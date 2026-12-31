"""
Velmeris, the light of a drowned ballroom: a great jellyfish that rose into the palace's silver chandelier and has worn it ever
since. Its bell glows from within, blue and lilac; six silver arms curl out over it, each with a candle whose flame burns blue
under water, ropes of pearls swung between them. Beneath the bell, as under the brim of a hat, a pale quiet face looks out, and
its frilled arms hang down like the train of a gown.
"""
from creature import *

INKB, ULTRA, AQUA, ICE, LILAC, PLUM = np.array([24, 28, 86.]), np.array([44, 78, 186.]), np.array([92, 186, 232.]), np.array([224, 244, 255.]), np.array([186, 160, 236.]), np.array([104, 58, 168.])
SILVER, PEARL, WAX, GLOW = np.array([204, 210, 222.]), np.array([246, 238, 232.]), np.array([250, 244, 226.]), np.array([120, 236, 255.])
JELLY, MS = (0, .20), (.62, .30)
BO = np.array([0, 2.12, -.08]); BU = unit(np.array([0, .95, -.30])); bin_, BM = frame(BO, BU)
def out(r, a, h): return BO + np.stack([r * np.cos(a), r * np.sin(a), h * np.ones(np.shape(a))], -1) @ BM.T
# ---- the bell
def bell(p):
    q = bin_(p); r = np.hypot(q[:, 0], q[:, 1]); h = q[:, 2]; an = np.arctan2(q[:, 1], q[:, 0]); s = an * 16 / (2 * np.pi); k = np.abs(s % 1 - .5) * 2; low = step(.25, -.25, h); o = ellipsoid(q, (0, 0, -.06), (1., 1., .82)) + .016 * (1 - k)**2 * low - .006 * low; i = ellipsoid(q, (0, 0, -.13), (.945, .945, .79)); lap = -.30 - .10 * np.sqrt(np.clip(1 - k**2, 0, 1)); d = np.maximum(np.maximum(o, -i), (lap - h) * .8); inner = -i > o - .004; w = (1 - k) * np.pi / 16 * r; pearl = np.min([np.linalg.norm(p - e, axis=1) for e in RIMP], 0) - .036
    def paint(j):
        t = np.clip((h[j] + .36) / 1.10, 0, 1); c = ramp(t, PLUM, ULTRA * 1.05, AQUA, (170, 220, 246), ICE); c = lerp(c, LILAC, .55 * step(.2, .7, bumps(p[j], 2.7)) * step(.9, .5, t)); can = step(.020, .008, w[j]) * step(.95, .80, t); sp, si = grain(.115, 6).near(p[j]); dot = step(.030, .018, sp) * (rnd(si, 1) > .45) * step(.25, .40, k[j]) * step(.92, .75, t) * step(.10, .22, t); c = lerp(c, GLOW, np.maximum(.85 * can, .8 * dot)); g = .22 + .26 * t + .5 * can + .4 * dot; ci = ramp(np.clip(.5 + .5 * bumps(p[j], 4) + .4 * (k[j] - .5), 0, 1), INKB, PLUM * .8, ULTRA * .8); return np.where(inner[j][:, None], ci, c), np.where(inner[j], .25, g)
    return [Shape(d, paint, lambda j: .5 * step(.030, .010, w[j]) * ~inner[j], JELLY), Shape(pearl, lambda j: PEARL * (.94 + .06 * bumps(p[j], 20))[:, None], None, (.05, .16))]
