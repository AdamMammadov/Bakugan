"""
Borealdur's ball, the game's own design. Closed: a white bear asleep on watch: fur all round, the knitted cowl pulled up to its chin in
a broad band, its two paws folded over the edge of the wool, the lamp's great lens let in at the back like a port-hole with the
flame behind it, and the anchor hung at its side. Open: the bear gets up on short legs, the lens on one arm, the anchor in the
other paw.
What is the same on the monster (tools/monsters/borealdur.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
B = load(os.path.join(HERE, 'yelvorn.py'), 'wrapkit')
C = load(os.path.join(HERE, '..', 'monsters', 'borealdur.py'), 'keeper')
import beast
carry, piece, thin, at, ab, off, clip, Wrap, seeds, BOX = (getattr(B, k) for k in ('carry', 'piece', 'thin', 'at', 'ab', 'off', 'clip', 'Wrap', 'seeds', 'BOX'))
FUR0, FUR1, FUR2, BLACK, PADC, BRASS, IRON, LEATH, NAVY, WOOL, RED, GLASS, FLAME, FUR, METAL, SKIN, HO = (getattr(C, k) for k in ('FUR0', 'FUR1', 'FUR2', 'BLACK', 'PADC', 'BRASS', 'IRON', 'LEATH', 'NAVY', 'WOOL', 'RED', 'GLASS', 'FLAME', 'FUR', 'METAL', 'SKIN', 'HO'))
C.RIM = (.053, .047); LIT = 1.42                                      # locks this close shade each other: painted lighter to come out white
A = {}
def mon(name):
    if not A: P = C.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
FCE = unit(at(0, .34)); PARTED = [0]
def lie(p):
    """Which way the coat lies: down and back, and on the closed ball away from the face."""
    n = unit(p); f = np.stack([n[:, 0] * .4, -.9 * np.ones(len(p)), -.5 * np.ones(len(p))], 1); f = unit(f - (f * n).sum(1, keepdims=True) * n); c = n @ FCE; o = unit(n * c[:, None] - FCE + 1e-6); return unit(lerp(f, o, PARTED[0] * step(1.15, .55, np.arccos(np.clip(c, -1, 1)))))
def pelt(R):
    def shapes(p): f = lie(p); d = np.linalg.norm(p, axis=1) - R; return [Shape(d - .0075 * strands(p, f, 10, 4, 5), lambda k: LIT * furry(p[k], f[k], FUR0, FUR1, FUR2) * (.90 + .10 * step(-.9, .1, p[k, 1]))[:, None], lambda k: .8 * np.clip(.42 - .5 * hair(p[k], f[k]), 0, 1), FUR)]
    return shapes
def locks(name, keep, R, L, seed, faces, node, lim=None, gap=.075, rads=(.026, .040)):
    """Tufts of the coat standing on the ball, lying down along it."""
    skin = lambda p: np.linalg.norm(p, axis=1) - R; q, w, g = scatter(skin, (-1.,) * 3, (1.,) * 3, 9000, seed); ok = keep(q); q, w = q[ok], w[ok]; ok = spaced(q, gap); q, w = q[ok], w[ok]; f = lie(q) + .10 * w + g.normal(0, .12, q.shape); K = Locks(q - w * .010, f, L * g.uniform(.72, 1.22, len(q)), g.uniform(*rads, len(q)), .16, w, seed); fn = lambda p: [K.shape(p, FUR0 * LIT, FUR1 * LIT, FUR2 * LIT)]
    return piece(name, clip(fn, lim) if lim else fn, (-1.12,) * 3, (1.12,) * 3, .0094, faces, node, detail=.85, wear=(0, .06))

# ---- closed
KA, KB = -.50, -.06                                                  # the knitted band runs between these heights
N_, RW = 182, .0235
def knit(p):
    r = np.linalg.norm(p, axis=1); n = p / np.maximum(r, 1e-6)[:, None]; b = np.arcsin(np.clip(n[:, 1], -1, 1)); a = np.arctan2(n[:, 0], n[:, 2]); h = (b - (KA + KB) / 2) + .020 * np.cos(a * 2) - .012 * np.sin(a * 5); H = (KB - KA) / 2; d = np.maximum(np.abs(r - .918) - .026, np.abs(h) - H) * .9
    for s in (1, -1): d = melt(d, np.hypot(h - s * H, r - .922) - .036, .015)
    s = a * N_ / (2 * np.pi); v = h / RW; col = np.floor(s); cen = s - col - .5; vv = v + np.abs(cen) * 1.1; row = np.floor(vv); sh = np.sqrt(np.clip(1 - (2 * np.abs(cen) - .5)**2 * 3.2, 0, 1)) * (.55 + .45 * np.sin(np.pi * (vv - row))); rib = np.abs(h) > H - .035; rb = np.abs(np.cos(s * np.pi / 2)); d = d - np.where(rib, .010 * rb, .007 * sh)
    def paint(k):
        i, j = col[k].astype(int) + 4 + N_, row[k].astype(int); u = i % 14; w = j + 5; star = np.zeros(len(k), bool); ok = (u < 9) & (w >= 0) & (w < 11); star[ok] = C.STARP[w[ok], u[ok]]; dot = (u >= 9) & ((u - 11)**2 + (w - 5)**2 <= 1); c = np.where((star | dot)[:, None], WOOL, NAVY); c = np.where(np.isin(w, (-3, 13))[:, None], np.where((i % 4 < 2)[:, None], RED, WOOL), c); c = np.where(np.isin(w, (-2, 12))[:, None], RED * .95, c); c = np.where(rib[k][:, None], NAVY * 1.15, c); return c * (.80 + .28 * np.where(rib[k], rb[k], sh[k]))[:, None]
    return [Shape(d, paint, lambda k: .7 * (1 - np.where(rib[k], rb[k], sh[k])), (0, .95))]
BK = unit(ab(np.pi - .10, .36))
def port(p):
    """The lens let into the back: a bull's eye in rings of prisms, brass between them and round them."""
    r = np.linalg.norm(p, axis=1); n = p / np.maximum(r, 1e-6)[:, None]; s = np.arccos(np.clip(n @ BK, -1, 1)) * .92; E = np.array([0, .115, .190, .262, .330, .392]); i = np.clip(np.searchsorted(E, s) - 1, 0, 4); f = np.clip((s - E[i]) / (E[i + 1] - E[i]), 0, 1); face = np.where(i == 0, .905 + .050 * np.sqrt(np.clip(1 - (s / .125)**2, 0, 1)), .885 + .060 * f); g = np.maximum(np.maximum(r - face, .80 - r), s - .400) * .75; ring = np.min([np.hypot(s - e, r - .930) - .012 for e in E[1:-1]], 0); rim = np.maximum(np.abs(s - .420) - .040, np.abs(r - .915) - .040) - .010; u = unit(np.cross(BK, [0, 1., 0])); w = np.cross(u, BK); a = np.arctan2(n @ u, n @ w); k6 = np.round(a / (np.pi / 3)) * np.pi / 3; bar = np.maximum(np.hypot(np.abs(np.sin(a - k6)) * s, r - .935) - .015, np.maximum(.115 - s, s - .42)); k12 = np.round(a / (np.pi / 6)) * np.pi / 6; bolt = np.sqrt((np.sin(a - k12) * s)**2 + (s - .420)**2 + (r - .965)**2) - .020
    def glass(k): t = s[k] / .4; c = ramp(np.clip(t * 1.05, 0, 1), FLAME * 1.0, (236, 255, 214), GLASS * 1.02, (90, 196, 190), (44, 140, 160)); c = lerp(c, np.array([20, 84, 100.]), .55 * step(.22, .0, f[k]) * (i[k] > 0)); c = lerp(c, (240, 255, 246), .7 * step(.80, .97, f[k]) * (i[k] > 0)); return c, np.clip(1.05 - 1.1 * t + .25 * f[k], .10, 1.1)
    return [Shape(g, glass, lambda k: .5 * step(.08, .0, f[k]), (0, .06)), Shape(np.minimum(np.minimum(ring, rim), np.minimum(bar, bolt)), lambda k: lerp(beaten(p[k], BRASS, .022, .35, 1.), np.array([92, 150, 124.]), .35 * step(.25, .75, bumps(p[k], 5) + .4 * speck(p[k], 14))), lambda k: dents(p[k], .025) * .25, METAL)]
