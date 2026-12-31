"""
Requiem Vesperoth, the bat grown up: on its hind legs, wings open, the night sky on the inside of them turned to whoever
stands before it, a full moon on one wing and a thin one on the other. It carries an organ on its back, eleven silver pipes
with violet light in their mouths; the crystals have moved to its shoulders and a silver moon sits on its brow. It does not
roar. It plays.
"""
import os
from creature import *
V = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vesperoth.py'), 'bat'); FD, FC, FT, RD, RC, RT, SKIN, SILVER, STAR, MS, FUR = (getattr(V, k) for k in 'FD FC FT RD RC RT SKIN SILVER STAR MS FUR'.split())
A = {}
def mon(name):
    if not A: P = V.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]

# ---- the body, upright
SH = np.array([.40, 2.30, .06]); HIP = ((.23, 1.26, .0), (.42, .88, .34), (.37, .44, -.20), (.40, .10, .02))
def torso(p):
    m = fold(p); d = melt(ellipsoid(p, (0, 2.06, .10), (.43, .46, .36)), ellipsoid(p, (0, 1.58, .06), (.31, .40, .28)), .20); d = melt(d, ellipsoid(p, (0, 1.26, -.02), (.30, .26, .27)), .14); d = melt(d, limb(p, [(0, 2.20, .10), (0, 2.50, .22), (0, 2.74, .34)], (.32, .25, .22), 5)[0], .14); return melt(d, ellipsoid(m, (.32, 2.24, .06), (.20, .22, .21)), .10)
def thigh(m): return limb(m, HIP[:3], (.225, .155, .082), 7)[0]
def flesh(p): m = fold(p); return melt(torso(p), thigh(m), .08)
ARMC = [SH, (.78, 2.02, -.10), (1.12, 1.96, -.18)]; WR = np.array([1.50, 2.86, -.04]); EL = np.array(ARMC[2])
def arm(p): return limb(p, ARMC, (.185, .150, .112), 6)[0]
def fore(p): return limb(p, [EL, (1.36, 2.36, -.06), WR], (.112, .090, .076), 7)
def body(p):
    m = fold(p); t = torso(p); h = thigh(m); fur = melt(t, h, .08); s = limb(m, [HIP[2], (.39, .24, -.10), HIP[3]], (.076, .066, .072), 5)[0]; F, fn = V.toes(m - [HIP[3][0], 0, HIP[3][2] + .01], .25, .046, 4, .34); heel = ellipsoid(m, (HIP[3][0], .085, HIP[3][2]), (.095, .085, .115)); bare = melt(melt(s, heel, .05), F, .03); y = p[:, 1]
    f = unit(np.array([0, -1., -.15])); return [Shape(fur, lambda k: furry(p[k], f, FD, FC, FT), lambda k: .5 - .5 * hair(p[k], f), FUR), Shape(np.maximum(bare, -y), lambda k: hide(p[k], SKIN, .034), lambda k: creases(p[k], .034), (0, .55)), Shape(np.maximum(fn, .003 - y), lambda k: beaten(p[k], SILVER * .62, .02, .2), None, (.4, .35)), anklet(m, p)]
def anklet(m, p):
    a, b = np.array(HIP[2]), np.array([.39, .24, -.10]); v = unit(b - a); d = limb(m, [HIP[2], (.39, .24, -.10), HIP[3]], (.076, .066, .072), 5)[0]; h = (m - a) @ v; g = np.maximum(np.abs(d - .010) - .015, np.abs(h - .10) - .060); r = np.minimum.reduce([np.hypot(d - .024, h - k) - .012 for k in (.040, .160)]); return Shape(np.minimum(g, r), lambda k: beaten(p[k], SILVER, .024, .3), lambda k: dents(p[k], .024) * .3, MS)
def bend(p):
    x, y, z = p.T; m = fold(p); h = step(-.05, .05, torso(p) - np.minimum(thigh(m), 9)) * (y < 1.32); h = np.maximum(h, y < .8); k = step(2.18, 2.42, y + .3 * (z - .1)); n = step(2.52, 2.74, y + .3 * (z - .3)); return dict(leg_bl=h * (x > 0), leg_br=h * (x <= 0), neck=k * (1 - n) * (1 - h), head=k * n * (1 - h))
