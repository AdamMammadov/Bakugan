"""
Kaolith, the guardian of a temple that is no longer there: a lion-dog of white porcelain, broken once and put together again
with gold. The light it kept for the temple is still inside it and shows along the seams. Its mane, brows and tail are curls
of honey-coloured glaze, clouds are brushed on its shoulders in cobalt, and it walks with one paw on a lamp of gold openwork.
"""
from creature import *

WHITE, SHADE, COBALT, CEL = np.array([246, 242, 230.]), np.array([206, 194, 172.]), np.array([34, 60, 132.]), np.array([138, 178, 152.])
HONEY = ((92, 40, 10), (196, 112, 30), (242, 186, 88), (255, 236, 186)); GOLD, LIGHT = np.array([228, 176, 76.]), np.array([255, 222, 146.])
GLAZE, MG = (0, .12), (.55, .30)

# ---- porcelain: glaze, its fine crackle, the seams of gold, the brushed clouds
PIECES = grain(.50, 11); CRAZE = grain(.105, 3)
def seams(p):
    """How far to the nearest seam (below zero on it) and which piece this is."""
    e, i = PIECES.at(p + .018 * np.stack([speck(p, 9, 1), speck(p, 9, 2), speck(p, 9, 3)], 1)); w = (.0105 + .0040 * bumps(p, 7)) * step(-.62, -.20, bumps(p, 1.7) + .5 * bumps(p[:, [2, 0, 1]], 2.6)); return e - w, i
def china(d, p, brush=None, mud=None, k=1.):
    """The skin of the pieces and the gold between them. brush: cobalt laid on it, 0..1."""
    e, i = seams(p / k); e = e * k; r = rnd(i, 1); leaf = r > .955; green = r < .045
    def paint(m):
        c = lerp(np.tile(WHITE, (len(m), 1)), SHADE, np.clip(.16 + .22 * bumps(p[m], 3.1) + .08 * speck(p[m], 26), 0, .6)); cr = CRAZE.at(p[m] / k)[0]; c = lerp(c, (168, 146, 116), .34 * (1 - step(.0008, .0052, cr)) * step(-.2, .5, bumps(p[m], 2.3)))
        if green[m].any(): c = np.where(green[m][:, None], ramp(np.clip(.5 + .4 * bumps(p[m], 5), 0, 1), CEL * .82, CEL, CEL * 1.18), c)
        if brush is not None: b = brush[m] * ~green[m]; c = lerp(c, COBALT * (1 + .35 * bumps(p[m], 21))[:, None], b * np.clip(.80 + .25 * speck(p[m], 30), 0, 1))
        if mud is not None: c = lerp(c, SHADE * .72, mud[m])
        return c
    s = d + np.clip(e * 1.1, -.0045, .5)
    def gilt(m): g = np.clip(.35 + .9 * bumps(p[m], 2.1), 0, 1) * (1 - step(-.009, -.003, e[m])); return beaten(p[m], GOLD, .020, .15), .55 * g
    return [Shape(np.where(leaf, d + .002, d), paint, lambda m: np.maximum(.75 * (1 - step(.0, .006, e[m])), .16 * (1 - step(0, .005, CRAZE.at(p[m] / k)[0]))), GLAZE), Shape(np.where(leaf, np.minimum(s, d), s), gilt, lambda m: dents(p[m], .020) * .25, MG)]
def scroll(p, spots):
    """Clouds in a few turns of the brush, each with a tail: where, facing where, how big, which way it winds, where the tail goes."""
    o = np.zeros(len(p))
    for c, n, R, h, tail in spots:
        q = frame(c, n, tail)[0](p); r = np.hypot(q[:, 0], q[:, 1]); a = np.arctan2(q[:, 1] * h, q[:, 0]); s = a / (2 * np.pi) - r / (R * .36); k = np.abs((s % 1) - .5) * R * .36; line = (1 - step(.010, .021, .5 * R * .36 - k)) * step(R * 1.02, R * .94, r) * (np.abs(q[:, 2]) < R * .8)
        y = q[:, 1] * h; t = np.zeros(len(p))
        for j, (y0, L) in enumerate(((-.55, 2.5), (-.98, 1.9), (-.12, 2.0))): x = q[:, 0] / R; u = y / R - y0 - .20 * np.sin((x - .6) * 2.4 + j) ; t = np.maximum(t, (1 - step(.10, .17, np.abs(u) * (1 + .5 * np.clip(x - 1, 0, 2)))) * step(.45, .60, x) * step(L, L - .5, x) * (r > R * .96) * (np.abs(q[:, 2]) < R * .8))
        o = np.maximum(o, np.maximum(line, t))
    return o