FACE = Wrap(HO + [0, .02, .10], np.eye(3), at(0, .34), (0, 1, 0), .866, 1.42, .27, lambda q: .17 * step(.10, .20, q[:, 1]) * step(.09, .15, np.abs(q[:, 0])))
def earsat(c, t=.48, az=.70):
    """Where the two round ears stand about the face looking out along c."""
    x = np.array([1., 0, 0]); y = unit(np.cross(c, x)); return [(unit(c * np.cos(t) + (x * s * np.sin(az) + y * np.cos(az)) * np.sin(t)), unit(x * s * np.sin(az) * .6 + y * np.cos(az))) for s in (1, -1)]
def ears(c, r=.915, t=.48, az=.70):
    """The bear's round ears, pricked up out of the coat: on the ball they would lie buried in it."""
    def shapes(p):
        S = []
        for n, v in earsat(c, t, az):
            h = unit(n * .80 + c * .35); v = unit(v - (v @ h) * h); w = np.cross(v, h); M = np.stack([w, v, h], 1); q = (p - n * r) @ M; rim = ellipsoid(q, (0, 0, 0), (.122, .128, .078)); cup = ellipsoid(q, (0, -.012, .062), (.082, .088, .060)); d = melt(-melt(-rim, cup, .022), ellipsoid(q, (0, -.11, -.03), (.13, .07, .06)), .03); f = unit(np.tile(v, (len(p), 1)) + .5 * (q[:, :1] * w) / .12); inn = step(.024, .004, cup)
            S.append(Shape(d - .0055 * strands(p, f, 15, 4, 6) * (1 - .6 * inn), lambda k, f=f, inn=inn, q=q: lerp(LIT * furry(p[k], f[k], FUR0, FUR1, FUR2), np.array([150, 126, 122.]) * (.75 + .5 * step(-.06, .06, q[k, 1]))[:, None], .85 * inn[k]), lambda k, f=f, inn=inn: np.clip(.38 - .5 * hair(p[k], f[k]), 0, 1) * .8 * (1 - inn[k]), FUR))
        return S
    return shapes
