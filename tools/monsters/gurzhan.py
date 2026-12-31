"""
Gurzhan, the war mammoth of the steppe: a hill of umber hair on four pillars, one great tusk whole and one broken off and
capped with gold. It carries a knotted carpet on its back, madder red and indigo, a pair of copper war drums on its shoulders,
a gold plate with a turquoise on its brow and gold rings round its feet.
"""
from creature import *

FD, FC, FT = np.array([38, 24, 17.]), np.array([116, 72, 42.]), np.array([206, 152, 96.])   # hair: root, length, tip
SKIN, IVORY, GOLD, COPPER = np.array([104, 84, 72.]), np.array([226, 210, 176.]), np.array([212, 160, 74.]), np.array([176, 92, 54.])
TURQ, LEATHER, PARCH, AMBER = np.array([38, 172, 168.]), np.array([92, 52, 32.]), np.array([222, 200, 160.]), np.array([255, 176, 48.])
MADDER, INDIGO, CREAM, OCHRE = np.array([140, 28, 32.]), np.array([26, 40, 88.]), np.array([224, 204, 166.]), np.array([204, 142, 58.])
MG, MC, FUR = (.42, .32), (.38, .40), (0, .88)

# ---- the body
FL = {1: ((.30, 1.18, .40), (.35, .76, .50), (.36, .36, .50), (.36, .10, .54)), -1: ((.30, 1.18, .36), (.34, .76, .36), (.35, .36, .26), (.35, .10, .28))}
HL = {1: ((.28, 1.08, -.72), (.34, .72, -.68), (.33, .36, -.86), (.33, .10, -.86)), -1: ((.28, 1.08, -.70), (.34, .72, -.56), (.33, .36, -.66), (.33, .10, -.62))}
def trunk_(m): d = melt(ellipsoid(m, (0, 1.22, -.18), (.50, .48, .80)), ellipsoid(m, (0, 1.62, .20), (.38, .37, .44)), .18); d = melt(d, ellipsoid(m, (0, 1.16, -.70), (.44, .44, .40)), .12); return melt(d, ellipsoid(m, (0, 1.62, .62), (.27, .32, .34)), .12)
def legs(p):
    r = p[:, 0] > 0; q = p * np.where(r, 1, -1)[:, None] ** np.array([1, 0, 0]); d = np.full(len(p), 9.); f = np.full(len(p), 9.)
    for s, w in ((1, r), (-1, ~r)):
        if not w.any(): continue
        a = limb(q[w], FL[s], (.235, .190, .165, .180))[0]; b = limb(q[w], HL[s], (.265, .200, .160, .175))[0]; d[w] = np.minimum(a, b)
        for E in (FL[s][3], HL[s][3]):
            e = np.array([E[0], 0, E[2]])
            for t in (-.62, 0, .62): o = e + [np.sin(t) * .170, .062, np.cos(t) * .170]; f[w] = np.minimum(f[w], ellipsoid(frame(o, (np.sin(t), 0, np.cos(t)))[0](q[w]), (0, 0, 0), (.058, .062, .030)))
    return np.maximum(d, -p[:, 1]), np.maximum(f, -p[:, 1])
def flesh(p): return melt(trunk_(fold(p)), legs(p)[0], .09)
def lie(p):
    x, y, z = p.T; return unit(np.stack([.35 * x, -np.ones(len(p)), -.30 - .25 * (y > 1.3)], 1))
def body(p):
    f = lie(p); d = flesh(p); toe = legs(p)[1]; low = step(.34, .20, p[:, 1])
    def paint(k): return lerp(furry(p[k], f[k], FD, FC, FT), hide(p[k], SKIN * .72, .05), low[k])
    return [Shape(d - .010 * strands(p, f, 12, 4, 6) * (1 - low), paint, lambda k: np.clip(.45 - .5 * hair(p[k], f[k]), 0, 1) * (1 - low[k]) + creases(p[k], .05) * low[k], FUR), Shape(toe, lambda k: np.array([74, 62, 52.]) * (1.1 + .3 * bumps(p[k], 14) + 2.2 * np.clip(p[k, 1], 0, .1))[:, None], None, (0, .55))]