def armour(p):
    """The arm, bare below, its silver plate with the moon's faces, and the thumb."""
    d = arm(p); f, t = fore(p); v = unit(WR - EL); s = (p - EL) @ v / np.linalg.norm(WR - EL); pad = ellipsoid(p, WR + [0, .02, .01], (.105, .105, .105)); th = limb(p, [WR, WR + [-.05, .12, .10], WR + [-.13, .20, .16]], (.060, .050, .040), 5)[0]; cap = ellipsoid(p, WR + [-.15, .215, .17], (.050, .048, .050)); X = unit(np.array([-.1, 0, 1.]) - (np.array([-.1, 0, 1.]) @ v) * v); f2 = unit(np.array([.8, -.4, 0])); bare = melt(melt(f, pad, .05), th, .03)
    on = np.maximum(.26 - s, s - .76) * 1.0; sh = np.maximum(np.abs(f - .014) - .016, on); rim = np.min([np.hypot(f - .026, (s - k) * 1.0) - .017 for k in (.26, .76)], 0); r = np.full(len(p), 9.); lit = np.zeros(len(p)); C = curve([EL, (1.36, 2.36, -.06), WR], 7)
    for i, k in enumerate((.33, .42, .51, .60, .69)): c = np.array([np.interp(k, np.linspace(0, 1, len(C)), C[:, j]) for j in range(3)]) + X * .11; q = p - c; y_, x_ = q @ v, q @ np.cross(v, X); e = np.hypot(x_, y_); w = (e < r) & (q @ X > -.06); r = np.where(w, e, r); lit = np.where(w, (np.hypot(x_ - (i - 2) * .030, y_) > .032) if i != 2 else 1., lit)
    disc = step(.040, .036, r)
    return [Shape(d, lambda k: furry(p[k], f2, FD, FC, FT), lambda k: .5 - .5 * hair(p[k], f2), FUR), Shape(bare, lambda k: hide(p[k], SKIN, .034), lambda k: creases(p[k], .034), (0, .55)), Shape(np.minimum(np.minimum(sh, rim), cap), lambda k: (lerp(beaten(p[k], SILVER, .024, .35), np.where((lit[k] > .5)[:, None], np.array([240, 236, 255.]), np.array([26, 20, 48.])), disc[k]), disc[k] * lit[k] * .75), lambda k: np.maximum(dents(p[k], .024) * .3 * (1 - disc[k]), (1 - step(.0, .005, np.abs(r[k] - .042)))), MS)]

# ---- wings, open
F1 = [WR, (1.86, 3.28, -.06), (2.20, 3.66, -.26), (2.42, 3.92, -.58)]; F2 = [WR, (2.00, 2.96, -.10), (2.42, 2.90, -.32), (2.76, 2.70, -.66)]; F3 = [WR, (1.96, 2.52, -.12), (2.28, 2.04, -.34), (2.48, 1.56, -.66)]; F4 = [WR, (1.66, 2.16, -.12), (1.72, 1.46, -.30), (1.76, .80, -.56)]; F5 = [WR, (1.20, 2.06, -.16), (.72, 1.60, -.16), (.42, .98, -.14)]
OUT = np.array([(0, .1, -1.), (.1, 0, -1.), (.1, 0, -1.), (.1, 0, -1.), (.0, 0, -1.)]); SHEET = V.Sheet([F1, F2, F3, F4, F5], OUT, .10, .17, sags=[1, 1, 1, .8])
SIGNS_R = (([(.30, .74), (.52, .56), (.70, .74), (.50, .90), (.52, .36)], [(4, 1), (1, 0), (0, 3), (3, 2), (2, 1)]), ([(1.16, .60), (1.34, .44), (1.58, .56), (1.52, .78), (1.80, .84), (1.30, .82)], [(0, 1), (1, 2), (2, 3), (3, 4), (3, 5), (5, 0)]),
           ([(2.20, .40), (2.36, .58), (2.24, .78), (2.60, .84), (2.80, .60)], [(0, 1), (1, 2), (2, 3), (3, 4), (4, 1)]), ([(3.16, .72), (3.36, .56), (3.58, .66), (3.80, .52), (3.50, .86)], [(0, 1), (1, 2), (2, 3), (2, 4)]))
