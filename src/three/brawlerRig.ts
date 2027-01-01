import * as THREE from 'three'
import { ACTING } from './brawlerActing'
import { dress, EYES, MOUTHS, type Look } from './brawlerLook'

/**
 * The game's own people (drawn by tools/brawlers): one skin on a skeleton, moved here. A pose says where the limbs point,
 * in the model's own space: it faces +z, and its right hand (at -x) throws. Every joint is a spring, so a move starts
 * late, runs over a little and settles; hair, jacket and strap trail behind. Feet stay where they are put: the legs bend
 * to reach them. Between moves it breathes, blinks, looks about and plays with its ball. How each one stands and what it
 * does to pass the time is its own (`brawlerActing.ts`); places on the body are given for a body of the first one's size.
 */
export type V3 = readonly [number, number, number]
export type Hand = 'hook' | 'relax' | 'fist' | 'point' | 'open' | 'hold' | 'grip' | 'splay'
export interface Arm {
  /** Which way the upper arm and the forearm point… */
  up?: V3
  fore?: V3
  /** …or where the wrist goes on the body (as the model was drawn), the elbow towards `pole`. */
  to?: V3
  pole?: V3
  /** Which way the back of the hand looks; the fingers follow the forearm unless told. */
  back: V3
  fingers?: V3
  hand?: Hand
}
export interface Pose {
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
  /** The face: eyes, mouth, each brow (raised by, turned in towards the nose), where it looks (to its left, up). */
  eyes?: keyof typeof EYES
  mouth?: keyof typeof MOUTHS
  brows?: readonly [number, number, number, number]
  look?: readonly [number, number]
  /** How high it jumps for joy. */
  hop?: number
}

export const REST_R: Arm = { up: [-0.4, -0.91, -0.08], fore: [-0.12, -0.92, 0.36], back: [-0.92, 0, 0.3] }
export const REST_L: Arm = { up: [0.4, -0.91, -0.08], fore: [0.12, -0.92, 0.34], back: [0.92, 0, 0.3] }

// the weight on one leg, the other foot out, a thumb hooked behind the belt
const IDLE: Pose = {
  hips: [-0.03, -0.014, 0],
  turn: [0, 0.16, 0.055],
  spine: [0.02, -0.02, -0.06],
  chest: [-0.05, -0.08, -0.045],
  head: [0.03, -0.1, 0.06],
  R: REST_R,
  L: { to: [0.162, 0.985, 0.052], pole: [0.9, 0.1, -0.7], back: [0.78, 0.12, 0.6], fingers: [-0.4, -0.9, 0.16], hand: 'hook' },
  footR: [-0.02, 0.0, 0, 0.16],
  footL: [0.07, 0.05, 0, 0.42],
}

export type RigPose =
  | 'idle'
  | 'card'
  | 'point'
  | 'flinch'
  | 'cheer'
  | 'slump'
  | 'wind'
  | 'release'
  | 'follow'
  | 'clap'
  | 'wave'
  | 'fists'
  | 'head'
  | 'toss'
  | 'glove'
  | 'nape'
  | 'wrist'
  | 'loosen'

