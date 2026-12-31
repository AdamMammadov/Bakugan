"""
Vesperoth's ball, the game's own design. Closed: the bat asleep in its own wings: plum leather drawn tight over the finger
bones is most of the ball, the front edges fall open like the lapels of a coat and show the stars on the inside, the face
looks out over a ruff of silver hair with its ears laid back over the top, and behind, where the wings part, the amethysts
glitter in their agate rim. Open: it stands up on its feet and throws both wings wide, the whole sky on them.
What is the same on the monster (tools/monsters/vesperoth.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
B = load(os.path.join(HERE, 'yelvorn.py'), 'wrapkit')
V = load(os.path.join(HERE, '..', 'monsters', 'vesperoth.py'), 'bat')
import beast
carry, piece, thin, at, ab, off, clip, Wrap, seeds, flat = (getattr(B, k) for k in ('carry', 'piece', 'thin', 'at', 'ab', 'off', 'clip', 'Wrap', 'seeds', 'flat'))
BOX, HO, SILVER, MS, SKIN, LEATHER = B.BOX, V.HO, V.SILVER, V.MS, V.SKIN, V.LEATHER; RIM = .980; w0 = dict(wear=(0, .06)); DARK, PALE = (V.FD, V.FC, V.FT), (V.RD, V.RC, V.RT)
A = {}
def mon(name):
    if not A: P = V.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
def bk(a, b, r=1.): return ab(a, b, r) * [-1, 1, -1]

# ---- closed
FO = HO + [0, 0, .16]; FACE = Wrap(FO, np.eye(3), at(0, .34), (0, 1, 0), .850, 1.10, .46, lambda q: .10 * step(.16, .30, np.abs(q[:, 0])) + .02 * step(.18, .30, q[:, 1]))
def mask(p): q = FACE.back(unit(p) * .88) - FO; x, y = np.abs(q[:, 0]), q[:, 1]; return np.minimum((np.hypot(x / .30, (y - .03) / .27) - 1) * .28, (np.hypot(x / .17, (y + .16) / .17) - 1) * .16)
def inner(b): return np.interp(b, [-1.30, -1.10, -.70, -.25, .15, .55], [.02, .06, .22, .42, .56, .66])      # the coat's edge: how far from the middle at each height
def outer(b): return inner(b) + np.interp(b, [-1.30, -1.0, -.45, .10, .50], [.03, .17, .40, .38, .14])       # where the fold is
RIBS = [[(.72, .46), (.62, .02), (.56, -.42), (.30, -.92), (.10, -1.30)], [(.72, .46), (1.02, .06), (1.00, -.46), (.78, -1.02), (.46, -1.52)], [(.72, .46), (1.34, .22), (1.52, -.30), (1.40, -.96), (1.02, -1.62)], [(.72, .46), (1.42, .52), (1.94, .20), (2.10, -.45), (1.90, -1.20)], [(.72, .46), (1.02, .86), (1.55, 1.10), (2.05, 1.18), (2.45, .95)]]
RC_ = {s: [np.array([ab(s * a, b, 1.) for a, b in curve(np.c_[np.array(r), np.zeros(len(r))], 9)[:, :2]]) for r in RIBS] for s in (1, -1)}
class Dome:
    """The inside of a lapel, spots on it given as angles from the middle of the front."""
    def on(s, a, b): return ab(a, b, .900)
LSIGN = (([(-.60, .28), (-.52, .02), (-.66, -.10), (-.46, -.32), (-.36, -.58), (-.20, -.84)], [(0, 1), (1, 2), (1, 3), (3, 4), (4, 5)]), ([(.52, -.12), (.64, -.02), (.50, -.36), (.58, -.44), (.36, -.52), (.26, -.78), (.40, -.70)], [(0, 1), (0, 2), (2, 3), (2, 4), (4, 5), (5, 6), (6, 4)]))
SKY = V.Sky(Dome(), LSIGN, None, 3); _m = ab(.66, .20); SKY.moon = _m * .90, unit(np.cross([0, 1., 0], _m)), np.cross(_m, unit(np.cross([0, 1., 0], _m))), .066
def geom(p):
    """Where on the coat: how far under the lapel's edge and fold, nearest finger bone."""
    r = np.linalg.norm(p, axis=1); u = p / np.maximum(r, 1e-6)[:, None]; a, b = off(p); x = np.abs(a); i, o = inner(b), outer(b); front = step(.70, .52, b) * (u[:, 2] > -.2); top = b < .56; return r, u, a, b, x, (x - i) * front + 9 * (1 - top) * 0, x - o, front
