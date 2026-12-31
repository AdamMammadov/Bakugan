/**
 * Sets every deck's card amounts so that no Bakugan is stronger than another: at the same G-Power each wins about half
 * its battles, with the three cards a new player has, with five and with all seven. A deck keeps its character (its kinds of
 * card, its big and its small ones); only how much they move changes. Writes src/data/balance.ts.
 *
 *   bash tools/balance/tune.sh
 */
import { readFileSync, writeFileSync } from 'node:fs'
import { BAKUGAN, type Ability, type Entrant } from '../../src/data/bakugan'
import { ORIGINAL_ABILITIES, ROSTER } from '../../src/data/roster'
import { field } from './sim'

/** The owner's own giant, never met by players, and its instant win stay as they are. */
const SKIP = ['dharak']
/** The G-Power the decks meet at, and what a usual card is worth there: first forms, evolutions. */
const STAGE = [
  { level: 490, usual: 125, min: 60, max: 210 },
  { level: 650, usual: 165, min: 80, max: 280 },
]
/** The card counts the decks are measured at; the cards a step adds make up for what it lacks. */
const STEPS = [3, 5, 7]
const stepOf = (i: number) => Math.max(0, STEPS.findIndex((n) => i < n || n === 7))
const ROUNDS = 26
/** The last rounds, whose amounts are averaged. */
const SETTLED = 10
const POLISH = 5

interface Deck {
  key: string
  id: string
  form: number
  stage: 0 | 1
  cards: Ability[]
  /** Amounts before rounding. */
  raw: number[]
}

const source = (id: string) => ORIGINAL_ABILITIES[id] ?? ROSTER.find((b) => b.id === id)!.abilities
const sourceForm = (id: string, form: number) => ROSTER.find((b) => b.id === id)?.evolutions[form]?.abilities

/** At most one nullify card among the first three and two among the first five: with more, there is nothing to fight with. */
function ordered(cards: Ability[]) {
  const c = [...cards]
  for (const [n, most] of [[3, 1], [5, 2]])
    for (let i = 0, shields = 0; i < n; i++) {
      if (c[i].type !== 'shield' || ++shields <= most) continue
      const j = c.findIndex((x, k) => k >= n && x.type !== 'shield')
      if (j < 0) break
      ;[c[i], c[j]] = [c[j], c[i]]
    }
  return c
}

/** A Bakugan's great card (the giant beam) stays its best: never under this many usual cards. */
const great = (a: Ability) => (a.effect === 'chaosBeam' ? 1.25 : 1)

/** A card's worth: a stolen G counts twice (one side loses it, the other gains it). */
const twice = (a: Ability) => (a.type === 'drain' ? 1.8 : 1)

function deck(id: string, form: number, stage: 0 | 1, key: string, from: Ability[]): Deck {
  const cards = ordered(from)
  const { usual } = STAGE[stage]
  const worth = cards.map((a) => (a.type === 'shield' ? 0 : Math.max(a.amount, 20) * twice(a)))
  const some = worth.filter(Boolean)
  const mean = Math.exp(some.reduce((n, w) => n + Math.log(w), 0) / some.length)
  // the same shape, less extreme: a 250 beside a 50 becomes about 160 beside 85
  const raw = cards.map((a, i) => (worth[i] ? (usual * great(a) * (worth[i] / mean) ** 0.4) / (a.type === 'drain' ? 1.6 : 1) : 0))
  return { key, id, form, stage, cards, raw }
}

const decks: Deck[] = []
for (const b of BAKUGAN) {
  if (SKIP.includes(b.id)) continue
  decks.push(deck(b.id, 0, 0, b.id, source(b.id)))
  b.evolutions.forEach((e, form) => {
    const own = sourceForm(b.id, form)
    if (form > 0 && (own || e.gPower > b.baseG)) decks.push(deck(b.id, form, 1, `${b.id}/${form}`, own ?? source(b.id)))
  })
}

const clamp = (n: number, lo: number, hi: number) => Math.min(hi, Math.max(lo, n))
/** Rounded to tens so that each step's cards keep their total. */
function rounded(d: Deck) {
  const { min, max } = STAGE[d.stage]
  let carry = 0
  return d.raw.map((r, i) => {
    if (STEPS.includes(i)) carry = 0
    if (!r) return 0
    const lo = great(d.cards[i]) > 1 ? STAGE[d.stage].usual * 1.15 : d.cards[i].type === 'drain' ? min * 0.65 : min
    const hi = d.cards[i].type === 'drain' ? max * 0.75 : max
    const want = clamp(r, lo, hi) + carry
    const n = Math.max(Math.round(want / 10) * 10, Math.ceil((lo - 5) / 10) * 10)
    carry = want - n
    return n
  })
}

