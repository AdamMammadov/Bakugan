// node tools/brawlers/fans.cjs [port] [folder of the models]: the picture the stands are filled from -> public/characters/fans.webp
const { chromium } = require('playwright')
const { execFileSync } = require('child_process')
const fs = require('fs'), path = require('path'), os = require('os')
const W = 192, OVER = 3, port = process.argv[2] || 5173, models = process.argv[3] || 'models/brawlers'
;(async () => {
  const dir = fs.mkdtempSync(path.join(os.tmpdir(), 'fans-'))
  const b = await chromium.launch({ args: ['--use-gl=angle', '--use-angle=swiftshader', '--enable-unsafe-swiftshader'] })
  const p = await b.newPage()
  p.on('pageerror', (e) => console.log('page', String(e).slice(0, 300)))
  await p.goto(`http://localhost:${port}/vite.svg`).catch(() => {})
  await p.goto(`http://localhost:${port}/`, { waitUntil: 'domcontentloaded' })
  const ids = await p.evaluate(async () => (await import('/src/three/fans.ts')).FANS)
  for (const [r, id] of ids.entries()) {
    const cells = await p.evaluate(async ([u, w, o]) => (await import('/tools/brawlers/fans.ts')).row(u, w, o), [`/${models}/${id}.glb`, W, OVER])
    cells.forEach((c, i) => fs.writeFileSync(path.join(dir, `${r}-${i}.png`), Buffer.from(c.split(',')[1], 'base64')))
    console.log(id, cells.length)
  }
  await b.close()
  execFileSync('python3', [path.join(__dirname, 'fans.py'), dir, String(ids.length), String(W), path.join(__dirname, '../../public/characters/fans.webp')], { stdio: 'inherit' })
  fs.rmSync(dir, { recursive: true })
})()
