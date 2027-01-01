import * as THREE from 'three'

/**
 * The game's own people (drawn by tools/brawlers): one skin on a skeleton, lit like animation (two flat tones) and moved
 * here. A pose says where the limbs point, in the model's own space: it faces +z, and its right hand (at -x) throws.
 * Feet stay where they are put: the legs bend to reach them.
 */
type V3 = readonly [number, number, number]
interface Arm {
  /** Which way the upper arm, the forearm and the back of the hand point; the fingers follow the forearm unless told. */
  up: V3
  fore: V3
  back: V3
  fingers?: V3
}
interface Pose {
  /** Hips: moved by, turned by (x: lean, y: turn, z: tilt). */
  hips: V3
  turn: V3
  spine: V3
  chest: V3
  head: V3
  R: Arm
  L: Arm
  /** Feet: forward, out to the side, lifted, turned out. */
  footR: readonly [number, number, number, number]
  footL: readonly [number, number, number, number]
}

const REST_R: Arm = { up: [-0.3, -0.95, 0.02], fore: [-0.1, -0.95, 0.3], back: [-1, 0, 0.1] }
const REST_L: Arm = { up: [0.3, -0.95, -0.04], fore: [0.1, -0.95, 0.28], back: [1, 0, 0.1] }

const IDLE: Pose = {
  hips: [0.018, -0.012, 0],
  turn: [0, 0.1, -0.03],
  spine: [0, 0, 0.03],
  chest: [-0.03, -0.05, 0.02],
  head: [0.02, -0.06, -0.02],
  R: REST_R,
  L: { up: [0.62, -0.74, -0.3], fore: [-0.52, -0.62, 0.5], back: [0.75, -0.3, 0.55] },
  footR: [0.05, 0.03, 0, 0.18],
  footL: [-0.02, 0.01, 0, 0.1],
}

export type RigPose = 'idle' | 'card' | 'point' | 'flinch' | 'cheer' | 'slump' | 'wind' | 'release' | 'follow' | 'clap' | 'wave' | 'fists' | 'head'

