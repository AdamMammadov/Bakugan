#!/bin/bash
# run.sh <file.ts> [arguments]: bundles a script of this folder for node and runs it (from the project's root)
set -e
out=$(mktemp -d)
npx rolldown "$1" --platform node --format esm -o "$out/a.mjs" --transform.define "import.meta.env.BASE_URL='/'" > "$out/log" 2>&1 || { tail -20 "$out/log"; exit 1; }
cat > "$out/boot.mjs" <<'JS'
Object.assign(globalThis, {
  window: globalThis,
  localStorage: { getItem: () => null, setItem() {}, removeItem() {} },
  location: { search: '', hostname: 'node', href: 'http://node/' },
  document: { addEventListener() {}, cookie: '' },
})
await import('./a.mjs')
JS
node "$out/boot.mjs" "${@:2}"
