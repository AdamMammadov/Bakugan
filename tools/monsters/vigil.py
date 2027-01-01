"""
Vigil Fanarix, Fanarix evolved: the fox up on its hind legs in the coat of the lantern bearers, straw rope round its waist, fire
climbing up from the hem. It carries the whole festival on one bamboo pole, three tiers of paper lanterns under a paper flame, a
round fan in the other paw, and behind it stand nine tails like a wheel, a little live fire on the end of every one.
"""
from creature import *
F = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fanarix.py'), 'fox')
FD, FC, FT, CREAM, CD, INK, STRAW, BRASS, RED, PAPER, FUR, MB = (getattr(F, k) for k in ('FD', 'FC', 'FT', 'CREAM', 'CD', 'INK', 'STRAW', 'BRASS', 'RED', 'PAPER', 'FUR', 'MB'))
NAVY, NAVD, WHITE = np.array([32, 48, 108.]), np.array([14, 20, 50.]), np.array([250, 242, 222.]); BAMB, BAMD = np.array([206, 178, 96.]), np.array([128, 98, 44.])
A = {}
def mon(name):
    if not A: P = F.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
# ---- how it stands
TRUNK = [(0, 1.00, -.06), (0, 1.34, -.02), (0, 1.70, .02), (0, 1.94, .06), (0, 2.16, .12)]; TR = (.215, .185, .215, .135, .120)
LEG = {1: [(.13, 1.02, -.04), (.27, .72, .22), (.25, .34, -.14), (.26, .10, -.04)], -1: [(.13, 1.02, -.04), (.21, .68, .14), (.20, .33, -.24), (.21, .10, -.14)]}
ARM = {1: [(.20, 1.80, .02), (.46, 1.50, .02), (.62, 1.64, .40)], -1: [(-.20, 1.80, .02), (-.54, 1.42, .00), (-.775, 1.56, .437)]}
PA, PB = np.array([-.66, .02, .56]), np.array([-1.00, 3.66, .34]); PX = unit(PB - PA)                    # the pole
def pole_at(y): return PA + PX * ((y - PA[1]) / PX[1])
HR, HL = pole_at(1.56), np.array(ARM[1][2]) + [.02, .05, .05]; FX = unit(np.array([.20, .92, .10]))              # right hand on the pole, the left on the fan
def flesh(p):
    d = limb(p, TRUNK, TR, 9)[0]; q = fold(p); d = melt(d, ellipsoid(q, (.12, 1.06, -.05), (.13, .19, .16)), .08)
    for s in (1, -1):
        w = p[:, 0] * s > 0; e = np.full(len(p), 9.)
        if w.any(): e[w] = melt(limb(q[w], LEG[s], (.150, .115, .052, .046), 7)[0], paws(q[w], (LEG[s][3][0], 0, LEG[s][3][2] + .05), .078, .056, .115, 4, .3, .014)[0], .03)
        d = melt(d, e, .06); d = melt(d, limb(p, ARM[s], (.095, .072, .056), 8)[0], .05)
    d = melt(d, ellipsoid(p, HR + [.035, 0, -.055], (.070, .080, .060)), .03); d = melt(d, grasp(p, HR, PX, .034, .026, 4, .050), .012); d = melt(d, ellipsoid(p, HL + [-.02, -.02, -.050], (.066, .076, .056)), .03); return melt(d, grasp(p, HL, FX, .022, .025, 4, .048), .012)
def nails(p):
    d = np.full(len(p), 9.); q = fold(p)
    for s in (1, -1):
        w = p[:, 0] * s > 0
        if w.any(): d[w] = paws(q[w], (LEG[s][3][0], 0, LEG[s][3][2] + .05), .078, .056, .115, 4, .3, .014)[1]
    return d
