/** Prints how often each Bakugan players can meet wins at the same G-Power: bash tools/balance/run.sh tools/balance/check.ts */
import { BAKUGAN } from '../../src/data/bakugan'
import { entrant, field } from './sim'

for (const [cards, form, level] of [[3, 0, 490], [5, 0, 490], [7, 0, 490], [3, 1, 650], [7, 1, 650]] as const) {
  if (process.argv[2] && +process.argv[2] !== form) continue
  const list = BAKUGAN.filter((b) => b.id !== 'dharak' && (!form || (b.evolutions[1]?.gPower ?? 0) > b.baseG)).map((b) => entrant(b.id, form, cards, level))
  const r = field(list, form ? 40 : 16, 7)
  const rows = list.map((e, i) => [r.rate[i], e.bakugan.id] as const).sort((a, b) => b[0] - a[0])
  console.log(`\n${cards} cards, ${form ? 'evolved' : 'first form'}: ${JSON.stringify(r.ends)}, ${r.moves.toFixed(1)} moves a battle`)
  console.log(rows.map(([v, id]) => `${Math.round(v * 100)}% ${id}`).join(' · '))
}