# ---- the snail curls of its mane
class Curls:
    def __init__(s, at, up, R, seed=0, way=(0, 1., 0)):
        from scipy.spatial import cKDTree
        g = np.random.default_rng(seed); s.at, s.R, s.up = np.asarray(at, float), np.asarray(R, float), unit(np.asarray(up, float)); s.F = np.array([frame(o, n, way)[1] for o, n in zip(s.at, s.up)]); s.h = np.where(g.uniform(0, 1, len(s.at)) < .5, 1, -1); s.a = g.uniform(0, 2 * np.pi, len(s.at)); s.tree = cKDTree(s.at + s.up * s.R[:, None] * .3)
    def at_(s, p, k=5):
        k = min(k, len(s.at)); _, j = s.tree.query(p, k=k); d = np.full(len(p), 9.); g = np.zeros(len(p)); u = np.zeros(len(p)); w = np.zeros(len(p), int)
        for c in range(k):
            i = j[:, c]; q = np.einsum('ij,ijk->ik', p - s.at[i], s.F[i]); R = s.R[i]; r = np.hypot(q[:, 0], q[:, 1]); a = (np.arctan2(q[:, 1], q[:, 0]) + s.a[i]) * s.h[i]; x = np.clip(r / R, 0, 1.2); v = np.abs(((a / (2 * np.pi) - 2.15 * x**.85) % 1) - .5) * 2; rd = 1 - v**2.2; H = R * (.62 * np.sqrt(np.clip(1.02 - x * x, 0, 1)) + .34 * (1 - np.clip(x, 0, 1))**1.3) + R * .13 * rd * step(1.1, .8, x); e = np.maximum(np.maximum((q[:, 2] - H) * .58, r - R * 1.01), -q[:, 2] - R * .5); f = e < d; d = np.where(f, e, d); g = np.where(f, v, g); u = np.where(f, x, u); w = np.where(f, i, w)
        return d, g, u, w
    def shape(s, p, cols=HONEY):
        d, g, u, w = s.at_(p); return Shape(d, lambda m: ramp(np.clip(.80 - .62 * step(.45, 1., g[m]) - .20 * u[m] + .16 * (rnd(w[m]) - .5) + .08 * bumps(p[m], 9), 0, 1), *cols), lambda m: step(.55, 1., g[m]), GLAZE)
def packed(q, big, rank, small=(.066, .050)):
    """Which of these spots get a curl, and how big: large ones first, then small ones where there is still room between them."""
    from scipy.spatial import cKDTree
    out = np.ones(len(q), bool); t = cKDTree(q); keep = []; R = []
    for i in np.argsort(rank):
        if out[i]: keep.append(i); R.append(big[i]); out[t.query_ball_point(q[i], big[i] * 1.42)] = False
    for r in small:
        d, j = cKDTree(q[keep]).query(q, k=4); free = (d - np.array(R)[j] * .86).min(1) > r * .80
        for i in np.argsort(rank):
            if free[i]: keep.append(i); R.append(r); free[t.query_ball_point(q[i], r * 1.6)] = False
    return np.array(keep), np.array(R)
