"""
Meridian Albasteth's ball, the game's own design. Closed: the globe of lapis it keeps under its paw, the night sky with its gold lines and
its figures of stars; the noon line stands up round it as a gold hoop with the hours cut in, a second hoop lies aslant with the twelve
suns of the year on it, and where they meet in front the cat's face looks out of its mane, a sun of enamelled rays. Open: the globe stands
on four legs of alabaster, the head goes up in its ring of rays, and the four wings open over it.
What is the same on the monster (tools/monsters/meridian.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
B = load(os.path.join(HERE, 'yelvorn.py'), 'wrapkit')
O = load(os.path.join(HERE, 'albasteth.py'), 'templeball'); C = O.C
M = load(os.path.join(HERE, '..', 'monsters', 'meridian.py'), 'meridian')
import beast
carry, piece, thin, at, ab, off, clip, Wrap, BOX = (getattr(B, k) for k in ('carry', 'piece', 'thin', 'at', 'ab', 'off', 'clip', 'Wrap', 'BOX'))
GOLD, LAPIS, TURQ, CARN, LINEN, NIGHT, GILT, GLASS = (getattr(M, k) for k in ('GOLD', 'LAPIS', 'TURQ', 'CARN', 'LINEN', 'NIGHT', 'GILT', 'GLASS')); PALE = np.array([255, 244, 206.])
A = {}
def mon(name):
    if not A: P = M.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
# ---- the globe: sky, lines, figures of stars, the two hoops
TILT = rot((0, 0, 1), .41); DIALAT = at(np.pi, .0)
def figures():
    """Stars joined to figures, scattered over the sky; none of them stands for anything but itself."""
    g = np.random.default_rng(22); S, E = [], []
    for c in B.seeds(17, 5, .2)[0]:
        x = unit(np.cross(c, [.3, 1., .2])); y = np.cross(c, x); n = g.integers(4, 7); P = [c]; d = g.uniform(0, 6.28)
        for _ in range(n - 1): d += g.uniform(-1.1, 1.1); P.append(unit(P[-1] + (x * np.cos(d) + y * np.sin(d)) * g.uniform(.10, .17)))
        k = len(S); S += P; E += [(k + i, k + i + 1) for i in range(n - 1)]
        if n > 4: P2 = unit(P[2] + (x * np.cos(d + 1.9) + y * np.sin(d + 1.9)) * .13); S.append(P2); E.append((k + 2, len(S) - 1))
    return np.array(S), E
FS, FE = figures(); FT = cKDTree(FS); _sz = np.random.default_rng(3).uniform(.013, .024, len(FS)); DUST = grain(.060, 4)
def globe(R, dial=True):
    def shapes(p):
        r = np.linalg.norm(p, axis=1); u = unit(p); q = u @ TILT; la = np.arcsin(np.clip(q[:, 1], -1, 1)); lo = np.arctan2(q[:, 0], q[:, 2]); m = np.abs(((lo / (np.pi / 6)) % 1) - .5); mer = (.5 - m) * np.pi / 6 * np.cos(la) * R + 9 * (np.abs(la) > 1.28); par = np.min([np.abs(la - x) for x in (-1.28, -.86, -.43, .43, .86, 1.28)], 0) * R; ln = np.minimum(mer, par)
        sd, si = FT.query(u); star = sd - _sz[si]; fig = np.full(len(p), 9.); near = np.flatnonzero((np.abs(r - R) < .1))
        for a, b in FE: A_, B_ = FS[a], FS[b]; t = np.clip(((u[near] - A_) @ (B_ - A_)) / ((B_ - A_) @ (B_ - A_)), 0, 1); fig[near] = np.minimum(fig[near], np.linalg.norm(u[near] - A_ - t[:, None] * (B_ - A_), axis=1))
        dc, di = DUST.near(u); dust = (dc < .006 + .009 * rnd(di, 1)) & (rnd(di, 2) > .55); band = np.exp(-((u @ unit(np.array([.55, .62, .2])) + .08 * bumps(u, 2.6)) / .20)**2)
        w = np.arccos(np.clip(u @ DIALAT, -1, 1)); a = np.arctan2(u[:, 0], u[:, 1]); d = r - R - .006 * step(.006, .002, star) - .004 * step(.006, .003, ln)
        def paint(k):
            c = LAPIS * (.60 + .24 * bumps(u[k], 4) + .14 * speck(u[k], 12))[:, None]; c = lerp(c, LAPIS * .38, .6 * step(.2, .7, bumps(u[k], 3))); c = lerp(c, TURQ * .9, .34 * band[k] * (1 + .6 * bumps(u[k], 6))); c = np.where(dust[k][:, None], PALE * .95, c); c = lerp(c, GOLD * .92, .9 * step(.0075, .004, ln[k])); c = lerp(c, PALE, .75 * step(.0065, .003, fig[k])); s = step(.004, -.002, star[k]); return lerp(c, PALE, s), .55 * s + .12 * dust[k]
        out = [Shape(d, paint, None, (0, .12))]
        if dial:                                                           # the sundial behind: petals of the hours round a boss
            k_ = np.abs(((a * 12 / (2 * np.pi)) % 1) - .5) * 2; b = w * R; pet = np.maximum(r - R - .012 - .026 * np.sqrt(np.clip(1 - k_**2, 0, 1)) * step(.05, .12, b), np.abs(b - .195) - .115); ring = np.minimum(np.hypot(b - .335, r - R - .010) - .026, np.linalg.norm(p - DIALAT * (R + .010), axis=1) - .082); no = np.floor(a * 12 / (2 * np.pi)).astype(int) % 3; cols = np.array([CARN, LAPIS * 1.15, TURQ])
            out += [Shape(pet, lambda k: lerp(cols[no[k]] * (.86 + .2 * bumps(p[k], 9))[:, None], GOLD, step(.80, .92, k_[k])), None, (.2, .2)), Shape(ring, lambda k: beaten(p[k], GOLD, .02, .3, 1.), None, GILT)]
        return out
    return shapes
EN = unit(np.array([.42, .88, .22])); EX = unit(np.cross(EN, [0, 0, 1.])); EY = np.cross(EN, EX)
def hoops(R, cut=None):
    """The noon line, upright from front to back, and the path of the sun aslant, with its twelve suns."""
    def shapes(p):
        r = np.linalg.norm(p, axis=1); u = unit(p); x = np.abs(u[:, 0]) * R; a = np.arctan2(u[:, 2], u[:, 1]); tick = np.abs(((a * 48 / (2 * np.pi)) % 1) - .5) * 2; big = np.abs(((a * 12 / (2 * np.pi)) % 1) - .5) * 2; h = r - R - .018; noon = np.hypot(np.maximum(x - .046, 0), np.maximum(np.abs(h) - .012, 0)) - .012; noon = noon + .010 * step(.30, .16, tick) * step(.010, .016, x) * step(.050, .044, x); noon = np.minimum(noon, np.hypot(x - .056, h - .012) - .011)
        e = u @ EN * R; path = np.hypot(np.maximum(np.abs(e) - .024, 0), np.maximum(np.abs(h + .002) - .010, 0)) - .011; b = np.arctan2(u @ EY, u @ EX); f = b * 12 / (2 * np.pi); c = np.round(f); da = (f - c) * 2 * np.pi / 12 * R; dd = np.hypot(da, e); disc = np.maximum(dd - .074, r - R - .040 - .012 * np.sqrt(np.clip(1 - (dd / .074)**2, 0, 1))); rim = np.hypot(dd - .076, h - .012) - .014; ray = np.abs(((np.arctan2(da, e) * 8 / (2 * np.pi)) % 1) - .5) * 2; lit = .5 + .5 * np.cos((c - 3) * 2 * np.pi / 12)
        gold = np.minimum(np.minimum(noon, path), rim); gold = gold if cut is None else np.maximum(gold, cut(u)); disc = disc if cut is None else np.maximum(disc, cut(u)); gold, disc = np.maximum(gold, R - .05 - r), np.maximum(disc, R - .05 - r)
        return [Shape(gold, lambda k: lerp(beaten(p[k], GOLD, .025, .35, 1.), np.array([96, 62, 20.]), .7 * step(.30, .16, tick[k]) * (x[k] < .046) * (x[k] > .012)), lambda k: .8 * step(.30, .16, tick[k]) * (x[k] < .046) * (x[k] > .012) + .6 * step(.14, .06, big[k]) * (x[k] < .012), GILT), Shape(disc, lambda k: (lerp(ramp(np.clip(dd[k] / .074, 0, 1), (255, 252, 226), (252, 212, 110), (232, 150, 44)), np.array([196, 104, 40.]), .55 * (1 - lit[k])), (.25 + .6 * lit[k]) * step(1.1, .2, dd[k] / .074)), lambda k: .4 * step(.2, .05, ray[k]) * (dd[k] > .03), (0, .28))]
    return shapes
# ---- the mane, lying over the front of the ball
FC = at(0, .03)
def rays():
    X = np.array([1., 0, 0]); Y = np.cross(FC, X); C_, S_, H, K = [], [], [], []; L_ = 14; s = np.linspace(0, 1, L_)
    for row, (n, w0, L, w, R) in enumerate(((26, .30, .68, .082, .924), (26, .30, .50, .070, .942), (22, .28, .32, .062, .958))):
        for i in range(n):
            a = (i + .5 * (row == 1)) / n * 2 * np.pi; l = L * (1 if row else 1 - .16 * (i % 2)) * (1 - .10 * step(.2, 1., -np.cos(a))); t = w0 + l * s; e = X * np.sin(a) + Y * np.cos(a); d = FC * np.cos(t)[:, None] + e * np.sin(t)[:, None]; C_.append(d * (R - .030 * s**1.5 + .005 * (i % 2))[:, None]); S_.append(np.tile(X * np.cos(a) - Y * np.sin(a), (L_, 1))); H.append(w * np.clip(.50 + .9 * s, 0, 1) * np.sqrt(np.clip(1 - np.clip((s - .80) / .205, 0, 1)**2, .02, 1))); K.append((row, i))
    return Strips(np.array(C_), np.array(S_), np.array(H), .0095), np.array(K)
RY, RK = rays()
def mane(p):
    d, t, v, i = RY.at(p, 10); row, j = RK[i, 0], RK[i, 1]; st = np.abs(v); r = np.linalg.norm(p, axis=1); w = np.arccos(np.clip(unit(p) @ FC, -1, 1)); X = np.array([1., 0, 0]); a = np.arctan2(p @ X, p @ np.cross(FC, X)); disc = np.maximum(np.abs(r - .915) - .030, (w - .385) * .9); rim = np.hypot((w - .400) * .92, r - .940) - .026; ray = np.abs(((a * 16 / (2 * np.pi)) % 1) - .5) * 2
    def paint(k):
        c = M.RC[row[k], j[k] % 2] * (.80 + .32 * t[k] + .06 * speck(p[k], 20))[:, None]; lit = (row[k] == 0) & (j[k] % 2 == 0); c = np.where(((t[k] > .78) & ~lit)[:, None], LINEN * .98, c); c = np.where((np.abs(t[k] - .78) < .016)[:, None], GOLD, c); c = lerp(c, GOLD * 1.02, np.maximum(step(.78, .86, st[k]), step(.14, .07, st[k]))); ch = np.abs(((t[k] * 8 + st[k]) % 1) - .5); return lerp(c, GOLD * .95, .75 * step(.10, .04, ch) * (t[k] < .76)), .30 * lit * step(.2, 1., t[k])
    def sun(k): t_ = w[k] / .385; c = ramp(np.clip(t_, 0, 1), (255, 252, 226), (255, 236, 160), (252, 206, 96), (236, 164, 52)); return lerp(c, (255, 250, 220), .8 * step(.30, .16, ray[k]) * step(.45, .55, t_)), .70 * step(1.02, .1, t_) + .15
    return [Shape(np.maximum(d, .80 - r), paint, lambda k: .6 * np.maximum(step(.12, .04, np.abs(st[k] - .82)), step(.08, .02, np.abs(st[k] - .13))), (.30, .24)), Shape(disc, sun, None, (0, .3)), Shape(rim, lambda k: beaten(p[k], GOLD, .025, .35, 1.), None, GILT)]

# ---- closed
FACE = Wrap(O.FACE.a, O.FACE.A, at(0, .0), (0, 1, 0), .905, 1.16, .40, O.FACE.rise if hasattr(O.FACE, 'rise') else (lambda q: .26 * step(.12, .28, q[:, 1])))
def away(u): return .62 - np.arccos(np.clip(u @ FC, -1, 1))
def dialaway(u): return np.maximum(away(u), .36 - np.arccos(np.clip(u @ DIALAT, -1, 1)))
def closed_parts():
    n = 'all'; return thin([piece('globe', clip(globe(.892), .985), *BOX, .0088, 24000, n, soft=.003, detail=1.5, wear=(0, .05)), piece('hoops', clip(hoops(.892, dialaway), .985), *BOX, .0078, 18000, n, soft=.003, detail=1.05, wear=(0, .06)), piece('mane', clip(mane, .988), (-1.02, -1.02, -.2), (1.02,) * 3, .0078, 30000, n, soft=.003, detail=1.2, wear=(0, .06)), carry(O.mon('cat'), FACE, n, faces=17000, clip=.992, cut=O.facecut, detail=1.4), carry(O.mon('eyes'), FACE, n, faces=1800, clip=.992, detail=1.7)], 98000)

# ---- open
SC, UP = O.SC, O.UP; NECK = O.NECK; HC = NECK.on(np.array([O.HO]))[0]; MANE = Move(M.HO, np.eye(3), HC, rot((1, 0, 0), -.06), .80)
WG = Move((0, 1.74, .10), np.eye(3), (0, .70, -.06), np.eye(3), .68); TLM = Move(M.TAIL[0], np.eye(3), (0, .22, -.76), rot((1, 0, 0), .10), .86); LG = O.LG
def tailcut(p): q = TLM.back(p); return np.maximum(q[:, 2] + .93, 1.35 - q[:, 1])
def open_parts():
    S = [piece('globe', globe(.872, False), *BOX, .0094, 20000, 'body', soft=.003, detail=1.35, wear=(0, .05)), piece('hoops', hoops(.872), *BOX, .0084, 16000, 'body', soft=.003, detail=.95, wear=(0, .06)), carry(O.mon('cat'), NECK, 'head', faces=17000, cut=O.neckcut, detail=1.25), carry(O.mon('eyes'), NECK, 'head', faces=1800, detail=1.7), carry(O.mon('collar'), NECK, 'head', faces=14000, cut=O.collarcut, detail=1.2), carry(mon('mane'), MANE, 'head', faces=20000, detail=1.1), carry(mon('cat'), TLM, 'tail', 'tail', faces=5000, cut=tailcut, detail=.9), carry(mon('rings'), TLM, 'tail', 'tailrings', faces=1400, cut=tailcut, detail=.9), carry(mon('plume'), TLM, 'tail', faces=3500, detail=.9)]
    for s, e in ((1, 'l'), (-1, 'r')): S += [carry(mon('high'), WG, 'high_' + e, 'high_' + e, faces=16000, cut=O.half(WG, s), detail=.9), carry(mon('low'), WG, 'low_' + e, 'low_' + e, faces=7000, cut=O.half(WG, s), detail=.9)]
    for i, n in enumerate(O.C.LEGS): S += [carry(O.mon('cat'), LG[n], 'leg_' + n, 'leg_' + n, faces=6000, cut=O.legcut(i, n), detail=.95), carry(O.mon('rings'), LG[n], 'leg_' + n, 'ring_' + n, faces=1300, cut=O.ringcut(i, n), detail=.9)]
    return thin(S, 156000)
MOVES = dict(head=dict(at=(0, .70, .36), fold=(0, -.10, .05)), tail=dict(at=(0, .22, -.80), fold=(0, .05, -.10)))
for s, e in ((1, 'l'), (-1, 'r')): MOVES['high_' + e] = dict(at=(.12 * s, .74, -.02), fold=(.04 * s, .05, 0)); MOVES['low_' + e] = dict(at=(.12 * s, .66, -.10), fold=(.04 * s, .0, 0))
for n, m in LG.items(): MOVES['leg_' + n] = dict(at=m.b, fold=m.b * [.4, 1, .4])
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.1, rough=.25)