def lie(p): x, y, z = p.T; return unit(np.stack([.25 * x, -np.ones(len(p)), -.25 - .3 * step(.6, .4, y)], 1))
def body(p):
    f = lie(p); d = flesh(p); x, y, z = p.T
    def paint(k):
        r = .05 * bumps(p[k], 7); hand = step(.36, .46, np.abs(x[k]) + .6 * np.maximum(z[k], 0) * (y[k] > 1.2)) * (y[k] > 1.2); cream = step(.0, .10, z[k] + r) * step(.16, .08, np.abs(x[k])) * step(1.2, 1.4, y[k]); c = furry(p[k], f[k], FD, FC, FT); c = lerp(c, furry(p[k], f[k], CD, CREAM * .94, CREAM), cream); return lerp(c, furry(p[k], f[k], INK * .5, INK, INK * 2.1), np.maximum(step(.60, .42, y[k] + r), hand))
    return [Shape(d - .0045 * strands(p, f, 15, 4, 6), paint, lambda k: np.clip(.40 - .5 * hair(p[k], f[k]), 0, 1), FUR), Shape(nails(p), INK * .7, None, (0, .35))]
def bend(p):
    x, y, z = p.T; low = step(1.04, .84, y); o = {}
    for n, s in (('leg_bl', 1), ('leg_br', -1)): o[n] = low * (x * s > 0)
    for n, s in (('leg_fl', 1), ('leg_fr', -1)): o[n] = step(.17, .30, x * s) * step(1.15, 1.3, y)
    o['neck'] = step(1.90, 2.08, y) * step(.20, .14, np.abs(x)); return o
# ---- the coat of the lantern bearers
WAIST = 1.22
def flame_(u, v, w, i=0.):
    """A tongue of fire standing on v = 0, one high: negative inside; and the paler one inside it."""
    b = u - .16 * w * np.sin(v * 5 + i) ; a = np.abs(b) - w * np.clip(np.sin(np.pi * np.clip(v, 0, 1)**.55), 0, 1); a = np.where((v > -.4) & (v < 1), a, .1); c = np.abs(b) - .52 * w * np.clip(np.sin(np.pi * np.clip(v * 1.45, 0, 1)**.6), 0, 1); return a, np.where((v > -.4) & (v < .69), c, .1)