def bend(p):
    x, y, z = p.T; low = step(1.12, .84, y) * step(.04, .12, np.abs(x)); o = {}
    for n, s, f in (('leg_fl', 1, 1), ('leg_fr', -1, 1), ('leg_bl', 1, 0), ('leg_br', -1, 0)): o[n] = low * (x * s > 0) * ((z > -.10) if f else (z <= -.10))
    return o
R = np.random.default_rng(3)
def scatter(sdf, lo, hi, n, seed): g = np.random.default_rng(seed); q, w = onto(sdf, g.uniform(lo, hi, (n, 3))); ok = np.abs(sdf(q)) < .01; return q[ok], w[ok], g
def spaced(q, r):
    """Points no nearer to each other than r."""
    from scipy.spatial import cKDTree
    t = cKDTree(q); out = np.ones(len(q), bool)
    for i, near in enumerate(t.query_ball_point(q, r)):
        if out[i]: k = [j for j in near if j > i]; out[k] = False
    return out
def around(p): x, y, z = p.T; return np.arctan2(np.abs(x), y - 1.12) * .56   # how far down the side from the spine
RV = (-.90, .22); RU = .80   # the carpet: from the rump to the hump, and how far down
def coat(name, keep, lens, rads, n, seed, box, faces, bone, tilt=.0, gap=.040, cols=(FD, FC, FT)):
    q, w, g = scatter(flesh, *box, n, seed); ok = keep(q); q, w = q[ok], w[ok]; ok = spaced(q, gap); q, w = q[ok], w[ok]; f = lie(q) + g.normal(0, .12, q.shape) + w * tilt; m = len(q); L = np.array([lens(v) for v in q]) * g.uniform(.72, 1.25, m); K = Locks(q - w * .012, f, L, g.uniform(*rads, m), .26, w, seed); return forge(name, lambda p: [K.shape(p, *cols)], (-1, 0, -1.4), (1, 2.2, 1.2), .0105, faces, bone, detail=.72)
def under_rug(q): return (q[:, 2] > RV[0] + .03) & (q[:, 2] < RV[1] - .02) & (around(q) < RU - .05)

# ---- the head, the trunk and the tusks
def skull(m): d = melt(ellipsoid(m, (0, 1.98, .86), (.275, .33, .30)), ellipsoid(m, (0, 1.68, 1.00), (.255, .34, .26)), .10); d = melt(d, limb(m, [(.10, 1.78, 1.06), (.175, 1.50, 1.20)], (.10, .098), 4)[0], .05); d = melt(d, ellipsoid(m, (0, 1.42, 1.02), (.12, .12, .17)), .06); return melt(d, ellipsoid(m, (.17, 1.86, 1.04), (.085, .055, .085)), .05)
NOSE = [(0, 1.72, 1.16), (0, 1.38, 1.36), (.01, 1.00, 1.45), (.03, .64, 1.46), (.05, .36, 1.56), (.06, .30, 1.78), (.05, .44, 1.93)]; NR = (.190, .165, .134, .110, .092, .078, .070)
EY = onto(skull, [[.225, 1.775, 1.12]])[0][0]; en = unit(np.array([.80, .06, .55])); EC = EY - en * .024; ein, EM = frame(EC, en)
def grey(p, k): return hide(p[k], SKIN, .046)
def head(p):
    m = fold(p); x, y, z = p.T; d = skull(m); q = ein(m); le = np.linalg.norm(q, axis=1); eye = le - .060; d = -melt(-d, le - .064, .012); lid = np.maximum(np.abs(le - .070) - .013, -np.maximum(q[:, 1] - .030 + .32 * q[:, 0], -.034 - q[:, 1] + .2 * np.abs(q[:, 0]))); lid = np.maximum(lid, -q[:, 2] - .01); hairy = step(1.72, 1.98, y + .5 * np.abs(x) - .5 * (z - .86)); f = unit(np.stack([.5 * np.sign(x), -.9 + 0 * y, -.35 + 0 * y], 1))
    ear = frame((.33, 1.80, .70), (.62, .10, .78), (.78, 0, -.62)); e = ear[0](m); er = np.hypot((e[:, 0] - .10) / .165, (e[:, 1] + .02) / .215) - 1; ed = np.maximum(er * .165, np.abs(e[:, 2] - .16 * e[:, 0]**2 - .02 * np.sin(e[:, 1] * 16)) - .020 + .008 * np.clip(er + 1, 0, 1)); mouth = np.maximum(ellipsoid(p, (0, 1.375, 1.15), (.060, .020, .08)), 1.10 - z)
    def iris(k): r = np.hypot(q[k, 0], q[k, 1]) / .06; pu = r < .28; return np.where(pu[:, None], (14, 8, 6), ramp(np.clip(r * 1.3, 0, 1), (255, 214, 110), AMBER, (150, 74, 18), (40, 22, 14))), np.where(pu, 0, .8 * (1 - step(.55, .95, r)))
    return [Shape(-np.maximum(-d, -mouth) if 0 else d, lambda k: lerp(grey(p, k), furry(p[k], f[k], FD, FC, FT), hairy[k]) * (1 - .35 * step(.15, .06, le[k]))[:, None], lambda k: creases(p[k], .046) * (1 - hairy[k]) + np.clip(.45 - .5 * hair(p[k], f[k]), 0, 1) * hairy[k], (0, .78)), Shape(eye, iris, None, (0, .10)), Shape(lid, lambda k: hide(p[k], SKIN * .58, .022), lambda k: wrinkle(p[k], .018, 3) * .7, (0, .6)), Shape(ed, lambda k: lerp(furry(p[k], np.tile([0, -1., 0], (len(np.atleast_1d(k)), 1)), FD, FC, FT), hide(p[k], np.array([122, 80, 70.]), .05), (e[k, 2] > .0) * step(-.10, -.30, er[k])), lambda k: creases(p[k], .05) * .5, (0, .8))]