GEO = bk(0, .28); GR = .40
def ragged(u, k=1.): q = u * .9; return (.085 * bumps(q, 2.3) + .018 * bumps(q, 7)) * k      # stone does not break in circles
def back(u): return np.arccos(np.clip(u @ GEO, -1, 1)) + ragged(u)
def coat(p):
    r, u, a, b, x, ei, eo, front = geom(p); s = np.where(p[:, 0] >= 0, 1, -1); near = np.full(len(p), 9.); t = np.zeros(len(p))
    for g in (1, -1):
        m = np.flatnonzero(s == g)
        for c in RC_[g]: d, k = chain(u[m], c, np.zeros(len(c))); w = d < near[m]; t[m] = np.where(w, k, t[m]); near[m] = np.minimum(near[m], d)
    lap = (x < outer(b)) & (b < .62) & (u[:, 2] > 0); gap = back(u); sunk = .036 * (1 - np.exp(-(near / .11)**2)); h = .912 - sunk; h = np.where(lap, .900 + .018 * step(.05, .0, outer(b) - x), h); roll = .024 * np.exp(-((x - outer(b)) / .035)**2) * (b < .55) * (u[:, 2] > 0); d = r - h - roll; d = np.maximum(d, (inner(b) - x) * .85 * (b < .75) * (u[:, 2] > 0) - 9 * ((b >= .75) | (u[:, 2] <= 0))); d = np.maximum(d, .035 - mask(p)); d = np.maximum(d, (GR - .035 - gap) * .9); d = np.maximum(d, .79 - r)
    def paint(m): c, g = SKY.paint(u[m] * .90); L = lap[m]; k = V.hidden(p[m], a[m], .5 + .3 * t[m]); k = lerp(k, k * .72, np.exp(-(near[m] / .05)**2) * .5); return np.where(L[:, None], c, k), np.where(L, g, 0)
    return [Shape(d, paint, lambda m: np.where(lap[m], 0, .7 * (1 - step(.002, .010, V.VEIN.at(p[m])[0]))), (0, .46))]
def bones(p):
    d = np.full(len(p), 9.); j = np.full(len(p), 9.)
    for g in (1, -1):
        for i, c in enumerate(RC_[g]):
            C = c * .902; e, _ = chain(p, C, thick(len(C), .044, .038, .032, .026, .020)); d = np.minimum(d, e)
            for k, R in ((9, .054), (18, .046), (27, .038)):
                if k < len(C) - 1: T = unit(C[k + 1] - C[k - 1]); q = p - C[k]; j = np.minimum(j, np.maximum(np.linalg.norm(q, axis=1) - R, np.abs(q @ T) - R * .5))
    r, u, a, b, x, ei, eo, front = geom(p); cut = np.maximum(.040 - mask(p), (GR + .03 - back(u)) * .9); lap = (outer(b) - x) * .9 - 9 * ((b >= .55) | (u[:, 2] <= 0)); cut = np.maximum(cut, lap); hem = np.hypot((x - inner(b)) * .85, r - .905) - .0155; hem = np.maximum(hem, np.maximum(b - .60, np.maximum(-1.28 - b, -u[:, 2]))); hem = np.maximum(hem, .030 - mask(p))
    return [Shape(np.maximum(d, cut), lambda k: hide(p[k], SKIN * 1.12, .03), lambda k: creases(p[k], .03) * .6, (0, .5)), Shape(np.minimum(np.maximum(j, cut), hem), lambda k: beaten(p[k], SILVER, .018, .25), lambda k: dents(p[k], .018) * .3, MS)]
