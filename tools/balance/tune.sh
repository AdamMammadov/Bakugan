#!/bin/bash
# Sets the card amounts of every deck (tune.ts): first forms and evolutions side by side, then writes src/data/balance.ts
cd "$(dirname "$0")/../.."
t=$(mktemp -d)
bash tools/balance/run.sh tools/balance/tune.ts 0 "$t/0.json" & bash tools/balance/run.sh tools/balance/tune.ts 1 "$t/1.json" & wait
bash tools/balance/run.sh tools/balance/tune.ts write "$t/0.json" "$t/1.json"