def nose(p):
    c = curve(NOSE, 9); d, t = chain(p, c, thick(len(c), *NR)); i = np.clip((t * (len(c) - 1)).astype(int), 0, len(c) - 2); T = unit(c[i + 1] - c[i]); fr = np.cross(T, [1., 0, 0]); o = unit(p - c[i]); front = (o * fr).sum(1); ring = np.sin(t * 118 + 1.4 * bumps(p, 6)); d = d + .0055 * ring * step(.02, .12, t); end = c[-1]; Te = unit(c[-1] - c[-2]); e = (p - end) @ Te; w = p - end - e[:, None] * Te; bore = np.minimum(np.linalg.norm(w - [.024, 0, 0], axis=1), np.linalg.norm(w + [.024, 0, 0], axis=1)) - .017; tip = t > .85; d = np.maximum(np.where(tip, np.maximum(d, e - .030), d), -np.where(tip, np.maximum(bore, -e - .05), 9.))
    return [Shape(d, lambda k: hide(p[k], SKIN * 1.02, .05) * (1 + .13 * ring[k])[:, None] * (1 - .55 * (bore[k] < .004) * (e[k] > -.06) * tip[k])[:, None], lambda k: np.maximum(np.clip(-.9 * ring[k] - .1, 0, 1) * step(.02, .12, t[k]), creases(p[k], .05) * .5), (0, .74))]
TL = [(.165, 1.52, 1.18), (.27, 1.20, 1.36), (.43, .92, 1.66), (.54, .84, 2.02), (.52, .98, 2.32), (.38, 1.20, 2.46), (.25, 1.36, 2.44)]; TR = [(-.165, 1.52, 1.18), (-.27, 1.20, 1.36), (-.43, .92, 1.66), (-.52, .84, 1.93)]
def tusk(P, rad, bands, cap):
    c = curve(P, 9); Rr = thick(len(c), *rad); end = c[-1]; Te = unit(c[-1] - c[-2]); cut = c[int(cap * (len(c) - 1))]; Tc = unit(c[min(int(cap * (len(c) - 1)) + 1, len(c) - 1)] - cut)
    def shapes(p):
        d, t = chain(p, c, Rr); L = 64; g = np.sin(t * L * 1.7 + 2 * bumps(p, 5)); gold = np.min([np.maximum(d - .013, np.abs(t - b) - w) for b, w in bands], 0); capd = np.maximum(d - .012, cap - t); q = np.abs(((t * 34) % 1) - .5); a = p - c[np.clip((t * (len(c) - 1)).astype(int), 0, len(c) - 1)]
        return [Shape(d, lambda k: lerp(SKIN * 1.1, ramp(np.clip(.30 + .5 * t[k] + .045 * g[k] + .2 * bumps(p[k], 9), 0, 1), IVORY * [.66, .54, .42], IVORY * .92, IVORY, (240, 230, 206)), step(.045, .085, t[k] + .012 * bumps(p[k], 16))), lambda k: np.clip(.10 - .16 * g[k], 0, .3), (0, .34)), Shape(np.minimum(gold, capd), lambda k: beaten(p[k], GOLD * 1.08, .030, .25), lambda k: np.maximum(dents(p[k], .03) * .3, (1 - step(.08, .22, q[k])) * .7), MG)]
    return shapes