def hands(p):
    """The wrists at its shoulders, the thumbs laid over the edge of the coat."""
    d = np.full(len(p), 9.); c = np.full(len(p), 9.)
    for s in (1, -1): W = ab(s * .74, .47, .895); T = np.array([W, ab(s * .60, .36, .925), ab(s * .50, .20, .925)]); d = np.minimum(d, melt(ellipsoid(p, W, (.085, .085, .085)), limb(p, T, (.052, .044, .036), 6)[0], .03)); c = np.minimum(c, ellipsoid(p, ab(s * .485, .165, .925), (.040, .046, .040)))
    k = .02 - mask(p); return [Shape(np.maximum(d, k), lambda k: hide(p[k], SKIN * 1.1, .03), lambda k: creases(p[k], .03) * .7, (0, .5)), Shape(c, lambda k: beaten(p[k], SILVER, .018, .25), None, MS)]
def core(p): r = np.linalg.norm(p, axis=1); u = p / np.maximum(r, 1e-6)[:, None]; return [Shape(np.maximum(np.maximum(r - .835, .030 - mask(p)), (GR - .06 - back(u)) * .9), lambda k: furry(p[k], np.array([0, -1., 0]), *DARK), None, V.FUR)]
def hair_():
    P, g = seeds(9000, 5, .012); a, b = off(P); m = mask(P * .9); f = P[:, 2] > 0; ok = f & ((m > .02) | ((m > -.06) & (b < .10))) & (b < .62) & (np.abs(a) < inner(b) + .015); P, a, b = P[ok], a[ok], b[ok]; k = spaced(P * .86, .040); P, a = P[k], a[k]; n = len(P); L = flat(np.stack([.9 * P[:, 0], -1 + 0 * a, .2 + 0 * a], 1) + g.normal(0, .13, (n, 3)), P); K = Locks(P * .838, L + P * .10, g.uniform(.20, .31, n), g.uniform(.018, .027, n), .24, P, 3); return lambda p: [K.shape(p, *PALE)]
def topfur(skip=None, ears=None):
    ears = ears or globals()['ears']
    P, g = seeds(9000, 6, .012); a, b = off(P); m = mask(P * .9); q = FACE.back(P * .88) - FO; e = V.ear(fold(q)); ok = (P[:, 2] > -.35) & (m > .0) & (ears(P * .92)[0].d > .012) & (skip is None or ~skip(q)) & (b > .40) & (np.abs(a) < .62) & (P[:, 1] > .5); P = P[ok]; P = P[spaced(P * .86, .046)]; n = len(P); L = flat(np.stack([.5 * P[:, 0], 0 * P[:, 0], -1 + 0 * P[:, 0]], 1) + g.normal(0, .13, (n, 3)), P); K = Locks(P * .850, L + P * .10, g.uniform(.16, .24, n), g.uniform(.015, .022, n), .24, P, 4); return lambda p: [K.shape(p, *DARK)]
def rock(GEO=GEO, GR=GR, rings=((0, 1, .082), (.10, 6, .070), (.20, 11, .056), (.29, 16, .046), (.36, 20, .034)), seed=9):
    g = np.random.default_rng(seed); X = unit(np.cross([0, 1., 0], GEO)); Y = np.cross(GEO, X); BB, D, R, L = [], [], [], []
    for r, n, w in rings:
        for i in range(n): a = 2 * np.pi * (i + g.uniform(-.25, .25)) / n; o = unit(GEO + (np.cos(a) * X + np.sin(a) * Y) * np.tan(r)); BB.append(o * .775); D.append(o + g.normal(0, .10, 3) + (np.cos(a) * X + np.sin(a) * Y) * .15); R.append(w * g.uniform(.85, 1.15)); L.append(g.uniform(.10, .195) * (1 - .9 * max(r - .24, 0)))
    K = V.Crystals(BB, D, R, L, 5)
    def shapes(p):
        r = np.linalg.norm(p, axis=1); u = p / np.maximum(r, 1e-6)[:, None]; g_ = np.arccos(np.clip(u @ GEO, -1, 1)) + ragged(u, min(GR / .34, 1.)); b = np.hypot((g_ - GR) * .9, (r - .872 - .014 * bumps(p, 4)) * .8) - .050 * min(.45 + .55 * GR / .34, 1.) - .010 * bumps(p, 9); k = np.clip(((GR + .055 - g_)) / .11, 0, 1); bed_ = np.maximum(np.abs(r - .770) - .045, (g_ - GR) * .85); agate = lambda m: np.where((k[m] < .30)[:, None], hide(p[m], (92, 82, 86), .03), ramp((k[m] * 4.4 + .06 * speck(p[m], 20)) % 1, (232, 226, 238), (150, 150, 182), (92, 80, 132), (214, 204, 226)))
        return [K.shape(p), Shape(b, agate, lambda m: np.where(k[m] < .30, creases(p[m], .03), .3 * (1 - step(.0, .1, (k[m] * 4.4) % 1))), (0, .34)), Shape(bed_, lambda m: np.array([206, 190, 232.]) * (1 + .3 * speck(p[m], 40))[:, None], lambda m: .5 + .5 * speck(p[m], 46), (0, .2))]
    return shapes