const POSES: Record<RigPose, Pose> = {
  idle: IDLE,
  // a card between the fingers, held up to the other side; the left fist at the belt
  card: {
    hips: [0.01, -0.055, 0.02],
    turn: [0.02, 0.5, -0.03],
    spine: [-0.02, 0.06, 0.03],
    chest: [-0.1, 0.1, 0.07],
    head: [-0.02, -0.52, -0.06],
    R: { up: [-0.84, 0.04, 0.6], fore: [-0.2, 0.92, 0.38], back: [0.16, 0.34, -0.94], hand: 'hold' },
    L: { to: [0.19, 1.05, 0.03], pole: [0.8, 0.1, -0.9], back: [0.7, 0.72, 0.1], fingers: [-0.2, -0.3, 0.95], hand: 'fist' },
    footR: [-0.17, 0.05, 0, 0.62],
    footL: [0.17, 0.05, 0, 0.1],
    eyes: 'narrow',
    mouth: 'smirk',
    brows: [-0.004, 0.16, 0.012, -0.05],
  },
  // a long step in, the arm flung out, one finger at the opponent
  point: {
    hips: [0, -0.115, 0.1],
    turn: [0.08, 0.62, 0],
    spine: [0.06, 0.1, 0],
    chest: [0.05, 0.16, 0.05],
    head: [-0.1, -0.78, 0],
    R: { up: [-0.3, 0.02, 0.95], fore: [0.04, 0.1, 1], back: [-0.25, 1, 0], hand: 'point' },
    L: { to: [0.215, 1.1, -0.07], pole: [0.7, 0.25, -1], back: [0.95, 0.3, 0.1], fingers: [-0.1, -0.35, 0.93], hand: 'fist' },
    footR: [-0.3, 0.06, 0, 0.85],
    footL: [0.3, 0.03, 0, 0.05],
    eyes: 'stare',
    mouth: 'shout',
    brows: [-0.008, 0.24, -0.008, 0.24],
  },
  // struck back: forearms up before the face, a step back
  flinch: {
    hips: [0, -0.12, -0.1],
    turn: [-0.16, -0.24, 0.03],
    spine: [0.14, 0, 0],
    chest: [0.22, 0, 0],
    head: [0.12, 0.16, 0.12],
    R: { up: [-0.3, -0.2, 0.9], fore: [0.42, 0.88, 0.2], back: [-0.1, 0.1, 1], hand: 'splay' },
    L: { up: [0.34, -0.05, 0.92], fore: [-0.36, 0.9, 0.16], back: [0.1, 0.1, 1], hand: 'splay' },
    footR: [-0.3, 0.06, 0, 0.55],
    footL: [0.1, 0.06, 0, 0],
    eyes: 'wince',
    mouth: 'grit',
    brows: [0.004, 0.2, 0.004, 0.2],
  },
  // a fist punched into the air, off the ground
  cheer: {
    hips: [0, -0.02, 0],
    turn: [-0.04, 0.3, 0.05],
    spine: [-0.1, 0, -0.05],
    chest: [-0.2, 0.05, 0.1],
    head: [-0.16, -0.28, 0.05],
    R: { up: [-0.38, 0.9, 0.26], fore: [0.08, 0.99, 0.1], back: [-0.5, 0, -0.85], hand: 'fist' },
    L: { up: [0.7, -0.62, -0.2], fore: [-0.05, 0.42, 0.9], back: [0.95, 0.1, 0.2], hand: 'fist' },
    footR: [-0.03, 0.07, 0, 0.3],
    footL: [0.06, 0.07, 0, 0.3],
    eyes: 'happy',
    mouth: 'grin',
    brows: [0.016, -0.04, 0.016, -0.04],
    hop: 1,
  },
  // shoulders down, looking at the ground
  slump: {
    hips: [0, -0.065, -0.04],
    turn: [0.08, -0.1, 0.02],
    spine: [0.17, 0, 0],
    chest: [0.2, 0, 0.04],
    head: [0.3, 0.14, 0.08],
    R: { up: [-0.14, -0.96, 0.26], fore: [0.02, -0.97, 0.22], back: [-0.9, 0, 0.4] },
    L: { up: [0.16, -0.96, 0.22], fore: [-0.02, -0.97, 0.22], back: [0.9, 0, 0.4] },
    footR: [-0.04, 0.02, 0, 0.1],
    footL: [0.06, 0.03, 0, 0.2],
    eyes: 'sad',
    mouth: 'down',
    brows: [0.004, -0.3, 0.004, -0.3],
    look: [0, -0.8],
  },
  // the throw: drawn back over the shoulder, let go, swung through
  wind: {
    hips: [-0.04, -0.07, -0.13],
    turn: [-0.12, -0.78, -0.03],
    spine: [-0.08, -0.18, 0],
    chest: [-0.12, -0.28, -0.08],
    head: [0.02, 1.08, 0.04],
    R: { up: [-0.55, 0.42, -0.74], fore: [0.12, 0.9, -0.42], back: [0.1, -0.35, -1], hand: 'grip' },
    L: { up: [0.36, -0.16, 0.94], fore: [0.02, 0.06, 1], back: [0.5, 0.85, 0], hand: 'open' },
    footR: [-0.24, 0.05, 0, 0.9],
    footL: [0.24, 0.02, 0.2, 0],
    eyes: 'narrow',
    mouth: 'grit',
    brows: [-0.006, 0.2, -0.006, 0.2],
  },
  release: {
    hips: [0, -0.13, 0.15],
    turn: [0.2, 0.62, 0],
    spine: [0.14, 0.16, 0],
    chest: [0.12, 0.26, 0.07],
    head: [-0.22, -0.88, 0],
    R: { up: [-0.26, 0.36, 0.9], fore: [0.02, 0.06, 1], back: [0, 1, 0.1], hand: 'splay' },
    L: { up: [0.66, -0.42, -0.62], fore: [0.6, -0.5, 0.2], back: [0.9, 0.3, 0], hand: 'open' },
    footR: [-0.3, 0.05, 0.06, 0.55],
    footL: [0.38, 0.02, 0, 0],
    eyes: 'stare',
    mouth: 'shout',
    brows: [-0.008, 0.24, -0.008, 0.24],
  },
  follow: {
    hips: [0, -0.15, 0.16],
    turn: [0.3, 0.8, 0],
    spine: [0.22, 0.18, 0],
    chest: [0.18, 0.26, 0.05],
    head: [-0.42, -1.05, 0],
    R: { up: [0.2, -0.46, 0.86], fore: [0.66, -0.68, 0.3], back: [0.2, 0.9, 0.5], hand: 'open' },
    L: { up: [0.72, -0.4, -0.56], fore: [0.56, -0.66, -0.1], back: [0.9, 0.3, 0], hand: 'open' },
    footR: [-0.28, 0.05, 0.08, 0.55],
    footL: [0.38, 0.02, 0, 0],
    eyes: 'open',
    mouth: 'grin',
    brows: [-0.004, 0.14, -0.004, 0.14],
  },
  // what it does to pass the time: throwing the ball up and catching it, pulling its glove tight
  toss: {
    ...IDLE,
    chest: [-0.02, -0.04, -0.03],
    head: [0.16, -0.34, -0.06],
    R: { up: [-0.3, -0.93, 0.1], fore: [0.08, 0.16, 0.98], back: [0, -1, 0.1], hand: 'grip' },
    mouth: 'pleased',
    brows: [0.008, 0, 0.008, 0],
    look: [-0.5, -0.3],
  },
  glove: {
    ...IDLE,
    chest: [0.04, -0.04, -0.03],
    head: [0.28, -0.1, -0.05],
    R: { to: [-0.07, 1.165, 0.225], pole: [-0.9, -0.5, -0.3], back: [-0.2, 0.4, 0.9], fingers: [0.75, 0.55, 0.1], hand: 'fist' },
    L: { to: [0.095, 1.145, 0.24], pole: [0.9, -0.5, -0.3], back: [0.3, 0.3, 0.9], fingers: [-0.95, 0.1, 0.05], hand: 'grip' },
    eyes: 'narrow',
    mouth: 'smirk',
    brows: [-0.002, 0.1, 0.004, 0],
    look: [0, -0.7],
  },
  // a hand at the back of its neck, half a grin; a look at the band on its wrist; shoulders rolled loose before the next one
  nape: {
    ...IDLE,
    chest: [-0.07, -0.04, 0.02],
    head: [0.1, 0.22, -0.1],
    R: { to: [-0.085, 1.475, -0.115], pole: [-0.95, 0.35, 0.2], back: [-0.35, 0.2, -0.9], fingers: [0.9, 0.25, -0.3], hand: 'relax' },
    mouth: 'smirk',
    brows: [0.012, -0.08, 0.004, 0],
    look: [0.7, 0.1],
  },
  wrist: {
    ...IDLE,
    chest: [0.03, 0.02, -0.03],
    head: [0.24, 0.3, 0.05],
    R: REST_R,
    L: { to: [0.1, 1.17, 0.27], pole: [0.95, -0.4, -0.2], back: [0.05, 0.8, 0.5], fingers: [-0.95, 0.05, 0.2], hand: 'fist' },
    mouth: 'talk',
    brows: [-0.002, 0.08, 0.006, 0],
    look: [0.1, -0.8],
  },
  loosen: {
    ...IDLE,
    turn: [0, -0.06, -0.02],
    chest: [-0.14, 0.06, 0.05],
    head: [-0.06, 0.1, 0.24],
    R: { up: [-0.5, -0.84, -0.3], fore: [-0.22, -0.8, 0.5], back: [-0.9, 0.1, 0.3], hand: 'fist' },
    L: { up: [0.46, -0.84, -0.34], fore: [0.2, -0.86, 0.4], back: [0.9, 0.1, 0.3], hand: 'fist' },
    eyes: 'half',
    mouth: 'pleased',
    brows: [0.008, 0, 0.008, 0],
  },
  // what a fan in the stands does
  clap: {
    ...IDLE,
    R: { up: [-0.34, -0.76, 0.56], fore: [0.5, 0.36, 0.78], back: [-1, 0, 0.5], hand: 'open' },
    L: { up: [0.34, -0.76, 0.56], fore: [-0.5, 0.36, 0.78], back: [1, 0, 0.5], hand: 'open' },
    eyes: 'happy',
    mouth: 'pleased',
  },
  wave: { ...IDLE, R: { up: [-0.66, 0.5, 0.3], fore: [-0.3, 0.94, 0.16], back: [0, 0, -1], hand: 'splay' }, L: REST_L, mouth: 'grin' },
  fists: {
    ...IDLE,
    R: { up: [-0.72, 0.42, 0.34], fore: [-0.1, 0.98, 0.14], back: [0, 0, -1], hand: 'fist' },
    L: { up: [0.72, 0.42, 0.34], fore: [0.1, 0.98, 0.14], back: [0, 0, -1], hand: 'fist' },
    eyes: 'happy',
    mouth: 'grin',
  },
  head: {
    ...IDLE,
    R: { up: [-0.86, 0.2, 0.32], fore: [0.66, 0.74, 0.1], back: [-0.7, 0.6, 0.3], hand: 'open' },
    L: { up: [0.86, 0.2, 0.32], fore: [-0.66, 0.74, 0.1], back: [0.7, 0.6, 0.3], hand: 'open' },
    eyes: 'stare',
    mouth: 'talk',
    brows: [0.01, -0.25, 0.01, -0.25],
  },
}

