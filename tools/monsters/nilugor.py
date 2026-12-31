"""
Nilugor, the toad that is older than the pond, for the pond is on its back: blue-green, warted, wet, patient. Lily pads lie
over it like roof tiles, one lotus stands open there with a pearl of deep water in it, buds and a leaf as broad as a parasol
rise on their stems behind its head. Some of its warts have begun to shine, as things do that live far down.
"""
from creature import *

DEEP, TEAL, SEA, PALE = np.array([10, 44, 66.]), np.array([18, 92, 112.]), np.array([62, 158, 150.]), np.array([214, 230, 200.])
PAD, PADL, PADR, PINK, ROSE, CREAM, GOLD, GLOW = np.array([44, 112, 58.]), np.array([146, 190, 92.]), np.array([142, 66, 66.]), np.array([240, 116, 158.]), np.array([196, 36, 104.]), np.array([255, 240, 228.]), np.array([246, 190, 70.]), np.array([110, 244, 255.])
WET = (0, .24)
# ---- the toad
def bulk(m):
    x, y, z = m.T; d = melt(ellipsoid(m, (0, .80, -.16), (.70, .60, .74)), ellipsoid(m, (0, 1.00, .54), (.60, .37, .50)), .16); d = melt(d, ellipsoid(m, (0, .66, .66), (.47, .34, .40)), .07); d = melt(d, ellipsoid(m, (.46, 1.14, .16), (.17, .13, .27)), .07); return melt(d, ellipsoid(m, (.345, 1.290, .640), (.205, .190, .215)), .06)
ARM = {1: [(.54, .72, .40), (.92, .52, .46), (.80, .13, .76)], -1: [(.54, .72, .40), (.92, .52, .40), (.84, .13, .62)]}
HIND = [(.46, .58, -.50), (1.02, .80, -.04), (.80, .24, -.62), (.90, .10, -.34)]
def fingers(q, angs, lens, r, tip, web):
    """Toes spread on the ground from the origin: long, round-ended, skin between them. Distance, and how near a toe's tip."""
    d = ellipsoid(q, (0, .045, .02), (.12, .060, .13)); w = np.full(len(q), 9.); far = np.full(len(q), 9.); E = []
    for a, L in zip(angs, lens):
        e = np.array([np.sin(a), 0, np.cos(a)]); t = limb(q, [np.array([0, .055, 0]), e * L * .5 + [0, .085, 0], e * L + [0, .040, 0]], (r * 1.25, r, r * .85), 4)[0]; b = np.linalg.norm((q - e * L - [0, .046, 0]) * [1, 1.15, 1], axis=1) - tip; d = melt(d, np.minimum(t, b), .014); far = np.minimum(far, b); E.append((a, L))
    if web:
        an = np.arctan2(q[:, 0], q[:, 2]); rr = np.hypot(q[:, 0], q[:, 2]); A = [a for a, _ in E]; mid = np.interp(an, A, np.array([L for _, L in E]) * .92); k = np.interp(an, np.sort(np.r_[A, (np.array(A[1:]) + A[:-1]) / 2]), np.array([1, .72] * (len(A) - 1) + [1])); w = np.maximum(np.maximum(rr - mid * k, np.abs(q[:, 1] - .030 - .05 * np.sin(np.pi * np.clip(rr / .4, 0, 1))) - .010), np.maximum(A[0] - an, an - A[-1]) * rr) * .8; d = melt(d, w, .012)
    return np.maximum(d, -q[:, 1]), far
def limbs(p):
    m = fold(p); r = p[:, 0] > 0; d = np.full(len(p), 9.); far = d.copy()
    for s, w in ((1, r), (-1, ~r)):
        if not w.any(): continue
        q = m[w]; a = limb(q, ARM[s], (.215, .150, .100), 8)[0]; h, _ = fingers((q - [ARM[s][2][0], 0, ARM[s][2][2]]), (-.75, -.15, .45, 1.10), (.24, .31, .31, .25), .042, .058, False); a = melt(a, h, .06)
        b = limb(q, HIND[:2], (.31, .235), 7)[0]; b = melt(b, limb(q, HIND[1:3], (.215, .125), 6)[0], .05); b = melt(b, limb(q, HIND[2:], (.120, .080), 4)[0], .04); g, f2 = fingers((q - [.90, 0, -.30]), (-.35, .02, .38, .78, 1.25), (.34, .46, .52, .44, .30), .038, .050, True); b = melt(b, g, .05); d[w] = np.minimum(a, b); far[w] = np.minimum(_, f2)
    return d, far