def ears(p, A=ab(.24, .56), E=ab(.80, 1.50)):
    """Laid back over the top, the insides up."""
    m = fold(p); n = unit(np.cross(A, E)); T = unit(np.cross(n, A)); L = np.arccos(A @ E); r = np.linalg.norm(m, axis=1); u = m / np.maximum(r, 1e-6)[:, None]; y = np.arcsin(np.clip(u @ n, -1, 1)); s = np.arctan2(u @ T, u @ A) / L; t = np.clip(s, 0, 1); w = .215 * np.sin(np.pi * np.clip(.17 + .80 * t**.72, 0, 1))**.9 * np.sqrt(np.clip(1 - t**9, 0, 1)) + .004; e = np.maximum(np.maximum(np.abs(y) - w, np.maximum(-s, s - 1) * L) * .85, 0); lift = .905 + 1.05 * np.minimum(y * y, .05) + .030 * t; c = r - lift; leaf = np.hypot(e, np.maximum(np.abs(c) - .013, 0)) - .004; rm = np.hypot(np.where((s > 0) & (s < 1), (np.abs(y) - w) * .85, np.hypot((np.abs(y) - w) * .85, np.maximum(-s, s - 1) * L)), c - .004) - .0155; d = np.minimum(leaf, rm); rib = np.abs((t * 9 + 1.6 * (y / .2)**2) % 1 - .5) * 2; out = c > .004; o1, o2 = [np.array([sn, 0]) for sn in (.36, .47)]
    hoop = np.min([np.hypot(np.hypot((s - k) * L, y + sg * (np.interp(k, [0, .36, .47, 1], [.1, .240, .234, .0]))) - .040, r - .968) - .0088 for k, sg in ((.38, 1), (.50, 1))], 0); k_ = .022 - mask(p)
    def col(k): return np.where(out[k][:, None], ramp(np.clip(.35 + .5 * t[k] + .2 * bumps(p[k], 8) - .30 * (1 - step(.0, .35, rib[k])), 0, 1), (30, 14, 38), (80, 38, 88), (128, 70, 128)), hide(p[k], SKIN, .03))
    return [Shape(np.maximum(d, k_), col, lambda k: .5 * (1 - step(.0, .35, rib[k])) * out[k], (0, .5)), Shape(np.maximum(hoop, k_), lambda k: beaten(p[k], SILVER, .014, .2), None, MS)]
def feet(p):
    d = np.full(len(p), 9.); c = np.full(len(p), 9.)
    for s in (1, -1): o = ab(s * .30, -1.34, .86); n = unit(o); z = unit(ab(s * .34, -1.0) - ab(s * .30, -1.34)); z = unit(z - (z @ n) * n); M = np.stack([np.cross(n, z), n, z], 1); q = (p - o) @ M / .82; a, e = V.toes(q, .17, .038); a = melt(a, ellipsoid(q, (0, .03, -.02), (.075, .06, .085)), .03); d = np.minimum(d, a * .82); c = np.minimum(c, e * .82)
    return [Shape(d, lambda k: hide(p[k], SKIN, .03), lambda k: creases(p[k], .03), (0, .55)), Shape(c, lambda k: beaten(p[k], SILVER * .7, .02, .2), None, (.4, .35))]