PLATE = [(-.4, 2.24), (0, 2.24), (.10, 2.20), (.165, 2.08), (.160, 1.95), (.105, 1.84), (.085, 1.70), (.050, 1.58), (0, 1.53), (-.4, 1.53)]
GEM = onto(skull, [[0, 2.02, 1.2]])[0][0]; gin_, _g = frame(GEM, onto(skull, [[0, 2.02, 1.2]])[1][0])
def buta(a, b, r=1.):
    """The bent drop of the carpets: how far outside it, across and up."""
    a, b = a / r, b / r; return chain(np.c_[a, b, 0 * a], [(0, 0, 0), (-.004, .30, 0), (.10, .62, 0), (.30, .74, 0)], np.array([.40, .30, .16, .05]))[0] * r
def plate(p):
    m = fold(p); x, y, z = p.T; s = np.minimum(skull(m), chain(p, curve(NOSE[:3], 6), thick(13, .190, .165, .134))[0]); o = poly(m[:, 0], y, PLATE) * .92; d = np.maximum(np.maximum(np.abs(s - .022) - .015, o), .86 - z); edge = np.maximum(np.maximum(np.abs(o + .012) - .014, np.abs(s - .030) - .022), .86 - z); q = gin_(p); r = np.hypot(q[:, 0], q[:, 1]); g = ellipsoid(q, (0, 0, .030), (.056, .070, .034)); st = np.maximum(np.abs(np.hypot(q[:, 0] / .056, q[:, 1] / .070) - 1.10) * .06 - .012, np.abs(q[:, 2] - .035) - .022); lines_ = np.minimum(np.abs(buta(m[:, 0] - .045, y - 1.86, .115)), np.abs(buta(m[:, 0] - .035, y - 1.70, .07))); peb = np.min([np.linalg.norm(m - onto(lambda q_: skull(fold(q_)) - .036, [[a, b, 1.2]])[0][0], axis=1) for a, b in ((.115, 2.10), (.135, 2.00), (.105, 1.90), (.0, 1.66), (.0, 1.80))], 0) - .016
    return [Shape(d, lambda k: beaten(p[k], GOLD, .036, .45), lambda k: np.maximum(dents(p[k], .036) * .3, 1 - step(.003, .008, lines_[k])), MG), Shape(np.minimum(edge, st), lambda k: beaten(p[k], GOLD * 1.08, .024, .4), None, MG), Shape(np.minimum(g, peb), lambda k: (TURQ * (.85 + .3 * bumps(p[k], 16) - .25 * (np.abs(bumps(p[k], 24)) < .05))[:, None], np.full(len(np.atleast_1d(k)), .18)), None, (0, .16))]