_a = (np.arange(16) + .5) * 2 * np.pi / 16; RIMP = out(.905 * np.ones(16), _a, -.375)
# ---- the chandelier it carries
ARMC = [(.44, .70), (.62, .74), (.84, .58), (1.06, .56), (1.17, .70), (1.17, .80)]; CURL = [(.78, .62), (.86, .76), (.98, .78), (1.00, .69), (.93, .67)]
def flat2(L, y=0.): return [np.array([a, y, b]) for a, b in L]
def crown(p):
    q = bin_(p); r = np.hypot(q[:, 0], q[:, 1]); h = q[:, 2]; an = np.arctan2(q[:, 1], q[:, 0]) - np.pi / 2; f = (an / (np.pi / 3) + .5) % 1 - .5; x = np.stack([r * np.cos(f * np.pi / 3), r * np.sin(f * np.pi / 3), h], 1); arm = limb(x, flat2(ARMC), (.040, .030, .030, .026, .024, .030), 7)[0]; cu = limb(x, flat2(CURL), (.022, .020, .016, .013, .018), 6)[0]; band = np.minimum(np.hypot(r - .445, h - .700) - .040, np.maximum(np.abs(r - .47) - .012, np.abs(h - .700) - .058)); rc = np.hypot(x[:, 0] - 1.17, x[:, 1]); y = h
    cup = spun(rc, y, [(0, .78), (.030, .78), (.034, .80), (.085, .845), (.100, .875), (.088, .880), (.050, .862), (.048, .90), (0, .90)]); wax = np.maximum(np.maximum(rc - .036 - .004 * np.sin(5 * np.arctan2(x[:, 1], x[:, 0] - 1.17) + y * 9), .86 - y), y - 1.05); drip = np.min([chain(x, np.array([[1.17 + .036 * np.cos(e), .036 * np.sin(e), 1.045], [1.17 + .040 * np.cos(e), .040 * np.sin(e), l]]), np.array([.010, .013]))[0] for e, l in ((.4, .97), (2.2, .93), (3.9, .99), (5.2, .95))], 0); wax = np.minimum(wax, drip)
    fl = np.hypot(rc, np.maximum(np.abs(y - 1.135) - .0, 0) * .0) - .034 * np.clip(np.sin(np.pi * np.clip((y - 1.055) / .19, 0, 1)**.62), 0, 1); fl = np.maximum(fl, np.abs(y - 1.150) - .095) * .7; fin = spun(r, h, [(0, .70), (.16, .70), (.20, .735), (.12, .775), (.060, .80), (.050, .86), (.095, .91), (.105, .95), (.070, 1.0), (.035, 1.03), (.030, 1.07), (.055, 1.10), (.050, 1.135), (0, 1.16)]) * .9; pl = PT.query(p)[0] - .0265
    leaf = np.abs(((an * 18 / (2 * np.pi)) % 1) - .5) * 2; metal = np.minimum(np.minimum(np.minimum(arm, cu), np.minimum(band, cup)), fin)
    return [Shape(metal, lambda j: beaten(p[j], SILVER, .030, .55), lambda j: np.maximum(dents(p[j], .03) * .3, .8 * step(.75, .95, leaf[j]) * (np.abs(r[j] - .47) < .04)), MS), Shape(wax, lambda j: (lerp(WAX, (160, 226, 246), step(1.0, 1.05, y[j]) * .5), .25 * step(.96, 1.05, y[j])), None, (0, .45)), Shape(fl, lambda j: (ramp(np.clip((y[j] - 1.055) / .19, 0, 1), (40, 110, 240), GLOW, (236, 255, 255)), np.full(len(j), 1.15)), None, (0, .6)), Shape(pl, lambda j: PEARL * (.94 + .06 * bumps(p[j], 20))[:, None], None, (.05, .16))]
def swags():
    P = []
    for i in range(6):
        a0 = i * np.pi / 3 + np.pi / 2
        for t in np.linspace(.05, .95, 15): a = a0 + t * np.pi / 3; r = 1.17 * np.cos(np.pi / 6) / np.cos((t - .5) * np.pi / 3); P.append(out(r, a, .80 - .30 * np.sin(np.pi * t)**.8))
        for t in np.linspace(.08, .92, 9): a = a0 + t * np.pi / 3; P.append(out(.50 + .055 * np.sin(np.pi * t), a, .66 - .13 * np.sin(np.pi * t)))
    return np.array(P)