def closed_parts():
    n = 'all'; P = [piece('coat', coat, *BOX, .0090, 26000, n, soft=.003, detail=1.25, **w0), piece('core', core, *BOX, .0120, 4000, n, detail=.5, **w0), piece('bones', clip(bones, .985), *BOX, .0082, 12000, n, soft=.004, detail=.95, **w0), piece('hands', clip(hands, .988), *BOX, .0080, 4000, n, soft=.004, detail=1., **w0), piece('ruff', clip(hair_(), .975), *BOX, .0084, 15000, n, detail=.95, **w0), piece('topfur', clip(topfur(), .965), *BOX, .0084, 7000, n, detail=.85, **w0), piece('ears', clip(ears, .985), *BOX, .0080, 7000, n, soft=.004, detail=1.1, **w0), piece('rock', clip(rock(), .990), *BOX, .0082, 13000, n, soft=.003, detail=1.05, wear=(0, .04)), piece('feet', clip(feet, .980), *BOX, .0084, 4000, n, soft=.004, detail=.9, **w0)]
    return thin(P + [carry(mon(k), FACE, n, faces=f, clip=.992, detail=d) for k, f, d in (('head', 21000, 1.3), ('headfur', 7000, .9), ('jaw', 5000, 1.2))], 122000)

# ---- open
UP = 1.26; HEAD = Move(HO, np.eye(3), (0, .60, .78), np.eye(3), .96)
def ball(p): m = fold(p); return melt(np.linalg.norm(p, axis=1) - .840, ellipsoid(m, (.36, -.46, .02), (.28, .36, .32)), .12)
SH = np.array([.60, .44, .06]); WR = np.array([1.32, 1.06, .16]); ARM = [SH, (.94, .34, -.04), (1.12, .42, -.06)]
F1 = [WR, (1.62, 1.42, .14), (1.86, 1.70, -.02), (2.02, 1.92, -.26)]; F2 = [WR, (1.74, 1.14, .10), (2.08, 1.08, -.08), (2.34, .92, -.36)]; F3 = [WR, (1.70, .80, .08), (1.94, .42, -.08), (2.06, .04, -.34)]; F4 = [WR, (1.48, .58, .06), (1.50, .10, -.06), (1.50, -.40, -.26)]; F5 = [WR, (1.16, .52, .0), (.90, .12, -.02), (.66, -.34, -.04)]
SHEET = V.Sheet([F1, F2, F3, F4, F5], np.array([(0, .1, -1.), (.1, 0, -1.), (.1, 0, -1.), (.1, 0, -1.), (0, 0, -1.)]), .08, .17, sags=[1, 1, 1, .8]); NIGHT = V.Sky(SHEET, V.SIGNS, (1.50, .32, .085), 3)
def fingers(p): return V.fingers(p, (F1, F2, F3, F4), (.046, .034, .025, .019))
def arm(p):
    a = limb(p, ARM, (.150, .115, .092), 6)[0]; f, t = limb(p, [ARM[2], (1.26, .74, .06), WR], (.092, .076, .066), 6); v = unit(WR - np.array(ARM[2])); s = (p - ARM[2]) @ v / np.linalg.norm(WR - np.array(ARM[2])); g = np.maximum(np.abs(f - .012) - .014, np.maximum(.24 - s, s - .74) * .7); rim = np.min([np.hypot(f - .024, (s - k) * .7) - .015 for k in (.24, .49, .74)], 0); pad = ellipsoid(p, WR, (.088, .088, .088)); th = limb(p, [WR, WR + [-.05, .11, .08], WR + [-.12, .17, .13]], (.050, .042, .034), 5)[0]; cap = ellipsoid(p, WR + [-.135, .18, .14], (.042, .040, .042)); d = np.array([.8, -.2, 0])
    return [Shape(a, lambda k: furry(p[k], unit(d), *DARK), lambda k: .5 - .5 * hair(p[k], unit(d)), V.FUR), Shape(melt(melt(f, pad, .04), th, .03), lambda k: hide(p[k], SKIN, .034), lambda k: creases(p[k], .034), (0, .55)), Shape(np.minimum(np.minimum(g, rim), cap), lambda k: beaten(p[k], SILVER, .024, .3), lambda k: dents(p[k], .024) * .3, MS)]
