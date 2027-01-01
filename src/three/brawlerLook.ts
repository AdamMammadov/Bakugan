import * as THREE from 'three'

/**
 * How the game's own people are lit and drawn: animation's clean tones over real stuff. Each colour has a shade of its
 * own (skin goes warm, cloth goes deep); skin and hair keep a drawing's edge between light and shade, cloth rounds off
 * softly and shows what it is woven of; hair carries a ring of light that slides as you look round it, and a thin light
 * runs along the far edge. The face is drawn on plates: eyes and
 * a mouth that change, kept as masks in one picture (tools/brawlers/person.py) and coloured here.
 */

/** What one brawler's look changes from moment to moment. */
export interface Look {
  made: THREE.Material[]
  /** Which drawing each eye shows, and the mouth (see `EYES`, `MOUTHS`). */
  eyes(frame: number): void
  mouth(frame: number): void
  /** Where the eyes look: to its left, up (-1..1). */
  gaze(x: number, y: number): void
}
export const EYES = { open: 0, half: 1, shut: 2, happy: 3, stare: 4, wince: 5, sad: 6, narrow: 7 } as const
export const MOUTHS = { smile: 0, grin: 1, shout: 2, grit: 3, down: 4, talk: 5, pleased: 6, smirk: 7 } as const

const TONES = /* glsl */ `
varying vec3 vViewPosition;
struct ToonMaterial { vec3 diffuseColor; vec3 shadeColor; float open; float kind; float gloss; float shine; };
float gLit = 0.0;
float gAll = 0.0001;
vec3 gShine = vec3( 0.0 );
void RE_Direct_Toon( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
  float w = dot( directLight.color, vec3( 0.333 ) ); bool cloth = material.kind < 0.17; bool skin = material.kind > 0.17 && material.kind < 0.5;
  float turned = dot( geometryNormal, directLight.direction ) * 0.5 + 0.5; float in_ = turned - ( 1.0 - material.open ) * ( cloth ? 0.42 : 0.55 );
  // cloth rounds off softly, with the hint of an edge; skin and hair keep the crisp edge of a drawing, a little blurred
  float soft = skin ? 0.055 : 0.030; float crisp = smoothstep( 0.48 - soft, 0.48 + soft, in_ ); float round_ = smoothstep( 0.28, 0.80, in_ );
  float k = cloth ? mix( round_, crisp, 0.38 ) : ( material.kind > 0.85 ? mix( round_, crisp, 0.55 ) : skin ? mix( smoothstep( 0.30, 0.98, in_ ), crisp, 0.50 ) : mix( round_, crisp, 0.62 ) );
  float deep = smoothstep( 0.10, 0.34, in_ + 0.06 ); vec3 shade = material.shadeColor * mix( 0.72, 1.0, deep );
  gLit += k * w; gAll += w;
  vec3 c = mix( shade, material.diffuseColor, k );
  // light runs through skin: along the edge of the shade it glows red
  if ( skin ) c += material.diffuseColor * vec3( 0.20, 0.015, -0.02 ) * smoothstep( 0.05, 0.40, ( material.diffuseColor.r - material.diffuseColor.b ) / max( material.diffuseColor.r, 0.02 ) ) * ( 1.0 - smoothstep( 0.0, 0.085, abs( in_ - 0.455 ) ) );
  reflectedLight.directDiffuse += directLight.color * RECIPROCAL_PI * c;
  vec3 h = normalize( directLight.direction + geometryViewDir ); float n = max( dot( geometryNormal, h ), 0.0 );
  gShine += directLight.color * RECIPROCAL_PI * pow( n, material.gloss ) * material.shine * k;
}
void RE_IndirectDiffuse_Toon( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
  reflectedLight.indirectDiffuse += irradiance * RECIPROCAL_PI * mix( material.shadeColor, material.diffuseColor, 0.55 ) * ( 0.45 + 0.55 * material.open );
}
#define RE_Direct RE_Direct_Toon
#define RE_IndirectDiffuse RE_IndirectDiffuse_Toon
`
/** What it is woven of: twill, knit, nylon, fleece, leather, laid over the thing from its three sides. */
const WEAVE = /* glsl */ `
float weaveAt( float layer, float size ) {
  vec3 b = pow( abs( normalize( vFlatNormal ) ), vec3( 5.0 ) ); b /= b.x + b.y + b.z; vec3 p = vFlat / size;
  return texture( weaveMap, vec3( p.zy, layer ) ).r * b.x + texture( weaveMap, vec3( p.xz, layer ) ).r * b.y + texture( weaveMap, vec3( p.xy, layer ) ).r * b.z;
}
`
const MATERIAL = /* glsl */ `
ToonMaterial material; material.gloss = 20.0; material.shine = 0.0;
#ifdef LOOK_FACE
  material.open = 1.0; material.kind = 0.35;
#else
  vec4 look = texture2D( lookMap, vMapUv );
  material.open = look.g; material.kind = look.b; float cloth = look.r; float grain = 0.5;
  if ( cloth < 0.93 ) {
    float l = floor( cloth * 5.0 + 0.5 ); float size = l < 0.5 ? 0.062 : l < 1.5 ? 0.085 : l < 2.5 ? 0.070 : l < 3.5 ? 0.060 : 0.050; grain = weaveAt( l, size );
    float deep = l < 0.5 ? 0.00050 : l < 1.5 ? 0.00075 : l < 2.5 ? 0.00022 : l < 3.5 ? 0.00100 : 0.00030;
    vec3 dx = dFdx( - vViewPosition ), dy = dFdy( - vViewPosition ); vec2 dh = vec2( dFdx( grain ), dFdy( grain ) ) * deep; vec3 r1 = cross( dy, normal ), r2 = cross( normal, dx ); float det = dot( dx, r1 );
    normal = normalize( abs( det ) * normal - sign( det ) * ( dh.x * r1 + dh.y * r2 ) );
    diffuseColor.rgb *= 1.0 + ( grain - 0.5 ) * ( l < 1.5 ? 0.42 : l < 2.5 ? 0.16 : 0.26 );
    if ( l > 1.5 && l < 2.5 ) { material.gloss = 13.0; material.shine = 0.085; }
    else if ( l > 3.5 ) { material.gloss = 26.0; material.shine = 0.20; }
  } else if ( material.kind > 0.85 ) { material.gloss = 70.0; material.shine = 0.55; }
  else if ( material.kind > 0.17 && material.kind < 0.5 ) { material.gloss = 16.0; material.shine = 0.045; }
#endif
material.diffuseColor = diffuseColor.rgb;
{
  vec3 c = diffuseColor.rgb; float grey = dot( c, vec3( 0.299, 0.587, 0.114 ) );
  // the colour's own shade: deeper and fuller, a little towards violet; skin towards red (bloodless skin towards violet)
  vec3 s = mix( vec3( grey ), c, 1.12 ) * vec3( 0.46, 0.42, 0.54 );
  if ( material.kind > 0.17 && material.kind < 0.5 ) { float blood = smoothstep( 0.05, 0.40, ( c.r - c.b ) / max( c.r, 0.02 ) ); s = c * mix( vec3( 0.50, 0.45, 0.62 ), vec3( 0.76, 0.47, 0.41 ), blood ); }
  else if ( material.kind >= 0.5 && material.kind < 0.85 ) s = c * vec3( 0.50, 0.43, 0.54 );
  material.shadeColor = max( s, vec3( 0.0 ) );
}
`
const FINISH = /* glsl */ `
#ifndef LOOK_FACE
{
  vec3 V = normalize( vViewPosition ); vec3 N = normal; float lit = clamp( gLit / gAll, 0.0, 1.0 ); vec3 sky = ( viewMatrix * vec4( 0.0, 1.0, 0.0, 0.0 ) ).xyz;
  vec3 light = ( totalDiffuse / max( mix( material.shadeColor, material.diffuseColor, lit ), vec3( 0.02 ) ) ); light = min( light, vec3( 1.6 ) ); float facing = max( dot( N, V ), 0.0 );
  if ( material.kind >= 0.5 && material.kind < 0.85 ) {
    // the ring of light on hair: hair runs down the head, so it shines where the look meets it halfway, strand by strand
    vec3 T = normalize( sky - N * dot( sky, N ) + 1e-4 ); vec3 H = normalize( V + sky * 0.95 ); float s = sqrt( max( 1.0 - dot( T, H ) * dot( T, H ), 0.0 ) ); float jag = ( material.kind - 0.70 ) * 0.55;
    float band = smoothstep( 0.955, 0.988, s + jag * 0.42 ) * step( 0.25, material.open ) * smoothstep( 0.05, 0.30, facing ); float core = smoothstep( 0.988, 0.998, s + jag * 0.36 );
    outgoingLight += light * band * ( 0.20 + 0.80 * lit ) * ( material.diffuseColor * 0.75 + vec3( 0.046, 0.040, 0.072 ) ) * ( 0.85 + core * 1.3 );
  }
  outgoingLight += gShine * ( material.kind > 0.85 ? vec3( 1.0 ) : mix( vec3( 1.0 ), material.diffuseColor, 0.3 ) ) * material.open;
  float edge = 1.0 - facing; float up = dot( N, sky ) * 0.5 + 0.5;
  // the nap of cloth takes the light from the side
  if ( material.kind < 0.17 ) outgoingLight += light * pow( edge, 3.0 ) * 0.15 * material.open * ( material.diffuseColor + vec3( 0.02 ) );
  // the light along the far edge, from above and behind
  float rim = smoothstep( 0.60, 0.82, edge ) * smoothstep( 0.35, 0.66, up ) * material.open; outgoingLight += light * rim * ( material.diffuseColor * 0.50 + vec3( 0.030 ) );
}
#endif
`
const FACE = /* glsl */ `
{
  // one cell of the picture: R what is drawn dark, G the white (or teeth), B shade, crease or tongue
  vec2 at = vec2( mod( uFrame, 4.0 ), floor( uFrame / 4.0 ) ); vec3 m = texture2D( map, ( at + clamp( vMapUv, 0.004, 0.996 ) ) / vec2( 4.0, 5.0 ) ).rgb; vec3 c;
  if ( uEye > 0.5 ) {
    vec2 p = ( vMapUv * 2.0 - 1.0 ) * vec2( uHalf.x, -uHalf.y ); vec2 q = ( p - uIris.xy - vec2( uGaze.x * uSide * 0.040, uGaze.y * 0.030 ) ) / uIris.zw; q.x *= uSide; float r = length( q );
    vec3 iris = texture2D( map, ( vec2( q.x, -q.y ) / 1.04 * 0.5 + 0.5 + vec2( 0.0, 4.0 ) ) / vec2( 4.0, 5.0 ) ).rgb; iris = pow( iris, vec3( 2.2 ) );
    c = mix( vec3( 0.95, 0.93, 0.95 ), iris, 1.0 - smoothstep( 0.965, 1.0, r ) ); c *= mix( vec3( 1.0 ), vec3( 0.50, 0.46, 0.66 ), m.b * m.g );
    float crease = m.b * ( 1.0 - m.g ); float a = max( max( m.r, m.g ), crease * 0.75 ); c = mix( uCrease, c, clamp( m.g / max( a, 0.001 ), 0.0, 1.0 ) ); c = mix( c, uInk, m.r ); diffuseColor = vec4( c, a );
  } else {
    float a = max( m.r, max( m.g, m.b ) ); c = vec3( 0.125, 0.014, 0.018 ); c = mix( c, vec3( 0.97, 0.94, 0.92 ), m.g ); c = mix( c, vec3( 0.76, 0.14, 0.13 ), m.b * step( 0.5, m.r ) ); if ( m.r < 0.5 ) c = mix( c, uCrease * 1.9, m.b * ( 1.0 - m.r * 2.0 ) ); diffuseColor = vec4( c, a );
  }
}
`