from scipy.spatial import cKDTree
SW = swags(); PT = cKDTree(SW)
# ---- who looks out from under it
FO = np.array([0, 1.70, .20])
def skull(m): d = melt(ellipsoid(m, FO, (.235, .270, .235)), ellipsoid(m, FO + [0, -.17, .055], (.108, .150, .118)), .09); d = melt(d, limb(m, [FO + [0, .02, .225], FO + [0, -.10, .250]], (.020, .028), 3)[0], .05); d = -melt(-d, .0 + np.linalg.norm((m - FO - [.108, .010, .262]) * [1, 1.35, 1], axis=1) - .062, .05); return melt(d, limb(m, [FO + [0, -.18, .0], (0, 1.34, .02), (0, 1.12, -.04), (0, .84, -.06)], (.105, .085, .130, .060), 7)[0], .06)
EC, ein, EM = seat(skull, FO + [.100, .010, .20], (.30, .02, .95), .0)
def face(p):
    """The head, deep blue and half seen, and before it the porcelain mask of the last ball, silver-rimmed."""
    m = fold(p); d = skull(m); L = m - FO; x, y, z = L.T; w = .222 * (1 - .46 * step(-.06, -.31, y)**1.3); r = np.sqrt((x / w)**2 + (np.clip(y + .02, 0, 9) / .255)**2 + (np.clip(-.02 - y, 0, 9) / .300)**2); lip = limb(m, [FO + [0, -.172, .228], FO + [.046, -.180, .206]], (.012, .005), 3)[0]; lo = limb(m, [FO + [0, -.196, .222], FO + [.034, -.192, .206]], (.013, .006), 3)[0]; q = ein(m); a = q[:, 0]; b = q[:, 1] - .22 * a; alm = np.hypot(a / .068, b / (.030 * np.sqrt(np.clip(1 - (a / .075)**2, .05, 1)) + .004)); lid = np.exp(-((b - .032 + 3.6 * a * a) / .010)**2) * step(.085, .06, np.abs(a)); u = melt(d, np.minimum(lip, lo), .018) - .005 * lid + .010 * step(1.1, .8, alm); front = z > .02
    mask = np.maximum(np.abs(u - .020) - .009, (r - 1) * .20); mask = np.where(front, mask, np.maximum(mask, .05 - z)); rim = np.maximum(np.hypot((r - 1) * .20, d - .026) - .0125, -z); gem = ellipsoid(m, FO + [0, .200, .160], (.022, .034, .018)); e2, i2 = grain(.060, 3).at(p)
    def paint(k):
        c = lerp(np.array([246, 244, 240.]) * (1 + .02 * bumps(p[k], 7))[:, None], np.array([214, 196, 226.]), .55 * np.exp(-((x[k] - .135) / .05)**2 - ((y[k] + .11) / .05)**2)); c = lerp(c, np.array([196, 204, 226.]), .45 * step(.0016, .0004, e2[k])); brow = np.abs(b[k] - .078 + 2.4 * (a[k] - .01)**2) - .0095 * step(.10, -.02, np.abs(a[k] - .01)); c = lerp(c, ULTRA * .8, step(.004, -.001, brow) * step(.092, .080, np.abs(a[k]))); wing = np.abs(b[k] - .030 + 3.4 * a[k]**2) - .0085 * step(-.09, .06, a[k]); c = lerp(c, INKB, step(.003, -.001, wing) * step(.090, .078, np.abs(a[k]))); c = lerp(c, INKB, step(1.22, 1.05, alm[k])); c = lerp(c, np.array([70, 84, 190.]), step(.0312, .0286, np.minimum(lip, lo)[k])); tear = np.minimum(np.abs(x[k] - .098) * 1.7 + np.abs(y[k] + .085) - .030, .5) + 9 * (p[k, 0] < 0); c = lerp(c, np.array([92, 120, 214.]), step(.004, -.002, tear)); i = alm[k] < 1.0; cc = np.hypot(a[k] - .002, b[k]) / .030
        return np.where(i[:, None], ramp(np.clip(cc, 0, 1), (255, 255, 255), GLOW, (56, 120, 230), (30, 40, 130)), c), np.where(i, 1.05 * step(1.7, .6, cc), 0)
    def deep(k): fr = step(.012, .006, grain(.075, 8).near(p[k])[0]); return lerp(ramp(np.clip((p[k, 1] - .9) / 1., 0, 1), AQUA * .9, ULTRA, INKB * 1.5), GLOW, .8 * fr), .10 + .7 * fr
    return [Shape(d, deep, None, JELLY), Shape(mask, paint, None, (0, .16)), Shape(rim, lambda k: beaten(p[k], SILVER, .02, .4), lambda k: .5 * step(.2, .8, np.cos(np.arctan2(y[k], x[k]) * 40)), MS), Shape(gem, lambda k: (ramp(np.clip((p[k, 1] - FO[1] - .17) / .06, 0, 1), ULTRA, GLOW, ICE), np.full(len(k), .8)), None, (0, .05))]