class Full(V.Sky):
    """The same sky with the moon full, its seas on it."""
    def paint(s, p):
        c, g = V.Sky.paint(s, p)
        if s.full: o, X, Y, R = s.full; q = p - o; r = np.hypot(q @ X, q @ Y); m = 1 - step(R - .004, R, r); h = np.exp(-np.clip(r - R, 0, 9) / .07) * .45 * (1 - m); sea = step(.05, .45, bumps(p, 7.) + .5 * bumps(p, 15)); c = lerp(c, (190, 160, 255), h); c = lerp(c, np.array([244, 238, 250.]) * (1 - .34 * sea + .05 * speck(p, 40))[:, None], m); g = np.maximum(np.maximum(g, h), m * (.62 - .34 * sea))
        return c, g
NL = Full(SHEET, V.SIGNS, None, 3); _j = SHEET.tree.query(SHEET.on(np.array([1.50]), np.array([.34])))[1][0]; _X = unit(SHEET.Pv[_j]); NL.full = SHEET.P[_j], _X, np.cross(SHEET.N[_j], _X), .125
NR = V.Sky(SHEET, SIGNS_R, (1.44, .28, .110), 6)
def fingers(p): return V.fingers(p, (F1, F2, F3, F4), (.054, .040, .029, .021))
_O = (0, 1.24, -.20); TF = [[_O, (.30, .98, -.30), (.44, .66, -.46), (.44, .42, -.62)], [_O, (.18, .86, -.50), (.28, .50, -.76), (.30, .20, -.96)], [_O, (0, .84, -.56), (0, .46, -.88), (0, .14, -1.16)]]; TF = TF + [[tuple(np.array(q) * [-1, 1, 1]) for q in f] for f in TF[1::-1]]
TRAIN = V.Sheet(TF, (0, .55, -1.), .05, .16); NT = V.Sky(TRAIN, (([(1.3, .5), (1.6, .7), (2.0, .6), (2.4, .74), (2.7, .5)], [(0, 1), (1, 2), (2, 3), (3, 4)]),), None, 9)
def train(p): return V.skinned(TRAIN, NT)(p) + V.fingers(p, TF, (.055, .036, .026, .020))

# ---- the organ on its back
PIPES = [(i, 4.06 - (0, .10, .28, .52, .36, .66)[abs(i)], (.082, .074, .067, .060, .070, .055)[abs(i)]) for i in range(-5, 6)]; YB = 1.74; ZB = -.50
METAL = grain(.030, 14)
def pipes(p):
    d = np.full(len(p), 9.); w = np.zeros(len(p), int); h = np.zeros(len(p)); g = np.full(len(p), 9.); band = np.full(len(p), 9.); rr = np.ones(len(p)); an = np.zeros(len(p))
    for n, (i, top, R) in enumerate(PIPES):
        a = i * .052; ax = unit(np.array([np.sin(a), np.cos(a), -.07])); o = np.array([i * .132, YB, ZB]); q = p - o; y = q @ ax; X = unit(np.array([1., 0, 0]) - ax[0] * ax); Z = np.cross(X, ax); x, z = q @ X, q @ Z; r = np.hypot(x, z); H = (top - YB) / np.cos(a); M = .30 + .055 * (5 - abs(i)) * .8; foot = R * np.interp(y, [0, .06, M, M + .02], [.42, .45, 1., 1.]); wall = np.maximum(np.abs(r - R + .010) - .012, np.maximum(M - y, y - H)); cone = np.maximum(np.maximum(r - foot, -y), y - M - .01) * .97; e = np.minimum(wall, cone); W = R * .78; arch = M + .03 + .075 * np.sqrt(np.clip(1 - (x / W)**2, 0, 1)); cut = np.maximum(np.maximum(np.abs(x) - W, np.maximum(M + .012 - y, y - arch)), -z); e = np.maximum(e, -cut); lips = np.maximum(np.maximum(np.abs(x) - W * 1.08, np.abs(np.hypot(r - R - .004, y - M - .004)) - .012), -z - .0) ; lip2 = np.maximum(np.hypot(r - R - .004, y - arch - .004) - .009, np.maximum(np.abs(x) - W * 1.05, -z)); e = np.minimum(e, np.minimum(lips, lip2)); ring_ = np.min([np.hypot(r - R - .002, y - k) - .011 for k in (H - .012, H - .16, H - .40)], 0); e = np.minimum(e, ring_)
        k = e < d; d = np.where(k, e, d); w = np.where(k, n, w); h = np.where(k, H - y, h); an = np.where(k, np.arctan2(x, z), an); rr = np.where(k, r / R, rr); core = np.maximum(r - R * .80, np.maximum(M - .02 - y, y - (H - .10))); g = np.minimum(g, core)
    def tin(k):
        e, i = METAL.near(p[k]); c = beaten(p[k], SILVER * 1.03, .05, .18) * (.90 + .20 * rnd(i))[:, None] * (.92 + .12 * rnd(w[k], 5))[:, None]; en = (h[k] > .17) & (h[k] < .39); di = np.abs((an[k] / (2 * np.pi) * 8 + (h[k] - .17) / .22) % 1 - .5) + np.abs((an[k] / (2 * np.pi) * 8 - (h[k] - .17) / .22) % 1 - .5); pat = step(.46, .52, di); c = np.where(en[:, None], lerp(np.tile(np.array([74, 34, 128.]), (len(k), 1)) * (1 + .2 * bumps(p[k], 12))[:, None], c, pat), c); return c
    return [Shape(d, tin, lambda k: .25 * dents(p[k], .05), (.72, .24)), Shape(g, lambda k: (ramp(np.clip(.5 + .5 * bumps(p[k], 6), 0, 1), (120, 50, 230), (190, 110, 255), (232, 190, 255)), 1.15), None, (0, .4))]