const POSES: Record<RigPose, Pose> = {
  idle: IDLE,
  // the card held high, the other fist low, one foot forward
  card: {
    hips: [0, -0.03, 0.02],
    turn: [0, 0.34, 0],
    spine: [-0.04, 0, 0],
    chest: [-0.1, 0.06, 0.06],
    head: [-0.06, -0.3, 0],
    R: { up: [-0.55, 0.62, 0.5], fore: [0.06, 0.96, 0.24], back: [0.1, 0.2, -1] },
    L: { up: [0.55, -0.78, -0.3], fore: [0.2, -0.5, 0.84], back: [0.9, 0.4, 0] },
    footR: [-0.14, 0.05, 0, 0.5],
    footL: [0.14, 0.04, 0, 0],
  },
  // the arm flung out at the opponent
  point: {
    hips: [0, -0.06, 0.07],
    turn: [0.06, 0.5, 0],
    spine: [0.04, 0.05, 0],
    chest: [0.03, 0.12, 0],
    head: [-0.04, -0.6, 0],
    R: { up: [-0.3, -0.06, 0.95], fore: [0.06, 0.06, 1], back: [-0.2, 1, 0] },
    L: { up: [0.6, -0.68, -0.42], fore: [0.1, -0.35, 0.93], back: [0.9, 0.4, 0] },
    footR: [-0.2, 0.06, 0, 0.7],
    footL: [0.24, 0.03, 0, 0],
  },
  // struck back: forearms up before the face, a step back
  flinch: {
    hips: [0, -0.09, -0.08],
    turn: [-0.14, -0.2, 0],
    spine: [0.1, 0, 0],
    chest: [0.16, 0, 0],
    head: [0.1, 0.1, 0.08],
    R: { up: [-0.3, -0.25, 0.9], fore: [0.36, 0.9, 0.2], back: [0, 0, 1] },
    L: { up: [0.34, -0.1, 0.92], fore: [-0.3, 0.92, 0.16], back: [0, 0, 1] },
    footR: [-0.26, 0.05, 0, 0.5],
    footL: [0.1, 0.05, 0, 0],
  },
  // the throwing fist punched into the air
  cheer: {
    hips: [0, -0.01, 0],
    turn: [0, 0.16, 0.03],
    spine: [-0.06, 0, -0.03],
    chest: [-0.14, 0, 0.06],
    head: [-0.16, -0.1, 0],
    R: { up: [-0.34, 0.92, 0.16], fore: [-0.08, 1, 0.08], back: [0, 0, -1] },
    L: { up: [0.62, -0.7, 0.1], fore: [0.1, 0.62, 0.78], back: [0.7, -0.4, 0.5] },
    footR: [0, 0.07, 0, 0.25],
    footL: [0.03, 0.07, 0, 0.25],
  },
  // shoulders down, looking at the ground
  slump: {
    hips: [0, -0.055, -0.03],
    turn: [0.05, -0.08, 0],
    spine: [0.2, 0, 0],
    chest: [0.24, 0, 0.03],
    head: [0.42, 0.06, 0],
    R: { up: [-0.14, -0.96, 0.24], fore: [0.02, -0.97, 0.22], back: [-1, 0, 0.3] },
    L: { up: [0.14, -0.96, 0.24], fore: [-0.02, -0.97, 0.22], back: [1, 0, 0.3] },
    footR: [-0.03, 0.02, 0, 0.1],
    footL: [0.05, 0.02, 0, 0.1],
  },
  // the throw: drawn back over the shoulder, let go, swung through
  wind: {
    hips: [-0.03, -0.05, -0.1],
    turn: [-0.08, -0.62, 0],
    spine: [-0.06, -0.14, 0],
    chest: [-0.1, -0.22, -0.06],
    head: [0, 0.85, 0],
    R: { up: [-0.6, 0.34, -0.74], fore: [0.1, 0.92, -0.38], back: [0, -0.3, -1] },
    L: { up: [0.36, 0.05, 0.93], fore: [0.1, 0.18, 0.98], back: [0.4, 0.9, 0] },
    footR: [-0.2, 0.05, 0, 0.8],
    footL: [0.18, 0.02, 0.12, 0],
  },
  release: {
    hips: [0, -0.1, 0.12],
    turn: [0.16, 0.5, 0],
    spine: [0.12, 0.12, 0],
    chest: [0.1, 0.2, 0.05],
    head: [-0.16, -0.66, 0],
    R: { up: [-0.3, 0.3, 0.9], fore: [0.02, 0.1, 1], back: [0, 1, 0.1] },
    L: { up: [0.66, -0.5, -0.56], fore: [0.56, -0.66, 0.4], back: [0.9, 0.3, 0] },
    footR: [-0.24, 0.05, 0.05, 0.5],
    footL: [0.32, 0.02, 0, 0],
  },
  follow: {
    hips: [0, -0.12, 0.13],
    turn: [0.24, 0.66, 0],
    spine: [0.2, 0.14, 0],
    chest: [0.14, 0.22, 0.05],
    head: [-0.3, -0.84, 0],
    R: { up: [0.16, -0.42, 0.9], fore: [0.62, -0.66, 0.42], back: [0.2, 0.9, 0.5] },
    L: { up: [0.7, -0.5, -0.5], fore: [0.5, -0.7, 0.2], back: [0.9, 0.3, 0] },
    footR: [-0.22, 0.05, 0.06, 0.5],
    footL: [0.32, 0.02, 0, 0],
  },
  // what a fan in the stands does
  clap: {
    ...IDLE,
    R: { up: [-0.34, -0.76, 0.56], fore: [0.5, 0.36, 0.78], back: [-1, 0, 0.5] },
    L: { up: [0.34, -0.76, 0.56], fore: [-0.5, 0.36, 0.78], back: [1, 0, 0.5] },
  },
  wave: { ...IDLE, R: { up: [-0.66, 0.5, 0.3], fore: [-0.3, 0.94, 0.16], back: [0, 0, -1] }, L: REST_L },
  fists: {
    ...IDLE,
    R: { up: [-0.72, 0.42, 0.34], fore: [-0.1, 0.98, 0.14], back: [0, 0, -1] },
    L: { up: [0.72, 0.42, 0.34], fore: [0.1, 0.98, 0.14], back: [0, 0, -1] },
  },
  head: {
    ...IDLE,
    R: { up: [-0.86, 0.2, 0.32], fore: [0.66, 0.74, 0.1], back: [-0.7, 0.6, 0.3] },
    L: { up: [0.86, 0.2, 0.32], fore: [-0.66, 0.74, 0.1], back: [0.7, 0.6, 0.3] },
  },
}

const v = (a: V3) => new THREE.Vector3(...a)
const euler = (e: V3) => new THREE.Quaternion().setFromEuler(new THREE.Euler(e[0], e[1], e[2], 'YXZ'))
/** Axes with y along `a` and z as near `b` as it can be. */
function axes(a: THREE.Vector3, b: THREE.Vector3) {
  const y = a.clone().normalize()
  const x = new THREE.Vector3().crossVectors(y, b).normalize()
  return new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, y, new THREE.Vector3().crossVectors(x, y)))
}