def flesh(p): return melt(bulk(fold(p)), limbs(p)[0], .09)
EC, ein, EM = seat(lambda m: bulk(m), (.385, 1.330, .790), (.50, .14, .86), .100); ER = .148
W1, W2 = grain(.125, 11), grain(.062, 12)
def mouthline(m): x, y, z = m.T; return y - (.935 - .16 * np.clip(x - .10, 0, 1)**1.5 + .015 * np.cos(x * 9)) - .10 * np.clip(.75 - z, 0, 1)
def warts(p, m):
    """How high the warts stand here, which one it is, and how near its middle."""
    x, y, z = p.T; up = step(.55, .95, y + .22 * np.clip(-z, 0, 1)) * step(1.12, .92, z); d1, i1 = W1.near(p); r1 = .030 + .026 * rnd(i1, 1); on = rnd(i1, 2) > .30; a = np.clip(1 - (d1 / r1)**2, 0, 1)**.7 * on; d2, i2 = W2.near(p); r2 = .015 + .009 * rnd(i2, 1); b = np.clip(1 - (d2 / r2)**2, 0, 1)**.7 * (rnd(i2, 2) > .35) * (d1 > r1 * 1.15); return up * (.030 * a + .010 * b), a * up, i1, b * up
def bodyskin(p):
    m = fold(p); x, y, z = p.T; ax = m[:, 0]; li, far = limbs(p); bl = bulk(m); d = melt(bl, li, .09); q = ein(m); le = np.linalg.norm(q, axis=1); lidz = np.abs(le - ER - .01) < .05; skin = step(.12, -.03, mouthline(m)) * step(.30, .50, z) * step(.64, .50, ax); h, a, i1, b = warts(p, m); bare = step(.02, .16, np.maximum(skin, step(.44, .30, y - .15 * np.clip(z, -1, 1)) * step(.72, .54, ax))); h, a, b = (v * (1 - bare) for v in (h, a, b)); near = step(.24, .33, le); d = d - h * near; mo = mouthline(m); front = step(.36, .48, z) ; lipd = np.maximum(np.abs(mo) - .008, .40 - z); d = -melt(-d, np.maximum(np.abs(mo) - .010 - .020 * step(.35, .0, np.abs(x)) * 0, .42 - z), .014); d = d - .020 * np.exp(-((mo - .045) / .035)**2) * front; nos = np.linalg.norm(m - NOS, axis=1) - .020; d = -melt(-d, nos, .012); d = -melt(-d, le - ER - .012, .012)
    belly = skin; belly = np.maximum(belly, step(.44, .30, y - .15 * np.clip(z, -1, 1)) * step(.66, .50, ax)); bars = step(.10, .45, np.sin(17 * (np.minimum(HL(m, 0), 1)) + 1.2 * bumps(p, 4))) * (li < bl + .02)
    def paint(k):
        u = .50 + .34 * bumps(p[k], 3.1) + .16 * speck(p[k], 9) - .22 * step(.9, .3, y[k]) ; c = ramp(np.clip(u, 0, 1), DEEP, TEAL * .9, TEAL * 1.25, SEA); c = lerp(c, DEEP * .9, .62 * bars[k]); c = lerp(c, SEA * 1.12, .60 * a[k] + .35 * b[k]); shine = step(.35, .9, a[k]) * (rnd(i1[k], 5) > .66); c = lerp(c, GLOW, .85 * shine)
        c = lerp(c, lerp(PALE * (.96 + .05 * bumps(p[k], 9))[:, None], np.array([120, 176, 168.]), .22 * step(.1, .9, speck(p[k], 11, 3) * .6 + bumps(p[k], 6) * .5)), belly[k]); c = lerp(c, PALE * .92, .8 * step(.012, -.02, far[k])); c = lerp(c, DEEP * .5, .8 * np.maximum(1 - step(.0, .012, np.abs(mo[k])) * 1., 0) * front[k]); c = lerp(c, DEEP * .4, 1 - step(0, .012, nos[k])); return c, .95 * shine
    return [Shape(d, paint, lambda k: np.maximum(.55 * creases(p[k], .06, 3) * (1 - .8 * belly[k]), .5 * (1 - step(.0, .4, a[k])) * (a[k] > 0) * (1 - belly[k])), WET), Shape(le - ER, iris(q, ER * 1.12, ((255, 232, 130), (250, 190, 52), (214, 124, 26), (96, 52, 20)), (1.55, .60), .32, (6, 10, 16), .95), None, (0, .05)), Shape(lids(q, ER, .080, .070, .20, .020, 3.4), lambda k: ramp(np.clip(.6 + .3 * bumps(p[k], 9), 0, 1), DEEP, TEAL * 1.1, SEA), None, WET)]