GM = Move(V.GO, np.stack([[1., 0, 0], np.cross(V.GN, [1., 0, 0]), V.GN], 1), bk(0, .30, .800), np.stack([[1., 0, 0], np.cross(bk(0, .30), [1., 0, 0]), bk(0, .30)], 1), .86)
def body(p): f = np.array([0, -1., 0]); return [Shape(ball(p), lambda k: furry(p[k], f, *DARK), lambda k: .5 - .5 * hair(p[k], f), V.FUR)]
def fleece(front):
    P, g = seeds(9000, 8 + front, .014); q, w = onto(ball, P * .86); a, b = off(P); v = (P[:, 2] > 0) & (np.abs(a) < .30 + .55 * np.clip(b + .9, 0, 1.6)) & (b > -.95); top = np.linalg.norm(P - bk(0, .30), axis=1) > .50; ok = (v if front else ~v) & top; q, w, P = q[ok], w[ok], P[ok]; k = spaced(q, .056 if front else .060); q, w, P = q[k], w[k], P[k]; n = len(q); L = flat(np.stack([.4 * P[:, 0], -1. + 0 * P[:, 0], .15 - .5 * (P[:, 2] < 0)], 1) + g.normal(0, .14, (n, 3)), w); K = Locks(q - w * .012, L + w * .34, (g.uniform(.24, .36, n) if front else g.uniform(.17, .25, n)), (g.uniform(.020, .030, n) if front else g.uniform(.017, .025, n)), .24, w, 5); return lambda p: [K.shape(p, *(PALE if front else DARK))]
LEG = ((.38, -.60, .02), (.52, -.86, .24), (.46, -UP + .10, .06))
def leg(s):
    J = np.array(LEG) * [s, 1, 1]
    def shapes(p): a = limb(p, J, (.21, .125, .080), 7)[0]; q = p - J[2] + [0, .10, -.01]; F, c = V.toes(q, .22, .044, 4, .34); h = ellipsoid(q, (0, .085, 0), (.095, .085, .11)); d = melt(a, melt(h, F, .03), .05); k = step(-.86, -.98, p[:, 1]); f = np.array([0, -1., 0]); return [Shape(np.maximum(d, -UP - p[:, 1]), lambda i: lerp(furry(p[i], f, *DARK), hide(p[i], SKIN, .034), k[i]), lambda i: creases(p[i], .034), (0, .6)), Shape(np.maximum(c, -UP + .003 - p[:, 1]), lambda i: beaten(p[i], SILVER * .7, .02, .2), None, (.4, .35))]
    return shapes
def open_parts():
    P = [piece('body', body, *BOX, .0110, 9000, 'body', detail=.7, **w0), piece('fleece', fleece(1), *BOX, .0092, 21000, 'body', detail=.85, **w0), piece('coat', fleece(0), *BOX, .0094, 21000, 'body', detail=.75, **w0), carry(mon('geode'), GM, 'body', faces=13000, detail=1.)]
    P += [carry(mon(k), HEAD, 'head', faces=f, detail=d) for k, f, d in (('head', 21000, 1.2), ('headfur', 9000, .85), ('jaw', 5000, 1.1))]
    W = [piece('sail', V.skinned(SHEET, NIGHT, .0095), (.4, -.8, -.6), (2.6, 2.2, .5), .0100, 15000, 'wing_l', detail=1.25, wear=(0, .05)), piece('fingers', fingers, (1., -.7, -.6), (2.6, 2.2, .5), .0086, 6500, 'wing_l', soft=.004, detail=.9, **w0), piece('arm', arm, (.3, .1, -.4), (1.6, 1.5, .5), .0086, 6500, 'wing_l', soft=.004, detail=1., **w0)]
    for q in W: q.bone = None
    M = [mirrored(q, q.name + '_r', None) for q in W]
    for q in M: q.node = 'wing_r'
    P += W + M + [piece('leg_' + e, leg(s), (min(s * .15, s * .85), -1.4, -.4), (max(s * .15, s * .85), -.2, .5), .0088, 5000, 'leg_' + e, soft=.004, detail=.9, **w0) for s, e in ((1, 'l'), (-1, 'r'))]
    return thin(P, 158000)
MOVES = dict(head=dict(at=(0, .38, .50), fold=(0, .14, .20), turn=(0, .20)), wing_l=dict(at=SH, fold=SH * [.55, .5, 1], turn=(2, -.95)), wing_r=dict(at=SH * [-1, 1, 1], fold=SH * [-.55, .5, 1], turn=(2, .95)), leg_l=dict(at=np.array(LEG[0]), fold=np.array([.22, -.26, .02])), leg_r=dict(at=np.array(LEG[0]) * [-1, 1, 1], fold=np.array([-.22, -.26, .02])))
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.05, rough=.5)