/** The two flat tones of animation: shadow, then light, with a narrow soft edge between them. */
let tones: THREE.DataTexture | null = null
function toneMap() {
  if (tones) return tones
  const n = 64
  const a = new Uint8Array(n * 4)
  for (let i = 0; i < n; i++) {
    const t = THREE.MathUtils.smoothstep(i / (n - 1), 0.51, 0.56)
    a.set([118 + 137 * t, 112 + 143 * t, 132 + 123 * t, 255], i * 4)
  }
  tones = new THREE.DataTexture(a, n, 1, THREE.RGBAFormat)
  tones.minFilter = tones.magFilter = THREE.LinearFilter
  tones.needsUpdate = true
  return tones
}

/** Is this one of the game's own people (a skeleton), not an older model that only turns its arms? */
export const hasRig = (o: THREE.Object3D) => !!o.getObjectByName('foreR')

/** Gives the model its animation look (`light`: how much of the light it takes). Returns the materials made, to be thrown away with it. */
export function inkAndTone(body: THREE.Object3D, light = '#dcdcdc') {
  const made: THREE.Material[] = []
  body.traverse((o) => {
    const m = o as THREE.Mesh
    if (!m.isMesh) return
    m.frustumCulled = false
    const old = m.material as THREE.MeshStandardMaterial
    if (!old.isMeshStandardMaterial) return
    const mat = new THREE.MeshToonMaterial({
      map: old.map,
      // a little under white, so bright arena lights leave the colours in
      color: light,
      gradientMap: toneMap(),
      emissive: '#ffffff',
      emissiveMap: old.emissiveMap,
    })
    m.material = mat
    made.push(mat)
  })
  return made
}

const BONES = ['body', 'spine', 'chest', 'neck', 'head', 'hair', 'strap', 'armR', 'foreR', 'handR', 'armL', 'foreL', 'handL', 'legR', 'shinR', 'footR', 'legL', 'shinL', 'footL'] as const
type Bone = (typeof BONES)[number]

class BrawlerRig {
  private bone = {} as Record<Bone, THREE.Object3D>
  /** Where each joint is when the model stands as it was drawn. */
  private rest = {} as Record<Bone, THREE.Vector3>
  private now = {} as Record<Bone, THREE.Quaternion>
  private hip = new THREE.Vector3()
  /** Something held in the throwing hand goes in here: y along the fingers, z out of the back of the hand. */
  readonly grip = new THREE.Group()
  private back: { R: THREE.Quaternion; L: THREE.Quaternion }

  constructor(body: THREE.Object3D) {
    for (const n of BONES) {
      const b = body.getObjectByName(n)
      if (!b) continue
      this.bone[n] = b
      const p = b.position.clone()
      for (let q = b.parent; q && BONES.includes(q.name as Bone); q = q.parent) p.add(q.position)
      this.rest[n] = p
      this.now[n] = new THREE.Quaternion()
    }
    const hand = (s: 'R' | 'L') => axes(this.limb(`fore${s}`, `hand${s}`), v([s === 'R' ? -1 : 1, 1, 0]))
    this.back = { R: hand('R'), L: hand('L') }
    this.grip.quaternion.copy(this.back.R)
    this.grip.position.copy(new THREE.Vector3(0, 0.1, -0.022).applyQuaternion(this.back.R))
    this.bone.handR.add(this.grip)
  }

  private limb(a: Bone, b: Bone) {
    return this.rest[b].clone().sub(this.rest[a]).normalize()
  }

  /** Takes the pose at once (a picture, a fan in the stands). */
  snap(name: RigPose) {
    this.to(name, 1, 0)
  }