def tongues(p, L, cols=HONEY, k=8):
    """Flames of glaze: points along each, how thick."""
    d = np.full(len(p), 9.); t = np.zeros(len(p)); w = np.zeros(len(p), int); a = np.zeros(len(p))
    for i, (P, R) in enumerate(L):
        c = curve(P, k); e, u = chain(p, c, thick(len(c), *R)); f = e < d
        if f.any(): n = np.clip(np.round(u * (len(c) - 1)).astype(int), 0, len(c) - 1); T = unit(np.gradient(c, axis=0)); X = unit(np.cross(T, [.31, .2, .93])); Y = np.cross(T, X); v = p - c[n]; a = np.where(f, np.arctan2((v * Y[n]).sum(1), (v * X[n]).sum(1)), a)
        d = np.where(f, e, d); t = np.where(f, u, t); w = np.where(f, i, w)
    g = np.abs(np.sin(a * 2.5 + t * 3)); S = Shape(d + .010 * (1 - g)**2 * step(1., .8, t), lambda m: ramp(np.clip(.18 + .60 * t[m] + .30 * g[m] - .12 + .10 * bumps(p[m], 8) + .1 * (rnd(w[m]) - .5), 0, 1), *cols), lambda m: 1 - step(.0, .35, g[m]), GLAZE); S.more = t, g; return S

# ---- the body
FL = {1: ((.27, 1.22, .42), (.33, .84, .46), (.33, .46, .42), (.34, .17, .50)), -1: ((-.27, 1.22, .42), (-.36, .98, .76), (-.37, .92, 1.02), (-.37, .775, 1.10))}
HL = {1: ((.25, 1.10, -.60), (.36, .78, -.44), (.34, .46, -.76), (.35, .16, -.68)), -1: ((-.25, 1.10, -.60), (-.36, .76, -.52), (-.34, .46, -.88), (-.35, .16, -.82))}
def torso(p):
    m = fold(p); d = melt(ellipsoid(p, (0, 1.24, .38), (.43, .47, .42)), ellipsoid(p, (0, 1.16, -.62), (.36, .37, .37)), .30); d = melt(d, ellipsoid(p, (0, 1.18, -.14), (.35, .34, .62)), .16); d = melt(d, limb(p, [(0, 1.38, .42), (0, 1.74, .66)], (.38, .33), 4)[0], .16); d = melt(d, ellipsoid(m, (.27, 1.20, .40), (.19, .33, .27)), .10); return melt(d, ellipsoid(m, (.24, 1.00, -.58), (.20, .33, .32)), .10)
def paw(p, o, y=1.):
    """A round foot of four toes, blunt gold nails."""
    q = p - o; d = ellipsoid(q, (0, -.02, .05), (.165, .125, .20)); n = np.full(len(p), 9.)
    for x, z in ((-.115, .16), (-.042, .215), (.042, .215), (.115, .16)): d = melt(d, ellipsoid(q, (x, -.055, z), (.058, .082, .085)), .018); n = np.minimum(n, ellipsoid(q, (x * 1.06, -.088, z + .068), (.026, .030, .036)))
    return d, n
def limbs(p):
    d = np.full(len(p), 9.); n = np.full(len(p), 9.)
    for s in (1, -1):
        w = p[:, 0] * s > -.12
        for J, R in ((FL[s], (.21, .165, .128, .118)), (HL[s], (.22, .165, .115, .118))):
            q = p[w]; a = limb(q, J, R, 7)[0]; b, c = paw(q, np.array(J[3]) - [0, .02, 0]); d[w] = np.minimum(d[w], melt(a, b, .07)); n[w] = np.minimum(n[w], c)
    return d, n
def flesh(p): return melt(torso(p), limbs(p)[0], .07)
def bow(q): v, w = onto(flesh, [q]); return v[0], w[0]
SPOTS = []
for s in (1, -1):
    for q, R, h, t in (((s * .55, 1.24, .42), .155, s, (0, .10, -1.)), ((s * .52, 1.02, -.56), .165, -s, (0, .25, 1.)), ((s * .42, .98, -.16), .085, s, (0, -.1, -1.))): v, w = bow(q); SPOTS.append((v, w, R, h, t))
def body(p):
    t = torso(p); l, n = limbs(p); d = melt(t, l, .07); y = p[:, 1]; b = scroll(p, SPOTS); low = step(.20, .0, y) * (p[:, 0] > -9) * .5
    return china(np.maximum(d, -y), p, b, low) + [Shape(np.maximum(n, .004 - y), lambda k: beaten(p[k], GOLD, .024, .2), None, MG)]
