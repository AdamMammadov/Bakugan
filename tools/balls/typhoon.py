"""
Typhoon Zelmantis's ball, the game's own design. Closed: both great fans shut round it to one globe of pleated paper on cane ribs, and the
painted sea runs right round the ball, with the low sun and the slanting rain; over the crown lies the coat of rice straw like a thatch,
the face looks out from under its eaves, and the four jade blades are folded back along the sides. Open: it stands up on four canes,
the fans open to two suns behind, the hat goes up with the head and all four blades are out.
What is the same on the monster (tools/monsters/typhoon.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
B = load(os.path.join(HERE, 'yelvorn.py'), 'wrapkit')
O = load(os.path.join(HERE, 'zelmantis.py'), 'mantisball'); Z = O.Z
T = load(os.path.join(HERE, '..', 'monsters', 'typhoon.py'), 'typhoon')
import beast
carry, piece, thin, at, ab, off, clip, Wrap, BOX = (getattr(B, k) for k in ('carry', 'piece', 'thin', 'at', 'ab', 'off', 'clip', 'Wrap', 'BOX'))
JADE, STRAW, DRY, SAFF, EMBER, PAPER, STONE, SLATE, FOAM, NIGHT, CLOTH, POLISH = (getattr(T, k) for k in ('JADE', 'STRAW', 'DRY', 'SAFF', 'EMBER', 'PAPER', 'STONE', 'SLATE', 'FOAM', 'NIGHT', 'CLOTH', 'POLISH')); WHITE = np.array([250, 250, 242.])
A = {}
def mon(name):
    if not A: P = T.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
# ---- the globe of pleated paper with the sea painted round it
NF = 34
def sea(R, sink=None):
    def shapes(p):
        r = np.linalg.norm(p, axis=1); u = unit(p); la = np.arcsin(np.clip(u[:, 1], -1, 1)); lo = np.arctan2(u[:, 0], u[:, 2]); f = lo / (2 * np.pi) * NF; near = np.round(f); tri = np.abs(f - near) * 2; cs = np.cos(la); R_ = R - (0 if sink is None else sink(u)); d = (r - R_ - .034 * (.5 - tri) * np.minimum(cs * 2.2, 1)) * .85; lat = np.sin((f - near) / NF * 2 * np.pi) * cs * r; rib = np.hypot(lat, r - R_ - .016 * np.minimum(cs * 2.2, 1)) - .0155; rib = np.maximum(rib, np.abs(la) - 1.38); cap = np.maximum(np.abs(r - R_ - .016) - .030, 1.33 - np.abs(la)); hoop = np.hypot(r - R_ - .022, (np.abs(la) - 1.30) * R) - .020
        def paint(k):
            X, Y = lo[k], la[k] / 1.22; c = PAPER * (.98 + .03 * bumps(p[k], 5) - .07 * tri[k])[:, None]; c = lerp(c, FOAM * .98, .65 * step(-.2, .9, Y)); sun = np.min([np.arccos(np.clip(u[k] @ at(a, .36), -1, 1)) for a in (2.15, -2.15)], 0); c = np.where((sun < .30)[:, None], EMBER * 1.06, c)
            for j, (h, am, ph, n, C_) in enumerate(((.16, .15, .4, 7, SLATE * 1.35), (-.14, .17, 2.2, 6, SLATE), (-.44, .15, 4.0, 7, SLATE * .72), (-.74, .12, 5.3, 5, NIGHT * 1.2))):
                w = X * n + ph; cr = h + am * (1 - np.abs(np.sin(w / 2 + .35 * np.sin(w)))**.8 * 1.6); under = cr - Y; c = np.where((under > 0)[:, None], C_, c); li = np.abs(((under / .062) % 1) - .5) < .14; c = np.where(((under > .05) & (under < .32) & li)[:, None], FOAM * .92, c); fo = under + .032 * np.cos(w * 7); c = np.where(((fo > -.018) & (fo < .040))[:, None], WHITE, c); q = X * 21 / (2 * np.pi) * 2; dr = np.hypot((q % 1) - .5, ((Y - cr) * 12) - .9 - .5 * np.sin(np.floor(q) * 2.4)) < .20; c = np.where((dr & (np.sin(w / 2 + .35 * np.sin(w))**2 < .25))[:, None], WHITE, c)
            sl = (X * 24 / (2 * np.pi) * 2 - Y * 5.2); rn = np.abs((sl % 1) - .5) < .040; return np.where((rn & (Y > .26) & (np.sin(np.floor(sl) * 3.1 + Y * 9) > .1) & (sun > .33))[:, None], SLATE, c)
        return [Shape(d, paint, lambda k: .55 * step(.86, 1., tri[k]), (0, .72)), Shape(np.minimum(np.minimum(rib, cap), hoop), lambda k: ramp(np.clip(.5 + .5 * bumps(p[k] * 3, 3), 0, 1), DRY * .7, DRY, STRAW * .8), None, (0, .4))]
    return shapes
# ---- the straw over the crown, in courses, each tied with a cord
def thatch(rows, seed, keep, R=.86, lift=.10):
    g = np.random.default_rng(seed); Q, F, L, H, W = [], [], [], [], []
    for la, ln, n in rows:
        for m in range(2): a = (np.arange(n) + .5 * m) / n * 2 * np.pi + g.normal(0, .03, n); q = np.array([at(x, la, 1.) for x in a]); ok = keep(a, la); a, q = a[ok], q[ok]; s = np.array([at(x, la - np.pi / 2, 1.) for x in a]); Q.append(q * (R + .020 * m)); F.append(unit(s + q * lift + g.normal(0, .07, q.shape))); L.append(ln * g.uniform(.84, 1.12, len(a))); H.append(g.uniform(.022, .032, len(a))); W.append(q)
    K = Locks(*(np.concatenate(v) for v in (Q, F, L, H)), .22, np.concatenate(W), seed); cords = [(np.array([at(x, la + .02, R + .050) for x in np.linspace(0, 2 * np.pi, 90)]), la) for la, *_ in rows]
    def shapes(p):
        m = np.full(len(p), 9.); tw = np.zeros(len(p))
        for c, la in cords: d, w = rope(p, c, .034, max(16, int(70 * np.cos(la)))); f = d < m; m = np.minimum(m, d); tw = np.where(f, w, tw)
        a = np.arctan2(p[:, 0], p[:, 2]); y = np.arcsin(np.clip(unit(p)[:, 1], -1, 1)); m = np.where(keep(a, y) | (y > 1.0), m, 9.)
        return [K.shape(p, DRY * .92, STRAW * .88, STRAW * 1.10), Shape(m, lambda k: lerp(SAFF, EMBER, step(-.2, .5, tw[k])), lambda k: np.clip(-.7 * tw[k], 0, 1), CLOTH)]
    return shapes
def knot(c, k=1.):
    """Where the straw is gathered on top: a tuft tied with a saffron cord."""
    def shapes(p):
        q = (p - c) / k; r = np.hypot(q[:, 0], q[:, 2]); a = np.arctan2(q[:, 0], q[:, 2]); d = np.maximum(r - np.interp(q[:, 1], [-.05, .0, .05, .09], [.15, .085, .070, .085]) - .006 * np.cos(a * 17), np.maximum(q[:, 1] - .085, -.10 - q[:, 1])); c_ = np.hypot(r - .085, q[:, 1] - .025) - .026
        return [Shape(d * k * .9, lambda j: ramp(np.clip(.5 + .5 * np.cos(a[j] * 17), 0, 1), DRY * .9, STRAW), lambda j: np.clip(-np.cos(a[j] * 17), 0, 1), (0, .85)), Shape(c_ * k, lambda j: lerp(SAFF, EMBER, step(-.2, .5, np.sin(a[j] * 9 + q[j, 1] * 90))), None, CLOTH)]
    return shapes

# ---- closed
FB = .12; FACE = Wrap(O.FACE.a, O.FACE.A, at(0, FB), (0, 1, 0), .900, 1.30, .54)
def facecut(p): q = FACE.back(p) - Z.HO; return np.maximum(np.maximum(-.03 - q[:, 2], q[:, 1] - .19), q[:, 2] - .42)
def under(u): e = u - at(0, FB); return .062 * step(1.12, .92, np.hypot(e[:, 0] / .46, (e[:, 1] + .03) / .44)) * (u[:, 2] > 0) + .050 * step(.52, .68, np.arcsin(np.clip(u[:, 1], -1, 1)))
def eaves(a, la): return np.abs((a + np.pi) % (2 * np.pi) - np.pi) > np.where(la < .80, .62, -1)
SWEEP = [([(.56, -.36), (.98, -.52), (1.50, -.50), (2.06, -.30), (2.56, -.04)], .118), ([(.40, -.72), (.92, -.95), (1.55, -.92), (2.15, -.72), (2.66, -.46)], .108)]
BLT = [(s, Tube([at(a * s, b, .938) for a, b in L], [w * .55, w * .9, w, w * .85, w * .42], [unit(at(a * s, b)) for a, b in L], 12), w) for s in (1, -1) for L, w in SWEEP]
def blades(p):
    """Four blades of old jade folded back along the ball, two on either side, broad and blunt."""
    best = np.full(len(p), 9.); V_ = np.zeros(len(p)); T_ = V_.copy()
    for s, tb, w0 in BLT:
        d, t, a, v = tb.at(p); q = O.mid(tb, t); up = unit(q); o = p - q; h = (o * up).sum(1); wd = np.linalg.norm(o - h[:, None] * up, axis=1); w = np.interp(t, [0, .25, .5, .75, 1], np.array([.55, .9, 1., .85, .42]) * w0); f = (np.maximum(wd - w, np.abs(h) - .034 * (1 - .5 * np.clip(wd / w, 0, 1)**2)) - .008) * .85; n = f < best; best, V_, T_ = np.where(n, f, best), np.where(n, wd / w, V_), np.where(n, t, T_)
    def jade(k): c = ramp(np.clip(.55 + .40 * bumps(p[k], 3.2) + .12 * speck(p[k], 9), 0, 1), JADE * .9, STONE * .82, STONE, np.array([226, 244, 224.])); c = lerp(c, np.array([236, 250, 232.]), .7 * step(.6, .98, V_[k])); return lerp(c, JADE * .7, .55 * step(.09, .02, np.abs(bumps(p[k], 5.5)))), .10 + .10 * step(.6, 1., V_[k])
    wr = np.maximum(best - .012, np.abs(T_ - .12) - .060); tie = np.abs((T_ * 60) % 1 - .5) * 2
    return [Shape(best, jade, lambda k: .4 * np.exp(-((V_[k] - .62) / .06)**2), POLISH), Shape(wr, lambda k: lerp(SAFF * .95, EMBER, step(.55, .15, tie[k])), lambda k: .8 * step(.4, .1, tie[k]), CLOTH)]
def closed_parts():
    n = 'all'; return thin([piece('globe', clip(sea(.895, under), .972), *BOX, .0092, 26000, n, soft=.003, detail=1.35, wear=(0, .06)), piece('thatch', clip(thatch([(.64, .46, 46), (.96, .46, 34), (1.26, .38, 20)], 6, eaves, .850), .985), *BOX, .0084, 24000, n, detail=.95, wear=(0, .08)), piece('knot', clip(knot(np.array([0, .895, 0]), 1.), .992), (-.4, .6, -.4), (.4, 1.02, .4), .0076, 2500, n, detail=1., wear=(0, .08)), carry(O.mon('head'), FACE, n, faces=14000, clip=.988, cut=facecut, detail=1.5), piece('blades', clip(blades, .988), *BOX, .0082, 13000, n, soft=.004, detail=1.1, wear=(0, .06))], 98000)

# ---- open
UP = O.UP; HEAD = Move(Z.HO, np.eye(3), (0, 1.20, .50), rot((1, 0, 0), .08), 1.0)
def neckcut(p): q = HEAD.back(p); return np.maximum(1.62 - q[:, 1], .02 - q[:, 2] - .4 * (q[:, 1] - 1.62) - .2)
ARM = {s: Move((0, 2.40, .22), np.eye(3), (.20 * s, .32, .46), np.eye(3), .74) for s in (1, -1)}; WING = {s: Move((0, 2.30, -.10), np.eye(3), (.15 * s, .66, -.42), np.eye(3), .62) for s in (1, -1)}
def half(m, s, r=0.): return lambda p: np.maximum(-s * m.back(p)[:, 0], r - np.linalg.norm(p, axis=1))
def open_parts():
    P = [piece('globe', sea(.850), *BOX, .0094, 24000, 'body', soft=.003, detail=1.25, wear=(0, .06)), piece('thatch', thatch([(.42, .46, 50), (.80, .48, 38)], 6, lambda a, la: np.cos(a) < .86, .835, .34), (-1.3,) * 3, (1.3,) * 3, .0094, 20000, 'body', detail=.85, wear=(0, .08)), carry(O.mon('trunk'), HEAD, 'head', faces=6000, cut=neckcut, detail=.9), carry(O.mon('head'), HEAD, 'head', faces=14000, detail=1.35), carry(O.mon('hat'), HEAD, 'head', faces=14000, detail=1.05)]
    for s, e in ((1, 'l'), (-1, 'r')):
        P += [carry(mon('arms_low'), ARM[s], 'low_' + e, faces=6000, cut=half(ARM[s], s, .70), detail=.95), carry(mon('arms_high'), ARM[s], 'high_' + e, faces=6000, cut=half(ARM[s], s, .70), detail=.95), carry(mon('suns'), WING[s], 'wing_' + e, faces=17000, cut=half(WING[s], s), detail=1.1), carry(mon('struts'), WING[s], 'wing_' + e, faces=1800, cut=half(WING[s], s), detail=.7)]
        for f in 'fb': L = np.array(O.STAND['l', f]) * [s, 1, 1]; lo, hi = L.min(0) - .16, L.max(0) + .16; lo[1] = -UP - .02; P.append(piece('leg_' + f + e, O.standing(s, f), tuple(lo), tuple(hi), .0086, 4500, 'leg_' + f + e, soft=.004, detail=.9, wear=(0, .08)))
    return thin(P, 156000)
MOVES = dict(head=dict(at=(0, .60, .28), fold=(0, -.30, .05)))
for s, e in ((1, 'l'), (-1, 'r')):
    MOVES['low_' + e] = dict(at=(.40 * s, .20, .55), fold=(.14 * s, .0, .10)); MOVES['high_' + e] = dict(at=(.45 * s, .45, .40), fold=(.14 * s, .10, .05)); MOVES['wing_' + e] = dict(at=(.24 * s, .66, -.42), fold=(.06 * s, .05, -.05))
    for f in 'fb': c = np.array(O.STAND['l', f][0]) * [s, 1, 1]; MOVES['leg_' + f + e] = dict(at=c, fold=c * [.3, .3, .3])
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.0, rough=.42)