NOS = onto(bulk, [[.105, 1.16, 1.02]])[0][0]
def HL(m, _): return limb(m, HIND[:3], (.3, .23, .12), 6)[1]
def bend(p):
    x, y, z = p.T; ax = np.abs(x); li, _ = limbs(p); bl = bulk(fold(p)); k = step(-.06, .06, bl - li) * step(.52, .72, ax); o = {}; s = x > 0; f = z + .35 * (ax - .8) > .12 - .3 * step(.5, .1, y) * 0
    m = fold(p); arm = np.minimum(limb(m, ARM[1], (.21, .15, .10), 6)[0], limb(m, ARM[-1], (.21, .15, .10), 6)[0]); hind = np.minimum(limb(m, HIND, (.3, .23, .12, .08), 6)[0], np.linalg.norm(m - [.98, .05, .0], axis=1) - .22); f = arm < hind
    for n, a, b in (('leg_fl', s, f), ('leg_fr', ~s, f), ('leg_bl', s, ~f), ('leg_br', ~s, ~f)): o[n] = k * a * b
    o['head'] = step(.10, .50, z + .25 * (y - .9)) * (1 - k); return o

# ---- the pond on its back
BACK = lambda q: bulk(fold(q))
def lay(x, y, z): v, w = onto(BACK, [[x, y, z]]); return v[0], unit(w[0] * [1, 1, 1] + [0, .25, 0])
PADS = [(0, 1.5, .02, .25, .3), (.30, 1.4, -.10, .22, 1.9), (-.31, 1.4, -.12, .23, 4.4), (.10, 1.5, -.52, .27, 2.6), (-.26, 1.4, -.46, .25, 5.4), (.44, 1.2, -.42, .23, .9), (-.50, 1.2, -.38, .21, 3.4), (.24, 1.2, -.74, .22, 2.0), (-.12, 1.2, -.82, .24, 4.6), (.52, 1.0, -.10, .17, 1.2), (-.54, 1.0, -.06, .18, 3.9), (-.44, 1.0, -.68, .18, 5.0), (.46, .9, -.70, .17, 1.6), (.04, .9, -.92, .20, 3.0)]
PF = []
for n, (x, y, z, R, a) in enumerate(PADS): o, w = lay(x, y, z); PF.append((frame(o + w * (.030 + .010 * (n % 3)), w, (np.cos(a), .1, np.sin(a)))[0], R, n))
STEMS = [([(.16, 1.30, -.46), (.34, 1.78, -.66), (.30, 2.16, -.60)], .024), ([(-.20, 1.30, -.50), (-.42, 1.66, -.72), (-.48, 1.94, -.70)], .022), ([(-.02, 1.25, -.62), (-.10, 1.90, -.95), (.02, 2.46, -.84)], .030)]
PARA = frame((.02, 2.46, -.84), (.10, .93, .34), (1, 0, 0))[0]
def leafdisc(q, R, n, dish=.55, frill=.0):
    """A lily pad lying in its own axes: slit to the middle, veined, its rim turned up a little."""
    r = np.hypot(q[:, 0], q[:, 1]); a = np.arctan2(q[:, 1], q[:, 0]); w = 1 + .035 * np.sin(a * 5 + n) + frill * np.sin(a * 7 + n); z = q[:, 2] - dish * R * np.clip(r / R, 0, 1.2)**3 * .30 - frill * R * np.sin(a * 7 + n) * (r / R)**2; slit = r * np.cos(np.clip(np.abs(a), 0, 1.4)) * .0 + (.020 + .13 * r - np.abs(q[:, 1])) * (q[:, 0] > 0) - 9 * (q[:, 0] <= 0); d = np.maximum(np.maximum(r - R * w, slit), np.abs(z) - .0105) * .85; return d, r / R, a, z
