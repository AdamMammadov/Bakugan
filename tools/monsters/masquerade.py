"""
Masquerade Velmeris, Velmeris evolved: it has learned to walk. The bell of the jellyfish is its hat now, the silver chandelier still on it
with every candle burning, and under a ruff of gathered frills it has come out in full dress: a narrow bodice of deep-sea glass, a
skirt as wide as a second bell with the silver hoops worn outside, and two long frilled arms that hold up a mask each on a silver
stick, one that laughs and one that weeps. Which of the three faces is its own nobody has found out.
"""
from creature import *
V = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'velmeris.py'), 'jelly')
INKB, ULTRA, AQUA, ICE, LILAC, PLUM, SILVER, PEARL, GLOW, JELLY, MS = (getattr(V, k) for k in ('INKB', 'ULTRA', 'AQUA', 'ICE', 'LILAC', 'PLUM', 'SILVER', 'PEARL', 'GLOW', 'JELLY', 'MS')); GOLD = np.array([236, 196, 112.])
A = {}
def mon(name):
    if not A: P = V.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
FM = Move(V.FO, np.eye(3), (0, 2.76, .16), rot((1, 0, 0), .04), 1.0)
HAT = Move(V.BO, V.BM, (0, 3.08, .0), frame((0, 0, 0), unit(np.array([.06, .97, -.16])))[1], .70)
SK = Move(V.BO, V.BM, (0, 1.42, -.04), frame((0, 0, 0), (0, 1., 0))[1], np.array([1.16, 1.16, 1.10])); sin_ = lambda p: V.bin_(SK.back(p))
def facecut(p): q = FM.back(p); return 1.24 - q[:, 1]
# ---- the bodice, and the hoops over the skirt
BOD = [(0, 1.98, -.03), (0, 2.16, -.01), (0, 2.34, .01), (0, 2.50, .02)]; BR = (.300, .150, .200, .105)
def bodice(p):
    d, t = limb(p, BOD, BR, 9); x, y, z = p.T; a = np.arctan2(x, z); n = np.abs(((a * 12 / (2 * np.pi)) % 1) - .5) * 2; d = d - .007 * (1 - n**2); lace = np.minimum(np.abs(np.abs(x) - .020 - .11 * step(2.10, 2.36, y) - .10 * step(2.10, 1.98, y)), 9.) + 9 * (z < 0); cross_ = np.min([np.abs(y - 2.06 - .058 * i - s * .9 * x) for i in range(6) for s in (1, -1)], 0) + 9 * ((z < 0) | (np.abs(x) > .020 + .11 * step(2.10, 2.36, y) + .10 * step(2.10, 1.98, y))); bt = np.min([np.linalg.norm(p - np.array([0, 2.075 + .075 * i, 0]) - np.array([0, 0, np.interp(2.075 + .075 * i, [1.98, 2.16, 2.34, 2.5], [.27, .143, .213, .127])]), axis=1) for i in range(6)], 0) - .024
    def cloth(k): c = ramp(np.clip((y[k] - 1.95) / .55 + .12 * bumps(p[k], 5), 0, 1), PLUM * .9, INKB * 1.3, ULTRA * .9, AQUA * .8); fr = step(.012, .006, grain(.080, 8).near(p[k])[0]); c = lerp(c, SILVER, .9 * step(.011, .006, lace[k])); return lerp(c, GLOW, .85 * fr), .10 + .7 * fr
    return [Shape(d, cloth, lambda k: .5 * step(.80, .98, n[k]), (0, .30)), Shape(bt, lambda k: PEARL * (.94 + .06 * bumps(p[k], 20))[:, None], None, (.05, .16))]