def bend(p):
    x, y, z = p.T; low = step(1.06, .78, y); o = {}; o['leg_fl'] = low * (x > 0) * (z > -.02); o['leg_bl'] = low * (x > 0) * (z <= -.02); o['leg_br'] = low * (x <= 0) * (z <= -.02); o['leg_fr'] = (x <= 0) * np.maximum(low * (z > -.02), step(.62, .80, z) * step(1.22, 1.04, y)); k = step(.36, .74, z + .55 * (y - 1.45)) * step(1.34, 1.62, y) * (1 - o['leg_fr']); h = step(1.62, 1.84, y + .3 * (z - .7)); o['neck'] = k * (1 - h); o['head'] = k * h; return o

# ---- the head
HO = np.array([0, 1.98, .98])
def skull(m):
    d = melt(ellipsoid(m, (0, .10, -.06), (.35, .30, .31)), slab_(m, (0, .000, .285), (.175, .092, .150), .085), .10); d = melt(d, ellipsoid(m, (.225, -.055, .13), (.125, .125, .145)), .06); d = melt(d, limb(m, [(0, .21, .24), (0, .150, .36), (0, .105, .435)], (.085, .070, .066), 4)[0], .05); d = melt(d, ellipsoid(m, (.066, .070, .438), (.050, .044, .052)), .020); return melt(d, ellipsoid(m, (.170, .165, .285), (.105, .085, .085)), .04)
def slab_(m, c, h, r): e = np.abs(m - np.asarray(c)) - (np.asarray(h) - r); return np.linalg.norm(np.maximum(e, 0), axis=1) + np.minimum(e.max(1), 0) - r
EC = np.array([.150, .118, .352]); ein, EM = frame(EC, unit(np.array([.34, .02, .94])))
def head(p):
    q0 = p - HO; m = fold(q0); x, y, z = q0.T; d = skull(m); lip = -.075 - .055 * np.cos(np.clip(np.abs(x) / .20, 0, 1) * np.pi) * step(.1, .3, z); cave = np.maximum(ellipsoid(m, (0, -.150, .220), (.165, .085, .27)), y - lip); d = np.maximum(d, np.where(z > .02, lip - y, -9) * .9); q = ein(m); le = np.linalg.norm(q, axis=1); eye = le - .082; d = -melt(-d, le - .088, .012); nos = np.linalg.norm((m - [.066, .058, .490]) * [.85, 1.25, .7], axis=1) - .021; d = -melt(-d, nos, .010)
    a, b = q[:, 0], q[:, 1]; rim = np.maximum(np.abs(le - .092) - .012, -np.maximum(b - .034 - .10 * a - .0 * a, -.040 - b)); rim = np.maximum(rim, -q[:, 2] - .02); roof = np.maximum(ellipsoid(m, (0, -.085, .20), (.158, .055, .24)), y - lip - .015)
    th = np.min([chain(m, [(hx, -.10, hz), (hx * 1.0, -.10 - L, hz + .004)], np.array([r, r * (.74 if L < .1 else .52)]))[0] for hx, hz, L, r in ((.024, .420, .020, .024), (.070, .414, .022, .024), (.128, .385, .104, .036), (.158, .305, .034, .027), (.166, .245, .030, .026), (.170, .185, .026, .025))], 0)
    ear = frame((.300, .220, -.06), (.50, -.10, .86), (.80, .46, -.38)); e = ear[0](m); ew = .100 * np.sin(np.pi * np.clip(e[:, 0] / .30, .06, 1)**.75) + .012; ed = np.maximum(np.hypot(np.maximum(np.abs(e[:, 1]) - ew, 0), np.maximum(-e[:, 0], np.maximum(e[:, 0] - .26, 0))) + np.minimum(np.abs(e[:, 1]) - ew, 0), np.abs(e[:, 2] + 2.6 * e[:, 1]**2 - .02) - .020) * .8
    # painted: a line of cobalt round the lips, dots where whiskers would grow, a cloud on the cheek
    phil = (1 - step(.004, .009, np.abs(x))) * (z > .38) * (y < .05); dots = np.min([np.hypot(m[:, 1] - b_, m[:, 2] - c_) for b_, c_ in ((.030, .345), (-.005, .305), (.035, .265), (-.015, .375), (-.020, .240))], 0); br = np.maximum((1 - step(.008, .013, dots)) * (m[:, 0] > .10), phil); br = np.maximum(br, scroll(m, CHEEK)); pad = step(.016, -.006, np.maximum(np.maximum(np.abs(x) * .80 - .072 - .55 * (y - .085), y - .148), .036 - y)) * step(.40, .43, z)
    def iris(k): r = np.hypot(a[k], b[k] * 1.0) / .070; pu = np.hypot(a[k] + .006, b[k]) / .070 < .30; return np.where(pu[:, None], (54, 22, 4), ramp(np.clip(r, 0, 1), (255, 250, 214), (255, 214, 106), (238, 142, 30), (120, 54, 10))), np.where(pu, 0, 1.25 * (1 - step(.70, 1.05, r)))
    S = china(d, p, np.clip(br, 0, 1)); was = S[0].col; S[0].col = lambda k: lerp(was(k), np.array([46, 40, 48.]) * (1 + .3 * bumps(p[k], 14))[:, None], np.maximum(pad[k], 1 - step(0, .010, nos[k])))
    return S + [Shape(eye, iris, None, (0, .06)), Shape(rim, lambda k: beaten(p[k], GOLD, .018, .2), None, MG), Shape(roof, lambda k: np.array([150, 66, 34.]) * (1 + .15 * bumps(p[k], 12))[:, None], None, (0, .3)), Shape(th, lambda k: lerp(np.tile(WHITE * 1.01, (len(k), 1)), GOLD, step(-.166, -.184, y[k]) * .9), None, (0, .10)), Shape(ed, lambda k: lerp(WHITE * (.97 + .05 * bumps(p[k], 9))[:, None], ramp(np.clip(.2 + e[k, 0] * 2.4, 0, 1), *HONEY), (e[k, 2] > .004 - 2.6 * e[k, 1]**2) * step(.02, .28, 1 - np.abs(e[k, 1]) / np.maximum(ew[k], .01))), None, GLAZE)]