def clear(q, c, far=.17, t=.48, az=.70): u = unit(q); return np.all([np.arccos(np.clip(u @ n, -1, 1)) > far for n, _ in earsat(c, t, az)], 0)
def facecut(p): q = FACE.back(p) - HO; return np.maximum(np.maximum(-.16 - q[:, 2], -.230 - q[:, 1]), np.abs(q[:, 0]) - .36)
def mitts(p):
    """Its two paws hooked over the edge of the wool."""
    m = fold(p); d = np.full(len(p), 9.); nail = d.copy(); f = np.tile([0, 1., .2], (len(p), 1))
    for i in range(4): x = .22 + .090 * i; y = .055 + .018 * np.sin(i * 1.2 + .6); o = ab(x, y - .06, .950); d = melt(d, limb(m, [ab(x * 1.02, y + .10, .885), ab(x, y + .03, .950), o + [0, -.045, 0], ab(x, y - .15, .930)], (.046, .054, .052, .036), 5)[0], .010); nail = np.minimum(nail, limb(m, [ab(x, y - .150, .945), ab(x, y - .205, .945)], (.019, .013), 3)[0])
    return [Shape(d - .004 * strands(p, f, 16, 4, 6), lambda k: furry(p[k], f[k], FUR0, FUR1, FUR2), lambda k: np.clip(.35 - .5 * hair(p[k], f[k]), 0, 1) * .8, FUR), Shape(nail, PADC, None, (0, .35))]
S1 = unit(np.cross(C.AX, unit(np.array([.10, .55, .83])))); ANC = Wrap(C.AO + C.AX * .25, np.stack([np.cross(C.AX, S1), C.AX, S1], 1), at(-1.36, .02), (0, 1, .12), .945, .56, .42)
def closed_parts():
    PARTED[0] = 1; n = 'all'; bare = lambda q: (unit(q) @ BK < np.cos(.60)) & (unit(q)[:, 1] < -.52); crown = lambda q: (unit(q) @ BK < np.cos(.58)) & (unit(q)[:, 1] > .10) & (np.arccos(np.clip(unit(q) @ FCE, -1, 1)) > .47) & clear(q, FCE)
    return thin([piece('pelt', clip(pelt(.874), .975), *BOX, .0098, 14000, n, detail=1., wear=(0, .05)), locks('locks', lambda q: bare(q) | crown(q), .868, .20, 5, 17000, n, .975), carry(mon('head'), FACE, n, faces=17000, clip=.990, cut=facecut, detail=1.4), piece('ears', clip(ears(FCE), .992), (-.75, .3, .2), (.75, 1., 1.), .0078, 6000, n, detail=1.1, wear=(0, .05)), piece('knit', clip(knit, .980), *BOX, .0076, 20000, n, soft=.002, detail=1.5, wear=(0, .10)), piece('port', clip(port, .990), *BOX, .0074, 15000, n, soft=.003, detail=1.15, wear=(.15, .15)), piece('mitts', clip(mitts, .992), *BOX, .0078, 8000, n, detail=1.1, wear=(0, .05)), carry(mon('anchor'), ANC, n, faces=8000, clip=.990, detail=1.1)], 98000)