def hoops(p):
    """The crinoline, worn on the outside: bent silver wire over the skirt, a pearl wherever two wires cross."""
    q = sin_(p); r = np.hypot(q[:, 0], q[:, 1]); h = q[:, 2]; an = np.arctan2(q[:, 1], q[:, 0]); o = ellipsoid(q, (0, 0, -.06), (1., 1., .82)); f = np.abs(((an * 8 / (2 * np.pi)) % 1) - .5) / 8 * 2 * np.pi; rad = np.hypot(np.maximum(o - .040, -9) * 1.0, (np.pi / 8 - np.abs(f - 0)) * r) - .0165; rad = np.maximum(rad, np.maximum(-.36 - h, h - .735)); H = np.full(len(p), 9.); pe = H.copy()
    for y0 in (.56, .22, -.14): R = np.sqrt(1 - ((y0 + .06) / .82)**2) + .036; H = np.minimum(H, np.hypot(r - R, h - y0) - .0175); pe = np.minimum(pe, np.sqrt(((np.pi / 8 - f) * R)**2 + (r - R - .012)**2 + (h - y0)**2) - .034)
    top = np.hypot(r - .34, h - .735) - .034; return [Shape(np.minimum(np.minimum(rad, H), top) * 1.1, lambda k: beaten(p[k], SILVER, .028, .5), lambda k: dents(p[k], .03) * .3, MS), Shape(pe * 1.1, lambda k: PEARL * (.94 + .06 * bumps(p[k], 20))[:, None], None, (.05, .16))]
# ---- ruff and frilled arms
def ribbon(L, W, turns, seed, side, N=230): return V.frilled(L, W, turns, seed, side, N)
def collar():
    N = 420; t = np.linspace(0, 2 * np.pi, N); O = []
    for j, (R, y, n, w) in enumerate(((.250, 2.545, 19, .150), (.300, 2.495, 22, .175))): e = np.stack([np.sin(t), 0 * t, np.cos(t)], 1); ph = n * t + j; b = .62 * np.sin(ph); d = e * np.cos(b)[:, None] + np.array([0, 1., 0]) * np.sin(b)[:, None]; O.append((e * (R - .12) + [0, y, .03] + d * w * .5, d, np.full(N, w)))
    return Strips(*map(np.array, zip(*O)), .0075)
RUFF = collar()
def ruff(p):
    d, t, v, i = RUFF.at(p, 24)
    def paint(k): c = ramp(np.clip(.45 + .55 * v[k], 0, 1), LILAC, ICE, ICE); e = step(.86, .97, v[k]); return lerp(c, GLOW, .8 * e), .14 + .7 * e
    return [Shape(d, paint, None, JELLY)]
ARMS = {1: [(.14, 2.38, .0), (.46, 2.36, .02), (.78, 2.12, .22), (1.06, 2.30, .56), (1.02, 2.52, .74)], -1: [(-.14, 2.38, .0), (-.48, 2.30, .0), (-.82, 1.92, .18), (-1.14, 1.96, .48), (-1.16, 2.16, .66)]}
def sleeve(s):
    K = Strips(*map(np.array, zip(*ribbon(ARMS[s], (.060, .115, .135, .085, .030), 7.5, 21 + s, unit(np.array([0, .75, .6]))))), .0075)
    def shapes(p):
        d, t, v, i = K.at(p, 16); fr = i > 0
        def paint(k): c = ramp(np.clip(.95 - .9 * t[k] + .10 * bumps(p[k], 6), 0, 1), ICE, (176, 214, 246), LILAC, PLUM * 1.25, ULTRA); c = lerp(c, ICE, .75 * step(.55, 1., v[k] * np.where(fr[k], 1, 0))); e = step(.80, .96, v[k]) * fr[k]; return lerp(c, GLOW, .8 * e), .18 + .75 * e
        core, tc = limb(p, ARMS[s], (.055, .050, .044, .038, .042), 9); return [Shape(d, paint, None, JELLY), Shape(core, lambda k: (ramp(np.clip(tc[k], 0, 1), ULTRA, AQUA, ICE), .15 + .3 * tc[k]), None, JELLY)]
    return shapes
