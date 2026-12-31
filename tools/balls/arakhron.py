"""
Arakhron's ball, the game's own design. Closed: a clock made as a ball, such as travellers hung in their coaches: the enamel dial
looks out in front, a quarter to midnight, wheels run in the open sides, and eight legs of blued steel are folded round it for a
cage; under the dial the row of loupes watches back. Open: the legs unfold and lift it, the winding crown stands up on top and the
spider puts its head out from under its own clock.
What is the same on the monster (tools/monsters/arakhron.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
B = load(os.path.join(HERE, 'yelvorn.py'), 'wrapkit')
C = load(os.path.join(HERE, '..', 'monsters', 'arakhron.py'), 'clock')
import beast
carry, piece, thin, at, ab, off, clip, Wrap, seeds, BOX = (getattr(B, k) for k in ('carry', 'piece', 'thin', 'at', 'ab', 'off', 'clip', 'Wrap', 'seeds', 'BOX'))
STEEL, BLUED, BRASS, OLD, ENAM, INK, VELV, VIOL, GLOW, ROSE, BLUE, METAL, DARKM, VELVET, HO = (getattr(C, k) for k in ('STEEL', 'BLUED', 'BRASS', 'OLD', 'ENAM', 'INK', 'VELV', 'VIOL', 'GLOW', 'ROSE', 'BLUE', 'METAL', 'DARKM', 'VELVET', 'HO'))
A = {}
def mon(name):
    if not A: P = C.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
SH = .52; DIAL = Wrap(C.CO, C.CM, at(0, .30), (0, 1, 0), .905 - .070 * SH, .700, SH)
def dialcut(p): q = C.into(DIAL.back(p)); return np.maximum(np.maximum(-.010 - q[:, 2], q[:, 1] - .838), np.hypot(q[:, 0], q[:, 1]) - .90)
# ---- the case: engraved steel, with two round windows in each side and one behind, the wheels turning in them
WIN = [(ab(1.42, .52), .285), (ab(1.52, -.28), .235), (ab(2.42, .10), .300), (ab(-1.42, .52), .285), (ab(-1.52, -.28), .235), (ab(-2.42, .10), .300)]
WF = [frame(unit(c) * .800, unit(c), np.cross([0, 1., 0], c)) for c, w in WIN]
def case(R=.872):
    def shapes(p):
        r = np.linalg.norm(p, axis=1); n = p / np.maximum(r, 1e-6)[:, None]; d = r - R; rim = np.full(len(p), 9.); e = np.full(len(p), 9.)
        for (c, w), _ in zip(WIN, WF): s = np.arccos(np.clip(n @ unit(c), -1, 1)) * R; d = np.maximum(d, -np.maximum(s - w, .770 - r)); rim = np.minimum(rim, np.hypot(s - w, r - R) - .022); e = np.minimum(e, s - w)
        hoop = np.maximum(np.abs(p[:, 0]) - .030, np.abs(r - R - .006) - .014); hoop = np.where(e > 0, hoop, 9.)
        g = np.full(len(p), 9.); ru = g.copy(); tone = np.zeros(len(p))
        for i, ((c, w), (into, M)) in enumerate(zip(WIN, WF)):
            q = into(p); near = np.abs(q[:, 2]) < .2
            if not near.any(): continue
            for o, k, t, h, sp in ((np.array([.18 * w, .10 * w]), .70 * w, 16 + 2 * (i % 3), .020, 5), (np.array([-.55 * w, -.42 * w]), .42 * w, 10, .050, 4)):
                f = C.gear(q - [*o, h], k, t, .013, sp); tone = np.where(f < g, h, tone); g = np.minimum(g, f); ru = np.minimum(ru, np.linalg.norm(q - [*o, h + .030], axis=1) - .020)
        g = np.maximum(g, r - .905)
        def steel(k): b = np.arctan2(n[k, 1], n[k, 2]); u = n[k, 0]; w = np.sin(np.hypot(b * 1.0, u * 1.2) * 60 + 2.2 * np.cos(np.arctan2(u, b) * 10)); return lerp(beaten(p[k], BLUE * 1.15, .05, .3, .6), VELV * .9, .8 * step(.80, .775, r[k])) * (1 - .22 * (w > .2) * (r[k] > R - .02))[:, None]
        def cut(k): b = np.arctan2(n[k, 1], n[k, 2]); u = n[k, 0]; return .35 * step(.1, .5, np.sin(np.hypot(b, u * 1.2) * 60 + 2.2 * np.cos(np.arctan2(u, b) * 10))) * (r[k] > R - .02)
        return [Shape(d, steel, cut, DARKM), Shape(np.minimum(np.minimum(rim, hoop), g), lambda k: beaten(p[k], np.where((tone[k] > .03)[:, None], OLD, BRASS), .020, .3, 1.), None, METAL), Shape(ru, lambda k: (ROSE * 1.15, np.full(len(k), .25)), None, (0, .06))]
    return shapes

# ---- closed
FOLD = [[(.62, -.52), (.98, -.02), (1.06, .52), (.80, 1.02)], [(.88, -.66), (1.92, -.06), (1.94, .50), (1.75, 1.05)], [(1.15, -.80), (1.98, -.56), (2.78, -.16), (2.90, .42)], [(1.6, -1.0), (2.45, -.80), (3.04, -.50), (3.06, -.12)]]
def way(a, b, n, r): a, b = unit(a), unit(b); w = np.arccos(np.clip(a @ b, -1, 1)); return [(a * np.sin((1 - t) * w) + b * np.sin(t * w)) / np.sin(w) * r for t in np.linspace(0, 1, n)]
SEGS = [[way(ab(*L[i]), ab(*L[i + 1]), 8, .922) for i in range(3)] for L in FOLD]
def cage(p):
    m = fold(p); st = np.full(len(p), 9.); br = st.copy()
    for S in SEGS:
        for i, P in enumerate(S):
            P = np.array(P); w = [.050, .042, .032][i]; R_ = w * np.array([.80, .95, 1.08, 1.12, 1.08, .98, .86, .74]); st = np.minimum(st, chain(m, P, R_)[0]); o = (P[3] + P[4]) / 2; ax = unit(P[4] - P[3]); q = m - o; h = q @ ax; rr = np.linalg.norm(q - h[:, None] * ax, axis=1)
            if i < 2:
                for x in (-.030, 0, .030): br = np.minimum(br, np.hypot(rr - w * 1.10, h - x) - .013)
            if i: br = np.minimum(br, np.linalg.norm(m - P[0], axis=1) - (.066 if i == 1 else .054)); e = unit(P[0]); q = m - P[0]; h = q @ e; rr = np.linalg.norm(q - h[:, None] * e, axis=1); br = np.minimum(br, np.maximum(rr - .040, np.abs(h) - .062) - .006)
        e = S[2][-1]; br = np.minimum(br, np.linalg.norm((m - e), axis=1) - .040)
    return [Shape(st, lambda k: beaten(p[k], BLUE, .05, .22, .5), lambda k: dents(p[k], .06) * .15, DARKM), Shape(br, lambda k: beaten(p[k], BRASS, .02, .35, 1.), None, METAL)]
FACE = Wrap(HO + [0, .06, .10], np.eye(3), at(0, -.55), (0, 1, 0), .868, 1.02, .50)
def facecut(p): q = FACE.back(p) - HO; return np.maximum(-.02 - q[:, 2], np.abs(q[:, 0]) - .31)
KN = unit(ab(0, 1.155))
def knob(p):
    """The winding crown, pressed down, and its bow laid flat behind it."""
    q = p - KN * .86; h = q @ KN; x = p[:, 0]; z = q @ unit(np.cross(KN, [1., 0, 0])); r = np.hypot(x, z); a = np.arctan2(x, z); d = np.maximum(r - .115 + .007 * np.cos(a * 16), np.abs(h - .055) - .055) - .008; o = unit(ab(np.pi, 1.30)); s = np.arccos(np.clip(unit(p) @ o, -1, 1)) * .92; bow = np.hypot(s - .215, np.linalg.norm(p, axis=1) - .915) - .028; return [Shape(np.minimum(d, bow), lambda k: beaten(p[k], BRASS, .022, .3, 1.), None, METAL)]
def closed_parts():
    n = 'all'; return thin([piece('case', clip(case(), .97), *BOX, .0084, 34000, n, soft=.003, detail=1.05, wear=(.1, .12)), carry(mon('watch'), DIAL, n, faces=20000, clip=.988, cut=dialcut, detail=1.5), carry(mon('head'), FACE, n, faces=11000, clip=.990, cut=facecut, detail=1.4), piece('cage', clip(cage, .985), *BOX, .0078, 24000, n, soft=.004, detail=1., wear=(.15, .15)), piece('knob', clip(knob, .988), *BOX, .0078, 5000, n, soft=.003, detail=1., wear=(.15, .15))], 98000)

# ---- open
UP = 1.16; SC = .87; HEAD = Move(HO, np.eye(3), (0, -.36, .86), rot((1, 0, 0), -.10), 1.12)
def neckcut(p): return .70 - HEAD.back(p)[:, 2]
TOP = Move(C.CO + C.CM[:, 1] * .80, C.CM, (0, .855, -.06), frame((0, 0, 0), (0, .12, .99), (1, 0, 0))[1], .92)
def topcut(p): return .800 - C.into(TOP.back(p))[:, 1]
LG = {(e, s): Move((.20 * s, 0, .54 if e == 'f' else .13), np.eye(3), (.60 * s, -UP, .34 if e == 'f' else -.16), np.eye(3), SC) for e in 'fb' for s in (1, -1)}
def legcut(e, s):
    M = LG[e, s]
    def cut(p): q = M.back(p); m = fold(q); D = np.array([limb(m, L, (.05, .05, .04, .03), 8)[0] for L in C.LEGS]); f = D[:2].min(0) < D[2:].min(0); return np.where((f == (e == 'f')) & (q[:, 0] * s > 0), -.1, .1)
    return cut
def open_parts():
    S = [piece('case', case(), (-1.,) * 3, (1.,) * 3, .0086, 36000, 'body', soft=.003, detail=1.05, wear=(.1, .12)), carry(mon('watch'), DIAL, 'body', 'dial', faces=21000, cut=dialcut, detail=1.5), carry(mon('watch'), TOP, 'crown', 'crown', faces=6000, cut=topcut, detail=1.1), carry(mon('trunk'), HEAD, 'head', faces=6000, cut=neckcut, detail=1.1), carry(mon('head'), HEAD, 'head', faces=15000, detail=1.4)]
    for (e, s), M in LG.items(): S.append(carry(mon('legs'), M, 'leg_' + e + 'lr'[s < 0], faces=14000, cut=legcut(e, s), detail=.95))
    return thin(S, 150000)
MOVES = dict(head=dict(at=(0, -.36, .70), fold=(0, -.12, .20)), crown=dict(at=(0, .86, -.06), fold=(0, .30, -.04)))
for (e, s), M in LG.items(): c = np.array([.60 * s, -.25, .34 if e == 'f' else -.16]); MOVES['leg_' + e + 'lr'[s < 0]] = dict(at=c, fold=c * [.4, .6, .5])
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.55, rough=.35)