def tuft(crown=True):
    """The crown of hair and the long hair of the cheeks and the chin."""
    q, w, g = scatter(lambda p: skull(fold(p)), (-.45, 1.2, .5), (.45, 2.4, 1.4), 2600, 8); ax = np.abs(q[:, 0]); top = (q[:, 1] > 2.12) & (q[:, 2] < 1.02); cheek = (ax > .17) & (q[:, 1] < 1.70) & (q[:, 2] < 1.10); back = (q[:, 2] < .80) & (q[:, 1] > 1.6); chin = (q[:, 1] < 1.36) & (q[:, 2] < 1.16); ok = top & crown | cheek | back & (crown | (q[:, 1] < 2.0)) | chin; q, w, top, chin, back = q[ok], w[ok], top[ok], chin[ok], back[ok]; ok = spaced(q, .036); q, w, top, chin, back = q[ok], w[ok], top[ok], chin[ok], back[ok]; f = np.where(top[:, None], [0, .35, -.8] + w * .9 + np.c_[q[:, 0] * 1.5, 0 * ax[:len(q)], 0 * ax[:len(q)]] if 0 else np.stack([q[:, 0] * 2.2, .40 + 0 * w[:, 0], -.75 + 0 * w[:, 0]], 1), np.stack([.5 * np.sign(q[:, 0]) * (np.abs(q[:, 0]) > .1), -1 + 0 * w[:, 0], -.30 + 0 * w[:, 0]], 1)) + g.normal(0, .14, q.shape); L = np.where(top, .24, np.where(chin, .30, np.where(back, .26, .27))) * g.uniform(.7, 1.25, len(q)); K = Locks(q - w * .012, f, L, g.uniform(.024, .036, len(q)), .30, w, 8); return forge('tuft', lambda p: [K.shape(p, FD, FC * 1.06, FT)], (-.8, .8, .2), (.8, 2.7, 1.4), .0095, 12000, 'head', detail=.8)

# ---- the carpet
def knots(u, v):
    """The pattern, knot by knot: madder field, stepped medallions, bent drops between them, an indigo border."""
    k = .0098; U, V = (np.floor(u / k) + .5) * k, (np.floor((v - np.mean(RV)) / k) + .5) * k; hv = (RV[1] - RV[0]) / 2; a, b = np.abs(U), np.abs(V); eu, ev = RU - a, hv - b; e = np.minimum(eu, ev); al = np.where(eu < ev, V, U); c = np.tile(MADDER, (len(U), 1))
    P = .148; r = np.floor(al / P + .5); f = al - r * P; dm = np.abs(f) + np.abs(e - .083) * 1.1; odd = (r % 2 == 0)[:, None]
    def put(m, col): c[m] = np.asarray(col, float)[m] if np.ndim(col) == 2 else col
    # the field
    for cu, cv, R_ in ((0, 0, .235), (.40, .30, .150), (.40, -.30, .150), (.0, .47, .0)):
        x, y = (U if cu == 0 else a) - cu, V - cv; q = np.maximum(np.abs(x) + np.abs(y), np.maximum(np.abs(x), np.abs(y)) * 1.30); s = R_ / .235
        if not R_: continue
        hook = (np.abs(((np.abs(x) - np.abs(y)) / (.036 * s)) % 1 - .5) < .25)
        for lim, col in ((.235, INDIGO), (.214, CREAM), (.200, INDIGO), (.168, OCHRE), (.156, MADDER * .85), (.112, CREAM), (.100, TURQ * .62), (.068, OCHRE), (.054, INDIGO), (.026, CREAM)): put(q < lim * s, col)
        put((q < .196 * s) & (q > .172 * s) & hook, CREAM); put((q < .150 * s) & (q > .120 * s) & hook, OCHRE)
    for cu, cv, w in ((.40, .02, 1), (.17, .33, 1), (.17, -.33, 1), (.60, .0, 1), (.60, .42, 1), (.60, -.42, 1)):
        d = buta(a - cu, (V - cv) + .03, .072 if cu < .5 else .056); put(d < .012, CREAM); put(d < .003, TURQ * .70); put(d < -.012, OCHRE); put(d < -.020, INDIGO)
    # the border
    put(e < .152, CREAM); put(e < .143, OCHRE); put(e < .134, INDIGO); m = e < .134; put(m & (dm < .062), CREAM); put(m & (dm < .050), np.where(odd, MADDER, TURQ * .62)); put(m & (dm < .022), OCHRE); put(m & (np.abs(np.abs(f) - P / 2) + np.abs(np.abs(e - .083) - .034) < .016), CREAM); put(e < .032, CREAM); put(e < .024, MADDER * .8); return c