/** How far each finger bends at its two joints (thumb: under the palm, towards the fingers, its tip), and how far they spread. */
const HANDS: Record<Hand, { thumb: V3; f: readonly [number, number][]; spread: number }> = {
  hook: { thumb: [0.5, 0.25, 0.3], f: [[0.25, 0.4], [0.34, 0.5], [0.44, 0.58], [0.52, 0.62]], spread: 0.02 },
  relax: { thumb: [0.35, 0.15, 0.25], f: [[0.2, 0.3], [0.32, 0.42], [0.42, 0.5], [0.5, 0.55]], spread: 0 },
  fist: { thumb: [1.0, 0.55, 0.75], f: [[1.45, 1.75], [1.5, 1.75], [1.5, 1.75], [1.5, 1.7]], spread: -0.02 },
  point: { thumb: [0.95, 0.5, 0.7], f: [[-0.1, 0.0], [1.4, 1.7], [1.5, 1.75], [1.5, 1.7]], spread: 0 },
  open: { thumb: [0.1, -0.1, 0.05], f: [[0.0, 0.1], [0.02, 0.1], [0.06, 0.12], [0.1, 0.14]], spread: 0.05 },
  splay: { thumb: [-0.15, -0.35, 0.05], f: [[-0.1, 0.12], [-0.08, 0.12], [-0.05, 0.14], [0.0, 0.16]], spread: 0.16 },
  hold: { thumb: [0.85, 0.35, 0.15], f: [[0.12, 0.12], [0.16, 0.16], [0.95, 1.2], [1.2, 1.4]], spread: -0.01 },
  grip: { thumb: [0.55, 0.0, 0.35], f: [[0.5, 0.75], [0.5, 0.75], [0.52, 0.8], [0.55, 0.85]], spread: 0.07 },
}
const FINGERS = ['index', 'middle', 'ring', 'little'] as const