/** The five weaves as heights (0..1, .5 in the middle), each repeating without a seam. */
let weave: THREE.DataArrayTexture | null = null
function weaves() {
  if (weave) return weave
  const n = 256
  const data = new Uint8Array(n * n * 5)
  const hash = (x: number, y: number, k: number) => {
    let h = Math.imul(x, 374761393) ^ Math.imul(y, 668265263) ^ Math.imul(k, 1274126177)
    h = Math.imul(h ^ (h >>> 13), 1274126177)
    return ((h ^ (h >>> 16)) & 1023) / 1023
  }
  const noise = (x: number, y: number, f: number, k: number) => {
    const u = (x / n) * f, v = (y / n) * f
    const i = Math.floor(u), j = Math.floor(v)
    const s = (u - i) ** 2 * (3 - 2 * (u - i)), t = (v - j) ** 2 * (3 - 2 * (v - j))
    const g = (a: number, b: number) => hash((i + a) % f, (j + b) % f, k)
    return (g(0, 0) * (1 - s) + g(1, 0) * s) * (1 - t) + (g(0, 1) * (1 - s) + g(1, 1) * s) * t
  }
  const wave = (a: number) => 0.5 + 0.5 * Math.cos(a * Math.PI * 2)
  const cell = (x: number, y: number, f: number) => {
    const u = (x / n) * f, v = (y / n) * f
    let a = 9, b = 9
    for (let i = -1; i < 2; i++)
      for (let j = -1; j < 2; j++) {
        const c = Math.floor(u) + i, d = Math.floor(v) + j
        const q = Math.hypot(c + hash((c + f) % f, (d + f) % f, 7) - u, d + hash((c + f) % f, (d + f) % f, 8) - v)
        if (q < a) [a, b] = [q, a]
        else if (q < b) b = q
      }
    return Math.min(1, (b - a) * 2.6)
  }
  for (let y = 0; y < n; y++)
    for (let x = 0; x < n; x++) {
      const o = y * n + x
      // twill: cords running aslant, each thread of its own thickness
      const warp = Math.floor(x / 4), slub = noise(x, y, 64, 1)
      const twill = 0.62 * wave((x + y) / 8) ** 0.8 + 0.2 * wave((x - y * 3) / 8) + 0.34 * (hash(warp, 0, 2) - 0.5) + 0.3 * (slub - 0.5)
      // knit: rows of little vees
      const cx = ((x % 16) / 16 - 0.5) * 2, row = y / 16 - Math.abs(cx) * 0.55
      const knit = (0.25 + 0.75 * wave(row)) * (1 - Math.abs(Math.abs(cx) - 0.5) * 1.35) * (0.9 + 0.25 * (hash(Math.floor(x / 16), Math.floor(y / 16), 3) - 0.5)) + 0.16 * noise(x, y, 64, 4)
      // nylon: a fine even weave with a stronger thread every so often
      const rip = Math.max(x % 32 < 2 ? 1 : 0, y % 32 < 2 ? 1 : 0)
      const nylon = 0.34 + 0.26 * wave(x / 4) * wave(y / 4) + 0.34 * rip + 0.12 * (noise(x, y, 32, 5) - 0.5)
      const fleece = 0.5 * noise(x, y, 32, 6) + 0.34 * noise(x, y, 64, 9) + 0.22 * noise(x, y, 128, 10)
      const leather = 0.25 + 0.6 * cell(x, y, 28) + 0.16 * (noise(x, y, 64, 11) - 0.5)
      ;[twill, knit, nylon, fleece, leather].forEach((h, k) => (data[k * n * n + o] = Math.max(0, Math.min(255, h * 255))))
    }
  // every weave is as light as it is dark, so from afar it changes nothing
  for (let k = 0; k < 5; k++) {
    const part = data.subarray(k * n * n, (k + 1) * n * n)
    const mean = part.reduce((a, b) => a + b, 0) / part.length
    part.forEach((v, i) => (part[i] = Math.max(0, Math.min(255, v - mean + 127.5))))
  }
  weave = new THREE.DataArrayTexture(data, n, n, 5)
  weave.format = THREE.RedFormat
  weave.wrapS = weave.wrapT = THREE.RepeatWrapping
  weave.minFilter = THREE.LinearMipmapLinearFilter
  weave.magFilter = THREE.LinearFilter
  weave.generateMipmaps = true
  weave.anisotropy = 4
  weave.needsUpdate = true
  return weave
}

