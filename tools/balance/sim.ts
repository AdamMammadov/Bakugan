/**
 * How fair the Bakugan are: every one fights every other, many battles each, both played equally well.
 * tune.ts sets the cards with it, check.ts prints how fair they are (tools/balance/run.sh runs either).
 */
import { BAKUGAN, abilitiesOf, formBrawlG, type Entrant } from '../../src/data/bakugan'
import { gateDeck } from '../../src/data/gates'
import {
  chooseDuelMove, chooseGate, duelStep, setGate, startBattle, throwBakugan, type AiLevel, type Duel, type SideIndex,
} from '../../src/battle/engine'

export const seeded = (s: number) => () => {
  s = (s + 0x6d2b79f5) | 0
  let t = Math.imul(s ^ (s >>> 15), 1 | s)
  t = (t + Math.imul(t ^ (t >>> 7), 61 | t)) ^ t
  return ((t ^ (t >>> 14)) >>> 0) / 4294967296
}
/** One battle of a match, the Gate Card chosen as a brawler chooses it. */
export function battle(a: Entrant, b: Entrant, first: SideIndex, rng: () => number, level: AiLevel = { noise: 25, depth: 2 }): Duel {
  let m = startBattle([a], [b], [gateDeck([a]), gateDeck([b])], first, [1, 1])
  const g = chooseGate(m, level, rng)
  m = setGate(m, g.member, g.gate)
  m = throwBakugan(m, first, 0, rng)
  m = throwBakugan(m, first ? 0 : 1, 0, rng)
  let d = m.duel!
  for (let i = 0; i < 20 && !d.done; i++) d = duelStep(d, chooseDuelMove(d, level, rng)).duel
  return d
}

/** Share of battles each entrant wins against the field, and how the battles end. */
export function field(list: Entrant[], n: number, seed = 1) {
  const rng = seeded(seed)
  const wins = list.map(() => 0)
  const played = list.map(() => 0)
  const ends = { ko: 0, clash: 0, finisher: 0 }
  let moves = 0
  let total = 0
  for (let i = 0; i < list.length; i++)
    for (let j = i + 1; j < list.length; j++)
      for (let k = 0; k < n; k++) {
        const d = battle(list[i], list[j], (k % 2) as SideIndex, rng)
        const w = d.winner === 0 ? i : j
        wins[w]++
        played[i]++
        played[j]++
        ends[d.end!]++
        moves += d.moves
        total++
      }
  return { rate: wins.map((w, i) => w / played[i]), ends, moves: moves / total, total }
}

export const entrant = (id: string, form: number, cards: number, level?: number): Entrant => {
  const bakugan = BAKUGAN.find((b) => b.id === id)!
  const f = Math.min(form, bakugan.evolutions.length - 1)
  const e: Entrant = { bakugan, form: f, cards: abilitiesOf(bakugan, f).slice(0, cards).map((a) => a.id) }
  return level ? { ...e, bonusG: level - formBrawlG(e) } : e
}