const v = (a: V3) => new THREE.Vector3(...a)
const euler = (e: V3) => new THREE.Quaternion().setFromEuler(new THREE.Euler(e[0], e[1], e[2], 'YXZ'))
const about = (axis: THREE.Vector3, a: number) => new THREE.Quaternion().setFromAxisAngle(axis, a)
/** Axes with y along `a` and z as near `b` as it can be. */
function axes(a: THREE.Vector3, b: THREE.Vector3) {
  const y = a.clone().normalize()
  const x = new THREE.Vector3().crossVectors(y, b).normalize()
  return new THREE.Quaternion().setFromRotationMatrix(new THREE.Matrix4().makeBasis(x, y, new THREE.Vector3().crossVectors(x, y)))
}

/** Is this one of the game's own people (a skeleton), not an older model that only turns its arms? */
export const hasRig = (o: THREE.Object3D) => !!o.getObjectByName('foreR')

const SIDES = ['R', 'L'] as const
type Side = (typeof SIDES)[number]
/** What trails behind: where it hangs from, which way its loose end lies, how stiff it is, how much the air moves it. */
interface Loose {
  of: string
  end: V3
  stiff: number
  air: number
  /** How much it hangs straight down instead of keeping its place on what it hangs from (0..1). */
  hang?: number
  /** A coat's or a skirt's panel: the thigh that pushes it, how much, and whether only forwards (1) or backwards (-1). */
  leg?: 'L' | 'R'
  follow?: number
  side?: number
}
const LOOSE: Record<string, Loose> = {
  hairT: { of: 'head', end: [0.03, 0.12, -0.02], stiff: 190, air: 0.5 },
  hairF: { of: 'head', end: [0, -0.12, 0.03], stiff: 230, air: 0.3 },
  hairL: { of: 'head', end: [0.03, -0.15, 0], stiff: 150, air: 0.7 },
  hairR: { of: 'head', end: [-0.03, -0.15, 0], stiff: 150, air: 0.7 },
  hairB: { of: 'head', end: [0, -0.13, -0.1], stiff: 140, air: 0.8 },
  flapL: { of: 'chest', end: [0.02, -0.15, 0.03], stiff: 130, air: 0.5 },
  flapR: { of: 'chest', end: [-0.02, -0.15, 0.03], stiff: 130, air: 0.5 },
  strap: { of: 'body', end: [0.01, -0.1, 0.01], stiff: 70, air: 1 },
}
/** Shown hands move in this much of a hurry (springs: how stiff, how much they are held back). */
const PACE: Record<string, readonly [number, number]> = {
  idle: [60, 13],
  slump: [34, 11],
  toss: [80, 15],
  glove: [70, 14],
  nape: [44, 12],
  wrist: [56, 13],
  loosen: [40, 11],
  wind: [210, 22],
  release: [900, 42],
  follow: [420, 32],
  flinch: [480, 30],
  point: [300, 23],
  cheer: [230, 20],
  card: [200, 21],
}

/** What it may do while it waits, and for how long. */
const PLAY: Record<string, number> = { toss: 4.6, glove: 2.4, nape: 2.8, wrist: 2.6, loosen: 2.2 }
/** The size of the body the poses were drawn for: shoulders, hips, head. */
const DRAWN = { wide: 0.14, shoulder: 1.318, hip: 0.88, head: 1.44 }

class Spring {
  v = 0
  x = 0
  to(goal: number, dt: number, k: number, c: number) {
    this.v += ((goal - this.x) * k - this.v * c) * dt
    this.x += this.v * dt
    return this.x
  }
}

class BrawlerRig {
  private bone: Record<string, THREE.Object3D> = {}
  /** Where each joint is when the model stands as it was drawn. */
  private rest: Record<string, THREE.Vector3> = {}
  private now: Record<string, THREE.Quaternion> = {}
  private spin: Record<string, THREE.Vector3> = {}
  private world: Record<string, THREE.Quaternion> = {}
  private pos: Record<string, THREE.Vector3> = {}
  /** The hips (3) and the feet (4 each), as springs. */
  private low = Array.from({ length: 11 }, () => new Spring())
  private loose: Record<string, { at: THREE.Vector3; speed: THREE.Vector3 }> = {}
  private curls: Record<Side, number[]> = { R: [], L: [] }
  private brows = [0, 0, 0, 0]
  /** Something held in the throwing hand goes in here: y along the fingers, z out of the back of the hand. */
  readonly grip = new THREE.Group()
  private back: Record<Side, THREE.Quaternion>
  look: Look | null = null
  /** The ball in its hand, when it has one out. */
  private ball: THREE.Object3D | null = null

