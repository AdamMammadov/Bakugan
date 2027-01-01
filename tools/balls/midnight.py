"""
Midnight Arakhron's ball, the game's own design. Closed: the tall clock of the hall turned to a ball of black walnut, staves of veneer with
violet let into every one of them; in front the glass door with the pendulum behind it and the spider's face over it, its foremost legs
round the door; above the face the moon goes by in its arch, and on top sits the bell. Along either side lies one of the two great hands,
and behind, the dial stands at midnight. Open: the clock rises out of the ball again and the spider lifts both hands to fight.
What is the same on the monster (tools/monsters/midnight.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
B = load(os.path.join(HERE, 'yelvorn.py'), 'wrapkit')
O = load(os.path.join(HERE, 'arakhron.py'), 'clockball')
M = load(os.path.join(HERE, '..', 'monsters', 'midnight.py'), 'midnight'); N = M.N
import beast
carry, piece, thin, at, ab, off, clip, Wrap, BOX = (getattr(B, k) for k in ('carry', 'piece', 'thin', 'at', 'ab', 'off', 'clip', 'Wrap', 'BOX'))
BLUED, BRASS, INK, VELV, VIOL, GLOW, ROSE, METAL, DARKM, ENAMEL, WAL, WALD, WALL_ = (getattr(M, k) for k in ('BLUED', 'BRASS', 'INK', 'VELV', 'VIOL', 'GLOW', 'ROSE', 'METAL', 'DARKM', 'ENAMEL', 'WAL', 'WALD', 'WALL_'))
A = {}
def mon(name):
    if not A: P = M.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
# ---- the case
R = .888; NG = 12; BC = at(np.pi, .06); BX = unit(np.cross([0, 1., 0], BC)); BY = np.cross(BC, BX); DR = .50
def around(u, c, x, y): w = np.arccos(np.clip(u @ c, -1, 1)); k = w / np.maximum(np.sin(w), .05); return (u @ x) * k, (u @ y) * k, w
def door(a, b, hw=.262, top=-.285, low=-.88): return np.where(b > top, np.hypot(a, b - top) - hw, np.maximum(np.abs(a) - hw, low - b))
LUNA = .60, .285
def case(p):
    r = np.linalg.norm(p, axis=1); u = unit(p); la = np.arcsin(np.clip(u[:, 1], -1, 1)); lo = np.arctan2(u[:, 0], u[:, 2]); cs = np.cos(la); a, b = off(p); a, b = np.where(u[:, 2] > -.3, a, 9.), np.where(u[:, 2] > -.3, b, 9.); gi = np.round(lo / (2 * np.pi) * NG); x = (lo - gi * 2 * np.pi / NG) * cs; hw = np.pi / NG * cs; joint = hw - np.abs(x); wd = door(a, b); lu = np.maximum(np.hypot(a, b - LUNA[0]) - LUNA[1], LUNA[0] + .03 - b); bx, by, bw = around(u, BC, BX, BY)
    wood = r - R + .012 * step(.030, .0, joint) - .014 * np.sqrt(np.clip(joint / .25, 0, 1)) + .014; cove = np.min([np.hypot((la - c) * R, r - R) - h for c, h in ((1.03, .030), (.975, .016), (-1.03, .034), (-.975, .016))], 0); cove = np.where(np.minimum(wd, lu) > .02, cove, 9.); wood = melt(wood, cove, .012); wood = np.maximum(wood, -np.maximum(wd, .800 - r)); wood = np.maximum(wood, -np.maximum(lu, .862 - r)); wood = np.maximum(wood, -np.maximum(bw - DR, .858 - r))
    ov = np.abs(np.abs(x) - .78 * hw * np.cos(np.clip(la * 1.62, -1.5, 1.5))**.7) + 9 * (np.abs(la) > .90); sc = np.abs(np.abs(x) - .30 * hw * np.abs(np.sin(la * 11))) + 9 * (np.abs(la) > .57); dot = np.hypot(x, np.abs(la) - .68) - .020; inl = np.minimum(np.minimum(ov, sc), np.maximum(dot, 0)); inl = np.minimum(inl, np.abs(wd - .055)); inl = np.where((wd < .050) | (lu < .03) | (bw < DR + .03), 9., inl)
    def walnut(k): g = strands(np.stack([x[k] + gi[k] * 1.7, la[k], 0 * x[k]], 1), np.tile([.04, 1., 0], (len(k), 1)), 20, 6, 2); c = ramp(np.clip(.40 + .32 * g + .24 * np.sin(x[k] * 19 + 2.2 * bumps(p[k], 2.4) + la[k] * 3 + gi[k]) + .10 * (gi[k] % 2), 0, 1), WALD, WAL * .80, WAL, WALL_ * .85); c = lerp(c, WALD * .8, step(.016, .006, joint[k])); li = step(.0105, .006, inl[k]); return lerp(c, VIOL * 1.15, li), .32 * li
    bz = np.minimum(np.minimum(np.hypot(wd, r - R + .004) - .020, np.hypot(lu, r - R + .002) - .017), np.hypot(bw - DR - .004, r - R - .002) - .028)
    px = a + .05; pend = np.minimum(np.maximum(np.hypot(px + .10 * (b + .62), r - .862) - .0105, np.maximum(-.62 - b, b - .02)), np.maximum(np.hypot(px, b + .62) - .112, np.abs(r - .862) - .012 - .020 * np.clip(1 - (np.hypot(px, b + .62) / .112)**2, 0, 1)) - .005); pend = np.maximum(pend, wd)
    th = np.pi / 2 - la; s = th * .92; bell = np.maximum(np.abs(r - .905 - .030 * step(.40, .10, s) - .018 * np.exp(-((s - .33) / .05)**2)) - .030, s - .375); bell = np.minimum(bell, np.hypot(s - .375, r - .915) - .034); bell = np.minimum(bell, np.linalg.norm(p - [0, .965, 0], axis=1) - .060); foot = np.maximum(np.abs(r - .905) - .026 - .012 * np.cos(np.clip((np.pi - th) * 11, 0, 20)), (np.pi - th) * .92 - .28) - .004; hm = np.minimum(limb(p, [at(1.35, .90, .90), at(1.35, 1.02, .945), at(1.35, 1.10, .955)], (.014, .013, .013), 4)[0], np.linalg.norm(p - at(1.35, 1.12, .950), axis=1) - .036)
    br = np.min([bz, pend, bell, foot, hm], 0); dark = np.maximum(np.abs(r - .812) - .014, wd - .012)
    def night(k): gl = np.exp(-(np.hypot(a[k] + .04, b[k] + .50) / .36)**2); c = lerp(VELV * .7, VIOL * 1.1, gl); st, si = grain(.085, 6).near(np.stack([a[k], b[k], 0 * a[k]], 1)); s_ = st < .007 + .006 * rnd(si, 1); return np.where(s_[:, None], GLOW * [1.2, 1.3, 1.], c), np.where(s_, .9, .38 * gl)
    K_ = DR / .745; nu = N.numerals(bx / K_, by / K_) * K_; an = np.arctan2(bx, by); mi = np.minimum(np.minimum(np.abs(bw - DR * .915), np.abs(bw - DR * .955)) - .0026, np.maximum(np.abs(((an * 60 / (2 * np.pi)) + .5) % 1 - .5) * bw * 2 * np.pi / 60 - .0032, np.abs(bw - DR * .935) - .011)); dial = np.maximum(bw - DR - .006, np.abs(r - .872) - .012); ro = np.abs(bw - DR * .41 - .026 * np.cos(an * 12)) - .0034
    def face(k): c = lerp(np.array([252, 244, 255.]), np.array([206, 176, 246.]), np.clip(bw[k] / DR, 0, 1)**2); m_ = np.minimum(np.minimum(nu, mi), ro)[k]; c = lerp(c, INK, step(.0028, -.001, m_)); return c, .62 * step(-.001, .0028, m_)
    v = by; t = np.clip(v / .34, 0, 1); ha = np.maximum(np.abs(bx) - .0085 - .030 * np.sin(np.pi * t**.66), np.maximum(-.11 - v, v - .36)); ring = np.abs(np.hypot(bx, v + .125) - .034) - .010; ha = np.minimum(ha, ring); ha = np.maximum(ha, np.abs(r - .896) - .010) ; hub = np.maximum(bw - .036, np.abs(r - .900) - .022)
    luna = np.maximum(np.abs(r - .872) - .012, lu - .006)
    def sky(k): X, H = a[k], b[k] - LUNA[0] - .03; mo = np.hypot(X, H - .115) - .082; st = np.min([np.hypot(X - c, H - e) for c, e in ((-.19, .05), (-.15, .15), (.18, .07), (.15, .16), (-.225, .02), (.23, .025), (-.09, .215), (.09, .215))], 0) - .0085; c = lerp(VIOL * .9, INK * 1.6, np.clip(H / .26, 0, 1)); m_ = np.minimum(mo, st) < 0; return np.where(m_[:, None], np.array([255, 240, 206.]) * (1 - .10 * (bumps(p[k], 16) > .2))[:, None], c), .85 * m_
    return [Shape(wood, walnut, lambda k: np.maximum(.6 * step(.009, .003, inl[k]), .8 * step(.012, .004, joint[k])), (0, .30)), Shape(br, lambda k: beaten(p[k], BRASS, .022, .3, 1.), None, METAL), Shape(dark, night, None, (0, .5)), Shape(dial, face, None, ENAMEL), Shape(ha, lambda k: beaten(p[k], BLUED, .03, .24, .6), None, (.5, .22)), Shape(hub, lambda k: beaten(p[k], BRASS, .02, .3, 1.), None, METAL), Shape(luna, sky, None, ENAMEL)]

# ---- closed
WAY = [[(.36, .22), (.66, -.06), (.56, -.56), (.24, -.96)], [(.58, .44), (1.06, .22), (1.10, -.42), (.62, -.94)]]; SEGS = [[O.way(ab(*L[i]), ab(*L[i + 1]), 8, .935) for i in range(3)] for L in WAY]
def legs(p):
    old, O.SEGS = O.SEGS, SEGS
    try: return O.cage(p)
    finally: O.SEGS = old
FACE = Wrap(O.FACE.a, O.FACE.A, at(0, .285), (0, 1, 0), .880, 1.16, .50)
def facecut(p): q = FACE.back(p) - O.C.HO; return np.maximum(-.02 - q[:, 2], np.abs(q[:, 0]) - .31)
def handon(s): m = M.HF[s][1]; v, w = m[:, 0], m[:, 2]; mid = .36 if s > 0 else .20; return Wrap(M.HD[s] + M.UPW + v * mid, np.stack([np.cross(v, w), v, w], 1), at(s * 1.74, .0), (0, .74, -.55), .918, .66, .80)
HAND = {s: handon(s) for s in (1, -1)}
def handcut(s): return lambda p: -s * HAND[s].back(p)[:, 0]
def closed_parts():
    n = 'all'; P = [piece('case', clip(case, .985), *BOX, .0078, 46000, n, soft=.003, detail=1.4, wear=(.08, .12)), carry(O.mon('head'), FACE, n, faces=13000, clip=.992, cut=facecut, detail=1.4), piece('legs', clip(legs, .988), *BOX, .0078, 14000, n, soft=.004, detail=1., wear=(.15, .15))]
    for s, e in ((1, 'l'), (-1, 'r')): P.append(carry(mon('hands'), HAND[s], n, 'hand_' + e, faces=6500, clip=.990, cut=handcut(s), detail=1.2))
    return thin(P, 98000)

# ---- open
UP, SC = O.UP, .74; HEAD = O.HEAD; TALL = Move(M.CO + M.UPW, M.CM, (0, .80, -.20), frame((0, 0, 0), unit(np.array([0, .99, -.12])), (1, 0, 0))[1], .47)
LG = {(e, s): Move((.24 * s, 0, .54 if e != 'b' else .13), np.eye(3), (.60 * s, -UP, .40 if e != 'b' else -.16), np.eye(3), SC) for e in 'afb' for s in (1, -1)}; WHO = dict(a=(0,), f=(1,), b=(2, 3))
def legcut(e, s):
    m = LG[e, s]
    def cut(p): q = m.back(p); t = fold(q) - M.UPW; D = np.array([limb(t, L, (.05, .05, .04, .03), 8)[0] for L in N.LEGS]); return np.where(np.isin(D.argmin(0), WHO[e]) & (q[:, 0] * s > 0), -.1, .1)
    return cut
def open_parts():
    S = [piece('case', case, (-1.,) * 3, (1.,) * 3, .0082, 42000, 'body', soft=.003, detail=1.3, wear=(.08, .12)), carry(mon('case'), TALL, 'clock', 'clock', faces=34000, detail=1.1), carry(O.mon('trunk'), HEAD, 'head', faces=5000, cut=O.neckcut, detail=1.), carry(O.mon('head'), HEAD, 'head', faces=14000, detail=1.35)]
    for (e, s), m in LG.items(): S.append(carry(mon('legs'), m, {'a': 'arm_', 'f': 'leg_f', 'b': 'leg_b'}[e] + 'lr'[s < 0], faces=9000 if e == 'b' else 5000, cut=legcut(e, s), detail=.9))
    for s, e in ((1, 'l'), (-1, 'r')): S.append(carry(mon('hands'), LG['a', s], 'arm_' + e, 'hand_' + e, faces=5000, cut=(lambda m, s: lambda p: -s * m.back(p)[:, 0])(LG['a', s], s), detail=1.1))
    return thin(S, 156000)
MOVES = dict(head=dict(at=(0, -.36, .70), fold=(0, -.12, .20)), clock=dict(at=(0, .80, -.20), fold=(0, -.60, .05)))
for (e, s), m in LG.items(): c = np.array([.60 * s, -.05, .40 if e != 'b' else -.16]); MOVES[{'a': 'arm_', 'f': 'leg_f', 'b': 'leg_b'}[e] + 'lr'[s < 0]] = dict(at=c, fold=c * [.4, .6, .5])
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.35, rough=.35)
