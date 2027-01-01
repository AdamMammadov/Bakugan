/** One deck against the whole field: bash tools/balance/run.sh tools/balance/one.ts <bakugan id> <form> */
import { BAKUGAN } from '../../src/data/bakugan'
import { battle, entrant, seeded } from './sim'

const [id, form] = [process.argv[2], +(process.argv[3] ?? 0)]
for (const cards of [3, 4, 5, 6, 7]) {
  const rng = seeded(11)
  const level = form ? 650 : 490
  const me = entrant(id, form, cards, level)
  let wins = 0
  let n = 0
  for (const b of BAKUGAN) {
    if (b.id === id) continue
    for (let k = 0; k < 160; k++, n++) wins += battle(me, entrant(b.id, form, cards, level), (k % 2) as 0 | 1, rng).winner === 0 ? 1 : 0
  }
  console.log(`${id}/${form} with ${cards} cards: ${Math.round((wins / n) * 100)}%`)
}