# ---- the two masks on their sticks
STK = {1: unit(np.array([.10, .98, .10])), -1: unit(np.array([-.14, .97, .12]))}; HND = {s: np.array(ARMS[s][-1]) for s in (1, -1)}; MF = {s: frame(HND[s] + STK[s] * .56 + [0, 0, .03], unit(np.array([.22 * s, .02, 1.])), (1, 0, 0)) for s in (1, -1)}
def mask(s):
    """s = 1 laughs in gold and cream, s = -1 weeps in blue and silver."""
    def shapes(p):
        q = (p - HND[s] - STK[s] * .56 - [0, 0, .03]) @ MF[s][1]; q = MF[s][0](p); x, y, z = q.T; ax = np.abs(x); w = .205 * (1 - .34 * step(-.04, -.30, y)**1.3); r = np.sqrt((x / w)**2 + (np.clip(y, 0, 9) / .255)**2 + (np.clip(-y, 0, 9) / .285)**2); dome = z - .115 * np.sqrt(np.clip(1.06 - r**2, 0, 1.2)) + .030; ns = .042 * np.exp(-(x / .026)**2 - ((y + .035) / .062)**2) + .016 * np.exp(-((ax - .105) / .05)**2 - ((y + .02 - .05 * s) / .05)**2); f = dome - ns; em = ax - .092; ey = y - .055 - s * (.030 - 5.2 * em**2); eye = np.maximum(np.abs(ey) - .021, np.abs(em) - .058); my = y + .150 - s * (3.4 * x * x - .030); mo = np.maximum(np.abs(my) - .024 * np.clip(1 - (ax / .112)**2, 0, 1)**.5, ax - .108); hole = np.minimum(eye, mo); d = np.maximum(np.maximum(np.abs(f) - .012, (r - 1) * .19), -np.maximum(hole, -.05 - z)); d = d * .8; rim = np.hypot((r - 1) * .19, f) - .0135; h = (p - HND[s]) @ STK[s]; rr = np.linalg.norm(p - HND[s] - h[:, None] * STK[s], axis=1); st = np.maximum(rr - .0155 - .010 * step(.93, .99, np.abs(np.cos(h * 13))), np.maximum(-.20 - h, h - .32)); kn = np.linalg.norm(p - HND[s] + STK[s] * .22, axis=1) - .034; base, dark, acc = ((np.array([250, 240, 214.]), np.array([150, 40, 80.]), GOLD) if s > 0 else (np.array([206, 222, 246.]), INKB, ULTRA)); fr = grasp(p, HND[s], STK[s], .016, .017, 3, .036)
        def paint(k):
            back = f[k] < -.004; c = base * (1 + .02 * bumps(p[k], 9))[:, None]; c = lerp(c, (base + dark) / 2, .35 * np.exp(-((ax[k] - .125) / .04)**2 - ((y[k] + .055) / .04)**2)); c = lerp(c, dark, step(.020, .012, eye[k])); c = lerp(c, dark, step(.016, .009, mo[k])); half = x[k] * s > .0; di = ((np.floor(x[k] / .058 + y[k] / .075) + np.floor(x[k] / .058 - y[k] / .075)) % 2 == 0); c = lerp(c, acc, .85 * (half & di & (y[k] > .135))); br = np.abs(y[k] - .128 - s * (.024 - 5. * em[k]**2)) - .008; c = lerp(c, dark, step(.004, -.002, br) * step(.062, .055, np.abs(em[k])))
            if s < 0: c = lerp(c, GLOW, step(.003, -.003, np.hypot((x[k] - .096), np.where(y[k] > -.055, (y[k] + .055) * .45, y[k] + .055)) - .020))
            return np.where(back[:, None], dark * .8, c), (0. if s > 0 else 1.) * step(.003, -.003, np.hypot((x[k] - .096), np.where(y[k] > -.055, (y[k] + .055) * .45, y[k] + .055)) - .020) * (1. - back)
        return [Shape(d, paint, None, (0, .18)), Shape(np.minimum(np.minimum(rim, st), kn), lambda k: beaten(p[k], GOLD if s > 0 else SILVER, .022, .4), lambda k: dents(p[k], .022) * .3, MS), Shape(fr, lambda k: (np.tile(ICE, (len(k), 1)), .3), None, JELLY)]
    return shapes
