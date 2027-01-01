import type { Pose, RigPose } from './brawlerRig'

/**
 * How each of the game's own people carries itself: the way it stands, what it does to pass the time, and where its
 * temper shows in a move everyone makes. Jett's are the ones in brawlerRig.ts; the others say here what is theirs.
 */
export interface Acting {
  /** The way it stands. */
  idle: Partial<Pose>
  /** What it does while it waits, and for how many seconds. */
  play: Record<string, Partial<Pose> & { long: number }>
  /** Moves that differ from the usual ones. */
  poses?: Partial<Record<RigPose, Partial<Pose>>>
  /** How brisk its moves are (stiffness, damping). */
  pace?: Record<string, readonly [number, number]>
}

export const ACTING: Record<string, Acting> = {
  // on the balls of her feet, a hand on her hip, never quite still
  piper: {
    idle: {
      hips: [0.035, -0.016, 0],
      turn: [0, -0.2, -0.075],
      spine: [0.02, 0.03, 0.08],
      chest: [-0.07, 0.1, 0.06],
      head: [-0.02, 0.12, -0.1],
      R: { to: [-0.172, 1.0, -0.01], pole: [-1, 0.15, -0.35], back: [-0.5, 0.4, 0.75], fingers: [0.55, -0.62, 0.55], hand: 'open' },
      L: { up: [0.42, -0.9, -0.1], fore: [0.2, -0.88, 0.42], back: [0.95, 0, 0.25], hand: 'relax' },
      footR: [0.08, 0.05, 0, 0.5],
      footL: [-0.02, 0.0, 0, 0.16],
      mouth: 'pleased',
      brows: [0.006, -0.03, 0.006, -0.03],
    },
    play: {
      toss: { long: 4.6 },
      // both hands up into the curls, to push them back over the band
      curls: { long: 2.6, chest: [-0.16, 0.05, 0], head: [-0.08, 0.05, 0.1], R: { to: [-0.17, 1.66, -0.02], pole: [-1, 0.2, 0.1], back: [-0.6, 0.3, -0.5], fingers: [0.35, 0.75, -0.45], hand: 'splay' }, L: { to: [0.17, 1.66, -0.02], pole: [1, 0.2, 0.1], back: [0.6, 0.3, -0.5], fingers: [-0.35, 0.75, -0.45], hand: 'splay' }, eyes: 'shut', mouth: 'pleased' },
      // arms stretched over her head, up on her toes
      stretch: { long: 2.4, hips: [0, 0.02, 0], turn: [0, 0, 0.1], chest: [-0.2, 0, 0.12], head: [-0.1, 0, 0.16], R: { up: [-0.28, 0.94, 0.05], fore: [0.32, 0.94, 0.02], back: [0, 0.3, -1], hand: 'fist' }, L: { up: [0.36, 0.92, 0.05], fore: [-0.24, 0.96, 0.02], back: [0, 0.3, -1], hand: 'open' }, footR: [0.02, 0.03, 0, 0.3], footL: [0, 0.03, 0, 0.3], eyes: 'happy', mouth: 'talk' },
      // she has seen someone in the stands
      hello: { long: 2.2, head: [-0.06, 0.34, -0.14], L: { up: [0.66, 0.34, 0.32], fore: [0.3, 0.94, 0.2], back: [0, 0, -1], hand: 'splay' }, eyes: 'happy', mouth: 'grin', brows: [0.014, -0.05, 0.014, -0.05] },
    },
    poses: {
      cheer: { R: { up: [-0.5, 0.86, 0.2], fore: [-0.12, 0.98, 0.1], back: [0, 0, -1], hand: 'splay' }, L: { up: [0.5, 0.86, 0.2], fore: [0.12, 0.98, 0.1], back: [0, 0, -1], hand: 'splay' }, hop: 1.25 },
    },
    pace: { idle: [74, 13] },
  },
  // toes in, lost in his coat, a hand on the strap of his satchel
  otto: {
    idle: {
      hips: [0, -0.01, 0],
      turn: [0, 0.06, 0.02],
      spine: [0.03, 0, -0.02],
      chest: [0.02, 0.02, -0.02],
      head: [-0.05, 0.04, 0.09],
      R: { up: [-0.46, -0.88, 0.02], fore: [-0.2, -0.95, 0.22], back: [-0.95, 0, 0.3], hand: 'relax' },
      L: { to: [0.075, 1.225, 0.15], pole: [0.95, -0.6, -0.2], back: [0.25, 0.35, 0.9], fingers: [-0.75, 0.55, 0.1], hand: 'fist' },
      footR: [0, 0.01, 0, -0.16],
      footL: [0.02, 0.01, 0, -0.1],
      mouth: 'pleased',
      brows: [0.008, -0.06, 0.008, -0.06],
      look: [0, 0.15],
    },
    play: {
      toss: { long: 4.6, mouth: 'talk' },
      // rocking on his heels, looking up at how high the roof is
      rock: { long: 2.8, turn: [-0.05, 0.02, 0], head: [-0.34, -0.2, 0.06], chest: [-0.06, 0, 0], R: { up: [-0.3, -0.92, -0.26], fore: [0.3, -0.92, -0.2], back: [-0.4, 0, -0.9], hand: 'relax' }, L: { up: [0.3, -0.92, -0.26], fore: [-0.3, -0.92, -0.2], back: [0.4, 0, -0.9], hand: 'relax' }, mouth: 'talk', look: [-0.3, 0.9], brows: [0.016, -0.08, 0.016, -0.08] },
      // the hat has slid over his eyes again
      hat: { long: 2.2, head: [0.1, 0, -0.06], R: { to: [-0.16, 1.68, 0.06], pole: [-1, 0.1, 0.1], back: [-0.8, 0.2, 0.5], fingers: [0.3, 0.8, 0.3], hand: 'grip' }, L: { to: [0.16, 1.68, 0.06], pole: [1, 0.1, 0.1], back: [0.8, 0.2, 0.5], fingers: [-0.3, 0.8, 0.3], hand: 'grip' }, eyes: 'shut', mouth: 'grit' },
      // a cold nose, and a sleeve long enough for it
      nose: { long: 1.9, head: [0.12, 0.1, 0.05], R: { to: [-0.02, 1.535, 0.17], pole: [-0.9, -0.6, 0.2], back: [-0.3, 0.3, 0.9], fingers: [0.95, 0.2, 0], hand: 'fist' }, eyes: 'wince', mouth: 'down', brows: [0, 0.1, 0, 0.1] },
    },
    poses: {
      cheer: { R: { up: [-0.6, 0.76, 0.1], fore: [-0.3, 0.95, 0], back: [0, 0, -1], hand: 'splay' }, L: { up: [0.6, 0.76, 0.1], fore: [0.3, 0.95, 0], back: [0, 0, -1], hand: 'splay' }, hop: 1.5 },
      slump: { footR: [0, 0, 0, -0.22], footL: [0.02, 0, 0, -0.2], mouth: 'down' },
    },
    pace: { idle: [66, 12] },
  },
  // one hip out, weight on a long leg, a thumb on the harness: as if leaning on the air
  soren: {
    idle: {
      hips: [-0.03, -0.012, 0],
      turn: [0, 0.24, 0.05],
      spine: [-0.03, -0.02, -0.05],
      chest: [-0.05, -0.1, -0.03],
      head: [0.04, -0.2, 0.05],
      R: { up: [-0.34, -0.94, -0.02], fore: [-0.08, -0.97, 0.18], back: [-0.95, 0, 0.3], hand: 'relax' },
      L: { to: [0.09, 1.12, 0.14], pole: [1, -0.35, -0.35], back: [0.35, -0.1, 0.92], fingers: [-0.82, 0.52, 0.16], hand: 'hook' },
      footR: [-0.01, 0.0, 0, 0.2],
      footL: [0.07, 0.07, 0, 0.42],
      mouth: 'pleased',
      look: [0.3, 0.05],
    },
    play: {
      // the ball runs over the backs of his fingers
      toss: { long: 4.4 },
      // eyes shut, his face to the wind
      breeze: { long: 3.4, chest: [-0.13, -0.05, 0], head: [-0.2, 0.28, -0.08], R: { up: [-0.42, -0.88, -0.14], fore: [-0.3, -0.9, 0.2], back: [-0.3, 0.3, -0.9], hand: 'open' }, eyes: 'shut', mouth: 'pleased' },
      // a wet finger held up: from the west
      finger: { long: 2.4, head: [-0.14, -0.16, 0.08], R: { up: [-0.44, 0.2, 0.84], fore: [0.0, 0.98, 0.12], back: [0.1, 0, -1], hand: 'point' }, look: [-0.5, 0.7], mouth: 'pleased' },
      // hair out of his eyes
      sweep: { long: 2.1, head: [0.06, 0.02, 0.14], L: { to: [0.06, 1.66, 0.12], pole: [1, 0.3, 0.2], back: [0.3, 0.5, 0.7], fingers: [-0.5, 0.72, -0.3], hand: 'splay' }, eyes: 'shut' },
    },
    poses: {
      cheer: { turn: [0, 0.18, 0], chest: [-0.06, 0, 0.05], head: [0.02, -0.12, 0.08], R: { up: [-0.5, 0.3, 0.72], fore: [-0.16, 0.96, 0.1], back: [0.1, 0.1, -1], hand: 'splay' }, L: { to: [0.15, 1.0, 0.05], pole: [0.9, 0.1, -0.7], back: [0.78, 0.12, 0.6], fingers: [-0.4, -0.9, 0.16], hand: 'hook' }, hop: 0, mouth: 'pleased', eyes: 'happy' },
    },
    pace: { idle: [44, 11] },
  },
  // feet planted, arms folded, chin level: a wall with freckles
  brynn: {
    idle: {
      hips: [0.01, -0.02, 0],
      turn: [0, 0.1, 0.02],
      spine: [-0.02, 0, -0.02],
      chest: [-0.07, -0.03, -0.02],
      head: [-0.02, -0.06, -0.06],
      R: { to: [0.03, 1.165, 0.175], pole: [-1, -0.45, 0.1], back: [0.1, 0.35, 0.92], fingers: [0.9, 0.3, -0.3], hand: 'relax' },
      L: { to: [-0.02, 1.12, 0.215], pole: [1, -0.45, 0.1], back: [-0.3, 0.2, 0.92], fingers: [-0.82, 0.48, -0.3], hand: 'grip' },
      footR: [0.06, 0.03, 0, 0.34],
      footL: [0.06, -0.01, 0, 0.3],
      mouth: 'pleased',
    },
    play: {
      toss: { long: 4.6 },
      // knuckles into a palm, twice
      punch: { long: 2.0, chest: [0.02, 0, 0], head: [0.05, 0, 0.05], R: { to: [-0.045, 1.17, 0.27], pole: [-1, 0.05, 0], back: [-0.3, 0.9, 0.3], fingers: [0.9, 0.1, 0.35], hand: 'fist' }, L: { to: [0.065, 1.17, 0.275], pole: [1, -0.1, 0], back: [0.9, 0.3, 0.2], fingers: [-0.25, 0.85, 0.45], hand: 'open' }, mouth: 'grin', brows: [-0.008, 0.1, -0.008, 0.1] },
      // the braid goes back over the shoulder
      braid: { long: 2.2, head: [0.04, 0.3, 0.12], L: { to: [0.13, 1.33, 0.17], pole: [1, -0.5, 0.2], back: [0.4, -0.2, 0.9], fingers: [-0.5, 0.8, 0.2], hand: 'grip' }, R: { to: [-0.172, 1.02, 0.0], pole: [-1, 0.15, -0.35], back: [-0.5, 0.4, 0.75], fingers: [0.55, -0.62, 0.55], hand: 'fist' }, mouth: 'pleased' },
      // a laugh that can be heard in the last row
      laugh: { long: 2.3, hips: [0, -0.02, 0], chest: [-0.18, 0, 0], head: [-0.26, 0.04, 0.05], R: { to: [-0.172, 1.02, 0.0], pole: [-1, 0.15, -0.35], back: [-0.5, 0.4, 0.75], fingers: [0.55, -0.62, 0.55], hand: 'fist' }, L: { to: [0.172, 1.02, 0.0], pole: [1, 0.15, -0.35], back: [0.5, 0.4, 0.75], fingers: [-0.55, -0.62, 0.55], hand: 'fist' }, eyes: 'happy', mouth: 'grin' },
    },
    poses: {
      cheer: { hips: [0, -0.03, 0], chest: [-0.1, 0, 0], R: { up: [-0.86, 0.1, 0.2], fore: [0.2, 0.97, 0.1], back: [-0.9, 0, -0.3], hand: 'fist' }, L: { up: [0.86, 0.1, 0.2], fore: [-0.2, 0.97, 0.1], back: [0.9, 0, -0.3], hand: 'fist' }, footR: [0.08, 0.02, 0, 0.36], footL: [0.08, 0, 0, 0.32], hop: 0.35 },
    },
    pace: { idle: [58, 14] },
  },
  // small, hands folded, one foot turned in, looking up over the rims of her glasses
  nell: {
    idle: {
      hips: [0.012, -0.008, 0],
      turn: [0, -0.12, -0.03],
      spine: [0.05, 0, 0.03],
      chest: [0.06, 0.04, 0.02],
      head: [0.1, 0.1, 0.1],
      R: { to: [-0.012, 0.975, 0.185], pole: [-1, -0.25, -0.2], back: [-0.25, 0.3, 0.92], fingers: [0.72, -0.66, 0.18], hand: 'relax' },
      L: { to: [0.02, 0.985, 0.2], pole: [1, -0.25, -0.2], back: [0.25, 0.3, 0.92], fingers: [-0.72, -0.66, 0.1], hand: 'relax' },
      footR: [-0.02, 0, 0, 0.1],
      footL: [-0.03, 0.02, 0, -0.14],
      mouth: 'pleased',
      brows: [0.006, -0.08, 0.006, -0.08],
      look: [0, 0.3],
    },
    play: {
      toss: { long: 4.6 },
      // one finger, and the glasses are back where they belong
      glasses: { long: 1.9, head: [0.02, 0.06, 0.04], R: { to: [-0.035, 1.5, 0.215], pole: [-0.9, -0.5, 0.2], back: [-0.3, 0.1, 0.9], fingers: [0.25, 0.9, -0.1], hand: 'point' }, L: { to: [-0.06, 1.16, 0.17], pole: [1, -0.4, 0], back: [0.2, 0.3, 0.9], fingers: [-0.9, 0.3, 0.1], hand: 'relax' }, eyes: 'shut' },
      // something in the dark up there: only she has seen it
      listen: { long: 3.0, turn: [0, 0.1, 0], head: [-0.1, 0.5, 0.1], look: [0.5, 0.5], R: { to: [-0.01, 1.18, 0.16], pole: [-1, -0.5, 0], back: [-0.2, 0.3, 0.9], fingers: [0.8, 0.55, 0.1], hand: 'relax' }, mouth: 'talk', brows: [0.016, -0.1, 0.016, -0.1] },
      // a strand behind the ear
      tuck: { long: 2.1, head: [0.12, -0.16, -0.1], R: { to: [-0.125, 1.5, 0.05], pole: [-1, -0.3, 0.2], back: [-0.6, 0.2, 0.7], fingers: [0.35, 0.8, -0.5], hand: 'relax' }, look: [-0.3, -0.4], mouth: 'pleased' },
    },
    poses: {
      cheer: { spine: [0, 0, 0], chest: [-0.03, 0, 0], head: [0.02, 0, 0.08], R: { to: [-0.05, 1.28, 0.2], pole: [-1, -0.5, 0.1], back: [-0.5, -0.1, 0.85], fingers: [0.3, 0.9, 0.2], hand: 'fist' }, L: { to: [0.05, 1.28, 0.2], pole: [1, -0.5, 0.1], back: [0.5, -0.1, 0.85], fingers: [-0.3, 0.9, 0.2], hand: 'fist' }, footR: [0, 0, 0, -0.1], footL: [0, 0, 0, -0.1], hop: 0.7, eyes: 'happy', mouth: 'smile' },
    },
    pace: { idle: [50, 13] },
  },
  // upright as a mast, one hand behind his back, the other at the edge of his coat
  desmond: {
    idle: {
      hips: [0, 0, 0],
      turn: [0, -0.16, 0],
      spine: [-0.02, 0, 0],
      chest: [-0.06, 0.06, 0],
      head: [0.0, 0.1, 0.0],
      R: { to: [-0.05, 1.015, -0.19], pole: [-1, 0.2, -0.3], back: [0.1, -0.2, -0.95], fingers: [0.9, -0.35, 0.1], hand: 'fist' },
      L: { to: [0.105, 1.235, 0.165], pole: [1, -0.5, -0.1], back: [0.5, 0.2, 0.8], fingers: [-0.7, 0.66, 0.16], hand: 'grip' },
      footR: [-0.02, -0.02, 0, 0.36],
      footL: [0.0, 0.05, 0, 0.26],
      mouth: 'pleased',
      brows: [-0.004, 0.02, -0.004, 0.02],
    },
    play: {
      toss: { long: 4.4 },
      // the watch is looked at, not because he is late
      watch: { long: 2.8, head: [0.22, -0.06, 0], R: { to: [-0.035, 1.2, 0.24], pole: [-1, -0.4, 0], back: [0.2, -0.85, 0.45], fingers: [0.75, 0.1, 0.6], hand: 'open' }, look: [-0.1, -0.5] },
      // the cravat is put straight by a hair's breadth
      cravat: { long: 2.1, head: [-0.1, 0.04, 0], R: { to: [-0.035, 1.37, 0.19], pole: [-1, -0.2, 0.2], back: [-0.4, 0.3, 0.8], fingers: [0.6, 0.72, -0.2], hand: 'hold' }, eyes: 'shut' },
      // a hand over the beard, thinking
      think: { long: 3.2, head: [0.08, -0.18, 0.05], R: { to: [-0.03, 1.475, 0.175], pole: [-0.9, -0.7, 0.3], back: [-0.25, -0.2, 0.9], fingers: [0.55, 0.8, -0.1], hand: 'relax' }, L: { to: [-0.06, 1.16, 0.17], pole: [1, -0.4, 0], back: [0.2, 0.3, 0.9], fingers: [-0.9, 0.3, 0.1], hand: 'relax' }, look: [-0.5, 0.2] },
    },
    poses: {
      cheer: { turn: [0, 0.1, 0], spine: [0.12, 0, 0], chest: [0.1, 0, 0], head: [0.12, 0, 0], R: { to: [0.06, 1.28, 0.17], pole: [-1, -0.3, 0.1], back: [-0.2, 0.2, 0.9], fingers: [0.9, 0.4, 0], hand: 'open' }, L: { to: [0.05, 1.015, -0.19], pole: [1, 0.2, -0.3], back: [-0.1, -0.2, -0.95], fingers: [-0.9, -0.35, 0.1], hand: 'fist' }, hop: 0, mouth: 'pleased', eyes: 'shut' },
    },
    pace: { idle: [40, 12] },
  },
  // hanging from his own shoulders, hands in the pouch, head on one side, watching from under the hair
  dex: {
    idle: {
      hips: [-0.03, -0.03, 0.02],
      turn: [0.02, 0.2, 0.05],
      spine: [0.1, -0.04, -0.06],
      chest: [0.2, -0.06, -0.03],
      head: [-0.12, -0.16, 0.16],
      R: { to: [-0.075, 1.045, 0.16], pole: [-1, 0.1, -0.35], back: [-0.5, 0.2, 0.8], fingers: [0.75, -0.6, 0.1], hand: 'relax' },
      L: { to: [0.075, 1.045, 0.16], pole: [1, 0.1, -0.35], back: [0.5, 0.2, 0.8], fingers: [-0.75, -0.6, 0.1], hand: 'relax' },
      footR: [0, 0.0, 0, 0.3],
      footL: [0.06, 0.09, 0, 0.5],
      mouth: 'smirk',
      brows: [0, 0.06, 0.01, -0.02],
      look: [0.25, 0.1],
    },
    play: {
      toss: { long: 4.0 },
      // fingers walking on air: this is how a spider comes down
      spider: { long: 2.6, head: [-0.02, -0.1, 0.24], R: { up: [-0.3, -0.2, 0.9], fore: [0.24, 0.72, 0.62], back: [0.1, 0.9, -0.3], hand: 'splay' }, mouth: 'grin', look: [-0.3, 0.1] },
      // a yawn he does nothing to hide
      yawn: { long: 2.8, chest: [0.02, 0, 0], head: [-0.3, 0, 0.08], R: { to: [-0.15, 1.66, -0.06], pole: [-1, 0.3, 0], back: [-0.5, 0.2, -0.8], fingers: [0.7, 0.6, -0.3], hand: 'relax' }, eyes: 'shut', mouth: 'shout' },
      // the hair is blown out of the eye; it falls back
      blow: { long: 1.7, head: [-0.16, -0.1, -0.1], eyes: 'wince', mouth: 'talk' },
    },
    poses: {
      cheer: { hips: [0, -0.06, 0], spine: [0.1, 0, 0], chest: [0.14, 0, 0.06], head: [-0.2, 0, -0.14], R: { up: [-0.7, -0.3, 0.55], fore: [0.1, 0.8, 0.56], back: [0, 0.6, -0.8], hand: 'splay' }, L: { up: [0.7, -0.3, 0.55], fore: [-0.1, 0.8, 0.56], back: [0, 0.6, -0.8], hand: 'splay' }, hop: 0.2, mouth: 'grin', eyes: 'stare' },
    },
    pace: { idle: [70, 9] },
  },
  // chin up, shoulders level, one fist closed on the edge of the mantle: he has already decided how this ends
  varek: {
    idle: {
      hips: [0, 0, 0],
      turn: [0, 0.22, 0],
      spine: [-0.03, 0, 0],
      chest: [-0.1, -0.08, 0],
      head: [-0.1, -0.14, -0.02],
      R: { up: [-0.46, -0.88, -0.12], fore: [-0.16, -0.96, 0.2], back: [-0.85, 0, 0.5], hand: 'fist' },
      L: { to: [0.05, 1.33, 0.19], pole: [1, -0.5, 0.1], back: [0.3, 0.1, 0.92], fingers: [-0.82, 0.55, 0.05], hand: 'fist' },
      footR: [0.04, -0.03, 0, 0.3],
      footL: [0.02, 0.07, 0, 0.16],
      mouth: 'down',
      brows: [-0.012, 0.12, -0.012, 0.12],
    },
    play: {
      toss: { long: 4.2, mouth: 'smirk' },
      // a hand closed slowly, as if on something
      crush: { long: 2.8, head: [0.14, -0.2, -0.02], R: { up: [-0.42, -0.5, 0.74], fore: [0.1, 0.62, 0.78], back: [0.1, -0.7, 0.7], hand: 'fist' }, mouth: 'smirk', look: [-0.3, -0.3], eyes: 'narrow' },
      // the glove is pulled tight
      glove: { long: 2.2, head: [0.16, 0.1, 0], R: { to: [-0.05, 1.28, 0.27], pole: [-1, -0.2, 0], back: [-0.3, 0.8, 0.4], fingers: [0.5, 0.6, 0.6], hand: 'splay' }, L: { to: [0.02, 1.2, 0.27], pole: [1, -0.3, 0], back: [0.3, 0.8, 0.4], fingers: [-0.85, 0.3, 0.3], hand: 'grip' }, look: [0, -0.5] },
      // he looks along the rows as one looks at weather
      survey: { long: 3.4, turn: [0, -0.1, 0], head: [-0.16, 0.44, 0], look: [0.4, 0.2] },
    },
    poses: {
      cheer: { turn: [0, 0.1, 0], chest: [-0.16, 0, 0], head: [-0.2, 0, 0], R: { up: [-0.8, -0.05, 0.3], fore: [-0.3, 0.9, 0.3], back: [-0.2, 0.3, -0.9], hand: 'fist' }, L: { up: [0.5, -0.84, -0.1], fore: [0.3, -0.9, 0.2], back: [0.9, 0, 0.3], hand: 'splay' }, hop: 0, mouth: 'smirk', eyes: 'narrow' },
    },
    pace: { idle: [38, 12] },
  },
}