  private clock = 0
  private blink = 1.5
  private glance = { at: 0, x: 0, y: 0 }
  private was: RigPose = 'idle'
  /** Its own poses, moves to pass the time and loose things. */
  private poses: Record<string, Pose> = POSES
  private plays = PLAY
  private pace = PACE
  private hangs: Record<string, Loose> = LOOSE
  private tall = 1
  private wide = 1
  private since = 0
  /** When it next does something to pass the time, and what. */
  private bored = 4 + Math.random() * 3
  private played: string | null = null
  private play: { pose: string; start: number; long: number } | null = null

  constructor(body: THREE.Object3D) {
    const root = body.getObjectByName('body')!
    const read = (b: THREE.Object3D, from: THREE.Vector3) => {
      const p = b.position.clone().add(from)
      if (b !== root && (b as THREE.Mesh).isMesh) return
      this.bone[b.name] = b
      this.rest[b.name] = p
      this.now[b.name] = new THREE.Quaternion()
      this.spin[b.name] = new THREE.Vector3()
      b.children.forEach((c) => read(c, p))
    }
    read(root, new THREE.Vector3())
    const known = root.userData as { who?: string; loose?: Record<string, Loose> }
    if (known.loose) this.hangs = { ...LOOSE, ...known.loose }
    const own = known.who ? ACTING[known.who] : undefined
    if (own) {
      const idle: Pose = { ...IDLE, ...own.idle }
      // what was drawn from the first one's way of standing takes this one's
      this.poses = { ...POSES, idle }
      for (const n of ['toss', 'clap', 'wave', 'head', 'fists'] as const) this.poses[n] = { ...idle, ...changed(POSES[n]) }
      for (const n in own.poses) this.poses[n] = { ...(this.poses[n] ?? idle), ...own.poses[n as RigPose] }
      this.plays = {}
      this.pace = { ...PACE, ...own.pace }
      for (const n in own.play) {
        const { long, ...pose } = own.play[n]
        this.plays[n] = long
        this.poses[n] = { ...(n in POSES ? this.poses[n] : idle), ...pose }
      }
    }
    this.tall = this.rest.legR.y / DRAWN.hip
    this.wide = Math.abs(this.rest.armR.x) / DRAWN.wide
    const hand = (s: Side) => axes(this.limb(`fore${s}`, `hand${s}`), v([s === 'R' ? -1 : 1, 1, 0]))
    this.back = { R: hand('R'), L: hand('L') }
    this.grip.quaternion.copy(this.back.R)
    this.bone.handR.add(this.grip)
  }

  /** A place on the body the poses were drawn for, on this body. */
  private place(a: V3) {
    const sh = this.rest.armR.y, hip = this.rest.legR.y
    const y = a[1] > DRAWN.shoulder ? sh + ((a[1] - DRAWN.shoulder) * (this.rest.head.y - sh)) / (DRAWN.head - DRAWN.shoulder) : hip + ((a[1] - DRAWN.hip) * (sh - hip)) / (DRAWN.shoulder - DRAWN.hip)
    return new THREE.Vector3(a[0] * this.wide, y, a[2] * this.wide)
  }

  private limb(a: string, b: string) {
    return this.rest[b].clone().sub(this.rest[a]).normalize()
  }

  /** Gives it a ball of its own to play with and to throw (null: takes it away). */
  carry(ball: THREE.Object3D | null) {
    if (this.ball) this.grip.remove(this.ball)
    this.ball = ball
    if (ball) this.grip.add(ball)
  }

  /** Takes the pose at once (a picture, a fan in the stands). */
  snap(name: RigPose) {
    this.pose(name, 0, 0)
    this.pose(name, 0, 0)
    this.face(this.poses[name], name, 0)
  }

  /** What it should be doing now; `dt` seconds have passed. `lively`: it may play with its ball while it waits. */
  step(name: RigPose, dt: number, lively = true) {
    dt = Math.min(dt, 0.12)
    this.clock += dt
    if (name !== this.was) {
      this.was = name
      this.since = 0
      this.play = null
      this.bored = this.clock + 4 + Math.random() * 5
    }
    this.since += dt
    let doing: string = name
    if (name === 'idle' && lively) {
      if (!this.play && this.clock > this.bored) {
        // (never the same thing twice running)
        const all = Object.keys(this.plays).filter((p) => p !== this.played)
        const pose = (this.played = all[Math.floor(Math.random() * all.length)])
        this.play = { pose, start: this.clock, long: this.plays[pose] }
      }
      if (this.play && this.clock > this.play.start + this.play.long) {
        this.play = null
        this.bored = this.clock + 5 + Math.random() * 7
      }
      if (this.play) doing = this.play.pose
    }
    // small steps keep stiff springs steady when frames are slow
    const n = Math.max(1, Math.ceil(dt / 0.012))
    for (let i = 0; i < n; i++) this.pose(doing, dt / n, this.clock - dt + (dt * (i + 1)) / n)
    this.face(this.poses[doing], doing, dt)
    this.hold(doing)
  }