_v, _w = onto(skull, [[.36, -.05, .17]]); CHEEK = [(_v[0], _w[0], .075, 1, (0, .2, -1.))]
def brows(p):
    m = fold(p - HO); S = tongues(m, [([(.050, .195, .400), (.120, .262, .395), (.215, .285, .330), (.300, .300, .220), (.335, .385, .130), (.300, .440, .080)], (.040, .052, .056, .050, .036, .022)), ([(.215, .262, .330), (.320, .245, .260), (.400, .300, .150), (.405, .370, .090)], (.030, .040, .032, .020))]); K = BROW.shape(m); return [S, K]
BROW = Curls([(.090, .262, .372), (0, .330, .262)], [(.2, .5, .85), (0, .62, .78)], [.062, .085], 3)
JO = np.array([0, -.105, .02]); _a = .46; JM = np.array([[1, 0, 0], [0, np.cos(_a), np.sin(_a)], [0, -np.sin(_a), np.cos(_a)]]).T
def jaw(p):
    q0 = (p - HO - JO) @ JM; m = fold(q0); x, y, z = q0.T; d = melt(ellipsoid(m, (0, -.070, .22), (.160, .070, .190)), limb(m, [(.200, .02, -.04), (.160, -.030, .16)], (.055, .060), 4)[0], .06); d = np.maximum(d, y + .012 - .03 * np.clip(np.abs(x) / .16, 0, 1)**2); d = melt(d, ellipsoid(m, (.180, .015, .105), (.034, .080, .095)), .03); pit = ellipsoid(m, (0, -.012, .22), (.112, .038, .15)); d = -melt(-d, pit, .015); tg = np.maximum(limb(q0, [(0, -.03, .04), (0, .010, .20), (0, .012, .34)], (.060, .066, .044), 5)[0], np.abs(y - .006 + .3 * np.abs(x)) - .024)
    th = np.min([chain(m, [(hx, -.03, hz), (hx, -.03 + L, hz + .004)], np.array([r, r * (.74 if L < .08 else .52)]))[0] for hx, hz, L, r in ((.024, .392, .036, .021), (.064, .386, .038, .021), (.112, .355, .088, .031), (.138, .275, .044, .024), (.144, .215, .040, .023))], 0)
    return china(d, p) + [Shape(tg, lambda k: ramp(np.clip(.55 + .5 * bumps(p[k], 10) - .4 * step(.012, 0, np.abs(x[k])), 0, 1), (150, 52, 34), (214, 96, 66), (236, 140, 104)), None, (0, .22)), Shape(th, lambda k: np.tile(WHITE * 1.01, (len(k), 1)), None, (0, .10))]