def case(p):
    """What the pipes stand in: black wood with silver arches, held on by two straps."""
    q = p - [0, YB - .10, ZB]; q = np.c_[q[:, 0], q[:, 1] + .10 * (q[:, 0] / .8)**2, q[:, 2] + .16 * (q[:, 0] / .8)**2 * -1]; e = np.abs(q) - [.76, .155, .115]; d = np.linalg.norm(np.maximum(e + .03, 0), axis=1) + np.minimum((e + .03).max(1), 0) - .03; mold = np.min([np.maximum(np.maximum(np.abs(q[:, 1] - k) - .018, np.abs(q[:, 0]) - .785), np.abs(q[:, 2]) - .138) for k in (.135, -.135)], 0); u = ((q[:, 0] / .19 + .5) % 1 - .5) * .19; ar = np.hypot(np.where(q[:, 1] > .0, np.hypot(u, q[:, 1]) - .066, np.abs(u) - .066), np.abs(q[:, 2]) - .115) - .009; ar = np.maximum(ar, np.maximum(np.abs(q[:, 1]) - .115, np.abs(q[:, 0]) - .72)); m = fold(p); st = limb(m, [(.30, 1.70, -.40), (.36, 2.10, -.40), (.34, 2.46, -.16), (.30, 2.44, .22), (.22, 2.14, .42), (.0, 1.86, .44)], (.05,) * 6, 8)[0]; s = torso(p); strap = np.maximum(np.abs(s - .030) - .020, np.abs(st) * .9 - .0 - .012) ; hold = ellipsoid(p, (0, 1.80, -.34), (.30, .22, .16))
    wood = lambda k: ramp(np.clip(.45 + .40 * strands(p[k], np.array([1., 0, 0]), 26, 9, 1) + .25 * bumps(p[k], 4), 0, 1), (20, 13, 20), (44, 28, 38), (78, 52, 62))
    return [Shape(np.minimum(d, hold), wood, lambda k: np.clip(.5 - .5 * strands(p[k], np.array([1., 0, 0]), 26, 9, 1), 0, 1) * .5, (0, .42)), Shape(np.minimum(mold, ar), lambda k: beaten(p[k], SILVER, .024, .35), lambda k: dents(p[k], .024) * .3, MS), Shape(strap, lambda k: hide(p[k], (58, 34, 48), .03), None, (0, .5))]