def coat(p):
    x, y, z = p.T; a = np.arctan2(x, z + .02); fold_ = np.sin(a * 9 + .8 * np.sin(a * 3)); lap = 1 + .06 * fold_ * step(1.16, .92, y); core = limb(p * np.stack([1 / lap, np.ones(len(p)), 1 / lap], 1), [(0, 1.93, .04), (0, 1.76, .02), (0, 1.50, .00), (0, WAIST, -.03), (0, 1.02, -.04), (0, .80, -.05)], (.150, .262, .250, .235, .315, .375), 6)[0]
    slit = np.where(z > 0, .012 + .150 * step(1.40, 1.92, y) + .150 * step(1.14, .82, y) - np.abs(x), -9.); d = np.maximum(np.maximum(np.abs(core) - .013, .80 + .02 * np.cos(a * 4) - y), np.maximum(y - 1.955, slit)); sl = np.full(len(p), 9.); end = sl.copy(); sa = sl.copy(); run_ = sl.copy()
    for s in (1, -1):
        S0, E0, H0 = (np.array(v) for v in ARM[s]); w = E0 + (H0 - E0) * .52; e, t = limb(p, [S0 - [.05 * s, 0, 0], E0 + [0, -.02, 0], w + [0, -.045, 0]], (.110, .150, .205), 7); D = unit(H0 - E0); cut = (p - w) @ D; wv = np.maximum(np.abs(e) - .013, cut - .012 * np.sin(8 * np.arctan2(p[:, 1] - w[1], p[:, 0] - w[0]))); wv = np.maximum(wv, -(core + .004)); m = wv < sl; sl = np.where(m, wv, sl); end = np.where(m, -cut, end)
    shell = np.minimum(d, sl); sleeve = sl < d; lapel = np.where(z > 0, np.abs(x) - (.012 + .150 * step(1.40, 1.92, y) + .150 * step(1.14, .82, y)), 9.); neck_ = np.minimum(lapel, 1.955 - y)
    def cloth(k):
        n = 13; u = a[k] / (2 * np.pi) * n; i = np.floor(u); f = u - i - .5; v = (y[k] - .81) / (.26 + .09 * rnd(i, 3)); fl, inn = flame_(f, v, .40, i); wv = .5 + .5 * np.sin(p[k] @ np.array([210., 40., 160.])); wf = .5 + .5 * np.sin(y[k] * 330); c = NAVY * (.84 + .12 * wv * wf + .10 * bumps(p[k], 5) - .16 * step(-.2, -.95, fold_[k]) * step(1.2, 1., y[k]))[:, None]; hem = ~sleeve[k]
        c = lerp(c, lerp(np.tile(RED, (len(k), 1)), (244, 108, 34), np.clip(v * 1.1, 0, 1)), step(.03, -.03, fl) * hem); c = lerp(c, lerp(np.tile((255, 224, 130), (len(k), 1)), (255, 176, 66), np.clip(v * 1.6, 0, 1)), step(.03, -.03, inn) * hem); c = lerp(c, RED * .9, step(.050, .044, y[k] - .80) * hem)
        # the mark of its street on the back: a white ring with a flame in it
        r = np.hypot(x[k], y[k] - 1.60); back = (z[k] < -.05) & hem; b1, b2 = flame_(x[k] / .11, (y[k] - 1.51) / .20, .46, .6); c = lerp(c, WHITE, (np.abs(r - .148) < .016) * back); c = lerp(c, WHITE, step(.03, -.03, b1) * back * (b2 > 0)); c = lerp(c, WHITE * .97, step(.052, .046, neck_[k]) * hem * (step(.8, .86, y[k]))); se = sleeve[k]; c = lerp(c, WHITE * .96, se * step(.075, .069, end[k])); c = lerp(c, RED, se * (np.abs(end[k] - .100) < .012)); return c
    return [Shape(shell * .8, cloth, lambda k: .5 * step(-.35, -.95, fold_[k]) * step(1.2, 1., y[k]) * ~sleeve[k], (0, .82))]
def coatbend(p):
    x, y, z = p.T; o = {}
    for n, s in (('leg_fl', 1), ('leg_fr', -1)): o[n] = step(.20, .33, x * s) * step(1.22, 1.40, y)
    return o
def belt(p):
    t = np.linspace(0, 2 * np.pi, 72); C = np.stack([.268 * np.sin(t), WAIST + .012 * np.cos(t), -.03 + .268 * np.cos(t)], 1); d, tw = rope(p, C, .044, 96); bow = np.full(len(p), 9.); kn = np.array([0, WAIST + .005, .275]); hs = bow.copy()
    d2, t2 = rope(p, curve([kn, kn + [.10, .07, .05], kn + [.15, -.02, .06], kn + [.03, -.03, .05], kn + [-.10, .07, .05], kn + [-.15, -.02, .06], kn + [-.01, -.01, .04]], 7), .026, 60); d = np.where(d2 < d, d2, d); tw = np.where(d2 <= d, t2, tw)
    for s in (1, -1): A0 = kn + [.05 * s, -.03, .045]; B0 = A0 + [.05 * s, -.26, .035]; e = B0 - A0; u = np.clip(((p - A0) @ e) / (e @ e), 0, 1); w = p - A0 - u[:, None] * e; an = np.arctan2(w[:, 0], w[:, 2]); hs = np.minimum(hs, np.linalg.norm(w, axis=1) - np.interp(u, [0, .15, .25, .35, 1], [.018, .028, .017, .024, .040]) - .003 * np.sin(an * 12))
    q = p - kn - [0, -.115, .050]; r = np.linalg.norm(q, axis=1); bell = np.abs(r - .062) - .008; bell = -melt(-bell, np.maximum(np.abs(q[:, 0]) - .007, q[:, 1] + .006), .004); band = np.hypot(np.hypot(q[:, 0], q[:, 2]) - .065, q[:, 1] - .010) - .008; h = strands(p, np.tile([0, -1., .1], (len(p), 1)), 60, 8)
    return [Shape(d, lambda k: STRAW * (.82 + .20 * tw[k] + .16 * speck(p[k], 46))[:, None], lambda k: np.clip(.2 - .8 * tw[k] + .3 * speck(p[k], 60), 0, 1), (0, .82)), Shape(hs * .9, lambda k: STRAW * (.86 + .24 * h[k])[:, None], lambda k: np.clip(.5 - .6 * h[k], 0, 1), (0, .85)), Shape(np.minimum(bell, band), lambda k: beaten(p[k], BRASS, .022, .25), lambda k: dents(p[k], .022) * .25, MB)]