def drape(p): x, y, z = p.T; return flesh(p) - .048 - .010 * np.sin(z * 9 + 3 * around(p)) * step(.35, .8, around(p))
def rug(p):
    x, y, z = p.T; u = around(p) * np.sign(x); s = drape(p); o = np.maximum(np.maximum(np.abs(u) - RU, RV[0] - z), z - RV[1]); d = np.maximum(np.abs(s) - .014, o); roll = np.hypot(s, o + .010) - .0205
    wv = lambda k: np.sin(u[k] * 640) * .5 + np.sin(z[k] * 640) * .5
    return [Shape(d, lambda k: knots(u[k], z[k]) * (.86 + .16 * bumps(p[k], 5) + .10 * speck(p[k], 70) + .05 * wv(k))[:, None], lambda k: np.clip(.25 + .3 * wv(k), 0, .6), (0, .92)), Shape(np.maximum(roll, np.maximum(np.abs(u) - RU - .01, y * 0 - 9)), lambda k: (np.where((np.sin((u[k] + z[k]) * 150) > 0)[:, None], MADDER * .75, CREAM * .8)), lambda k: 1 - step(0, .5, np.abs(np.sin((u[k] + z[k]) * 150))), (0, .9))]
def ledge(a, z, off=.048):
    """A point on the carpet at a distance down the side."""
    t = np.linspace(.15, 1.1, 191); s = np.sign(a) or 1; q = np.c_[np.sin(abs(a) / .56) * t * s, 1.12 + np.cos(a / .56) * t, np.full(191, z)]; return q[np.flatnonzero(flesh(q) < off).max()]
def tassels():
    Q = [ledge(s * RU, z) for s in (1, -1) for z in np.arange(RV[0] + .03, RV[1], .066)] + [ledge(u, RV[0], .040) for u in np.arange(-RU + .06, RU, .068)]; Q = np.array(Q); g = np.random.default_rng(2); E = Q + np.c_[g.normal(0, .010, len(Q)), -.105 - g.uniform(0, .02, len(Q)), g.normal(0, .010, len(Q))]; E[:, 0] += np.sign(Q[:, 0]) * .012; back = np.abs(Q[:, 2] - RV[0]) < .02; E[back, 2] -= .035
    from scipy.spatial import cKDTree
    T = cKDTree((Q + E) / 2)
    def shapes(p):
        _, j = T.query(p, k=3); d = np.full(len(p), 9.); tt = np.zeros(len(p)); w = np.zeros(len(p), int)
        for n in range(3): i = j[:, n]; e = E[i] - Q[i]; t = np.clip(((p - Q[i]) * e).sum(1) / (e * e).sum(1), 0, 1); r = np.interp(t, [0, .16, .26, .34, .7, 1], [.010, .021, .012, .019, .024, .021]); k = (np.linalg.norm(p - Q[i] - t[:, None] * e, axis=1) - r) * .9; f = k < d; d = np.where(f, k, d); tt = np.where(f, t, tt); w = np.where(f, i, w)
        a = np.sin(np.arctan2(p[:, 0] - Q[w, 0], p[:, 2] - Q[w, 2]) * 9); return [Shape(d, lambda k: np.where((tt[k] < .30)[:, None], GOLD * .8, np.where((w[k] % 2 == 0)[:, None], MADDER, INDIGO * 1.2)) * (.9 + .25 * a[k] * (tt[k] > .3))[:, None], lambda k: np.clip(.4 - .5 * a[k], 0, 1) * (tt[k] > .32), (0, .85))]
    return forge('tassels', shapes, (-.95, .6, -1.25), (.95, 2., .3), .0074, 6500, 'body', detail=.9)