# ---- the head, with the moon on its brow
H2 = np.array([0, 2.86, .54]); _c, _s = np.cos(.06), np.sin(.06); TILT = np.array([[1, 0, 0], [0, _c, -_s], [0, _s, _c]]); HEAD = Move(V.HO, np.eye(3), H2, TILT, 1.06)
MV, MW = onto(V.skull, [[0, .27, .17]]); min_, MM = frame(MV[0] + MW[0] * .035 + [0, .165, -.01], unit(np.array([0, .22, 1.])))
def moon(p):
    q0 = p - V.HO; q = min_(q0); x, y, z = q.T; R = .165; cres = np.maximum(np.hypot(x, y) - R, -(np.hypot(x, y - .070) - R * .80)); d = np.hypot(np.maximum(cres, 0), np.maximum(np.abs(z) - .018, 0)) + np.minimum(np.maximum(cres, np.abs(z) - .018), 0) - .008; m = fold(q0); s = V.skull(m); n = unit(np.array([0, .90, -.30])); h = m @ n - MV[0] @ n + .30 * m[:, 0]; band = np.maximum(np.abs(s - .010) - .016, np.abs(h) - .020); foot = ellipsoid(q0, MV[0] + MW[0] * .02, (.045, .040, .035)); st = ellipsoid(q0 , MV[0] + MW[0] * .045 + [0, .0, .01], (.030, .030, .022)); tips = np.linalg.norm(np.c_[np.abs(x) - .146, y - .078, z], axis=1) - .024
    return [Shape(np.minimum(np.minimum(np.minimum(d, band), foot), tips), lambda k: beaten(p[k], SILVER * 1.08, .022, .22), lambda k: dents(p[k], .022) * .3, MS), Shape(st, lambda k: (np.tile(np.array([186, 110, 255.]), (len(k), 1)), 1.1), None, (0, .06))]

# ---- crystals on its shoulders
def shoulder():
    g = np.random.default_rng(12); O = np.array([.42, 2.42, .02]); N = unit(np.array([.42, .86, -.10])); X = unit(np.cross(N, [0, 0, 1.])); Y = np.cross(N, X); B, D, R, L = [], [], [], []
    for r, n, l, w, off in ((0, 1, .46, .070, 0), (.09, 5, .36, .054, .3), (.17, 8, .23, .040, .1), (.235, 11, .13, .028, .5)):
        for i in range(n): a = 2 * np.pi * (i + off + g.uniform(-.25, .25)) / n; o = np.cos(a) * X + np.sin(a) * Y; B.append(O + o * r * .85 + N * (.02 - .10 * r)); D.append(N + o * (r * 3.2 + g.uniform(-.12, .12)) + g.normal(0, .05, 3)); R.append(w * g.uniform(.82, 1.15)); L.append(l * g.uniform(.74, 1.22))
    K = V.Crystals(B, D, R, L, 4); return O, N, K
SO, SN, SK = shoulder()
def geode(p):
    q = p - SO; h = q @ SN; r = np.linalg.norm(q - np.outer(h, SN), axis=1); a = np.arctan2(q[:, 0], q[:, 2]); R = .275 + .020 * np.sin(3 * a + 1) + .014 * np.sin(7 * a); b = np.hypot(r - R, (h + .03) * .85) - .062 - .013 * bumps(p, 7); bed_ = np.maximum(np.abs(h + .02 + .3 * r * r) - .045, r - R); k = np.clip(((r - R) + .010 * bumps(p, 8) + .062) / .124, 0, 1); agate = lambda m: np.where((k[m] > .66)[:, None], hide(p[m], (92, 82, 86), .03), ramp((k[m] * 4.4 + .06 * speck(p[m], 20)) % 1, (232, 226, 238), (150, 150, 182), (92, 80, 132), (214, 204, 226)))
    return [SK.shape(p), Shape(b, agate, lambda m: np.where(k[m] > .66, creases(p[m], .03), .3 * (1 - step(.0, .1, (k[m] * 4.4) % 1))), (0, .34)), Shape(bed_, lambda m: np.array([206, 190, 232.]) * (1 + .3 * speck(p[m], 40))[:, None], lambda m: .5 + .5 * speck(p[m], 46), (0, .2))]

def ruff():
    keep = lambda q: (q[:, 1] > 1.66 + .9 * np.abs(q[:, 0])) & (q[:, 2] > -.10) & (np.linalg.norm(fold(q - H2) * [1, 1, .9], axis=1) > .28) & (np.linalg.norm(fold(q) - SO, axis=1) > .27); lie = lambda q: np.stack([.7 * q[:, 0], -.80 + .5 * step(2.4, 2.75, q[:, 1]), .30 - 1.0 * step(2.3, 2.7, q[:, 1])], 1); return V.coat('ruff', torso, (-.8, 1.3, -.5), (.8, 3.1, .85), 15000, 7, .046, keep, lie, lambda q: .27 + .20 * step(1.8, 2.2, q[:, 1]), (.017, .027), (RD, RC, RT), bend, 32000, .40, .0092, .22)