def pond(p):
    D = [leafdisc(f(p), R, n) for f, R, n in PF]; d = np.stack([x[0] for x in D]); w = d.argmin(0); k_ = np.arange(len(p)); r, a, z = (np.stack([x[j] for x in D])[w, k_] for j in (1, 2, 3)); pd, pr, pa, pz = leafdisc(PARA(p), .50, 3, -.9, .045); big = pd < d[w, k_]; dd = np.minimum(d[w, k_], pd); r, a, z, w = (np.where(big, u, v) for u, v in ((pr, r), (pa, a), (pz, z), (20, w)))
    vein = np.abs(((a / (2 * np.pi) * 14) % 1) - .5) * 2 * np.pi / 14 * r; fork = np.abs(np.abs(((a / (2 * np.pi) * 14) % 1) - .5) * 2 * np.pi / 14 * r - .20 * np.clip(r - .55, 0, 1)); fv = np.minimum(vein, np.where(r > .55, fork, 9)); st = np.full(len(p), 9.); su = np.zeros(len(p))
    for L, R in STEMS: e, t = limb(p, L, (R * 1.2, R, R * .85), 8); f = e < st; st = np.where(f, e, st); su = np.where(f, t, su)
    def paint(k):
        g = rnd(w[k], 1); c = lerp(PAD * (.80 + .4 * g)[:, None], PADL, np.clip(.30 + .25 * bumps(p[k], 8) + .3 * r[k]**3, 0, 1)); c = lerp(c, PADL * 1.12, .75 * (1 - step(.008, .022, fv[k]))); c = lerp(c, PADR, np.maximum(step(.90, .98, r[k]) * .8, .75 * (z[k] < -.003))); return lerp(c, np.array([176, 160, 70.]), .5 * step(.45, .7, speck(p[k], 7, 4)) * step(.4, .8, r[k]))
    return [Shape(dd, paint, lambda k: .55 * (1 - step(.0, .016, fv[k])), (0, .34)), Shape(st, lambda k: ramp(np.clip(su[k] + .15 * speck(p[k], 30), 0, 1), PAD * .7, PAD * 1.1, PADL * .9), None, (0, .45))]
# ---- the lotus, the buds
LT, LN = lay(0, 1.55, -.22); LT = LT + LN * .06; LN = unit(LN + [0, .4, .35]); lin, LM = frame(LT, LN)
def bloom(o, M, k, rings, seed, shut=.75):
    """A lotus: rings of (how many petals, how long, how far they lie open 0..1.6, turned by). Petal strips."""
    g = np.random.default_rng(seed); C, S, H = [], [], []; t = np.linspace(0, 1, 12)
    for n, L, op, tw in rings:
        for i in range(n):
            a = i * 2 * np.pi / n + tw + g.normal(0, .04); L_ = L * g.uniform(.94, 1.06); th = np.clip(op + .25 - shut * t + g.normal(0, .05), .02 if shut < 1 else -1., 1.7); dl = L_ / 11; rad = np.r_[0, np.cumsum(np.sin(th[1:]) * dl)] + .035; up = np.r_[0, np.cumsum(np.cos(th[1:]) * dl)]; e = np.array([np.cos(a), np.sin(a), 0]); f = np.array([-np.sin(a), np.cos(a), 0]); c = rad[:, None] * e + up[:, None] * [0, 0, 1.]; C.append(o + k * c @ M.T); S.append(np.tile(f @ M.T, (12, 1))); H.append(k * L_ * .30 * np.interp(t, [0, .15, .45, .70, .88, 1.], [.42, .72, 1., .84, .46, .06]))
    return Strips(np.array(C), np.array(S), np.array(H), .0075)
