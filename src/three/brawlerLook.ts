import * as THREE from 'three'

/**
 * How the game's own people are lit and drawn: animation's clean tones in place of smooth shading. Each colour has a
 * shade of its own (skin goes warm, cloth goes deep), the edge between light and shade is crisp, hair carries a ring of
 * light that slides as you look round it, and a thin light runs along the far edge. The face is drawn on plates: eyes and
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
struct ToonMaterial { vec3 diffuseColor; vec3 shadeColor; float open; float kind; };
float gLit = 0.0;
float gAll = 0.0001;
void RE_Direct_Toon( const in IncidentLight directLight, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
  float w = dot( directLight.color, vec3( 0.333 ) );
  float turned = dot( geometryNormal, directLight.direction ) * 0.5 + 0.5;
  // what lies in a fold or under something falls into shade sooner; cloth has a softer step than skin
  float soft = material.kind < 0.17 ? 0.035 : 0.018;
  float k = smoothstep( 0.48 - soft, 0.48 + soft, turned - ( 1.0 - material.open ) * 0.55 );
  float deep = smoothstep( 0.20, 0.26, turned - ( 1.0 - material.open ) * 0.20 );
  vec3 shade = material.shadeColor * mix( 0.80, 1.0, deep );
  gLit += k * w; gAll += w;
  reflectedLight.directDiffuse += directLight.color * RECIPROCAL_PI * mix( shade, material.diffuseColor, k );
}
void RE_IndirectDiffuse_Toon( const in vec3 irradiance, const in vec3 geometryPosition, const in vec3 geometryNormal, const in vec3 geometryViewDir, const in vec3 geometryClearcoatNormal, const in ToonMaterial material, inout ReflectedLight reflectedLight ) {
  reflectedLight.indirectDiffuse += irradiance * RECIPROCAL_PI * mix( material.shadeColor, material.diffuseColor, 0.55 );
}
#define RE_Direct RE_Direct_Toon
#define RE_IndirectDiffuse RE_IndirectDiffuse_Toon
`
const MATERIAL = /* glsl */ `
ToonMaterial material;
#ifdef LOOK_FACE
  material.open = 1.0; material.kind = 0.35;
#else
  vec4 look = texture2D( lookMap, vMapUv );
  material.open = look.g; material.kind = look.b;
#endif
material.diffuseColor = diffuseColor.rgb;
{
  vec3 c = diffuseColor.rgb; float grey = dot( c, vec3( 0.299, 0.587, 0.114 ) );
  // the colour's own shade: deeper and fuller, a little towards violet; skin towards red
  vec3 s = mix( vec3( grey ), c, 1.18 ) * vec3( 0.50, 0.44, 0.62 );
  if ( material.kind > 0.17 && material.kind < 0.5 ) s = c * vec3( 0.80, 0.50, 0.46 );
  else if ( material.kind >= 0.5 && material.kind < 0.85 ) s = c * vec3( 0.56, 0.48, 0.60 );
  material.shadeColor = max( s, vec3( 0.0 ) );
}
`
const FINISH = /* glsl */ `
#ifndef LOOK_FACE
{
  vec3 V = normalize( vViewPosition ); vec3 N = normal; float lit = clamp( gLit / gAll, 0.0, 1.0 ); vec3 sky = ( viewMatrix * vec4( 0.0, 1.0, 0.0, 0.0 ) ).xyz;
  vec3 light = ( totalDiffuse / max( mix( material.shadeColor, material.diffuseColor, lit ), vec3( 0.02 ) ) ); light = min( light, vec3( 1.6 ) );
  if ( material.kind >= 0.5 && material.kind < 0.85 ) {
    // the ring of light on hair: hair runs down the head, so it shines where the look meets it halfway
    vec3 T = normalize( sky - N * dot( sky, N ) + 1e-4 ); vec3 H = normalize( V + sky * 0.95 ); float s = sqrt( max( 1.0 - dot( T, H ) * dot( T, H ), 0.0 ) ); float jag = ( material.kind - 0.70 ) * 0.55;
    float band = smoothstep( 0.975, 0.983, s + jag * 0.35 ) * step( 0.25, material.open ) * smoothstep( 0.05, 0.25, dot( N, V ) ); float core = smoothstep( 0.992, 0.996, s + jag * 0.30 );
    outgoingLight += light * band * ( 0.25 + 0.75 * lit ) * ( material.diffuseColor * 0.9 + vec3( 0.050, 0.042, 0.085 ) ) * ( 1.0 + core * 1.3 );
  }
  if ( material.kind >= 0.85 ) { vec3 H = normalize( V + sky * 0.7 + vec3( -0.35, 0.0, 0.0 ) ); float g = pow( max( dot( N, H ), 0.0 ), 42.0 ); outgoingLight += light * smoothstep( 0.35, 0.50, g ) * 0.42 * material.open; }
  // the light along the far edge, from above and behind
  float edge = 1.0 - max( dot( N, V ), 0.0 ); float up = dot( N, sky ) * 0.5 + 0.5; float rim = smoothstep( 0.66, 0.74, edge ) * smoothstep( 0.35, 0.62, up ) * material.open;
  outgoingLight += light * rim * ( material.diffuseColor * 0.55 + vec3( 0.035 ) );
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
    float crease = m.b * ( 1.0 - m.g ); float a = max( max( m.r, m.g ), crease * 0.75 ); c = mix( vec3( 0.34, 0.085, 0.070 ), c, clamp( m.g / max( a, 0.001 ), 0.0, 1.0 ) ); c = mix( c, uInk, m.r ); diffuseColor = vec4( c, a );
  } else {
    float a = max( m.r, max( m.g, m.b ) ); c = vec3( 0.125, 0.014, 0.018 ); c = mix( c, vec3( 0.97, 0.94, 0.92 ), m.g ); c = mix( c, vec3( 0.76, 0.14, 0.13 ), m.b * step( 0.5, m.r ) ); if ( m.r < 0.5 ) c = mix( c, vec3( 0.62, 0.20, 0.15 ), m.b * ( 1.0 - m.r * 2.0 ) ); diffuseColor = vec4( c, a );
  }
}
`

/** Gives the model its look. `light`: how much of the light it takes. */
export function dress(body: THREE.Object3D, light = '#f4f4f4', ink = '#1c1220'): Look {
  const made: THREE.Material[] = []
  const eyes: { uFrame: { value: number }; uGaze: { value: THREE.Vector2 } }[] = []
  let mouth: { uFrame: { value: number } } | null = null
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
        uIris: { value: new THREE.Vector4(-0.004, -0.03, 0.112, 0.15) },
        uInk: { value: new THREE.Color(ink) },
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
    } else own.lookMap = { value: old.metalnessMap }
    mat.onBeforeCompile = (s) => {
      Object.assign(s.uniforms, own)
      const need = (a: string, b: string) => {
        if (!s.fragmentShader.includes(a)) console.warn('brawlerLook: the toon shader has changed', a)
        s.fragmentShader = s.fragmentShader.replace(a, b)
      }
      need('#include <common>', `#include <common>\n${face ? 'uniform float uFrame; uniform vec2 uGaze; uniform float uEye; uniform float uSide; uniform vec2 uHalf; uniform vec4 uIris; uniform vec3 uInk;' : 'uniform sampler2D lookMap;'}`)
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
