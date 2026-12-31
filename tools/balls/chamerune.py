"""
Chamerune's ball, the game's own design. Closed: a round of old temple stones, fitted one to another, each with its wind sign cut
in it and lit from within, moss in the joints and creepers over them; out of the front looks the sleeper itself with its two
turret eyes, its mittens under its chin and its tail wound like a watch spring at the side. Open: it stands up on its four
stilts, the stones rise to a crest along its back and the tail hangs in its coil behind.
What is the same on the monster (tools/monsters/chamerune.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
B = load(os.path.join(HERE, 'yelvorn.py'), 'wrapkit')
C = load(os.path.join(HERE, '..', 'monsters', 'chamerune.py'), 'lizard')
import beast
from scipy.spatial import cKDTree
carry, piece, thin, at, ab, off, clip, Wrap, seeds, BOX = (getattr(B, k) for k in ('carry', 'piece', 'thin', 'at', 'ab', 'off', 'clip', 'Wrap', 'seeds', 'BOX'))
LEAF, LIME, TEAL, ORNG, ROSE, DEEP, CREAM, ROCK, MOSS, SIGN, VINE, SKIN, STONE, HO = (getattr(C, k) for k in ('LEAF', 'LIME', 'TEAL', 'ORNG', 'ROSE', 'DEEP', 'CREAM', 'ROCK', 'MOSS', 'SIGN', 'VINE', 'SKIN', 'STONE', 'HO'))
A = {}
def mon(name):
    if not A: P = C.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
GR = grain(.062, 12)
def coat(d, p, band, up, amp=1.):
    """The pebbled skin: green over green, turquoise bands, an orange bead here and there."""
    b, i = GR.at(p); knob = (rnd(i, 7) > .93); d = d - (.009 * step(0, .018, b) + .012 * knob * step(.0, .03, b)) * amp
    def paint(k):
        g = rnd(i[k], 2); c = ramp(np.clip(.25 + .55 * up[k] + .22 * (g - .5), 0, 1), LIME * 1.02, LEAF * 1.15, LEAF, LEAF * .72); c = lerp(c, TEAL * (.85 + .35 * g)[:, None], .92 * step(.15, .45, band[k] + .3 * (g - .5))); c = lerp(c, CREAM, .8 * step(.12, -.05, up[k])); c = np.where(knob[k][:, None], ORNG * (.85 + .25 * g)[:, None], c); return lerp(c, DEEP * .8, .75 * step(.010, .002, b[k]))
    return Shape(d, paint, lambda k: .6 * step(.009, .001, b[k]), SKIN)

# ---- closed: the stones
SD_ = seeds(30, 7, .10)[0]; ST = cKDTree(SD_); FR_ = [frame((0, 0, 0), s, np.cross([0, 1., 0], s) if abs(s[1]) < .9 else (1., 0, 0))[1] for s in SD_]; COILAT = unit(ab(1.36, -.30))
def free(n):
    """How far a spot is from the parts of the ball the lizard keeps for itself: its face, its coil, its belly (above 0 = stone)."""
    f = np.arccos(np.clip(n @ unit(np.array([0, -.06, 1.])), -1, 1)) - .68; c = np.arccos(np.clip(n @ COILAT, -1, 1)) - .56; return np.minimum(np.minimum(f, c), n[:, 1] + .66 + .25 * np.maximum(n[:, 2], 0))
KEEP = free(SD_) > -.02
def blocks(p):
    r = np.linalg.norm(p, axis=1); n = p / np.maximum(r, 1e-6)[:, None]; e, j = ST.query(n, k=3); a = j[:, 0]; gap = np.minimum(*[((e[:, i]**2 - e[:, 0]**2) / (2 * np.linalg.norm(SD_[a] - SD_[j[:, i]], axis=1) + 1e-9)) for i in (1, 2)]); chip = .020 * bumps(p, 7) + .010 * speck(p, 16); R = .916 + .030 * rnd(a, 3); q = np.maximum(.040 - gap * r, 0); M = np.array(FR_)[a]; loc = np.einsum('ij,ijk->ik', n - SD_[a], M); sz = .165; sg = np.full(len(p), 9.); near = np.flatnonzero(r > .85)
    for w in np.unique(a[near]): k = near[a[near] == w]; sg[k] = C.wind(loc[k, 0] / sz, loc[k, 1] / sz, int(w)) * sz
    d = np.maximum(np.hypot(np.maximum(r - R + .030, 0), q) - .030, np.maximum(.013 - gap * r, .80 - r)) + chip * .45; d = np.maximum(d, -np.maximum(sg - .0125, R - .022 - r)); d = np.where(KEEP[a], d * .85, .12)
    def paint(k):
        c = ROCK * (.86 + .20 * bumps(p[k], 4) + .14 * speck(p[k], 19) + .22 * (rnd(a[k], 5) - .5))[:, None]; c = lerp(c, np.array([176, 160, 120.]), .6 * step(.3, .9, rnd(a[k], 6) + .3 * bumps(p[k], 3.1))); c = lerp(c, MOSS * (.85 + .4 * speck(p[k], 34))[:, None], .9 * step(.10, .55, bumps(p[k], 5) + .45 * speck(p[k], 13) + .35 * step(.05, .015, gap[k]) - .1)); li = step(.017, .008, sg[k]); return lerp(c, SIGN, li), 1.0 * li + .22 * step(.050, .015, sg[k]) * (1 - li)
    return [Shape(d, paint, lambda k: .5 * np.clip(-speck(p[k], 26), 0, 1), STONE)]
CU = frame((0, 0, 0), COILAT, (0, 1., 0))[1]; _a = np.linspace(0, 2 * np.pi * 2.1, 30); _r = np.linspace(.47, .07, 30)
CP = [ab(1.36, -1.25, .80), ab(1.00, -.95, .86)] + [unit(COILAT + (CU[:, 0] * np.cos(-2.5 - a) + CU[:, 1] * np.sin(-2.5 - a)) * r) * .905 for a, r in zip(_a, _r)]; CR_ = [.10, .115] + list(np.linspace(.112, .040, 30)); CT = Tube(CP, CR_, [unit(q) for q in CP], 6)
def hide(p):
    r = np.linalg.norm(p, axis=1); d = r - .855; band = np.sin(p[:, 0] * 9 + 1.1 * bumps(p, 2.4)); dc, t, a, v = CT.at(p); on = dc < d; e = melt(d, dc, .018); m = fold(p); toe = np.full(len(p), 9.)
    for i, (x, y) in enumerate(((.42, -.60), (.33, -.68), (.24, -.735))): o = ab(x, y, .895); toe = np.minimum(toe, limb(m, [ab(.52, -.80 + .03 * i, .86), o + unit(o) * .012, ab(x - .035, y + .14, .905)], (.062, .056, .042), 5)[0])
    f = toe < e; e = melt(e, toe, .012); s = coat(e, p, np.where(f, np.sin(p[:, 1] * 24), np.where(on, np.sin(t * 60 + bumps(p, 5)), band)), np.clip((p[:, 1] + .62) / .9 + .12 * bumps(p, 3.5), 0, 1) + .35 * on + .35 * f, 1 - .4 * (on | f)); return [s]
FACE = Wrap(HO + [0, -.02, .22], np.eye(3), at(0, .06), (0, 1, 0), .872, 1.24, .42)
def facecut(p): q = FACE.back(p) - HO; return np.maximum(np.maximum(.045 - q[:, 2], np.abs(q[:, 1] + .02) - .34), np.abs(q[:, 0]) - .50)
def vines():
    g = np.random.default_rng(14); V = []
    for A_ in ([(.62, .95), (.95, 1.18), (1.7, 1.0), (2.4, 1.12), (3.0, .80), (3.5, .30)], [(-.70, .80), (-1.05, .42), (-1.40, .52), (-1.80, .10), (-2.20, -.18), (-2.10, -.50)], [(2.4, 1.12), (2.55, .55), (2.30, .10), (2.50, -.35), (2.20, -.62)], [(-.70, .80), (-1.3, 1.22), (-2.6, 1.10), (-2.9, .45), (-2.6, .02)]): V.append(curve([ab(a, b, .955) for a, b in A_], 12))
    R, W, U, L, H = [], [], [], [], []
    for c in V:
        T = unit(np.gradient(c, axis=0))
        for i in range(3, len(c) - 1, 5): o = unit(c[i]); R.append(c[i]); W.append(unit(T[i] * g.choice([-1, 1]) * .7 + np.cross(o, T[i]) * g.choice([-1, 1]) * .9)); U.append(o); L.append(g.uniform(.12, .19)); H.append(g.uniform(.040, .058))
    return V, leaves(np.array(R), np.array(W), np.array(U), np.array(L), np.array(H), lift=.05, droop=.10, seed=4, thick=.006)
VI, LV = vines()
def creep(p): d = np.min([chain(p, c, np.linspace(.021, .011, len(c)))[0] for c in VI], 0); return [leafy(LV, p, (LEAF * .7, LEAF, LIME * .95, LIME * 1.1), CREAM, ORNG, .10), Shape(d, lambda k: ramp(np.clip(.5 + .5 * speck(p[k], 14), 0, 1), VINE * .6, VINE, VINE * 1.4), None, (0, .7))]
def closed_parts():
    n = 'all'; return thin([piece('hide', clip(hide, .980), *BOX, .0092, 26000, n, soft=.004, detail=1.1, wear=(0, .08)), piece('blocks', clip(blocks, .978), *BOX, .0084, 26000, n, soft=.004, detail=1.2, wear=(0, .10)), carry(mon('hide'), FACE, n, faces=16000, clip=.990, cut=facecut, detail=1.4), piece('vines', clip(creep, .992), *BOX, .0078, 14000, n, detail=1., wear=(0, .08))], 98000)

# ---- open
SC = .80; UP = 1.52 * SC - .10; HEAD = Move((0, 1.72, 1.10), np.eye(3), (0, .24, .70), rot((1, 0, 0), .04), 1.12)
def headcut(p): q = HEAD.back(p); return np.maximum(1.02 - q[:, 2], 1.20 - q[:, 1])
def body(p):
    r = np.linalg.norm(p, axis=1); return [coat(r - .862, p, np.sin(p[:, 2] * 8.2 + 1.1 * bumps(p, 2.4) + p[:, 1] * 2.2), np.clip((p[:, 1] + .45) / .9 + .12 * bumps(p, 3.5), 0, 1))]
def ridge():
    L = []
    for i, (b, h, w) in enumerate(((.62, .30, .17), (.92, .46, .21), (1.24, .60, .24), (1.57, .66, .25), (1.90, .58, .24), (2.20, .44, .21), (2.47, .30, .17), (2.70, .20, .13))): g = np.random.default_rng(40 + i); o = np.array([0, np.sin(b), np.cos(b)]); f = np.array([0, np.cos(b), -np.sin(b)]); into, M = frame(o * .80, unit(o + f * g.uniform(-.08, .08) + np.array([g.uniform(-.07, .07), 0, 0])), -f); L.append((into, M, h, w, .070 + .012 * g.uniform(), i))
    return L
RD = ridge(); _q = HEAD.on((HO + [0, .14, -.16])[None])[0]; CAP = [(*frame(_q, unit(np.array([0, 1., -.42])), unit(np.array([0, -.35, 1.]))), .46 * 1.12, .26 * 1.12, .088, 9)]
def carved(L):
    def shapes(p):
        old, C.SL = C.SL, L
        try: return C.stones(p)
        finally: C.SL = old
    return shapes
LGS = {(s, e): Move((.17 * s, 1.52, .72 if e == 'f' else -.58), np.eye(3), (.34 * s, .10, .46 if e == 'f' else -.44), np.eye(3), SC) for s in (1, -1) for e in 'fb'}
def legcut(s, e):
    m = LGS[s, e]
    def cut(p): q = m.back(p); d, toe, w, u = C.legs(fold(q)); return np.maximum(np.maximum(np.minimum(d, toe) - .012, -s * q[:, 0]), (.2 - q[:, 2]) if e == 'f' else (q[:, 2] - .2))
    return cut
_a = np.linspace(2.35, 2.35 + 2 * np.pi * 1.62, 17); _r = np.linspace(.50, .085, 17); TC_ = np.array([0, -.30, -1.40]); TP = [(0, .12, -.66), (0, .14, -.92)] + [TC_ + [.05 * i / 16, np.sin(a) * r, -np.cos(a) * r] for i, (a, r) in enumerate(zip(_a, _r))]; TT = Tube(TP, [.24, .19] + list(np.linspace(.150, .046, 17)), [(0, 1, 0)] * 2 + [unit(np.array(q) - TC_) for q in TP[2:]], 10)
def coil(p): d, t, a, v = TT.at(p); return [coat(d * .85, p, np.sin(t * 48 + bumps(p, 5)), np.clip(.75 - .35 * np.abs(a) / 1.6 + .12 * bumps(p, 3.5), .0, 1) + .1, .9)]
def creepopen(p):
    d = np.min([chain(p, c, np.linspace(.021, .011, len(c)))[0] for c in VO], 0); return [leafy(LO, p, (LEAF * .7, LEAF, LIME * .95, LIME * 1.1), CREAM, ORNG, .10), Shape(d, lambda k: ramp(np.clip(.5 + .5 * speck(p[k], 14), 0, 1), VINE * .6, VINE, VINE * 1.4), None, (0, .7))]
def vinesopen():
    g = np.random.default_rng(23); V = []; R, W, U, L, H = [], [], [], [], []
    for s in (1, -1):
        X = [.17, .30, .16, .36, .20, .42, .19, .27, .14]; c = curve([np.array([s * x, np.sin(b) * np.sqrt(1 - x * x), np.cos(b) * np.sqrt(1 - x * x)]) * .888 for x, b in zip(X, np.linspace(.70, 2.65, 9))], 10); V.append(c); o = c[34 if s > 0 else 52]; V.append(curve([o] + [unit(o + [s * .18 * j, -.20 * j, .03 * np.sin(j * 2)]) * .895 for j in (1, 2, 3, 4)], 10))
    for c in V:
        T = unit(np.gradient(c, axis=0))
        for i in range(3, len(c) - 1, 4): o = unit(c[i]); R.append(c[i]); W.append(unit(T[i] * g.choice([-1, 1]) * .8 + np.cross(o, T[i]) * g.choice([-1, 1]) * .7 + o * .25)); U.append(o); L.append(g.uniform(.11, .18)); H.append(g.uniform(.036, .054))
    return V, leaves(np.array(R), np.array(W), np.array(U), np.array(L), np.array(H), seed=8, thick=.006)
VO, LO = vinesopen()
def open_parts():
    S = [piece('body', body, (-.95,) * 3, (.95,) * 3, .0098, 20000, 'body', detail=1.1, wear=(0, .08)), piece('ridge', carved(RD), (-.4, .2, -1.2), (.4, 1.65, 1.), .0092, 22000, 'crest', soft=.004, detail=1.2, wear=(0, .10)), piece('cap', carved(CAP), (-.4, .3, .4), (.4, 1.2, 1.3), .0088, 5000, 'head', soft=.004, detail=1.2, wear=(0, .10)), carry(mon('hide'), HEAD, 'head', faces=21000, cut=headcut, detail=1.3), piece('coil', coil, (-.4, -1.1, -2.1), (.4, .5, -.4), .0092, 15000, 'tail', detail=1.1, wear=(0, .08)), piece('vines', creepopen, (-1.1,) * 3, (1.1,) * 3, .0080, 12000, 'body', detail=1., wear=(0, .08))]
    for (s, e), m in LGS.items(): S.append(carry(mon('hide'), m, 'leg_' + e + 'lr'[s < 0], faces=9000, cut=legcut(s, e), detail=1.1))
    return thin(S, 150000)
MOVES = dict(crest=dict(at=(0, .8, 0), fold=(0, -.35, 0)), head=dict(at=(0, .24, .60), fold=(0, .06, .22)), tail=dict(at=(0, .12, -.70), fold=(0, .05, -.10)))
for (s, e), m in LGS.items(): MOVES['leg_' + e + 'lr'[s < 0]] = dict(at=m.b, fold=m.b * [.4, 1, .4])
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.0, rough=.55)
