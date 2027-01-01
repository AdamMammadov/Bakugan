// node tools/pack.mjs file.glb …: packs the meshes of a model file without losing anything: each mesh's triangles are put in a good
// order and its numbers written the short way (EXT_meshopt_compression, which the game's loader reads by itself). Pictures stay as they are.
import { readFileSync, writeFileSync } from 'node:fs'
import { createRequire } from 'node:module'
const need = createRequire(process.env.PACK_FROM ?? import.meta.url)
const { MeshoptEncoder } = need('meshoptimizer')
await MeshoptEncoder.ready
const SIZE = { 5120: 1, 5121: 1, 5122: 2, 5123: 2, 5125: 4, 5126: 4 }, WIDE = { SCALAR: 1, VEC2: 2, VEC3: 3, VEC4: 4, MAT4: 16 }, EXT = 'EXT_meshopt_compression'

for (const file of process.argv.slice(2)) {
  const b = readFileSync(file), n = b.readUInt32LE(12), g = JSON.parse(b.subarray(20, 20 + n)), bin = b.subarray(28 + n)
  if (g.extensionsUsed?.includes(EXT)) { console.log(file, 'is packed already'); continue }
  /** The numbers of an accessor, each element padded to a whole number of fours. */
  const read = (i) => {
    const a = g.accessors[i], v = g.bufferViews[a.bufferView], one = SIZE[a.componentType] * WIDE[a.type], step = v.byteStride ?? one, wide = (one + 3) & ~3, out = new Uint8Array(wide * a.count), from = (v.byteOffset ?? 0) + (a.byteOffset ?? 0)
    for (let k = 0; k < a.count; k++) out.set(bin.subarray(from + k * step, from + k * step + one), k * wide)
    return { data: out, wide, count: a.count }
  }
  const indices = (i) => { const a = g.accessors[i], v = g.bufferViews[a.bufferView], o = bin.byteOffset + (v.byteOffset ?? 0) + (a.byteOffset ?? 0), raw = bin.buffer.slice(o, o + a.count * SIZE[a.componentType]); return Uint32Array.from(a.componentType === 5125 ? new Uint32Array(raw) : a.componentType === 5123 ? new Uint16Array(raw) : new Uint8Array(raw)) }
  const packed = new Map(), shared = new Map()
  for (const m of g.meshes) for (const p of m.primitives) { const key = JSON.stringify(Object.values(p.attributes).sort()); shared.set(key, (shared.get(key) ?? 0) + 1) }
  const owners = new Map(); for (const key of shared.keys()) for (const i of JSON.parse(key)) owners.set(i, (owners.get(i) ?? 0) + 1)
  for (const m of g.meshes) for (const p of m.primitives) {
    const at = Object.values(p.attributes), alone = shared.get(JSON.stringify([...at].sort())) === 1 && at.every((i) => owners.get(i) === 1) && !p.targets && (p.mode ?? 4) === 4, ix = indices(p.indices)
    if (alone) {
      const [remap, unique] = MeshoptEncoder.reorderMesh(ix, true, true)
      for (const i of at) { const { data, wide, count } = read(i), out = new Uint8Array(wide * unique); for (let k = 0; k < count; k++) if (remap[k] !== 0xffffffff) out.set(data.subarray(k * wide, (k + 1) * wide), remap[k] * wide); g.accessors[i].count = unique; packed.set(i, { data: out, wide, count: unique }) }
      const small = unique <= 65535; g.accessors[p.indices].componentType = small ? 5123 : 5125; packed.set(p.indices, { ix, small })
    } else { for (const i of at) if (!packed.has(i)) packed.set(i, read(i)); packed.set(p.indices, { ix, small: g.accessors[p.indices].componentType !== 5125 }) }
  }
  const used = new Set(); for (const m of g.meshes) for (const p of m.primitives) for (const i of [p.indices, ...Object.values(p.attributes), ...(p.targets ?? []).flatMap((t) => Object.values(t))]) used.add(i)
  for (const s of g.skins ?? []) if (s.inverseBindMatrices !== undefined) used.add(s.inverseBindMatrices)
  for (const n of g.animations ?? []) for (const s of n.samplers) { used.add(s.input); used.add(s.output) }
  const out = [], views = []; let at = 0, plain = 0
  const put = (x) => { const o = at; out.push(Buffer.from(x.buffer, x.byteOffset, x.byteLength)); at += x.byteLength; const pad = -at & 3; if (pad) { out.push(Buffer.alloc(pad)); at += pad } return o }
  g.accessors.forEach((a, i) => {
    if (!used.has(i)) return
    const q = packed.get(i), was = a.byteOffset ?? 0; a.byteOffset = 0
    if (!q) { const v = g.bufferViews[a.bufferView], one = SIZE[a.componentType] * WIDE[a.type], o = (v.byteOffset ?? 0) + was; a.bufferView = views.push({ buffer: 0, byteOffset: put(bin.subarray(o, o + one * a.count)), byteLength: one * a.count }) - 1; return }
    const tri = !!q.ix, step = tri ? (q.small ? 2 : 4) : q.wide, count = tri ? q.ix.length : q.count, src = tri ? new Uint8Array((q.small ? Uint16Array.from(q.ix) : q.ix).buffer) : q.data, mode = tri ? 'TRIANGLES' : 'ATTRIBUTES', enc = MeshoptEncoder.encodeGltfBuffer(src, count, step, mode)
    a.bufferView = views.push({ buffer: 1, byteOffset: plain, byteLength: step * count, ...(tri ? { target: 34963 } : { byteStride: step, target: 34962 }), extensions: { [EXT]: { buffer: 0, byteOffset: put(enc), byteLength: enc.byteLength, byteStride: step, count, mode } } }) - 1; plain += (step * count + 3) & ~3
  })
  const place = new Map([...used].sort((a, b) => a - b).map((i, k) => [i, k])), to = (o, k) => { if (o[k] !== undefined) o[k] = place.get(o[k]) }   // (numbers no mesh uses are left out)
  for (const m of g.meshes) for (const p of m.primitives) { to(p, 'indices'); for (const o of [p.attributes, ...(p.targets ?? [])]) for (const k in o) to(o, k) }
  for (const s of g.skins ?? []) to(s, 'inverseBindMatrices')
  for (const n of g.animations ?? []) for (const s of n.samplers) { to(s, 'input'); to(s, 'output') }
  g.accessors = g.accessors.filter((_, i) => used.has(i))
  for (const im of g.images ?? []) { const v = g.bufferViews[im.bufferView], o = v.byteOffset ?? 0; im.bufferView = views.push({ buffer: 0, byteOffset: put(bin.subarray(o, o + v.byteLength)), byteLength: v.byteLength }) - 1 }
  g.bufferViews = views; g.buffers = [{ byteLength: at }, { byteLength: plain, extensions: { [EXT]: { fallback: true } } }]
  g.extensionsUsed = [...new Set([...(g.extensionsUsed ?? []), EXT])]; g.extensionsRequired = [...new Set([...(g.extensionsRequired ?? []), EXT])]
  let j = Buffer.from(JSON.stringify(g)); j = Buffer.concat([j, Buffer.alloc(-j.length & 3, 32)])
  const h = Buffer.alloc(20), c = Buffer.alloc(8); h.write('glTF'); h.writeUInt32LE(2, 4); h.writeUInt32LE(28 + j.length + at, 8); h.writeUInt32LE(j.length, 12); h.write('JSON', 16); c.writeUInt32LE(at); c.write('BIN\0', 4)
  const all = Buffer.concat([h, j, c, ...out]); writeFileSync(file, all); console.log(file, `${b.length >> 10} -> ${all.length >> 10} KB`)
}