# ---- the pole, its tiers of lanterns and the paper flame on top
TIERS = [(2.50, .56, 4), (2.96, .42, 3), (3.36, .24, 2)]; TX = unit(np.cross(PX, [0, 0, 1.])); TX = -TX if TX[0] < 0 else TX
BOW = .34                                                             # the cross-canes hang like a bow under their load
HANG = [(pole_at(y) + TX * (L * .92 * (2 * i / (n - 1) - 1)) - PX * (BOW * (L * .92 * (2 * i / (n - 1) - 1))**2) + [0, -.02, .055], .62) for y, L, n in TIERS for i in range(n)]
def bamboo(p):
    q = p - PA; h = q @ PX; r = np.linalg.norm(q - h[:, None] * PX, axis=1); L = np.linalg.norm(PB - PA); nd = np.abs((h / .34) % 1 - .5) * 2; ring = step(.93, .99, nd); d = np.maximum(r - .031 - .006 * ring + .004 * step(.90, .86, nd) * step(.80, .88, nd), np.abs(h - L / 2) - L / 2); s = h / .34; kn = np.full(len(p), 9.)
    for y, l, n in TIERS: c = pole_at(y) + [0, 0, .045]; e = p - c; t = e @ TX; b = np.maximum(np.linalg.norm(e - t[:, None] * TX + (BOW * np.clip(t, -l, l)**2)[:, None] * PX, axis=1) - .0175 - .003 * step(.9, .98, np.abs((t / .16) % 1 - .5) * 2), np.abs(t) - l); d = np.minimum(d, b); g = pole_at(y); kq = p - g - [0, 0, .020]; kn = np.minimum(kn, np.maximum(np.maximum(np.hypot(kq @ PX * 1.0, kq @ TX) - .052, np.abs(kq[:, 2]) - .062), -9) - .004 * np.sin(kq @ PX * 260))
    return [Shape(d, lambda k: lerp(ramp(np.clip(.55 + .30 * bumps(p[k], 4) + .22 * strands(p[k], np.tile(PX, (len(k), 1)), 40, 7), 0, 1), BAMD, BAMB, BAMB * 1.12), BAMD * .8, .7 * ring[k]), lambda k: .6 * step(.86, .92, nd[k]) * step(.99, .93, nd[k]), (0, .42)), Shape(kn * .8, lambda k: STRAW * (.8 + .2 * np.sin(p[k] @ PX * 260))[:, None], lambda k: .5 * (np.sin(p[k] @ PX * 260) < -.4), (0, .85))]