const entrantOf = (d: Deck, n: number): Entrant => {
  const amounts = rounded(d)
  const abilities = d.cards.slice(0, n).map((a, i) => ({ ...a, amount: amounts[i] }))
  const b = BAKUGAN.find((x) => x.id === d.id)!
  const form = { ...b.evolutions[0], gPower: b.baseG, abilities }
  return { bakugan: { ...b, abilities, evolutions: [form] }, form: 0, bonusG: STAGE[d.stage].level - b.brawlG }
}

/** Tunes one stage's decks, all at once, and returns their amounts by card id. */
function tune(stage: 0 | 1) {
  const all = decks.filter((d) => d.stage === stage)
  const { min, max, usual } = STAGE[stage]
  const sum = all.map((d) => d.raw.map(() => 0))
  for (let round = 0; round < ROUNDS; round++) {
    const late = round / ROUNDS
    const n = Math.round((stage ? 6 : 2) * (1 + late))
    const step = 0.42 * (1 - late) ** 1.5 + 0.045
    const rate = STEPS.map((c, k) => field(all.map((d) => entrantOf(d, c)), n, 100 + 400 * k + round).rate)
    all.forEach((d, k) => {
      d.raw = d.raw.map((r, i) => r && clamp(r * Math.exp(-(rate[stepOf(i)][k] - 0.5) * step), min * 0.6, max * 1.02))
    })
    // keep the usual card's worth: only the differences between the decks are wanted
    const flat = all.flatMap((d) => d.raw.map((r, i) => (r ? r * (d.cards[i].type === 'drain' ? 1.6 : 1) : 0)).filter(Boolean))
    const drift = usual / (flat.reduce((a, b) => a + b, 0) / flat.length)
    for (const d of all) d.raw = d.raw.map((r) => r * drift ** 0.5)
    if (round >= ROUNDS - SETTLED) all.forEach((d, k) => d.raw.forEach((r, i) => (sum[k][i] += r / SETTLED)))
    if (round % 13 === 0 || round === ROUNDS - 1) {
      const far = (r: number[]) => `${Math.round(Math.min(...r) * 100)}–${Math.round(Math.max(...r) * 100)}%`
      console.log(`stage ${stage} round ${round}: ${rate.map((r, k) => `${STEPS[k]} cards ${far(r)}`).join(', ')}`)
    }
  }
  all.forEach((d, k) => {
    d.raw = sum[k]
    d.raw = rounded(d)
  })
  // the last touches, step by step: ten G more or less on one card of a deck still off, the fairest amounts kept
  STEPS.forEach((count, step) => {
    const best = all.map((d) => ({ off: 1, raw: d.raw }))
    for (let pass = 0; pass <= POLISH; pass++) {
      const rate = field(all.map((d) => entrantOf(d, count)), stage ? 24 : 10, 5000 + 40 * step + pass).rate
      all.forEach((d, k) => {
        const off = rate[k] - 0.5
        if (Math.abs(off) < best[k].off) best[k] = { off: Math.abs(off), raw: d.raw }
        d.raw = [...best[k].raw]
        if (pass === POLISH || best[k].off < 0.035) return
        const mine = d.raw.flatMap((r, i) => (r && stepOf(i) === step && great(d.cards[i]) === 1 ? [i] : []))
        if (mine.length) d.raw[mine[pass % mine.length]] -= 10 * Math.sign(off)
      })
    }
  })
  return Object.fromEntries(all.map((d) => [d.key, d.cards.map((a, i) => [a.id, rounded(d)[i]])]))
}

const [what, ...files] = process.argv.slice(2)
if (what !== 'write') writeFileSync(files[0], JSON.stringify(tune(what === '1' ? 1 : 0)))
else {
  const fair: Record<string, [string, number][]> = Object.assign({}, ...files.map((f) => JSON.parse(readFileSync(f, 'utf8'))))
  const body = decks.map((d) => `  '${d.key}': { ${fair[d.key].map(([id, n]) => `'${id}': ${n}`).join(', ')} },`).join('\n')
  writeFileSync(
    'src/data/balance.ts',
    `/**
 * Fair card amounts, in each deck's order: at the same G-Power every Bakugan wins about half its battles, with a new
 * player's three cards as with all seven. A key is a Bakugan's id, or id/form for an evolution's cards.
 * Written by tools/balance/tune.sh (it plays the battles out); run it again after adding a Bakugan or changing the rules.
 */
export const BALANCE: Record<string, Record<string, number>> = {
${body}
}
`,
  )
  console.log(decks.length, 'decks')
}