/** Gives the model its look. `light`: how much of the light it takes. */
export function dress(body: THREE.Object3D, light = '#f4f4f4', ink = '#1c1220'): Look {
  const made: THREE.Material[] = []
  const eyes: { uFrame: { value: number }; uGaze: { value: THREE.Vector2 } }[] = []
  let mouth: { uFrame: { value: number } } | null = null
  // what the model says of its own face: where the iris lies, the colour of a fold of its skin
  const known = (body.getObjectByName('body')?.userData ?? {}) as { iris?: [number, number, number, number]; crease?: [number, number, number] }
  body.traverse((o) => {
    const m = o as THREE.Mesh
    if (!m.isMesh) return
    m.frustumCulled = false
    const old = m.material as THREE.MeshStandardMaterial
    if (!old.isMeshStandardMaterial) return
    // (the loader may have put a number after the name to keep it unlike others)
    const name = (m.userData.name as string | undefined) ?? m.name
    const face = name.startsWith('face')
    const mat = new THREE.MeshToonMaterial({ map: old.map, color: light, emissive: face ? '#000000' : '#ffffff', emissiveMap: face ? null : old.emissiveMap })
    const own: Record<string, THREE.IUniform> = {}
    if (face) {
      const eye = name.startsWith('faceEye')
      if (old.map) old.map.colorSpace = THREE.NoColorSpace
      const u = {
        uFrame: { value: eye ? 0 : 8 },
        uGaze: { value: new THREE.Vector2() },
        uEye: { value: eye ? 1 : 0 },
        uSide: { value: name.endsWith('R') ? -1 : 1 },
        uHalf: { value: new THREE.Vector2(0.3, 0.3) },
        uIris: { value: new THREE.Vector4(...(known.iris ?? [-0.004, -0.03, 0.112, 0.15])) },
        uInk: { value: new THREE.Color(ink) },
        uCrease: { value: new THREE.Vector3(...(known.crease ?? [0.34, 0.085, 0.07])) },
      }
      Object.assign(own, u)
      if (eye) eyes.push(u)
      else mouth = u
      mat.transparent = true
      mat.depthWrite = false
      mat.polygonOffset = true
      mat.polygonOffsetFactor = -2
      mat.polygonOffsetUnits = -4
      mat.defines = { ...mat.defines, LOOK_FACE: '' }
      m.renderOrder = 2
    } else {
      // (the points are kept as fractions of the model's size; its bones know the size)
      const unit = (m as THREE.SkinnedMesh).skeleton?.boneInverses[0]?.elements[0] ?? 1
      Object.assign(own, { lookMap: { value: old.metalnessMap }, weaveMap: { value: weaves() }, uUnit: { value: unit } })
      mat.normalMap = old.normalMap
      mat.normalScale.copy(old.normalScale)
    }
    mat.onBeforeCompile = (s) => {
      Object.assign(s.uniforms, own)
      const need = (a: string, b: string) => {
        if (!s.fragmentShader.includes(a)) console.warn('brawlerLook: the toon shader has changed', a)
        s.fragmentShader = s.fragmentShader.replace(a, b)
      }
      need('#include <common>', `#include <common>\n${face ? 'uniform float uFrame; uniform vec2 uGaze; uniform float uEye; uniform float uSide; uniform vec2 uHalf; uniform vec4 uIris; uniform vec3 uInk; uniform vec3 uCrease;' : `uniform sampler2D lookMap; uniform mediump sampler2DArray weaveMap; varying vec3 vFlat; varying vec3 vFlatNormal;\n${WEAVE}`}`)
      if (!face) s.vertexShader = s.vertexShader.replace('#include <common>', '#include <common>\nuniform float uUnit; varying vec3 vFlat; varying vec3 vFlatNormal;').replace('#include <begin_vertex>', '#include <begin_vertex>\nvFlat = position * uUnit; vFlatNormal = normal;')
      need('#include <lights_toon_pars_fragment>', TONES)
      need('#include <lights_toon_fragment>', MATERIAL)
      if (face) need('#include <map_fragment>', `${FACE}\ndiffuseColor.rgb *= diffuse;`)
      need('vec3 outgoingLight = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse + totalEmissiveRadiance;', `vec3 totalDiffuse = reflectedLight.directDiffuse + reflectedLight.indirectDiffuse;\nvec3 outgoingLight = totalDiffuse + totalEmissiveRadiance;\n${FINISH}`)
    }
    mat.customProgramCacheKey = () => (face ? 'brawler-face' : 'brawler')
    m.material = mat
    made.push(mat)
  })
  return {
    made,
    eyes: (f) => eyes.forEach((e) => (e.uFrame.value = f)),
    mouth: (f) => {
      if (mouth) mouth.uFrame.value = 8 + f
    },
    gaze: (x, y) => eyes.forEach((e) => e.uGaze.value.set(x, y)),
  }
}