# ---- open
UP = 1.22; HEAD = Move((0, 2.22, .13), np.eye(3), (0, .86, .20), rot((1, 0, 0), .05), 1.04)
AR = {1: Move(C.ARML[0], np.eye(3), (.50, .32, .16), np.eye(3), .86), -1: Move(C.ARMR[0], np.eye(3), (-.54, .32, .10), np.eye(3), .86)}
LGS = {s: Move(C.LEG[s][0], np.eye(3), (.36 * s, .92 * .92 - UP, .02), np.eye(3), .92) for s in (1, -1)}
def armcut(s):
    def cut(p):
        q = AR[s].back(p); L = C.ARML if s > 0 else C.ARMR; d = limb(q, L, (.245, .180, .150), 8)[0]; d = melt(d, ellipsoid(q, (C.HAL + [0, 0, .06]) if s > 0 else C.HAR, (.17, .15, .16)), .05)
        if s < 0: d = melt(d, C.fingers(q), .03)
        return d - .016
    return cut
def legcut(s):
    def cut(p): q = LGS[s].back(p); a, b, l, feet = C.limbs(q); i = 0 if s > 0 else 1; return np.minimum(melt(l[i], feet[i][0], .05) - .016, feet[i][1] - .004)
    return cut
def half(m, s): return lambda p: -s * m.back(p)[:, 0]
def belt(p):
    """The harness round its middle, with the brass buckle."""
    r = np.linalg.norm(p, axis=1); a = np.arctan2(p[:, 0], p[:, 2]); h = p[:, 1] + .34 - .06 * np.cos(a); d = np.maximum(np.abs(r - .905) - .018, np.abs(h) - .080) - .006; ed = .080 - np.abs(h); o = ab(0, -.31, .935); q = p - o; bk = np.maximum(np.maximum(np.maximum(np.abs(q[:, 0]) - .135, np.abs(q[:, 1]) - .120), -np.maximum(np.abs(q[:, 0]) - .086, np.abs(q[:, 1]) - .070)), np.abs(q[:, 2] - .02) - .026) - .008; bk = np.minimum(bk, limb(p, [o + [-.10, 0, .030], o + [.10, 0, .036]], (.017, .014), 3)[0]); k_ = np.round(a / .26) * .26; sp = np.sqrt((np.sin(a - k_) * .9)**2 + h**2 + (r - .925)**2) - .028; studs = np.where(np.abs(a) > .30, sp, 9.)
    return [Shape(d, lambda k: lerp(LEATH * (.95 + .22 * bumps(p[k], 6) + .10 * speck(p[k], 26))[:, None], LEATH * 1.7, .8 * step(.006, .002, np.abs(ed[k] - .016)) * (np.sin(a[k] * 60) > -.2)), lambda k: .5 * step(.006, .001, np.abs(ed[k] - .016)), (0, .5)), Shape(np.minimum(bk, studs), lambda k: beaten(p[k], BRASS, .02, .35, 1.), None, METAL)]
def open_parts():
    PARTED[0] = 0
    keep = lambda q: (np.abs(q[:, 1] + .34) > .16) & ((q[:, 2] < .1) | (q[:, 1] < -.2)) & (q[:, 1] < .66)
    S = [piece('pelt', pelt(.864), (-1.,) * 3, (1.,) * 3, .0100, 17000, 'body', detail=.9, wear=(0, .05)), locks('locks', keep, .858, .24, 9, 24000, 'body', gap=.070, rads=(.030, .046)), piece('belt', belt, (-1.,) * 3, (1.,) * 3, .0080, 10000, 'body', soft=.004, detail=1., wear=(0, .15)), carry(mon('head'), HEAD, 'head', faces=17000, detail=1.4), carry(mon('cowl'), HEAD, 'head', faces=18000, detail=1.7), carry(mon('lens'), AR[1], 'arm_l', faces=20000, detail=1.2), carry(mon('anchor'), AR[-1], 'arm_r', faces=10000, detail=1.), carry(mon('chain'), AR[-1], 'arm_r', faces=6000, cut=lambda p: AR[-1].back(p)[:, 0] + .30, detail=.9)]
    for s, e in ((1, 'l'), (-1, 'r')): S += [carry(mon('pelt'), AR[s], 'arm_' + e, 'arm_' + e, faces=8000, cut=armcut(s), detail=.9), carry(mon('sleeves'), AR[s], 'arm_' + e, 'sleeve_' + e, faces=6000, cut=half(AR[s], s), detail=.8), carry(mon('pelt'), LGS[s], 'leg_' + e, 'leg_' + e, faces=8000, cut=legcut(s), detail=.9)]
    return thin(S, 150000)
MOVES = dict(head=dict(at=(0, .80, .15), fold=(0, -.05, .05)))
for s, e in ((1, 'l'), (-1, 'r')): MOVES['arm_' + e] = dict(at=(.52 * s, .32, .14), fold=(.16 * s, .05, .10)); MOVES['leg_' + e] = dict(at=(.36 * s, -.38, .02), fold=(.18 * s, -.15, 0))
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.0, rough=.7)