def beard(p): q = (p - HO - JO) @ JM; return [BEARD.shape(fold(q))]
BEARD = Curls([(0, -.115, .345), (.085, -.120, .285), (.150, -.105, .195), (.060, -.150, .200), (.200, -.070, .095), (.222, .030, .035)], [(0, -.7, .8), (.5, -.75, .6), (.85, -.6, .3), (.2, -1, .2), (.95, -.4, .1), (.95, -.1, .2)], [.075, .072, .070, .075, .072, .078], 5)

# ---- the mane: rows of curls round the face, over the neck and the chest, then down its back
def bed(p): return melt(ellipsoid(p, (0, 1.76, .62), (.50, .56, .40)), ellipsoid(p, (0, 1.42, .52), (.44, .42, .42)), .16)
def mane():
    g = np.random.default_rng(8); q, w = onto(bed, g.uniform((-.7, .9, -.1), (.7, 2.5, 1.2), (16000, 3))); f = q - HO; face = np.hypot(f[:, 0] / .34, (f[:, 1] - .01) / .36); ok = (np.abs(bed(q)) < .01) & ~((face < 1.) & (f[:, 2] > -.10)) & (q[:, 1] > 1.12 + .35 * np.clip(.45 - q[:, 2], 0, 1)) & (np.hypot(q[:, 0], q[:, 1] - 1.12) > .30) & (q[:, 2] > .24 - .15 * (q[:, 1] > 1.6)); q, w = q[ok], w[ok]; big = .098 + .030 * step(1.9, 1.3, q[:, 1]) - .012 * step(1.35, 1.05, face[ok]); keep, big = packed(q, big, rnd(np.arange(len(q)))); q, w = q[keep], w[keep]; K = Curls(q - w * .028, w + [0, .10, 0], big * 1.10, 8)
    def shapes(p): return [Shape(bed(p) + .006, lambda k: np.asarray(HONEY[0]) * np.ones((len(k), 1)), None, GLAZE), K.shape(p)]
    return forge('mane', shapes, (-.85, .8, -.2), (.85, 2.6, 1.3), .0092, 34000, bend, detail=.95, wear=(0, .10))
def ridge():
    z = np.array([.08, -.06, -.20, -.335, -.46, -.58, -.69, -.79]); r = np.linspace(.100, .078, len(z)); q, w = onto(torso, np.stack([.034 * np.array([1, -1] * 4), 1.75 + 0 * z, z], 1), 14); K = Curls(q - w * .022, w, r, 4, (0, 0, -1.)); return forge('ridge', lambda p: [K.shape(p)], (-.25, 1.2, -1.05), (.25, 1.8, .3), .0088, 6000, 'body', detail=.95, wear=(0, .10))