def lanterns(p):
    O = np.array([o for o, s in HANG]); SZ = .62; w = cKDTree(O + [0, -.17, 0]).query(p)[1]; q = (p - O[w]) / SZ; r = np.hypot(q[:, 0], q[:, 2]); y = q[:, 1]; a = np.arctan2(q[:, 0], q[:, 2]) + .4 * np.sin(w * 2.1); rib = np.abs(((y + .13) / .0315) % 1 - .5) * 2; on = step(-.125, -.140, y) * step(-.395, -.380, y); b = spun(r, y, F.LAMP) * .9 - .0050 * (1 - rib**2) * on; cap = np.abs(y + .26) > .131; cd = np.maximum(r - .012, np.abs(y + .035) - .085); ts = np.maximum(r - np.interp(-y, [.42, .435, .455, .47, .56, .60], [.012, .024, .013, .024, .034, .032]), np.abs(y + .51) - .090) * .85; A_ = (a + np.pi / 2) % np.pi - np.pi / 2; fire, inner = flame_(A_ * .13 / .045, (y + .345) / .17, .95, w * 1.)
    def paper(k): c = lerp(PAPER * (.96 + .06 * speck(p[k], 40))[:, None], (255, 232, 170), np.clip(1 - np.abs(y[k] + .28) / .12, 0, 1) * .8); red = step(.06, -.06, fire[k]) * (inner[k] > 0); c = lerp(c, RED * .95, red); c = lerp(c, INK, cap[k]); return c, np.where(cap[k], 0, .95 * (1 - .55 * red) * (.70 + .30 * rib[k]))
    return [Shape(b * SZ, paper, lambda k: np.where(cap[k], 0, .5 * step(.80, 1., rib[k])), (0, .55)), Shape(cd * SZ, INK, None, (0, .7)), Shape(ts * SZ, lambda k: lerp(RED * (.9 + .2 * np.sin(a[k] * 9))[:, None], BRASS, (y[k] > -.468) * 1.), lambda k: np.clip(-np.sin(a[k] * 9), 0, 1) * (y[k] < -.47), (0, .7))]
FI = PB + [0, .02, 0]
def finial(p):
    """The paper flame that crowns the pole: four folded sheets of red and gold paper round a small light."""
    q = p - FI; x, y, z = q.T; v = y / .40; d = np.full(len(p), 9.); sh = np.zeros(len(p))
    for i in range(4): c, s = np.cos(i * np.pi / 4), np.sin(i * np.pi / 4); u, w = c * x + s * z, c * z - s * x; e = np.maximum(np.abs(u - .022 * np.sin(v * 6 + i)) - .125 * np.clip(np.sin(np.pi * np.clip(v, 0, 1)**.60), 0, 1), np.maximum(np.abs(w) - .009, np.maximum(-y, y - .40))) * .7; m = e < d; d = np.where(m, e, d); sh = np.where(m, i, sh)
    r = np.hypot(x, z); return [Shape(d, lambda k: (lerp(ramp(np.clip(v[k] * 1.05 + .10 * (sh[k] % 2) - .5 * r[k], 0, 1), (255, 236, 150), (255, 168, 54), RED, RED * .9), (255, 240, 190), .0 * v[k]), .9 * step(.75, .0, v[k])), None, (0, .6)), Shape(np.maximum(np.hypot(r, (y + .01) * .8) - .062, -.06 - y) , BRASS, None, MB)]