  /** The ball: in the hand while it winds up, and going up and down while it plays. */
  private hold(doing: string) {
    if (!this.ball) return
    const t = this.play ? this.clock - this.play.start : 0
    const playing = doing === 'toss' && t > 0.35 && t < 4.2
    this.ball.visible = playing || doing === 'wind'
    let up = 0
    if (playing && t > 0.9 && t < 3.9) {
      const k = ((t - 0.9) % 1) / 0.62
      if (k < 1) up = 4 * k * (1 - k) * (t > 2.9 ? 0.3 : 0.2)
    }
    const g = this.grip.quaternion.clone()
    const world = (this.world.handR ?? new THREE.Quaternion()).clone().multiply(g)
    this.ball.position.copy(new THREE.Vector3(0, 0.095, -0.05)).add(new THREE.Vector3(0, up, 0).applyQuaternion(world.invert()))
    this.ball.rotation.set(up * 30, up * 9, 0)
  }

  private face(P: Pose, name: string, dt: number) {
    const b = P.brows ?? [0, 0, 0, 0]
    const k = dt ? 1 - Math.exp(-18 * dt) : 1
    this.brows = this.brows.map((x, i) => x + (b[i] - x) * k)
    SIDES.forEach((s, i) => {
      const o = this.bone[`brow${s}`]
      if (!o) return
      const r = this.rest[`brow${s}`].clone().sub(this.rest.head)
      o.position.set(r.x, r.y + this.brows[i * 2], r.z)
      // turned in: the end by the nose goes down
      o.rotation.z = this.brows[i * 2 + 1] * (s === 'R' ? -1 : 1)
    })
    if (!this.look) return
    let eyes: number = EYES[P.eyes ?? 'open']
    if (dt) {
      const left = this.blink - this.clock
      if (left < -0.17) this.blink = this.clock + (Math.random() < 0.18 ? 0.12 : 1.6 + Math.random() * 3.4)
      else if (left < 0 && eyes !== EYES.happy && eyes !== EYES.wince) eyes = left > -0.04 || left < -0.12 ? EYES.half : EYES.shut
      if (this.clock > this.glance.at) {
        const far = Math.random() < 0.35
        this.glance = { at: this.clock + 0.7 + Math.random() * 2.2, x: far ? (Math.random() - 0.5) * 1.5 : (Math.random() - 0.5) * 0.25, y: far ? (Math.random() - 0.5) * 0.7 : 0 }
      }
    }
    let [x, y] = P.look ?? [0, 0]
    if (name === 'idle' && dt) {
      x += this.glance.x
      y += this.glance.y
    }
    if (name === 'toss' && this.ball) y += Math.min(1.2, this.ball.position.length() * 3)
    this.look.eyes(eyes)
    this.look.gaze(x, y)
    this.look.mouth(MOUTHS[P.mouth ?? 'smile'])
  }