def pelt():
    keep = lambda q: (q[:, 1] < 1.80 + .9 * np.abs(q[:, 0])) & (q[:, 1] > .52) & ((q[:, 2] > -.10) | (q[:, 1] < 1.5)); lie = lambda q: np.stack([.15 * q[:, 0], -1. + 0 * q[:, 0], -.10 + 0 * q[:, 0]], 1); return V.coat('pelt', flesh, (-.75, .45, -.45), (.75, 2.3, .65), 15000, 8, .048, keep, lie, lambda q: .23 + 0 * q[:, 0], (.014, .021), (FD, FC, FT), bend, 26000, .26)
def armfur():
    keep = lambda q: (np.linalg.norm(q - SO, axis=1) > .30) & (q[:, 0] > .40); v = unit(np.array([.8, -.45, -.15])); return V.coat('armfur', arm, (.2, 1.7, -.5), (1.35, 2.6, .35), 5000, 9, .048, keep, lambda q: np.tile(v, (len(q), 1)), lambda q: .21 + 0 * q[:, 0], (.014, .021), (FD, FC, FT), 'wing_l', 8000, .26)
BONES = Bones(dict(neck=(None, (0, 2.32, .14), .30), head=('neck', (0, 2.68, .32), .5), jaw=('head', tuple(HEAD.on(V.HO + V.JO)), .6), leg_fl=(None, tuple(SH), .16), leg_fr=(None, tuple(SH * [-1, 1, 1]), .16), leg_bl=(None, HIP[0], .22), leg_br=(None, (-HIP[0][0], *HIP[0][1:]), .22), wing_l=('leg_fl', tuple(SH), .38), wing_r=('leg_fr', tuple(SH * [-1, 1, 1]), .38)))
def sail(sky, name): return forge(name, V.skinned(SHEET, sky, .0105), (.2, .5, -1.), (3., 4.1, .2), .0112, 19000, 'wing_l', detail=1.15, wear=(0, .05))
def parts():
    W = [forge('fingers', fingers, (1.2, .6, -.9), (3., 4.1, .2), .0092, 8000, 'wing_l', soft=.004, detail=.85), forge('arm', armour, (.2, 1.7, -.4), (1.8, 3.3, .4), .0088, 10000, 'wing_l', soft=.004, detail=1.1, wear=(.1, .2)), armfur()]; G = forge('geode', geode, (0, 2.1, -.5), (1.1, 3.2, .5), .0084, 8000, 'body', soft=.003, detail=1., wear=(0, .05))
    return [forge('body', body, (-.8, 0, -.5), (.8, 2.9, .75), .0108, 24000, bend, soft=.005, detail=.85), pelt(), ruff()] + [carry(mon(k), HEAD, b, faces=f, detail=d) for k, b, f, d in (('head', 'head', 22000, 1.25), ('headfur', 'head', 10000, .85), ('jaw', 'jaw', 5000, 1.15))] + [carry(forge('moon', moon, (-.4, 2., .7), (.4, 2.7, 1.4), .0072, 5000, 'head', soft=.004, detail=1.2, wear=(.15, .2)), HEAD, 'head'), forge('pipes', pipes, (-1.4, 1.6, -1.), (1.4, 4.2, -.2), .0092, 23000, 'body', soft=.002, detail=1.05, wear=(.15, .2)), forge('case', case, (-.9, 1.4, -.85), (.9, 2.7, .7), .0092, 9000, 'body', soft=.004, detail=.95, wear=(.1, .2)), forge('train', train, (-.6, 0, -1.3), (.6, 1.4, 0), .0096, 9000, 'body', soft=.003, detail=1.), G, mirrored(G, 'geode_r', 'body'), sail(NL, 'sail'), mirrored(sail(NR, 'sail_'), 'sail_r', 'wing_r')] + W + [mirrored(q, q.name + '_r', 'wing_r') for q in W]
if __name__ == '__main__': run(parts, BONES, (), 3.9, faces=205000)