# ---- ribbons from the sticks and the hat
def tails_():
    C, S, H = [], [], []; t = np.linspace(0, 1, 60)
    for s in (1, -1):
        for j in range(3): o = HND[s] + STK[s] * .30; L = [o, o + [(.05 + .05 * j) * s, -.10, .06 - .05 * j], o + [(.10 + .06 * j) * s, -.34 - .06 * j, .02 - .06 * j], o + [(.05 + .10 * j) * s, -.60 - .10 * j, .08 - .08 * j], o + [(.12 + .09 * j) * s, -.86 - .13 * j, .0 - .06 * j]]; c = curve(L, 14); u = np.linspace(0, 1, len(c)); c = np.stack([np.interp(t, u, c[:, k]) for k in range(3)], 1); C.append(c); S.append(np.stack([np.cos(t * 7 + j), .2 + 0 * t, np.sin(t * 7 + j)], 1)); H.append(np.interp(t, [0, .1, .9, 1], [.012, .030, .034, .012]))
    return Strips(np.array(C), np.array(S), np.array(H), .0065)
RB = tails_()
def ribbons(p):
    d, t, v, i = RB.at(p, 6); C = np.array([GOLD, (150, 40, 80), (250, 240, 214), ULTRA, SILVER, LILAC], float); return [Shape(d, lambda k: lerp(C[i[k]], C[i[k]] * .55, step(.62, .72, v[k]) * step(.92, .84, v[k])), None, (0, .4))]
GM = {n: Move((0, 0, 0), np.eye(3), (0, .10, 0), np.eye(3), (.98, .92, .98)) for n in V.GOWN}
BONES = Bones(dict(neck=(None, (0, 2.44, .02), .16), head=('neck', (0, 2.62, .06), .25), jaw=('head', (0, 2.6, .2), .0), leg_fl=(None, ARMS[1][0], .30), leg_fr=(None, ARMS[-1][0], .30), leg_bl=(None, (.16, 1.28, .0), .30), leg_br=(None, (-.16, 1.28, .0), .30), tail=(None, (0, 1.62, -.10), .10), tail_tip=('tail', (0, .95, -.10), .16)))
def parts():
    E = lambda p: dict(leg_fl=(p[:, 0] > 0) * 1., leg_fr=(p[:, 0] <= 0) * 1.)
    P = [carry(mon('bell'), SK, 'body', 'skirt', faces=26000, detail=.95), forge('hoops', hoops, (-1.3, .9, -1.3), (1.3, 2.4, 1.3), .0084, 14000, 'body', soft=.004, detail=1., wear=(.2, .2)), forge('bodice', bodice, (-.4, 1.7, -.4), (.4, 2.6, .4), .0068, 9000, 'body', soft=.004, detail=1.3, wear=(0, .08)), carry(mon('bell'), HAT, 'head', 'hat', faces=14000, detail=1.05), carry(mon('crown'), HAT, 'head', faces=27000, detail=1.15), carry(mon('face'), FM, 'head', faces=9000, cut=facecut, detail=1.35), forge('ruff', ruff, (-.6, 2.2, -.6), (.6, 2.8, .7), .0072, 13000, 'neck', soft=.003, detail=1., wear=(0, .05)), forge('ribbons', ribbons, (-1.8, 1.2, .2), (1.8, 2.9, 1.2), .0072, 7000, E, soft=.003, detail=.9, wear=(0, .05))]
    for s, n in ((1, 'l'), (-1, 'r')): P += [forge('sleeve_' + n, sleeve(s), (min(0, 1.6 * s), 1.6, -.4), (max(0, 1.6 * s), 2.8, 1.), .0086, 10000, 'leg_f' + n, detail=.9, wear=(0, .06)), forge('mask_' + n, mask(s), HND[s] - [.4, .4, .3], HND[s] + [.4, 1., .4], .0060, 7000, 'leg_f' + n, soft=.004, detail=1.3, wear=(0, .06))]
    for f in ('fl', 'fr', 'bl', 'br'): b = 'leg_b' + f[1]; m = GM['leg_' + f[0] + 'l']; P.append(carry(mon('gown_' + f), m, (lambda b: lambda p: {b: step(1.30, 1.0, p[:, 1])})(b), faces=9500))
    return P
if __name__ == '__main__': run(parts, BONES, (), 3.9, faces=182000)