# ---- the round fan in the other hand
FO = HL + FX * .44; FN = unit(np.array([.10, -.12, 1.])); fin, FM = frame(FO, FN, np.cross(FX, FN))
def fan(p):
    q = fin(p); x, y, z = q.T; sg = 1 if (FM[:, 1] @ FX) > 0 else -1; y = y * sg; r = np.hypot(x, y); a = np.arctan2(x, y); rays = np.cos(a * 34); leaf = np.maximum(r - .285 + .012 * np.abs(np.sin(a * 6)), np.abs(z + .10 * x * x / .3 - .0018 * rays) - .007); rim = np.hypot(r - .283 + .012 * np.abs(np.sin(a * 6)), z + .10 * x * x / .3) - .0105; h = p - HL; t = h @ FX; stick = np.maximum(np.linalg.norm(h - t[:, None] * FX, axis=1) - .0205, np.abs(t - .05) - .26); f1, f2 = flame_(x / .20, (y + .20) / .40, .62, .4)
    def paper(k): c = lerp(PAPER * [1., 1.03, 1.12] * (.95 + .05 * rays[k] + .04 * speck(p[k], 40))[:, None], RED * .96, step(.03, -.03, f1[k]) * (f2[k] > 0)); return lerp(c, NAVY, step(.232, .240, r[k]) * step(.262, .254, r[k]))
    return [Shape(leaf * .9, paper, lambda k: .30 * step(-.6, -1., rays[k]), (0, .7)), Shape(np.minimum(rim, stick), lambda k: lerp(BAMB * (.9 + .15 * speck(p[k], 30))[:, None], INK * 1.2, 0 * k), None, (0, .4))]
# ---- the wheel of tails
def tline(i):
    a = (i - 4) * .38; s, c = np.sin(a), np.cos(a); b = .10 * (i % 2); return [(0, 1.02, -.18), (.10 * s, 1.06 + .05 * c, -.44), (.42 * s, 1.16 + .36 * c, -.74 - b), (.90 * s, 1.24 + .84 * c, -.80 - b), (1.30 * s, 1.26 + 1.26 * c, -.66 - b), (1.52 * s, 1.24 + 1.50 * c, -.40 - b)]
TTR = (.050, .075, .118, .142, .112, .030); TT = [Tube(tline(i), TTR, [(0, 1, .2)] * 2 + [(0, .3, 1)] * 4, 9) for i in range(9)]
def shade(t, f, q): c = furry(q, f, FD, FC, FT); c = lerp(c, furry(q, f, INK * .8, FD * .8, FC * .6), step(.50, .66, t) * step(.84, .74, t) * .9); return lerp(c, furry(q, f, CD, CREAM * .96, CREAM), step(.74, .82, t))
def tails():
    g = np.random.default_rng(8); Q, W, U, L, H, A_ = [], [], [], [], [], []
    for T in TT: n = 270; t = g.uniform(.12, .97, n); a = g.uniform(-np.pi, np.pi, n); q, u, w = T.on(t, a, -.012); Q.append(q); U.append(u); W.append(w + u * .10); L.append(np.interp(t, [0, .3, .7, 1], [.16, .26, .30, .20]) * g.uniform(.75, 1.2, n)); H.append(np.interp(t, [0, .3, .7, 1], [.018, .030, .032, .019])); A_.append(t)
    A_ = np.concatenate(A_); K = Locks(np.concatenate(Q), np.concatenate(W), np.concatenate(L), np.concatenate(H), .28, np.concatenate(U), 8)
    def shapes(p):
        R = [T.at(p) for T in TT]; D = np.stack([b[0] for b in R]); w = D.argmin(0); i = np.arange(len(p)); d, t = D[w, i], np.stack([b[1] for b in R])[w, i]; f = np.stack([T.T[T.tree.query(p)[1]] for T in TT])[w, i]; dl, tl, j = K.at(p); fl = K.way[j]; tt = np.clip(A_[j] + .10 * tl, 0, 1)
        return [Shape(d, lambda k: shade(t[k], f[k], p[k]) * .8, lambda k: np.clip(.5 - .5 * hair(p[k], f[k]), 0, 1), FUR), Shape(dl, lambda k: shade(tt[k] + .02 * (rnd(j[k]) - .5), fl[k], p[k]) * (.76 + .30 * tl[k] + .16 * (rnd(j[k], 2) - .5))[:, None], lambda k: np.clip(.5 - .5 * hair(p[k], fl[k]), 0, 1), FUR)]
    return forge('tails', shapes, (-1.9, .6, -1.3), (1.9, 3.2, -.0), .0128, 56000, wag, detail=.75, wear=(0, .05))
