"""
Mirage Sahrakesh's ball, the game's own design. Closed: the flying carpet drawn up round the sleeper like a bundle, its medallion behind,
its border and its tassels brought forward; in front the seven tiled leaves of the fan have opened over the wool, and the serpent
lies once round the whole with its head on top of them, its gold-ringed tail under its chin. Open: the carpet spreads and floats, the
coils sit in the middle of it with the brass lamp before them, and the neck goes up with hood and fan behind it.
What is the same on the monster (tools/monsters/mirage.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
B = load(os.path.join(HERE, 'yelvorn.py'), 'wrapkit')
O = load(os.path.join(HERE, 'sahrakesh.py'), 'cobraball'); S_ = O.S_
M = load(os.path.join(HERE, '..', 'monsters', 'mirage.py'), 'mirage')
import beast
carry, piece, thin, at, ab, off, clip, Wrap, BOX = (getattr(B, k) for k in ('carry', 'piece', 'thin', 'at', 'ab', 'off', 'clip', 'Wrap', 'BOX'))
TURQ, LAPIS, GOLD, WHITE, SANDY, CORAL, GLAZE, GILT, MADDER, INDIGO, THREAD, CREAM = (getattr(M, k) for k in ('TURQ', 'LAPIS', 'GOLD', 'WHITE', 'SANDY', 'CORAL', 'GLAZE', 'GILT', 'MADDER', 'INDIGO', 'THREAD', 'CREAM'))
A = {}
def mon(name):
    if not A: P = M.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
# ---- the carpet, drawn up round the ball from behind
def wool(R):
    def shapes(p):
        r = np.linalg.norm(p, axis=1); a, b = off(p * [1, 1, -1]); g = .0270; X, Z = np.round(a / g) * g, np.round(b / g) * g; w = np.hypot(X, Z); an = np.arctan2(X, Z); pl = np.sin(an * 21 + 1.1 * np.sin(an * 5)) * step(1.5, 2.5, w); knot = np.maximum(np.abs(((a / g) % 1) - .5), np.abs(((b / g) % 1) - .5)) * 2; d = r - R - .018 * pl - .014 * np.exp(-((w - 2.02) / .05)**2)
        def paint(k):
            X_, Z_, w_, t = np.abs(X[k]), np.abs(Z[k]), w[k], an[k]; med = w_ / (1 + .055 * np.cos(16 * t)) / .98; c = np.tile(INDIGO * 1.05, (len(k), 1)); u, v = X_ / .24, Z_ / .24; i, j = np.round(u), np.round(v); b1 = np.hypot(u - i, v - j); pet = b1 < .32 + .07 * np.cos(6 * np.arctan2(u - i, v - j)); odd = (i + j) % 2 == 0; c = np.where((pet & odd)[:, None], np.where((b1 < .14)[:, None], MADDER, THREAD), c); vine = np.abs(np.sin(u * np.pi) * np.sin(v * np.pi)) < .060; c = np.where((vine & ~pet)[:, None], TURQ * .62, c)
            for R_, C_ in ((1., MADDER), (.92, CREAM), (.86, MADDER * .95), (.66, THREAD), (.60, TURQ * .8), (.40, CREAM), (.35, INDIGO), (.16, THREAD)): c = np.where((med < R_)[:, None], C_, c)
            ros = (med > .66) & (med < .86); c = np.where((ros & (np.abs(((t / (2 * np.pi) * 16) % 1) - .5) < .16))[:, None], THREAD, c); E = w_ - 1.62; l = (t / (2 * np.pi) * 20) % 1 - .5; s_ = np.abs(l) * .46 + np.abs(E - .20); band = (E > .04) & (E < .36)
            for m, C_ in ((band, MADDER), (band & (s_ < .150), CREAM), (band & (s_ < .108), INDIGO), (band & (s_ < .050), THREAD), (band & (np.hypot((np.abs(l) - .5) * .46, E - .20) < .050), TURQ * .9), ((E > .0) & (E < .04), THREAD), ((E > .36) & (E < .40), CREAM), ((E > .40) & (E < .47), TURQ * .62), (E >= .47, MADDER * .92), ((E > .56) & (E < .60), THREAD)): c = np.where(m[:, None], C_, c)
            return c * (.90 + .14 * rnd(np.round(a[k] / g) * 7 + np.round(b[k] / g) * 13, 1) + .05 * bumps(p[k], 3) + .10 * pl[k])[:, None]
        return [Shape(d, paint, lambda k: np.maximum(.55 * step(.70, .98, knot[k]), .5 * step(-.3, -1., pl[k])), (0, .96))]
    return shapes
def tassels(C, way, k=1.):
    """Tassels lying on the ball: a gold knob at each of these places, the threads running `way`."""
    C = np.array(C); N = unit(C); W = np.array(way); W = unit(W - (W * N).sum(1, keepdims=True) * N); X = np.cross(W, N); tr = cKDTree(C + W * .09 * k)
    def shapes(p):
        i = tr.query(p)[1]; q = (p - C[i]) / k; l = (q * W[i]).sum(1); x = (q * X[i]).sum(1); n = (q * N[i]).sum(1) + .30 * np.clip(l, 0, 1)**2; r = np.hypot(x, n * 1.25); a = np.arctan2(x, n); hd = np.minimum(np.sqrt(r * r + l * l) - .052, np.hypot(np.maximum(r - .036, 0), l - .075) - .016); t = np.clip((l - .08) / .20, 0, 1); sk = np.maximum(r - .038 - .030 * t**.7 - .005 * np.sin(a * 11), np.maximum(l - .28 - .010 * np.sin(a * 7), .07 - l)); return [Shape(hd * k, lambda j: beaten(p[j], GOLD, .02, .3, 1.), None, GILT), Shape(sk * k * .9, lambda j: MADDER * (1.05 + .22 * np.sin(a[j] * 11))[:, None], lambda j: np.clip(-.7 * np.sin(a[j] * 11), 0, 1), (0, .7))]
    return shapes

# ---- closed
FB = -.30; LEAF = [(i - 3) * .41 for i in range(7)]; LEN = [1.32, 1.34, 1.30, 1.26, 1.30, 1.34, 1.32]
def fan(p):
    """The seven leaves of glazed tile, lying open over the front of the ball."""
    r = np.linalg.norm(p, axis=1); a, b = off(p); q = np.stack([a, b - FB], 1); D, Q = [], []
    for i, (t_, L) in enumerate(zip(LEAF, LEN)):
        u = np.array([np.sin(t_), np.cos(t_)]); v = np.array([np.cos(t_), -np.sin(t_)]); l, x = q @ u, q @ v; end = L - .225; rr = np.where(l > end, np.hypot(x, l - end) - .225, np.abs(x) - np.interp(l, [0, .25, .7 * end, end], [.03, .09, .195, .225])); z = r - .905 - .016 * (i % 2) + .10 * x * x; d = np.maximum(np.maximum(np.abs(z) - .020, rr), -l); d = np.minimum(d, np.hypot(rr + .012, z) - .025 + 9 * (l < .03)); D.append(d * .9); Q.append((x, l - end, z, rr))
    D = np.stack(D); D = np.where(p[:, 2] < -.35, 9., D); w_ = D.argmin(0); i = np.arange(len(p)); x, y, zz, rr = (np.stack([e[j] for e in Q])[w_, i] for j in range(4)); j_, g, kind = M.N.girih(x / .118, y / .118); med = M.N.star(x / .158, y / .158, 8, 1.); inn = M.N.star(x / .158, y / .158, 8, .58); core = np.hypot(x, y) / .158; rim = rr > -.036
    def paint(k):
        gr = rnd(g[k] + w_[k], 1); c = np.where((kind[k] == 0)[:, None], (TURQ * (.80 + .4 * gr)[:, None]), np.where((kind[k] == 1)[:, None], LAPIS * (.8 + .4 * gr)[:, None], WHITE * (.94 + .06 * gr)[:, None])); m = med[k] < 0; cm = np.where((inn[k] < 0)[:, None], np.where((core[k] < .22)[:, None], GOLD * 1.05, LAPIS * .9), np.where((np.cos(16 * np.arctan2(y[k], x[k])) > 0)[:, None], CORAL, WHITE)); c = np.where(m[:, None], cm, c); c = np.where((np.abs(med[k]) < .09)[:, None], GOLD, c); jo = np.where(m, np.minimum(np.abs(inn[k]), np.abs(core[k] - .22)) * .158, j_[k] * .118); c = lerp(c, SANDY * .8, step(.0055, .0025, jo)); c = lerp(c, GOLD * (.94 + .08 * bumps(p[k], 20))[:, None], rim[k] * 1.); return c, .6 * (m & (core[k] < .22) & (zz[k] > 0))
    return [Shape(D[w_, i], paint, lambda k: np.where(rim[k], .5 * step(.4, .8, np.cos(y[k] * 70)), .8 * step(.0055, .0025, j_[k] * .118)), GLAZE)]
def girdle():
    """The serpent: from under its own head round to the right, once about the ball, sinking, and back to the front below."""
    t = np.linspace(0, 1, 60); lon = .10 + t * (2 * np.pi - .55); la = np.interp(t, [0, .08, .25, .5, .75, 1], [-.30, -.34, -.42, -.46, -.58, -.80]); return [at(x, y, R) for x, y, R in zip(lon, la, np.interp(t, [0, .8, 1], [.800, .815, .890]))]
GL = girdle(); GR = [float(x) for x in np.interp(np.linspace(0, 1, 60), [0, .10, .60, .85, 1], [.130, .180, .180, .125, .055])]; GT = O.coils(GL, GR); GV = float(GT.at(np.array([GL[-1]], float))[3][0])
def serpent(p):
    d, t, a, v = GT.at(p); s = S_.serpent(p, d, t, a, v, GR, 2.); return s
def rings(p):
    d, t, a, v = GT.at(p); r = np.interp(t, np.linspace(0, 1, 60), GR); o = np.min([np.hypot(d, t - c) * 1. if 0 else np.hypot(d, (t - c) * 5.0) for c in (.885, .925, .965)], 0) - .020; return [Shape(o, lambda k: beaten(p[k], GOLD, .02, .3, 1.), None, GILT)]
HEAD = Wrap(O.HEAD.a, O.HEAD.A, at(0, -.14), (0, 1, 0), .905, 1.06, .44, O.HEAD.rise)
def headcut(p): q = HEAD.back(p); return 2.40 - q[:, 1] + 9 * (np.abs(q[:, 0]) > .45)
TAB = [(ab(1.30 * np.sin(t), 1.30 * np.cos(t) + 0, .930), t) for t in (-2.55, -2.10, 2.10, 2.55)]
def closed_parts():
    n = 'all'; C = [c for c, t in TAB]; W = [ab(1.16 * np.sin(t), 1.16 * np.cos(t)) - ab(1.34 * np.sin(t), 1.34 * np.cos(t)) for c, t in TAB]
    return thin([piece('wool', clip(wool(.868), .965), *BOX, .0096, 19000, n, soft=.003, detail=1.35, wear=(0, .08)), piece('fan', clip(fan, .972), *BOX, .0080, 22000, n, soft=.003, detail=1.35, wear=(0, .05)), piece('serpent', clip(serpent, .985), *BOX, .0088, 20000, n, soft=.004, detail=1.1, wear=(0, .08)), piece('rings', clip(rings, .990), *BOX, .0072, 2500, n, detail=.9, wear=(.2, .2)), piece('tassels', clip(tassels(C, W), .988), *BOX, .0072, 5000, n, detail=1., wear=(.1, .1)), carry(O.mon('head'), HEAD, n, faces=18000, clip=.992, cut=headcut, detail=1.35)], 98000)

# ---- open
UP = 1.02; NK = O.NECK; FAN = Move(M.N.HO, np.eye(3), (0, 1.36, .06), np.eye(3), .86 / M.K); RUG = Move((0, .27, 0), np.eye(3), (0, -.955, .12), np.eye(3), .80)
def open_parts():
    return thin([piece('coils', O.heap, (-1.02,) * 3, (1.02,) * 3, .0100, 36000, 'body', soft=.004, detail=.95, wear=(0, .08)), carry(O.mon('body'), NK, 'neck', faces=13000, cut=O.neckcut, detail=1.1), carry(O.mon('hood'), NK, 'neck', faces=20000, detail=1.35), carry(O.mon('head'), NK, 'neck', faces=18000, detail=1.35), carry(mon('fan'), FAN, 'fan', faces=22000, detail=1.1), carry(mon('rug'), RUG, 'rug', faces=32000, detail=1.1), carry(mon('lamp'), RUG, 'rug', faces=6000, detail=1.)], 150000)
MOVES = dict(neck=dict(at=(0, .55, -.05), fold=(0, -.35, -.05)), fan=dict(at=(0, .95, -.20), fold=(0, -.20, -.10)), rug=dict(at=(0, -.955, .12), fold=(0, -.20, .0)))
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.0, rough=.4)