FLOWER = bloom(LT, LM, 1.0, [(6, .30, .30, .2), (8, .40, .62, .5), (10, .46, .98, .1), (10, .44, 1.32, .4)], 5)
BUDS = [bloom(np.array(STEMS[0][0][-1]), frame((0, 0, 0), (-.10, .95, .25), (1, 0, 0))[1], 1., [(5, .27, .30, 0), (6, .29, .40, .5)], 8, 1.35), bloom(np.array(STEMS[1][0][-1]), frame((0, 0, 0), (-.30, .90, .20), (1, 0, 0))[1], .82, [(5, .27, .30, 0), (6, .29, .38, .5)], 9, 1.35)]
def petals(K):
    def f(p):
        d, t, v, i = K.at(p); ve = np.abs(((v * 5) % 1) - .5)
        def paint(k): c = ramp(np.clip(t[k] * 1.05 + .10 * bumps(p[k], 7), 0, 1), (255, 244, 206), CREAM, (255, 206, 216), PINK, ROSE); return c * (.93 + .12 * rnd(i[k], 3) - .06 * (1 - step(.05, .16, ve[k])))[:, None]
        return Shape(d, paint, lambda k: .20 * (1 - step(.04, .14, ve[k])), (0, .50))
    return f
PEARL = LT + LM @ [0, 0, .150]
def lotus(p):
    q = lin(p); r = np.hypot(q[:, 0], q[:, 1]); a = np.arctan2(q[:, 1], q[:, 0]); st = np.maximum(np.abs(r - .085 - .25 * q[:, 2]) - .010, np.maximum(-q[:, 2], q[:, 2] - .10 - .012 * np.sin(a * 23))); st = np.maximum(st, .006 - np.abs(((a / (2 * np.pi) * 30) % 1) - .5) * 2 * np.pi / 30 * r - .004); pe = np.linalg.norm(p - PEARL, axis=1) - .100
    return [petals(FLOWER)(p), Shape(st, lambda k: lerp(GOLD, (255, 240, 170), step(.07, .10, q[k, 2])), None, (0, .5)), Shape(pe, lambda k: (ramp(np.clip(.5 + .5 * bumps(p[k], 14), 0, 1), (60, 200, 240), GLOW, (226, 255, 255)), np.full(len(k), 1.)), None, (0, .04))]
def buds(p): a, b = petals(BUDS[0])(p), petals(BUDS[1])(p); return [a, b]
BONES = Bones(dict(head=(None, (0, .90, .10), .20), jaw=('head', (0, .85, .40), .0), leg_fl=(None, (.56, .70, .38), .45), leg_fr=(None, (-.56, .70, .38), .45), leg_bl=(None, (.48, .58, -.46), .32), leg_br=(None, (-.48, .58, -.46), .32), tail=(None, (0, 1.28, -.56), .30), tail_tip=('tail', (0, 1.85, -.85), .3)))
def sway(p): e = step(1.40, 1.70, p[:, 1]) * step(-.40, -.50, p[:, 2]); t = step(1.75, 2.2, p[:, 1]); return dict(tail=e * (1 - t), tail_tip=e * t)
def parts():
    return [forge('hide', bodyskin, (-1.5, 0, -1.1), (1.5, 1.6, 1.4), .0105, 62000, bend, detail=1.1, wear=(0, .10)), forge('pond', pond, (-.9, .8, -1.5), (.9, 2.8, .4), .0084, 26000, sway, soft=.004, detail=1., wear=(0, .08)), forge('lotus', lotus, (-.7, 1.2, -.9), (.7, 2.2, .6), .0076, 21000, 'body', soft=.004, detail=1.1, wear=(0, .05)), forge('buds', buds, (-.8, 1.8, -.95), (.6, 2.5, -.3), .0072, 7000, 'tail_tip', soft=.004, detail=1.1, wear=(0, .05))]
if __name__ == '__main__': run(parts, BONES, (), 2.6, faces=150000)