TB = np.array([0, 1.34, -.93])
FLAME = [([(0, 0, 0), (0, .26, -.22), (0, .62, -.30), (.02, .96, -.16), (.05, 1.16, .06), (.04, 1.16, .20), (.02, 1.06, .22)], (.13, .15, .135, .110, .078, .050, .030))]
for s in (1, -1): FLAME += [([(s * .04, 0, 0), (s * .15, .20, -.18), (s * .25, .48, -.28), (s * .30, .76, -.20), (s * .30, .94, -.02), (s * .25, .94, .10), (s * .22, .86, .11)], (.10, .115, .105, .085, .062, .040, .026)), ([(s * .05, 0, 0), (s * .20, .10, -.16), (s * .36, .26, -.26), (s * .47, .46, -.24), (s * .50, .62, -.10), (s * .45, .64, .0), (s * .42, .57, .02)], (.08, .092, .084, .070, .052, .036, .024))]
def tail(p): return [tongues(p - TB, FLAME), TC.shape(p - TB)]
TC = Curls([(0, .10, .02), (.13, .08, -.02), (-.13, .08, -.02), (0, -.06, -.13), (.12, -.05, -.10), (-.12, -.05, -.10), (0, .16, -.24), (.15, .16, -.24), (-.15, .16, -.24)], [(0, 1, .4), (.8, .6, .3), (-.8, .6, .3), (0, -.3, -1), (.7, -.3, -.8), (-.7, -.3, -.8), (0, .2, -1), (.5, .1, -1), (-.5, .1, -1)], [.10, .095, .095, .10, .09, .09, .10, .09, .09], 6)
def wisps(p):
    """The curls of flame behind its elbows and hocks."""
    L = []
    for s in (1, -1):
        f, h = np.array(FL[s]), np.array(HL[s])
        for o, k in ((f[1] + [s * .03, .02, -.10], 1.), (h[2] + [s * .02, .06, -.02], .9)):
            for dx, dy, dz, r in ((.02, .0, 0, 1.), (.05, .10, .02, .82), (.0, -.10, .02, .74)): L.append(([o + [s * dx, dy, dz + .05], o + [s * (dx + .02), dy + .03 * k, dz - .10 * k], o + [s * (dx + .03), dy + .13 * k * r, dz - .20 * k * r], o + [s * (dx + .02), dy + .25 * k * r, dz - .19 * k * r], o + [s * dx, dy + .27 * k * r, dz - .12 * k * r]], np.array([.055, .058, .048, .034, .022]) * r))
    return [tongues(p, L, k=6)]

# ---- the collar with the sun on it, and the lamp under its paw
CN = unit(np.array([0, .88, .47])); CO = np.array([0, 1.10, .82]); SV, SW = onto(torso, [[0, 1.10, 1.0]]); sin_, SM = frame(SV[0] + SW[0] * .050 + [0, .0, .02], unit(SW[0] + [0, .1, 0]), (1., 0, 0))
def collar(p):
    h = (p - CO) @ CN; s = torso(p); band = np.maximum(np.abs(s - .012) - .020, np.abs(h) - .046); cords = np.hypot(s - .030, np.abs(h) - .046) - .013; a = np.arctan2(p[:, 0], p[:, 2] - .35); n = 34; k = (a / (2 * np.pi) * n + .5) % 1 - .5; bead = np.sqrt((k / n * 2 * np.pi * .47)**2 + h**2 + (s - .032)**2) - .021
    q = sin_(p); r = np.hypot(q[:, 0], q[:, 1]); an = np.arctan2(q[:, 0], q[:, 1]); ry = np.abs(((an / (2 * np.pi) * 14 + .5) % 1) - .5) * 2; disc = np.maximum(r - .112, np.abs(q[:, 2]) - .024); L = np.where(np.round(an / (2 * np.pi) * 14) % 2 == 0, .185, .150); rays = np.maximum(r - L * (1 - .50 * ry**1.2), np.abs(q[:, 2] + .004) - .016) * .75; ring_ = np.minimum(np.hypot(r - .110, q[:, 2] - .022) - .013, np.hypot(r - .066, q[:, 2] - .026) - .010); cab = ellipsoid(q, (0, 0, .018), (.056, .056, .040)); g = np.minimum(np.minimum(disc, rays), ring_)
    return [Shape(band, lambda i: beaten(p[i], COBALT * .75, .03, .2), None, (.35, .35)), Shape(np.minimum(np.minimum(cords, bead), g), lambda i: beaten(p[i], GOLD, .024, .25), lambda i: np.maximum(dents(p[i], .024) * .25, .8 * (1 - step(.0, .16, ry[i])) * (r[i] < .2) * (r[i] > .115)), MG), Shape(cab, lambda i: (np.tile(LIGHT, (len(i), 1)), 1.15 + 0 * r[i]), None, (0, .08))]