  /** One small step towards a pose; with no time passing, straight to it. */
  private pose(name: string, dt: number, time: number) {
    const P = this.poses[name]
    const [K, C] = this.pace[name] ?? [60, 13]
    const breath = time ? Math.sin(time * 2.1) : 0
    const slow = time ? Math.sin(time * 0.55) : 0
    const { world, pos, rest } = this
    const q = new THREE.Quaternion()
    const e = new THREE.Vector3()
    const set = (n: string, parent: string | null, w: THREE.Quaternion, k = K, c = C) => {
      const goal = parent ? world[parent].clone().invert().multiply(w) : w
      const a = this.now[n]
      if (!dt) a.copy(goal)
      else {
        // how it still has to turn, as an axis times an angle
        q.copy(a).invert().premultiply(goal)
        if (q.w < 0) q.set(-q.x, -q.y, -q.z, -q.w)
        const sin = Math.hypot(q.x, q.y, q.z)
        const far = sin > 1e-6 ? (2 * Math.atan2(sin, q.w)) / sin : 2
        e.set(q.x, q.y, q.z).multiplyScalar(far * k)
        const s = this.spin[n]
        s.addScaledVector(e.addScaledVector(s, -c), dt)
        const turn = s.length()
        if (turn > 1e-6) a.premultiply(q.setFromAxisAngle(e.copy(s).divideScalar(turn), turn * dt)).normalize()
      }
      this.bone[n].quaternion.copy(a)
      world[n] = parent ? world[parent].clone().multiply(a) : a.clone()
      if (parent) pos[n] = rest[n].clone().sub(rest[parent]).applyQuaternion(world[parent]).add(pos[parent])
    }
    const turned = (parent: string, x: V3) => world[parent].clone().multiply(euler(x))
    const low = (i: number, goal: number) => {
      const s = this.low[i]
      if (!dt) {
        s.x = goal
        s.v = 0
        return goal
      }
      return s.to(goal, dt, K, C)
    }

    // the jump for joy: twice, then it only bobs
    const hop = P.hop && dt ? Math.max(0, Math.sin(this.since * 7.4)) * (this.since < 2.4 ? 0.13 : 0) : 0
    const bob = P.hop && dt && this.since >= 2.4 ? Math.abs(Math.sin(this.since * 5)) * 0.02 : 0

    // the trunk
    set('body', null, euler([P.turn[0], P.turn[1] + slow * 0.015, P.turn[2] + slow * 0.012]))
    const hip = new THREE.Vector3(low(0, P.hips[0] * this.tall + slow * 0.006), low(1, P.hips[1] * this.tall), low(2, P.hips[2] * this.tall))
    const mid = new THREE.Vector3(0, rest.legR.y, 0)
    const at = mid.clone().add(hip).add(new THREE.Vector3(0, breath * 0.002 + hop - bob, 0))
    this.bone.body.position.copy(at.clone().sub(mid.clone().applyQuaternion(world.body)))
    pos.body = this.bone.body.position.clone()
    set('spine', 'body', turned('body', [P.spine[0] + breath * 0.008, P.spine[1], P.spine[2] - slow * 0.014]))
    set('chest', 'spine', turned('spine', [P.chest[0] - breath * 0.02, P.chest[1], P.chest[2] - slow * 0.01]))
    set('neck', 'chest', turned('chest', [P.head[0] * 0.35, P.head[1] * 0.35, P.head[2] * 0.35]))
    const idle = name === 'idle' && time ? 1 : 0
    const look = idle * (Math.sin(time * 0.43) * 0.07 + this.glance.x * 0.1)
    set('head', 'neck', turned('neck', [P.head[0] * 0.65 + breath * 0.01 - idle * this.glance.y * 0.06, P.head[1] * 0.65 + look, P.head[2] * 0.65 + idle * Math.sin(time * 0.31) * 0.02]))

    // the arms point where the body is turned
    for (const s of SIDES) {
      const A = P[s]
      const arm = `arm${s}`
      const fore = `fore${s}`
      const hand = `hand${s}`
      const dir = (a: V3) => v(a).normalize().applyQuaternion(world.body)
      const sway = s === 'R' ? breath * 0.014 : -breath * 0.014
      let up: THREE.Vector3
      let down: THREE.Vector3
      if (A.to) {
        const from = rest[arm].clone().sub(rest.chest).applyQuaternion(world.chest).add(pos.chest)
        const goal = this.place(A.to).sub(rest.chest).applyQuaternion(world.chest).add(pos.chest)
        ;[up, down] = reach(from, goal, rest[arm].distanceTo(rest[fore]), rest[fore].distanceTo(rest[hand]), dir(A.pole ?? [0, -1, -1]))
      } else {
        const u = A.up!
        up = dir([u[0] + sway, u[1], u[2]])
        down = dir(A.fore!)
      }
      set(arm, 'chest', new THREE.Quaternion().setFromUnitVectors(this.limb(arm, fore), up))
      set(fore, arm, new THREE.Quaternion().setFromUnitVectors(this.limb(fore, hand), down), K * 1.15, C)
      set(hand, fore, axes(A.fingers ? dir(A.fingers) : down, dir(A.back)).multiply(this.back[s].clone().invert()), K * 1.25, C * 1.05)
      this.fingers(s, HANDS[A.hand ?? 'relax'], dt, time)
    }

    // the legs reach their feet
    const turn = P.turn[1] * 0.4
    SIDES.forEach((s, i) => {
      const side = s === 'R' ? -1 : 1
      const F = P[`foot${s}`]
      const [fwd, out, lift, yaw] = [0, 1, 2, 3].map((k) => low(3 + i * 4 + k, F[k] * (k < 3 ? this.tall : 1)))
      const from = rest[`leg${s}`].clone().applyQuaternion(world.body).add(this.bone.body.position)
      const foot = rest[`foot${s}`].clone().add(new THREE.Vector3(side * out, lift + hop * (i ? 1.25 : 0.95), fwd - hop * (i ? 0.9 : 0.2)))
      const pole = new THREE.Vector3(side * (0.12 + yaw * 0.6), 0, 1).applyAxisAngle(new THREE.Vector3(0, 1, 0), turn)
      const [a, b] = reach(from, foot, rest[`leg${s}`].distanceTo(rest[`shin${s}`]), rest[`shin${s}`].distanceTo(rest[`foot${s}`]), pole)
      const exact = (n: string, parent: string, w: THREE.Quaternion) => {
        this.bone[n].quaternion.copy(world[parent].clone().invert().multiply(w))
        world[n] = w
      }
      exact(`leg${s}`, 'body', new THREE.Quaternion().setFromUnitVectors(this.limb(`leg${s}`, `shin${s}`), a))
      exact(`shin${s}`, `leg${s}`, new THREE.Quaternion().setFromUnitVectors(this.limb(`shin${s}`, `foot${s}`), b))
      // a foot off the ground hangs; the back foot of a long step stands on its toes
      exact(`foot${s}`, `shin${s}`, euler([Math.max(0, lift) * 2.4 + hop * 3 + Math.max(0, -fwd - 0.2) * 2.2, side * yaw, 0]))
    })

    this.trail(dt, time)
  }