# ---- the gown of frilled arms, the threads
def frilled(L, W, turns, seed, side, N=230):
    """A long soft ribbon along L with a frill gathered on both its edges: three strips."""
    c = curve(L, 14); u = np.linspace(0, 1, len(c)); t = np.linspace(0, 1, N); c = np.stack([np.interp(t, u, c[:, k]) for k in range(3)], 1); T = unit(np.gradient(c, axis=0)); S = unit(side - (T @ side)[:, None] * T); Q = np.cross(T, S); w = np.interp(t, np.linspace(0, 1, len(W)), W); g = np.random.default_rng(seed); ph = np.cumsum(1 + .35 * np.sin(np.linspace(0, 23, N) + g.uniform(0, 6))) / N * turns * 2 * np.pi; tw = .35 * np.sin(t * 7 + g.uniform(0, 6)); S, Q = S * np.cos(tw)[:, None] + Q * np.sin(tw)[:, None], Q * np.cos(tw)[:, None] - S * np.sin(tw)[:, None]; O = [(c, S, w)]
    for s in (1, -1): a = .80 * np.sin(ph + s); d = S * (s * np.cos(a))[:, None] + Q * np.sin(a)[:, None]; fw = w * .50 + .010; O.append((c + S * (s * w * .84)[:, None] + d * (fw * .88)[:, None], d, fw))
    return O
GOWN = {'leg_fl': [(.10, 1.34, .10), (.30, 1.10, .30), (.38, .74, .32), (.30, .40, .46), (.40, .08, .56)], 'leg_bl': [(.10, 1.30, -.08), (.36, 1.02, -.20), (.42, .62, -.40), (.34, .26, -.46), (.46, -.10, -.66)]}
def gown(n):
    s = 1 if n[-1] == 'l' else -1; g = 3 + 5 * ('b' in n) + (s < 0); L = np.array(GOWN[n[:-1] + 'l']) * [s, 1, 1] + np.random.default_rng(g).normal(0, .02, (5, 3)); K = Strips(*map(np.array, zip(*frilled(L, (.05, .13, .15, .11, .025), 6.5 + g % 3, g, unit(np.array([.8 * s, 0, -.6 if 'f' in n else .6]))))), .0075)
    def shapes(p):
        d, t, v, i = K.at(p, 16); fr = i > 0
        def paint(k): c = ramp(np.clip(.10 + .9 * t[k] + .10 * bumps(p[k], 6), 0, 1), ICE, (176, 214, 246), LILAC, PLUM * 1.25, ULTRA); c = lerp(c, ICE, .75 * step(.55, 1., v[k] * np.where(fr[k], 1, 0))); e = step(.80, .96, v[k]) * fr[k]; return lerp(c, GLOW, .8 * e), .20 + .75 * e
        return [Shape(d, paint, None, JELLY)]
    return shapes