# ---- drums, harness, rings
DC = np.array([.50, 1.86, .36]); DA = unit(np.array([.62, .72, .30])); din, DM = frame(DC, DA, (0, 0, 1))
def drum(p):
    """A copper kettledrum, its skin laced down over the rim."""
    q = din(p); x, y, z = q.T; r = np.hypot(x, y); a = np.arctan2(y, x); R0 = .205; bowl = np.maximum((np.sqrt((r / R0)**2 + (np.minimum(z, 0) / .27)**2) - 1) * .19, z); skin = np.maximum(r - R0 - .008, np.abs(z - .004) - .012); skirt = np.maximum(np.maximum(np.abs(r - R0 - .004) - .012, np.abs(z + .032) - .034 - .010 * np.sin(a * 14)), -z - .09); hoop = np.hypot(r - R0 - .010, z + .006) - .017; n = 14; s = np.abs(((a / (2 * np.pi) * n) % 1) - .5) * 2; zz = -.055 - .115 * s; Rz = R0 * np.sqrt(np.clip(1 - (zz / .27)**2, .05, 1)); lace = np.where((z < -.03) & (z > -.19), np.sqrt(((z - zz) * .82)**2 + (r - Rz - .006)**2) - .0085, 9); low = np.hypot(r - R0 * .74, z + .178) - .014; foot = np.maximum(r - .075, np.abs(z + .265) - .022)
    dr = np.minimum(np.abs(buta(np.abs(((a / (2 * np.pi) * 6 + .5) % 1) - .5) * 0 + ((a / (2 * np.pi) * 6 + .5) % 1 - .5) * r * 1.05, r - .105, .055)), 9); ink_ = np.maximum(1 - step(.003, .007, dr), 1 - step(.004, .008, np.abs(r - .168))); sun = 1 - step(-.002, .003, r - .040 - .014 * np.cos(a * 8))
    return [Shape(bowl, lambda k: beaten(p[k], COPPER, .040, .5, .5), lambda k: dents(p[k], .04) * .4, MC), Shape(np.minimum(skin, skirt), lambda k: lerp(PARCH * (.86 + .14 * bumps(p[k], 9) - .22 * step(.10, .0, r[k]) + .05 * speck(p[k], 50))[:, None], MADDER * .8, np.maximum(ink_[k], sun[k]) * (z[k] > .0)), None, (0, .7)), Shape(np.minimum(np.minimum(hoop, low), foot), lambda k: beaten(p[k], GOLD, .03, .5), None, MG), Shape(lace, lambda k: LEATHER * (1.25 + .3 * speck(p[k], 60))[:, None], None, (0, .7))]
def harness(p):
    x, y, z = p.T; s = trunk_(fold(p)); a = np.arctan2(np.abs(x), y - 1.3); e = np.abs(z - .315 - .05 * np.cos(a)); d = np.maximum(np.abs(s - .040) - .016, e - .050); ed = np.maximum(np.abs(s - .044) - .021, np.abs(e - .046) - .010); n = 34; c = np.abs(((a / np.pi * n / 2) % 1) - .5); stud = np.sqrt((c / n * 2 * np.pi * .52)**2 + e**2 + (s - .058)**2) - .020; m = fold(p); T = (p[:, 0] > 0); ank = np.full(len(p), 9.)
    lg = legs(p)[0]; ank = np.maximum(np.abs(lg - .014) - .020, np.abs(y - .30) - .040); ank2 = np.maximum(np.hypot(np.abs(lg - .034), np.abs(y - .30) - .036) - .013, y - .4); zz = np.abs(((np.arctan2(m[:, 0] - .345, np.where(z > -.1, z - np.where(T, .50, .27), z - np.where(T, -.84, -.66))) * 14 / (2 * np.pi)) % 1) - .5) * 2; zig = np.abs((y - .30) / .024 - (zz * 2 - 1)) * .02
    return [Shape(d, lambda k: LEATHER * (.86 + .22 * bumps(p[k], 12) + .14 * speck(p[k], 46))[:, None], lambda k: creases(p[k], .024) * .4, (0, .6)), Shape(np.minimum(ed, stud), lambda k: beaten(p[k], GOLD, .03, .5), None, MG), Shape(np.minimum(ank, ank2), lambda k: beaten(p[k], GOLD, .034, .5), lambda k: np.maximum(dents(p[k], .034) * .3, 1 - step(.002, .007, zig[k])), MG)]
