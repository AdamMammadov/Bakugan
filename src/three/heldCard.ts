import * as THREE from 'three'

/** The card a brawler holds up: a dark face in a bright frame, with a burst of its element's colour. Drawn once a colour. */
const faces = new Map<string, THREE.CanvasTexture>()
function face(color: string) {
  const had = faces.get(color)
  if (had) return had
  const [W, H] = [320, 448]
  const c = document.createElement('canvas')
  c.width = W
  c.height = H
  const g = c.getContext('2d')!
  const tone = new THREE.Color(color)
  const at = (light: number, a = 1) => {
    const t = light > 0 ? tone.clone().lerp(new THREE.Color('#fff6e6'), light) : tone.clone().multiplyScalar(1 + light)
    return `rgba(${[t.r, t.g, t.b].map((v) => Math.round(Math.pow(v, 1 / 2.2) * 255)).join(',')},${a})`
  }
  const sheet = (m: number, r: number) => {
    g.beginPath()
    g.roundRect(m, m, W - 2 * m, H - 2 * m, r)
  }
  sheet(2, 26)
  g.fillStyle = '#f4efe6'
  g.fill()
  sheet(12, 18)
  g.fillStyle = at(-0.1)
  g.fill()
  sheet(20, 13)
  g.fillStyle = '#140e18'
  g.fill()
  g.save()
  g.clip()
  // light out of the middle, and rays of two lengths
  const [x, y] = [W / 2, H * 0.43]
  const glow = g.createRadialGradient(x, y, 8, x, y, 230)
  glow.addColorStop(0, at(0.75))
  glow.addColorStop(0.28, at(0.1, 0.95))
  glow.addColorStop(0.7, at(-0.6, 0.75))
  glow.addColorStop(1, at(-0.85, 0.3))
  g.fillStyle = glow
  g.fillRect(0, 0, W, H)
  for (let i = 0; i < 20; i++) {
    const a = (i / 20) * Math.PI * 2 + 0.11
    const far = i % 2 ? 300 : 170
    const w = i % 2 ? 0.05 : 0.085
    g.beginPath()
    g.moveTo(x + Math.cos(a - w) * 50, y + Math.sin(a - w) * 50)
    g.lineTo(x + Math.cos(a) * far, y + Math.sin(a) * far)
    g.lineTo(x + Math.cos(a + w) * 50, y + Math.sin(a + w) * 50)
    g.fillStyle = at(0.35, i % 2 ? 0.5 : 0.8)
    g.fill()
  }
  // power rising: three arrowheads, one over another, in a six-sided plate
  const plate = (r: number) => {
    g.beginPath()
    for (let i = 0; i < 6; i++) g.lineTo(x + Math.sin((i * Math.PI) / 3) * r, y - Math.cos((i * Math.PI) / 3) * r)
    g.closePath()
  }
  plate(84)
  g.fillStyle = at(0.5)
  g.fill()
  plate(74)
  g.fillStyle = '#140e18'
  g.fill()
  for (let i = 0; i < 3; i++) {
    const top = y - 44 + i * 27
    const w = 44 - i * 7
    g.beginPath()
    g.moveTo(x, top)
    g.lineTo(x + w, top + w * 0.62)
    g.lineTo(x + w, top + w * 0.62 + 17)
    g.lineTo(x, top + 19)
    g.lineTo(x - w, top + w * 0.62 + 17)
    g.lineTo(x - w, top + w * 0.62)
    g.closePath()
    g.fillStyle = at(0.7 - i * 0.32)
    g.fill()
  }
  // the text field
  g.fillStyle = 'rgba(20,14,24,0.86)'
  g.fillRect(20, H * 0.76, W, H)
  g.fillStyle = at(0.5)
  g.fillRect(20, H * 0.76, W, 5)
  g.fillStyle = '#efe7da'
  for (const [i, w] of [200, 168, 110].entries()) g.fillRect(42, H * 0.76 + 26 + i * 20, w, 8)
  g.restore()
  const t = new THREE.CanvasTexture(c)
  t.colorSpace = THREE.SRGBColorSpace
  t.anisotropy = 8
  faces.set(color, t)
  return t
}

/** The card itself, standing on its foot. */
export function heldCard(color: string) {
  const shape = new THREE.PlaneGeometry(0.19, 0.266)
  shape.translate(0, 0.133, 0)
  const m = new THREE.Mesh(shape, new THREE.MeshBasicMaterial({ map: face(color), alphaTest: 0.5, side: THREE.DoubleSide, toneMapped: false }))
  m.castShadow = true
  return m
}