def wag(p): e = step(.75, 1.15, np.hypot(p[:, 0], p[:, 1] - 1.2)); s = step(-.10, -.30, p[:, 2]); return dict(tail=s * (1 - e), tail_tip=s * e)
FIRE = [('tail_tip', np.array(tline(i)[-1]) + [0, -.02, 0], .26, .17) for i in range(9)]
HM = Move(F.HO, np.eye(3), (0, 2.33, .22), rot((1, 0, 0), .10), 1.16)
BONES = Bones(dict(neck=(None, (0, 1.96, .06), .30), head=('neck', (0, 2.20, .14), .4), jaw=('head', (0, 2.24, .4), .0), leg_fl=(None, ARM[1][0], .30), leg_fr=(None, ARM[-1][0], .30), leg_bl=(None, LEG[1][0], .40), leg_br=(None, (-.13, 1.02, -.04), .40), tail=(None, (0, 1.02, -.18), .35), tail_tip=('tail', (0, 1.9, -.8), .35)))
def parts():
    ruff = lambda q: (q[:, 1] > 1.80) & (q[:, 1] < 2.18) & (np.abs(q[:, 0]) < .20) & (q[:, 2] > -.10); way = lambda q, w: np.stack([.40 * np.sign(q[:, 0]) * (np.abs(q[:, 0]) > .04), -.95 + 0 * q[:, 0], .10 + 0 * q[:, 0]], 1) + w * .30; nape = lambda q: (q[:, 1] > 1.84) & (q[:, 1] < 2.24) & (np.abs(q[:, 0]) < .22) & (q[:, 2] < .06)
    return [forge('hide', body, (-.75, 0, -.5), (.85, 2.3, .8), .0100, 22000, bend, detail=.85, wear=(0, .05)), carry(mon('head'), HM, 'head', faces=15000, detail=1.35), carry(mon('cheeks'), HM, 'head', faces=5000), tufts('ruff', flesh, ruff, way, lambda q: .21 + 0 * q[:, 0], (.020, .030), 6000, 14, ((-.3, 1.7, -.2), (.3, 2.3, .4)), .036, ((-.6, 1.4, -.4), (.6, 2.45, .7)), 11000, 'neck', (CD, CREAM, np.array([255, 252, 240.])), .0090), tufts('nape', flesh, nape, lambda q, w: np.stack([.2 * q[:, 0], -.9 + 0 * q[:, 0], -.5 + 0 * q[:, 0]], 1) + w * .3, lambda q: .20 + 0 * q[:, 0], (.018, .028), 5000, 15, ((-.3, 1.7, -.3), (.3, 2.3, .4)), .036, ((-.6, 1.4, -.6), (.6, 2.45, .5)), 6000, 'neck', (FD * 1.1, FC, FT), .0090),
        forge('coat', coat, (-.9, .7, -.6), (.9, 2.05, .75), .0094, 24000, coatbend, detail=1.2, wear=(0, .08)), forge('belt', belt, (-.4, .8, -.4), (.4, 1.45, .5), .0062, 11000, 'body', detail=1.1, wear=(.1, .10)), forge('pole', bamboo, (-1.2, -.02, .1), (.3, 3.75, .8), .0076, 9000, 'leg_fr', detail=1., wear=(0, .10)), forge('lanterns', lanterns, (-1.3, 1.9, .0), (.5, 3.5, .7), .0070, 26000, 'leg_fr', detail=1.2, wear=(0, .05)), forge('finial', finial, FI - [.2, .12, .2], FI + [.2, .45, .2], .0060, 3000, 'leg_fr', detail=1.1, wear=(0, .05)), forge('fan', fan, FO - [.4, .8, .3], FO + [.4, .4, .3], .0066, 5000, 'leg_fl', detail=1.3, wear=(0, .05)), tails()]
if __name__ == '__main__': run(parts, BONES, FIRE, 3.7, faces=178000)