  private fingers(s: Side, H: (typeof HANDS)[Hand], dt: number, time: number) {
    const want = [...H.thumb, ...H.f.flat(), H.spread]
    const c = this.curls[s]
    const k = dt ? 1 - Math.exp(-16 * dt) : 1
    want.forEach((w, i) => (c[i] = c[i] === undefined ? w : c[i] + (w - c[i]) * k))
    const x = new THREE.Vector3(1, 0, 0).applyQuaternion(this.back[s])
    const y = new THREE.Vector3(0, 1, 0).applyQuaternion(this.back[s])
    const z = new THREE.Vector3(0, 0, 1).applyQuaternion(this.back[s])
    const inward = s === 'L' ? 1 : -1 // (the thumb lies towards x on the left hand, away from it on the right)
    const bend = x.clone().negate()
    const alive = time ? Math.sin(time * 1.3 + (s === 'R' ? 0 : 2)) * 0.03 : 0
    FINGERS.forEach((f, i) => {
      const a = this.bone[`${f}1${s}`]
      const b = this.bone[`${f}2${s}`]
      if (!a || !b) return
      a.quaternion.copy(about(z, -inward * (1.3 - i) * c[11] * 0.8).multiply(about(bend, c[3 + i * 2] + alive * (1 + i * 0.3))))
      b.quaternion.copy(about(bend, c[4 + i * 2] + alive))
    })
    const t1 = this.bone[`thumb1${s}`]
    const t2 = this.bone[`thumb2${s}`]
    if (!t1 || !t2) return
    // under the palm: about the line of the fingers; towards them: about the back of the hand
    t1.quaternion.copy(about(y, inward * c[0]).multiply(about(z, inward * c[1])))
    t2.quaternion.copy(about(z, inward * c[2]).multiply(about(bend, c[2] * 0.4)))
  }

  /** Hair, jacket and strap: their loose ends are pulled back to where they belong, late and a little too far. */
  private trail(dt: number, time: number) {
    for (const n in this.hangs) {
      const o = this.bone[n]
      if (!o) continue
      const L = this.hangs[n]
      const of = this.world[L.of]
      const root = this.rest[n].clone().sub(this.rest[L.of]).applyQuaternion(of).add(this.pos[L.of])
      const end = v(L.end)
      const way = of.clone()
      if (L.hang) way.slerp(new THREE.Quaternion(), L.hang)
      if (L.leg) {
        // pushed by the thigh under it
        const thigh = this.world[`leg${L.leg}`]
        const fwd = this.limb(`leg${L.leg}`, `shin${L.leg}`).applyQuaternion(thigh).z
        way.slerp(thigh, (L.follow ?? 0.8) * (L.side && L.side * fwd < 0 ? 0.12 : 1))
      }
      const home = end.clone().applyQuaternion(way).add(root)
      const s = (this.loose[n] ??= { at: home.clone(), speed: new THREE.Vector3() })
      if (!dt) s.at.copy(home)
      else {
        const gust = (0.5 + 0.5 * Math.sin(time * 0.37)) * L.air
        const air = new THREE.Vector3(Math.sin(time * 2.3 + root.x * 9) * 0.5 + 0.35, Math.sin(time * 3.1) * 0.18, Math.sin(time * 1.7 + 2) * 0.35).multiplyScalar(gust * 1.1)
        s.speed.addScaledVector(home.clone().sub(s.at).multiplyScalar(L.stiff).addScaledVector(s.speed, -Math.sqrt(L.stiff) * 0.75).add(air), dt)
        s.at.addScaledVector(s.speed, dt)
      }
      const back = of.clone().invert()
      const rest = home.sub(root).applyQuaternion(back).normalize()
      const to = s.at.clone().sub(root).applyQuaternion(back).normalize()
      end.normalize()
      o.quaternion.setFromUnitVectors(rest, to)
      // never so far that it comes through what it hangs on
      const a = 2 * Math.acos(Math.min(1, Math.abs(o.quaternion.w)))
      if (a > 0.5) o.quaternion.slerp(new THREE.Quaternion(), 1 - 0.5 / a)
      o.quaternion.multiply(new THREE.Quaternion().setFromUnitVectors(end, rest))
      // (what hangs may have something hanging from it)
      this.world[n] = of.clone().multiply(o.quaternion)
      this.pos[n] = root
    }
  }
}

/** What a pose of the first one's changes in the way it stands. */
function changed(p: Pose) {
  return Object.fromEntries(Object.entries(p).filter(([k, x]) => x !== IDLE[k as keyof Pose])) as Partial<Pose>
}

/** Two bones of lengths `a` and `b` from one point to another, bent towards `pole`: which way each points. */
function reach(from: THREE.Vector3, to: THREE.Vector3, a: number, b: number, pole: THREE.Vector3): [THREE.Vector3, THREE.Vector3] {
  const line = to.clone().sub(from)
  const d = Math.min(Math.max(line.length(), Math.abs(a - b) + 0.01), (a + b) * 0.9995)
  line.normalize()
  const along = (a * a - b * b + d * d) / (2 * d)
  const off = pole.clone().addScaledVector(line, -pole.dot(line)).normalize()
  const joint = line.clone().multiplyScalar(along).addScaledVector(off, Math.sqrt(Math.max(a * a - along * along, 0)))
  return [joint.clone().normalize(), line.multiplyScalar(d).sub(joint).normalize()]
}

const rigs = new WeakMap<THREE.Object3D, BrawlerRig>()
/** The skeleton of this copy of a model. */
export function rigOf(body: THREE.Object3D) {
  let r = rigs.get(body)
  if (!r) rigs.set(body, (r = new BrawlerRig(body)))
  return r
}

/** Gives a copy of a model its look and its skeleton. Returns the materials made, to be thrown away with it. */
export function bringToLife(body: THREE.Object3D, light?: string) {
  const rig = rigOf(body)
  rig.look ??= dress(body, light)
  return { rig, made: rig.look.made }
}