LO, LR = np.array([-.37, .335, 1.13]), .335
def lamp(p):
    """A lamp of gold openwork: twelve ribs with a twist in them, a beaded belt, a flower at the top and the foot, daylight inside."""
    q = p - LO; r = np.linalg.norm(q, axis=1); lat = np.arcsin(np.clip(q[:, 1] / np.maximum(r, 1e-6), -1, 1)); lon = np.arctan2(q[:, 0], q[:, 2]); c = np.cos(lat) * LR; n = 12; f = lambda k: np.abs(((lon + k * lat) / (2 * np.pi) * n) % 1 - .5) / n * 2 * np.pi * c; e = f(.95); g = f(-.95); rib = np.hypot(np.maximum(e - .010, 0), r - LR + .022) - .016; rib2 = np.hypot(np.maximum(g - .004, 0), r - LR + .030) - .010
    belt = np.maximum(np.abs(r - LR + .012) - .020, np.abs(lat) * LR - .030); a = (lon / (2 * np.pi) * 24) % 1 - .5; bead = np.sqrt((a / 24 * 2 * np.pi * LR)**2 + (lat * LR)**2 + (r - LR - .006)**2) - .019; cap = np.maximum(np.abs(r - LR + .010) - .020, c - .098 - .022 * np.cos(lon * 6)); edge = np.hypot(r - LR - .004, np.abs(lat) * LR - .030) - .009; d = np.minimum(np.minimum(np.minimum(rib, rib2), np.minimum(belt, bead)), np.minimum(cap, edge)); d = np.maximum(d, -p[:, 1]); core = np.maximum(r - LR + .032, .004 - p[:, 1])
    return [Shape(core, lambda k: (ramp(np.clip(.50 + .55 * bumps(p[k], 6) + .2 * np.cos(lat[k]), 0, 1), (246, 150, 44), (255, 196, 92), (255, 232, 168)), 1.1 + .2 * bumps(p[k], 6)), None, (0, .5)), Shape(d, lambda k: beaten(p[k], GOLD, .026, .25), lambda k: np.maximum(dents(p[k], .026) * .3, .8 * (1 - step(.0, .010, np.abs(cap[k]))) * (np.abs(lat[k]) > 1)), MG)]

BONES = Bones(dict(neck=(None, (0, 1.46, .40), .32), head=('neck', (0, 1.86, .72), .5), jaw=('head', tuple(HO + JO), .55), leg_fl=(None, (.28, 1.14, .42), .5), leg_fr=(None, (-.28, 1.14, .44), .5), leg_bl=(None, (.27, 1.04, -.58), .3), leg_br=(None, (-.27, 1.04, -.60), .3), tail=(None, tuple(TB), .5), tail_tip=('tail', tuple(TB + [0, .55, -.28]), .5)))
def parts():
    up = lambda p: (lambda e: dict(tail=1 - e, tail_tip=e))(step(.42, .80, p[:, 1] - TB[1])); leg = lambda p: {n: ((p[:, 0] * s > 0) & ((p[:, 2] > .0) == f)) * 1. for n, s, f in (('leg_fl', 1, True), ('leg_fr', -1, True), ('leg_bl', 1, False), ('leg_br', -1, False))}
    return [forge('body', body, (-.8, 0, -1.25), (.8, 1.9, 1.6), .0100, 38000, bend, soft=.004, detail=1.05, wear=(0, .10)), forge('head', head, (-.72, 1.55, .45), (.72, 2.6, 1.65), .0078, 22000, 'head', soft=.005, detail=1.35, wear=(0, .10)), forge('brows', brows, (-.6, 2.0, .8), (.6, 2.6, 1.55), .0076, 6500, 'head', detail=1.1, wear=(0, .10)), forge('jaw', jaw, (-.35, 1.5, .8), (.35, 2., 1.6), .0076, 8000, 'jaw', soft=.005, detail=1.2, wear=(0, .10)), forge('beard', beard, (-.4, 1.4, .8), (.4, 2., 1.6), .0078, 5000, 'jaw', detail=1., wear=(0, .10)),
        mane(), ridge(), forge('tail', tail, (-.7, 1.1, -1.5), (.7, 2.7, -.5), .0090, 17000, up, detail=.95, wear=(0, .10)), forge('wisps', wisps, (-.7, .2, -1.5), (.7, 1.5, 1.), .0082, 9000, leg, detail=.95, wear=(0, .10)), forge('collar', collar, (-.65, .8, -.3), (.65, 1.8, 1.2), .0074, 9000, 'body', detail=1.2, wear=(.2, .25)), forge('lamp', lamp, tuple(LO - .38), tuple(LO + .38), .0078, 13000, 'leg_fr', detail=1.2, wear=(.2, .2))]
if __name__ == '__main__': run(parts, BONES, (), 2.6, faces=172000)