  /** Moves towards a pose: `k` (0..1) is how much of the way this frame, `time` keeps it breathing. */
  to(name: RigPose, k: number, time: number) {
    const P = POSES[name]
    const breath = time ? Math.sin(time * 2.1) : 0
    const world = {} as Record<Bone, THREE.Quaternion>
    const set = (n: Bone, parent: Bone | null, w: THREE.Quaternion) => {
      const local = parent ? world[parent].clone().invert().multiply(w) : w
      this.now[n].slerp(local, k)
      this.bone[n].quaternion.copy(this.now[n])
      // what hangs on it follows where it really is now, not where it is going
      world[n] = parent ? world[parent].clone().multiply(this.now[n]) : this.now[n].clone()
    }
    const turned = (parent: Bone, e: V3) => world[parent].clone().multiply(euler(e))

    set('body', null, euler(P.turn))
    this.hip.lerp(v(P.hips), k)
    const mid = new THREE.Vector3(0, this.rest.legR.y, 0)
    const at = mid.clone().add(this.hip).add(new THREE.Vector3(0, breath * 0.002, 0))
    this.bone.body.position.copy(at.clone().sub(mid.clone().applyQuaternion(world.body)))
    set('spine', 'body', turned('body', [P.spine[0] + breath * 0.006, P.spine[1], P.spine[2]]))
    set('chest', 'spine', turned('spine', [P.chest[0] - breath * 0.014, P.chest[1], P.chest[2]]))
    set('neck', 'chest', turned('chest', [P.head[0] * 0.35, P.head[1] * 0.35, P.head[2] * 0.35]))
    const look = time ? Math.sin(time * 0.43) * 0.05 : 0
    set('head', 'neck', turned('neck', [P.head[0] * 0.65 + breath * 0.008, P.head[1] * 0.65 + look, P.head[2] * 0.65]))
    if (this.bone.hair) set('hair', 'head', turned('head', [-P.head[0] * 0.25 + (time ? Math.sin(time * 1.7) * 0.02 : 0), 0, time ? Math.sin(time * 1.1) * 0.015 : 0]))
    if (this.bone.strap) set('strap', 'body', turned('body', [-P.turn[0] - 0.02 + (time ? Math.sin(time * 1.9) * 0.03 : 0), 0, -P.turn[2]]))

    // the arms point where the body is turned
    for (const s of ['R', 'L'] as const) {
      const A = P[s]
      const dir = (a: V3) => v(a).normalize().applyQuaternion(world.body)
      const sway = s === 'R' ? breath * 0.012 : -breath * 0.012
      set(`arm${s}`, 'chest', new THREE.Quaternion().setFromUnitVectors(this.limb(`arm${s}`, `fore${s}`), dir([A.up[0] + sway, A.up[1], A.up[2]])))
      set(`fore${s}`, `arm${s}`, new THREE.Quaternion().setFromUnitVectors(this.limb(`fore${s}`, `hand${s}`), dir(A.fore)))
      set(`hand${s}`, `fore${s}`, axes(dir(A.fingers ?? A.fore), dir(A.back)).multiply(this.back[s].clone().invert()))
    }

    // the legs reach their feet
    for (const s of ['R', 'L'] as const) {
      const side = s === 'R' ? -1 : 1
      const [fwd, out, lift, yaw] = P[`foot${s}`]
      const hip = this.rest[`leg${s}`].clone().applyQuaternion(world.body).add(this.bone.body.position)
      const foot = this.rest[`foot${s}`].clone().add(new THREE.Vector3(side * out, lift, fwd))
      const a = this.rest[`leg${s}`].distanceTo(this.rest[`shin${s}`])
      const b = this.rest[`shin${s}`].distanceTo(this.rest[`foot${s}`])
      const reach = foot.clone().sub(hip)
      const d = Math.min(reach.length(), (a + b) * 0.9995)
      reach.normalize()
      const along = (a * a - b * b + d * d) / (2 * d)
      const pole = new THREE.Vector3(side * (0.12 + yaw * 0.6), 0, 1).applyAxisAngle(new THREE.Vector3(0, 1, 0), P.turn[1] * 0.4)
      pole.addScaledVector(reach, -pole.dot(reach)).normalize()
      const knee = hip.clone().addScaledVector(reach, along).addScaledVector(pole, Math.sqrt(Math.max(a * a - along * along, 0)))
      const ankle = hip.clone().addScaledVector(reach, d)
      set(`leg${s}`, 'body', new THREE.Quaternion().setFromUnitVectors(this.limb(`leg${s}`, `shin${s}`), knee.clone().sub(hip).normalize()))
      set(`shin${s}`, `leg${s}`, new THREE.Quaternion().setFromUnitVectors(this.limb(`shin${s}`, `foot${s}`), ankle.sub(knee).normalize()))
      set(`foot${s}`, `shin${s}`, euler([lift * 3, side * yaw, 0]))
    }
  }
}

const rigs = new WeakMap<THREE.Object3D, BrawlerRig>()
/** The skeleton of this copy of a model. */
export function rigOf(body: THREE.Object3D) {
  let r = rigs.get(body)
  if (!r) rigs.set(body, (r = new BrawlerRig(body)))
  return r
}