TAIL = [(0, 1.34, -1.02), (0, 1.12, -1.16), (.01, .88, -1.19), (.03, .70, -1.16)]
def tail():
    c = curve(TAIL, 7); g = np.random.default_rng(5); n = 60; t = g.uniform(.45, 1., n); i = (t * (len(c) - 2)).astype(int); a = g.uniform(0, 2 * np.pi, n); u = np.stack([np.cos(a), 0 * a, np.sin(a)], 1); K = Locks(c[i] + u * .02, np.array([0, -1., 0]) + u * .28, g.uniform(.18, .30, n), g.uniform(.018, .028, n), .3, u, 5)
    def shapes(p): d, s = limb(p, TAIL, (.070, .052, .040, .030)); return [Shape(d, lambda k: furry(p[k], np.tile([0, -1., 0], (len(np.atleast_1d(k)), 1)), FD, FC, FT), None, FUR), K.shape(p, FD, FC, FT)]
    return forge('tail', shapes, (-.3, .25, -1.5), (.3, 1.5, -.9), .0095, 4500, lambda p: (lambda e: dict(tail=1 - e, tail_tip=e))(step(1.05, .85, p[:, 1])), detail=.8)

BONES = Bones(dict(neck=(None, (0, 1.62, .52), .45), head=('neck', (0, 1.78, .78), .45), jaw=('head', (0, 1.66, 1.12), -.75), leg_fl=(None, (.33, 1.12, .42), .6), leg_fr=(None, (-.33, 1.12, .38), .6), leg_bl=(None, (.32, 1.05, -.72), .3), leg_br=(None, (-.32, 1.05, -.70), .3), tail=(None, TAIL[0], .5), tail_tip=('tail', TAIL[2], .5)))
def nk(p): return dict(neck=step(.46, .74, p[:, 2]) * step(.98, 1.32, p[:, 1]))
def parts():
    side = lambda q: ~under_rug(q) & (q[:, 1] > .30); flank = lambda q: side(q) & (q[:, 1] > .80) & (q[:, 2] < .74)
    P = [forge('hide', body, (-.75, 0, -1.25), (.75, 2.1, 1.05), .0125, 15000, lambda p: bend(p) | nk(p), detail=.7, wear=(0, 0)),
        coat('coat', flank, lambda v: .20 + .20 * (v[1] < 1.35) - .05 * (v[1] > 1.7), (.030, .044), 7000, 11, ((-.7, .7, -1.2), (.7, 2.1, .9)), 26000, nk, gap=.046),
        coat('shanks', lambda q: (q[:, 1] < .86) & (q[:, 1] > .40) & (np.abs(q[:, 0]) > .06), lambda v: .20 + .08 * (v[1] > .6), (.026, .038), 5000, 12, ((-.65, .3, -1.2), (.65, .9, .9)), 15000, bend, gap=.044),
        forge('head', head, (-.72, 1.2, .4), (.72, 2.4, 1.45), .0086, 13000, 'head', detail=1.2, wear=(0, .10)), forge('nose', nose, (-.3, .15, .9), (.3, 2., 2.1), .0088, 8000, 'jaw', detail=1.1, wear=(0, .10)), forge('tusk_l', tusk(TL, (.098, .094, .088, .078, .066, .054, .046), ((.13, .022), (.46, .013), (.50, .006)), .93), (0, .7, 1.), (.8, 1.7, 2.7), .0082, 6000, 'head', detail=1.1, wear=(0, .15)), forge('tusk_r', tusk(TR, (.098, .094, .088, .080), ((.20, .034),), .90), (-.8, .7, 1.), (0, 1.7, 2.2), .0082, 4500, 'head', detail=1.1, wear=(0, .15)),
        forge('plate', plate, (-.3, 1.45, .8), (.3, 2.35, 1.5), .0066, 6500, 'head', detail=1.4, wear=(.35, .35)), tuft(), forge('rug', rug, (-.9, .7, -1.1), (.9, 2.2, .4), .0092, 14000, 'body', detail=1.5, wear=(0, .10)), tassels(), forge('drum_l', drum, (.2, 1.5, .0), (.9, 2.3, .8), .0072, 7000, 'body', detail=1.3, wear=(.3, .3)), forge('harness', harness, (-.8, .1, -1.2), (.8, 2.2, .9), .0078, 9000, lambda p: bend(p), detail=1.1, wear=(.3, .3)), tail()]
    q = next(k for k in P if k.name == 'drum_l'); return P + [mirrored(q, 'drum_r', 'body')]
if __name__ == '__main__': run(parts, BONES, (), 2.4, faces=132000)