def threads():
    g = np.random.default_rng(12); C, S, H, P = [], [], [], []; N = 60
    for i in range(16):
        a = _a[i]; o = out(.905, np.array([a]), -.40)[0]; away = unit((o - BO) * [1, 0, 1]); ln = g.uniform(1.25, 1.75) - .25 * (away[2] > .5); nx = out(.905, np.array([_a[(i + 1) % 16]]), -.40)[0]; front = min(o[2], nx[2]) > .2 and max(abs(o[0]), abs(nx[0])) < .78; L = [o] + [o + away * (.10 * ln * np.sin(j * 1.3 + i) * (j / 5)) + np.array([0, -ln * j / 5, 0]) + g.normal(0, .022 * ln, 3) for j in range(1, 6)]; L = [o + (nx - o) * f + np.array([0, -.17 * np.sin(np.pi * f), .0]) for f in np.linspace(0, 1, 6)] if front else L; c = curve(L, 14); u = np.linspace(0, 1, len(c)); t = np.linspace(0, 1, N); c = np.stack([np.interp(t, u, c[:, k]) for k in range(3)], 1); C.append(c); S.append(np.tile([.8, 0, .6], (N, 1))); H.append(np.linspace(.013, .007, N)); P += [c[int(N * f)] for f in ((.16, .22, .28, .46, .52, .74) if not front else (.12, .24, .37, .50, .63, .76))] + [c[-1] if not front else c[int(N * .88)]]
    return Strips(np.array(C), np.array(S), np.array(H), .0085), np.array(P)
TH, TP = threads(); TT = cKDTree(TP); TR = np.array([.022, .030, .022, .020, .027, .021, .034] * 16)
def drops(p):
    d, t, v, i = TH.at(p, 5); e, j = TT.query(p); last = (j % 7 == 6) & (TP[j, 1] < 1.2); return [Shape(d, lambda k: (ramp(t[k], LILAC, AQUA, GLOW), .25 + .5 * t[k]), None, JELLY), Shape(e - TR[j], lambda k: (np.where(last[k][:, None], GLOW, PEARL), np.where(last[k], 1., 0)), None, (.05, .16))]
BONES = Bones(dict(neck=(None, (0, 1.30, .0), .10), head=('neck', (0, 1.52, .06), .30), jaw=('head', (0, 1.55, .2), .0), leg_fl=(None, (.10, 1.30, .10), .30), leg_fr=(None, (-.10, 1.30, .10), .30), leg_bl=(None, (.10, 1.28, -.08), .30), leg_br=(None, (-.10, 1.28, -.08), .30), tail=(None, (0, 1.62, -.10), .10), tail_tip=('tail', (0, .95, -.10), .16)))
def hang(p): e = step(1.75, 1.35, p[:, 1]); t = step(1.15, .6, p[:, 1]); return dict(tail=e * (1 - t), tail_tip=e * t)
def parts():
    P = [forge('bell', bell, (-1.1, 1.4, -1.2), (1.1, 3.1, 1.1), .0110, 40000, 'body', soft=.004, detail=1., wear=(0, .06)), forge('crown', crown, (-1.35, 2., -1.6), (1.35, 3.4, 1.4), .0082, 34000, 'body', soft=.004, detail=1.1, wear=(.2, .2)), forge('face', face, (-.3, .75, -.2), (.3, 2.05, .6), .0070, 9000, lambda p: (lambda h: dict(head=h, neck=1 - h))(step(1.42, 1.58, p[:, 1])), soft=.004, detail=1.35, wear=(0, .04)), forge('threads', drops, (-1.4, 0, -1.4), (1.4, 1.95, 1.4), .0074, 24000, hang, soft=.003, detail=.7, wear=(0, .05))]
    for n in ('leg_fl', 'leg_fr', 'leg_bl', 'leg_br'): s = 1 if n[-1] == 'l' else -1; P.append(forge('gown_' + n[-2:], gown(n), (-1., -.4, -1.1), (1., 1.6, 1.), .0092, 13500, (lambda n: lambda p: {n: step(1.36, 1.05, p[:, 1])})(n), detail=.9, wear=(0, .06)))
    return P
if __name__ == '__main__': run(parts, BONES, (), 3.2, faces=170000)
