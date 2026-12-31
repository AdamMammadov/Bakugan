"""
Zelmantis's ball, the game's own design. Closed: a wanderer's plaited ball, six bands of split cane woven over and under one
another as such balls are made for playing; the straw hat is pulled down over the top, the face looks out from its shade, the
saffron scarf is wound round and knotted at the side, and the two jade blades lie folded along the weave. Open: the hat goes
back with the head, the blades unfold, the paper fans open at the back and it stands on four long canes.
What is the same on the monster (tools/monsters/zelmantis.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
B = load(os.path.join(HERE, 'yelvorn.py'), 'wrapkit')
Z = load(os.path.join(HERE, '..', 'monsters', 'zelmantis.py'), 'mantis')
import beast
carry, piece, thin, at, ab, off, clip, Wrap, seeds, BOX = (getattr(B, k) for k in ('carry', 'piece', 'thin', 'at', 'ab', 'off', 'clip', 'Wrap', 'seeds', 'BOX'))
JADE, CANE, CELA, MOSSY, STRAW, DRY, SAFF, EMBER, PAPER, INK, STONE, GLOSS, CLOTH, POLISH = (getattr(Z, k) for k in ('JADE', 'CANE', 'CELA', 'MOSSY', 'STRAW', 'DRY', 'SAFF', 'EMBER', 'PAPER', 'INK', 'STONE', 'GLOSS', 'CLOTH', 'POLISH'))
A = {}
def mon(name):
    if not A: P = Z.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
# ---- the plaited ball: six bands, each three canes wide, over one and under the next
PH = (1 + 5**.5) / 2; NN = unit(np.array([(0, 1, PH), (0, -1, PH), (1, PH, 0), (-1, PH, 0), (PH, 0, 1), (PH, 0, -1.)]))
def axes(i): n = NN[i]; u = unit(np.cross(n, NN[(i + 1) % 6])); return n, u, np.cross(n, u)
AX = [axes(i) for i in range(6)]
def height(i, q): n, u, w = AX[i]; return np.cos(5 * np.arctan2(q @ w, q @ u))
SG = [1.]
for _i in range(1, 6): _c = np.cross(NN[0], NN[_i]); SG.append(-np.sign(height(0, _c) * SG[0]) * np.sign(height(_i, _c)))
def weave(p, R=.880, low=None):
    """Bands of green and straw-coloured cane."""
    r = np.linalg.norm(p, axis=1); R = R - (0 if low is None else low(p / np.maximum(r, 1e-6)[:, None])); best = np.full(len(p), 9.); W, X, T = np.zeros(len(p), int), np.zeros(len(p)), np.zeros(len(p))
    for i in range(6):
        n, u, w = AX[i]; s = p @ n / np.maximum(r, 1e-6); a = np.arctan2(p @ w, p @ u); h = R + .024 * SG[i] * np.cos(5 * a); x = s / .098; k = np.clip(np.round(x), -2, 2); e = (x - k) * .098 * r; crown = .012 * np.sqrt(np.clip(1 - (e / .046)**2, 0, 1)); d = np.maximum(np.abs(r - h) - .016 - crown, np.abs(e) - .0425) * .85; near = d < best; best = np.where(near, d, best); W = np.where(near, i * 5 + k.astype(int) + 2, W); X = np.where(near, e / .043, X); T = np.where(near, a, T)
    core = r - R + .075; g = rnd(W, 5); seam = np.abs(((T * 2.2 + g * 7) % 1) - .5) * 2
    def paint(k): t = np.clip(.18 + .62 * g[k] + .20 * bumps(p[k], 4) + .10 * np.sin(X[k] * 9 + W[k]), 0, 1); c = np.where((g[k] > .52)[:, None], ramp(t, DRY * .95, STRAW * .82, STRAW, STRAW * 1.06), ramp(t + .25, MOSSY * 1.7, JADE * .95, CANE * .95, CANE * 1.1)); c = lerp(c, CELA, .55 * step(.10, .04, seam[k])); c = lerp(c, MOSSY * .7, .75 * step(.045, .01, seam[k])); return lerp(c, c * .55, step(.78, 1., np.abs(X[k])))
    return [Shape(core, lambda k: lerp(MOSSY * .55, INK * .5, step(-.5, .5, bumps(p[k], 6))), None, CLOTH), Shape(best, paint, lambda k: np.maximum(.7 * step(.05, .02, seam[k]), .35 * np.clip(-np.sin(X[k] * 14 + 2 * bumps(p[k], 7)), 0, 1)), GLOSS)]

# ---- closed
HTU = unit(np.array([.07, .97, .08])); HTS = .85; HATC = Move(Z.HP + Z.HU * .37, Z.HM, HTU * .988, frame((0, 0, 0), HTU)[1], HTS)
def hatcut(p): q = Z.hin(HATC.back(p)); return np.maximum(-q[:, 2] - .10, np.linalg.norm(HATC.back(p) - Z.HP, axis=1) - .95)
FACE = Wrap(Z.HO + [0, -.02, .10], np.eye(3), at(0, .27), (0, 1, 0), .900, 1.22, .52)
def facecut(p): q = FACE.back(p) - Z.HO; return np.maximum(np.maximum(-.03 - q[:, 2], q[:, 1] - .19), q[:, 2] - .42)
SU = unit(np.array([.12, .97, -.10])); SF = unit(np.array([0, 0, 1.]) - SU[2] * SU); SX = np.cross(SU, SF)
def mid(tb, t): return np.stack([np.interp(t, tb.u, tb.C[:, k]) for k in range(3)], 1)
def wound(p):
    """The scarf wound round the ball under the chin, twice, its knot and short ends at the left."""
    r = np.linalg.norm(p, axis=1); n = p / np.maximum(r, 1e-6)[:, None]; a = np.arctan2(n @ SX, n @ SF); y = np.arcsin(np.clip(n @ SU, -1, 1)); best = np.full(len(p), 9.); V_ = np.zeros(len(p)); F_ = V_.copy()
    for c, w, R, m in ((-.27, .095, .925, 2), (-.42, .085, .915, 3)): z = y - c - .035 * np.sin(a * m + c * 9); f = np.sin(z * 62 + 1.3 * np.sin(a * 3 + c)); d = np.maximum(np.abs(r - R - .010 * f) - .018, np.abs(z) - w); s = d < best; best = np.where(s, d, best); V_ = np.where(s, z / w, V_); F_ = np.where(s, f, F_)
    K = polar2(1.02, -.34, .925); kn = np.linalg.norm((p - K) * [1, 1.15, 1], axis=1) - .066; e = np.full(len(p), 9.); ev = np.zeros(len(p)); et = np.zeros(len(p))
    for L, w in (((1.02, -.34), (1.16, -.60), (1.06, -.82), (1.22, -1.04)), .085), (((1.02, -.34), (1.40, -.47), (1.62, -.66), (1.90, -.70)), .075):
        P = [polar2(q[0], q[1], .945) for q in L]; tb = Tube(P, [w * .5, w, w * 1.1, w * 1.25], [unit(q) for q in P], 10); d, t, x, v = tb.at(p); q = mid(tb, t); up = unit(q); o = p - q; h = (o * up).sum(1); wd = np.linalg.norm(o - h[:, None] * up, axis=1); ww = np.interp(t, [0, .3, 1], [w * .5, w, w * 1.2]); pl = .010 * np.sin(wd * 80 + t * 5); f = np.maximum(np.maximum(np.abs(h - pl) - .013, wd - ww) * .8, np.linalg.norm(p - P[0], axis=1) - 9); f = np.where((t > .985), np.maximum(f, .01), f); s = f < e; e, ev, et = np.where(s, f, e), np.where(s, wd / ww, ev), np.where(s, t, et)
    fly = e < np.minimum(best, kn)
    def paint(k): c = ramp(np.clip(.50 + .30 * bumps(p[k], 4) + .28 * F_[k] * ~fly[k], 0, 1), EMBER * 1.05, SAFF * .92, SAFF, SAFF * 1.08); hem = np.where(fly[k], np.maximum(ev[k], step(.86, .92, et[k])), np.abs(V_[k])); return lerp(c, PAPER * .98, .85 * step(.80, .90, hem) * step(1.0, .97, hem))
    return [Shape(np.minimum(melt(best, kn, .015), e), paint, lambda k: np.where(fly[k], .3 * np.clip(np.sin(ev[k] * 14), 0, 1), .5 * step(.2, -.8, F_[k])), CLOTH)]
def polar2(a, y, r): return (SU * np.sin(y) + (SF * np.cos(a) + SX * np.sin(a)) * np.cos(y)) * r
BLT = {s: Tube([ab(1.30 * s, .28, .925), ab(1.22 * s, -.18, .945), ab(.92 * s, -.62, .950), ab(.44 * s, -.90, .945), ab(-.02 * s, -.98 if s > 0 else -1.12, .93)], [.060, .100, .115, .100, .055], [unit(ab(l * s, b)) for l, b in ((1.30, .28), (1.22, -.18), (.92, -.62), (.44, -.90), (0, -1.0))], 12) for s in (1, -1)}
def blades(p):
    """The jade blades laid along the ball, broad and blunt."""
    best = np.full(len(p), 9.); V_ = np.zeros(len(p)); T_ = V_.copy()
    for s, tb in BLT.items():
        d, t, a, v = tb.at(p); q = mid(tb, t); up = unit(q); o = p - q; h = (o * up).sum(1); wd = np.linalg.norm(o - h[:, None] * up, axis=1); w = np.interp(t, [0, .25, .5, .75, 1], [.060, .100, .115, .100, .055]); f = (np.maximum(wd - w, np.abs(h) - .034 * (1 - .5 * np.clip(wd / w, 0, 1)**2)) - .008) * .85; n = f < best; best, V_, T_ = np.where(n, f, best), np.where(n, wd / w, V_), np.where(n, t, T_)
    def jade(k): c = ramp(np.clip(.55 + .40 * bumps(p[k], 3.2) + .12 * speck(p[k], 9), 0, 1), JADE * .9, STONE * .82, STONE, np.array([226, 244, 224.])); c = lerp(c, np.array([236, 250, 232.]), .7 * step(.6, .98, V_[k])); return lerp(c, JADE * .7, .55 * step(.09, .02, np.abs(bumps(p[k], 5.5)))), .10 + .10 * step(.6, 1., V_[k])
    wr = np.maximum(best - .012, np.abs(T_ - .10) - .055); tie = np.abs((T_ * 60) % 1 - .5) * 2
    return [Shape(best, jade, lambda k: .4 * np.exp(-((V_[k] - .62) / .06)**2), POLISH), Shape(wr, lambda k: lerp(SAFF * .95, EMBER, step(.55, .15, tie[k])), lambda k: .8 * step(.4, .1, tie[k]), CLOTH)]
def under(n):
    """The weave gives way under the hat and round the face."""
    f = FACE.c; a = np.arccos(np.clip(n @ HTU, -1, 1)); e = n - f; return np.maximum(.066 * step(.84, .74, a), .062 * step(1.12, .92, np.hypot(e[:, 0] / .44, (e @ FACE.u + .05) / .46)) * (n[:, 2] > 0))
def closed_parts():
    n = 'all'; return thin([piece('weave', clip(lambda p: weave(p, .884, under), .966), *BOX, .0090, 34000, n, soft=.004, detail=1.1, wear=(0, .08)), carry(mon('hat'), HATC, n, faces=20000, clip=.990, cut=hatcut, detail=1.2), carry(mon('head'), FACE, n, faces=13000, clip=.985, cut=facecut, detail=1.5), piece('scarf', clip(wound, .985), *BOX, .0082, 14000, n, soft=.004, detail=1.1, wear=(0, .06)), piece('blades', clip(blades, .988), *BOX, .0082, 8000, n, soft=.004, detail=1.1, wear=(0, .06))], 98000)

# ---- open
UP = 1.16; HEAD = Move(Z.HO, np.eye(3), (0, 1.16, .52), rot((1, 0, 0), .10), .95)
def neckcut(p): q = HEAD.back(p); return np.maximum(1.62 - q[:, 1], .02 - q[:, 2] - .4 * (q[:, 1] - 1.62) - .2)
def half(m, s): return lambda p: -s * m.back(p)[:, 0]
def armat(s): return Move((0, 2.02, .26), np.eye(3), (.30 * s, .30, .62), rot((0, 1, 0), .22 * s), .82)
def wingat(s): return Move((.09 * s, 1.72, 0), np.eye(3), (.26 * s, .60, -.42), np.eye(3), .82)
STAND = {('l', 'f'): [(.42, -.28, .42), (1.00, .22, .66), (1.22, -.52, .94), (1.30, -UP + .05, 1.12)], ('l', 'b'): [(.44, -.28, -.42), (1.02, .26, -.74), (1.28, -.50, -1.10), (1.40, -UP + .05, -1.32)]}
def standing(s, e):
    L = STAND['l', e]
    def shapes(p):
        m = p * [s, 1, 1]; d, u = limb(m, L, (.092, .072, .054, .036), 9); d, q, w = Z.cane(d, u, Z.long(L), .058, .27, .15); d = np.minimum(d, ellipsoid(m, np.array(L[3]) + [.02, -.002, .03], (.066, .050, .092))); return [Shape(np.maximum(d, -(p[:, 1] + UP)), Z.woody(p, q, w), lambda k: .7 * np.exp(-(w[k] / .006)**2), GLOSS)]
    return shapes
def open_parts():
    S = [piece('weave', weave, (-1.,) * 3, (1.,) * 3, .0094, 34000, 'body', soft=.004, detail=1., wear=(0, .08)), carry(mon('trunk'), HEAD, 'head', faces=7000, cut=neckcut, detail=1.), carry(mon('head'), HEAD, 'head', faces=15000, detail=1.4), carry(mon('hat'), HEAD, 'head', faces=20000, detail=1.2), carry(mon('scarf'), HEAD, 'head', faces=14000, detail=1.1)]
    for s, e in ((1, 'l'), (-1, 'r')):
        S += [carry(mon('arms'), armat(s), 'arm_' + e, 'arms_' + e, faces=9000, cut=half(armat(s), s), detail=1.1), carry(mon('fans'), wingat(s), 'wing_' + e, 'fans_' + e, faces=15000, cut=half(wingat(s), s), detail=1.2)]
        for f in 'fb': L = np.array(STAND['l', f]) * [s, 1, 1]; lo, hi = L.min(0) - .16, L.max(0) + .16; lo[1] = -UP - .02; S.append(piece('leg_' + f + e, standing(s, f), tuple(lo), tuple(hi), .0086, 5000, 'leg_' + f + e, soft=.004, detail=.9, wear=(0, .08)))
    return thin(S, 150000)
MOVES = dict(head=dict(at=(0, .60, .28), fold=(0, -.30, .05)))
for s, e in ((1, 'l'), (-1, 'r')):
    MOVES['arm_' + e] = dict(at=(.40 * s, .30, .62), fold=(.16 * s, .05, .10)); MOVES['wing_' + e] = dict(at=(.30 * s, .60, -.42), fold=(.08 * s, .10, -.05))
    for f in 'fb': c = np.array(STAND['l', f][0]) * [s, 1, 1]; MOVES['leg_' + f + e] = dict(at=c, fold=c * [.3, .3, .3])
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.0, rough=.42)
