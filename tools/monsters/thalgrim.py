"""
Thalgrim, the captain from the bottom of the sea: a great octopus, sea green over cream, blue rings alight on its skin. It
wears a drowned helmet of green bronze with coral growing on it, a bronze collar, a rope belt hung with glass net floats;
one arm is wound round a ship's anchor, another holds a ship's wheel for a shield, six more carry it.
"""
from creature import *

SEA, DEEP, FOAM, SAND = np.array([18, 78, 92.]), np.array([5, 20, 36.]), np.array([72, 150, 142.]), np.array([146, 112, 62.])
CREAM, ROSE, RING = np.array([236, 208, 174.]), np.array([206, 124, 112.]), np.array([70, 222, 255.])
BRONZE, BRASS, IRON, RUST = np.array([150, 104, 62.]), np.array([206, 158, 82.]), np.array([70, 72, 80.]), np.array([134, 66, 34.])
OAK, ROPE, CORAL, SHELL = np.array([112, 68, 38.]), np.array([176, 142, 96.]), np.array([226, 70, 58.]), np.array([214, 206, 190.])
WET, MG, MB, MI = (0, .38), (.42, .34), (.36, .44), (.38, .46)

class Arm:
    """One arm of the octopus: a tapering limb along a curve, its sucker side `under` carried along it without twisting (or, from
    `hold` on, turned to what it is wound round)."""
    def __init__(s, pts, rad, under=(0, -1., 0), n=7, hold=None):
        s.C = curve(pts, n); m = len(s.C); s.R = thick(m, *rad); T = np.gradient(s.C, axis=0); s.T = unit(T); D = np.empty_like(s.C); d = np.asarray(under, float)
        for i in range(m): d = d - (d @ s.T[i]) * s.T[i]; d = d / np.linalg.norm(d); D[i] = d
        if hold:
            k, o, a = hold; w = step(k - .06, k + .04, np.linspace(0, 1, m))[:, None]; v = np.asarray(o) - s.C; v = v - (v @ a)[:, None] * a; v = v - (v * s.T).sum(1, keepdims=True) * s.T; D = unit(D * (1 - w) + unit(v) * w)
        s.D = D; s.S = np.cross(s.T, D); s.L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(s.C, axis=0), axis=1))]
    def near(s, p):
        """Distance, how far along (0..1), and which side: 1 on the suckers, -1 on the back."""
        best = np.full(len(p), 9.); at = np.zeros(len(p)); m = len(s.C)
        for i in range(m - 1):
            A, e = s.C[i], s.C[i + 1] - s.C[i]; t = np.clip((p - A) @ e / (e @ e), 0, 1); d = np.linalg.norm(p - A - t[:, None] * e, axis=1) - (s.R[i] * (1 - t) + s.R[i + 1] * t); f = d < best; best = np.where(f, d, best); at = np.where(f, i + t, at)
        i = np.minimum(at.astype(int), m - 2); t = (at - i)[:, None]; c = s.C[i] * (1 - t) + s.C[i + 1] * t; D = s.D[i] * (1 - t) + s.D[i + 1] * t; return best, at / (m - 1), (unit(p - c) * unit(D)).sum(1)
    def spot(s, l, a):
        """The point on the skin at length l, turned a from the suckers' middle; the way out of it, and the thickness."""
        P = np.stack([np.interp(l, s.L, s.C[:, k]) for k in range(3)], -1); D, S = (unit(np.stack([np.interp(l, s.L, v[:, k]) for k in range(3)], -1)) for v in (s.D, s.S)); r = np.interp(l, s.L, s.R); n = np.cos(a) * D + np.sin(a) * S; return P + n * r, n, r
    def cups(s, a=.08, b=.985):
        """Two rows of suckers, smaller and smaller to the tip."""
        out = []; l = s.L[-1] * a
        while l < s.L[-1] * b:
            r = np.interp(l, s.L, s.R)
            for g in (1, -1): c, n, _ = s.spot(l + (g > 0) * .42 * r, g * .50); out.append((c - n * r * .04, n, r * .40))
            l += max(r * .86, .012)
        return out
    def marks(s, g, a=.05, b=.8):
        out = []; l = s.L[-1] * a
        while l < s.L[-1] * b: r = np.interp(l, s.L, s.R); c, n, _ = s.spot(l, np.pi + g.uniform(-.85, .85)); out.append((c, r * g.uniform(.34, .56))); l += r * g.uniform(1.25, 1.9)
        return out
def flip(L): return [tuple([v[0] * [-1, 1, 1], v[1] * [-1, 1, 1], v[2]] if len(v) == 3 else [v[0] * [-1, 1, 1], v[1]]) for v in L]
def cupped(p, cups):
    """Suckers: soft rings with a hollow in the middle."""
    from scipy.spatial import cKDTree
    c, n, r = (np.array([k[i] for k in cups]) for i in range(3)); _, j = cKDTree(c).query(p, k=3); d = np.full(len(p), 9.); q = np.zeros(len(p))
    for k in range(3): i = j[:, k]; v = p - c[i]; h = (v * n[i]).sum(1); a = np.sqrt(np.maximum((v * v).sum(1) - h * h, 0)); ri = r[i]; e = np.minimum(np.hypot(a - ri * .72, (h - ri * .20) * .95) - ri * .34, np.maximum(a - ri * .8, np.abs(h + ri * .10) - ri * .22)); f = e < d; d = np.where(f, e, d); q = np.where(f, a / ri, q)
    return Shape(d, lambda m: ramp(q[m] * .82, (92, 40, 48), ROSE * .85, ROSE, CREAM * 1.02, CREAM) * (1 + .06 * speck(p[m], 50))[:, None], lambda m: (1 - step(.12, .42, q[m])) * .8, WET)
class Rings:
    def __init__(s, marks): from scipy.spatial import cKDTree; s.c = np.array([k[0] for k in marks]); s.r = np.array([k[1] for k in marks]); s.t = cKDTree(s.c)
    def at(s, p):
        """0 away from any ring, 1 on the lit line; and how dark the skin is about it."""
        _, j = s.t.query(p, k=3); lit = np.zeros(len(p)); dark = np.zeros(len(p)); w = .10 * speck(p, 30, 3) + .22 * bumps(p, 9)
        for k in range(3): i = j[:, k]; q = np.linalg.norm(p - s.c[i], axis=1) / s.r[i] * (1 + w); lit = np.maximum(lit, 1 - step(.10, .24, np.abs(q - .72))); dark = np.maximum(dark, 1 - step(.90, 1.75, q))
        return lit, dark
def pebbles(p, size=.030): g = grain(size, 12); d, i = g.near(p); return np.clip(1 - (d / (size * .60))**2, 0, 1), i
def skin(p, under, rings=None, top=None):
    """Wet skin: dark on the back, foam green on the sides, cream where the suckers are; the rings alight."""
    g, i = pebbles(p); b = bumps(p, 4.2) + .5 * bumps(p, 11); c = ramp(np.clip(.34 + .30 * b + .20 * g + .16 * (rnd(i) - .5), 0, 1), DEEP * 1.5, SEA, SEA * 1.3, FOAM); c = lerp(c, DEEP * 1.6, .45 * step(.1, .7, bumps(p, 2.6))); u = np.clip(under, 0, 1); c = lerp(c, CREAM * (1 + .07 * speck(p, 26))[:, None], u); lit = np.zeros(len(p))
    if rings: lit, dark = rings.at(p); keep = np.clip(1 - 1.6 * u, 0, 1); lit = lit * keep; c = lerp(c, SAND * (1 + .25 * b)[:, None], dark * keep * .80); c = lerp(c, DEEP * .7, step(.62, .95, dark) * keep * .85); c = lerp(c, RING, lit)
    return c, lit * .95
def pores(p): return .55 * pebbles(p)[0] + .25 * wrinkle(p, .05, 5)

# ---- how it stands: three arms to a side on the ground, one raised on each
G1 = Arm([(.17, .74, .22), (.34, .50, .44), (.46, .16, .62), (.62, .085, .84), (.86, .07, .90), (1.03, .10, .78), (1.02, .20, .66), (.92, .24, .68)], (.165, .150, .120, .096, .072, .050, .032, .016))
G2 = Arm([(.28, .74, -.02), (.60, .54, .02), (.86, .20, .06), (1.10, .085, .10), (1.36, .065, .04), (1.54, .10, -.12), (1.52, .22, -.24), (1.40, .27, -.20)], (.170, .155, .125, .100, .075, .052, .033, .016))
G3 = Arm([(.18, .74, -.24), (.38, .54, -.50), (.52, .20, -.76), (.66, .085, -1.00), (.62, .065, -1.26), (.42, .09, -1.42), (.24, .18, -1.36), (.26, .27, -1.24)], (.170, .155, .125, .100, .075, .052, .033, .016))
GROUND = (G1, G2, G3); g_ = np.random.default_rng(4)
def torso(m): return melt(ellipsoid(m, (0, .66, -.02), (.40, .30, .40)), ellipsoid(m, (0, 1.00, -.02), (.35, .34, .33)), .12)
def flesh(p):
    m = fold(p); d = np.full(len(p), 9.); un = np.zeros(len(p)); al = np.zeros(len(p))
    for a in GROUND: e, t, c = a.near(m); f = e < d; un = np.where(f, c, un); al = np.where(f, t, al); d = melt(d, e, .07) if a is not G1 else e
    b = torso(m); return melt(d, b, .13), np.where(b < d - .02, 0, un), al
MARKS = [k for a in GROUND for L in (a.marks(g_),) for k in L]; RG = Rings(MARKS + flip(a_ for a in GROUND for a_ in a.marks(g_)))
def body(p): d, u, _ = flesh(p); return [Shape(d, lambda k: skin(p[k], step(.05, .55, u[k]) , RG), lambda k: pores(p[k]) * (1 - .8 * step(.0, .5, u[k])), WET)]
def bend(p): x, y, z = p.T; t = step(-.38, -.72, z) * step(.62, .30, y) * step(1.0, .8, np.abs(x)); e = step(-1.02, -1.24, z); return dict(tail=t * (1 - e), tail_tip=t * e)
def cups(a, side): L = a.cups(); L = L if side > 0 else flip(L); return lambda p: [cupped(p, L)]

# ---- the anchor and the wheel, and the arms that hold them
AL, AD = np.array([-1.00, .50, .66]), unit(np.array([-.10, 1., -.10])); ain, AM = frame(AL, AD, (1, 0, .28)); AT = 1.52   # its shank: from below, and up
HUB, HN = np.array([.86, 1.12, .70]), unit(np.array([.34, .08, 1.])); win, WM = frame(HUB, HN); wl = lambda *v: HUB + WM @ np.asarray(v, float)
def coil(z0, z1, turns, a0, r0, r1, n=22):
    """Wound round the shank from z0 to z1."""
    t = np.linspace(0, 1, n); a = a0 + turns * 2 * np.pi * t; r = .046 + r0 + (r1 - r0) * t; return [AL + AM @ np.array([r_ * np.cos(b), r_ * np.sin(b), z]) for r_, b, z in zip(r, a, z0 + (z1 - z0) * t)]
RA = Arm([(-.24, 1.00, .02), (-.52, .98, -.06), (-.82, 1.00, .02), (-.98, 1.00, .26)] + coil(.44, .82, 1.75, -1.9, .070, .026), (.150, .135, .115, .098, .084, .078, .072, .066, .060, .052, .044, .034, .022), n=4, hold=(.30, AL, AD))
LA = Arm([(.24, 1.00, .02), (.54, .96, -.06), (.88, .96, .02), (1.10, 1.02, .28), wl(.20, -.05, -.17), wl(.02, .0, -.135), wl(-.13, .04, -.085), wl(-.205, .075, .02), wl(-.175, .085, .10), wl(-.095, .055, .115)], (.150, .135, .118, .100, .080, .066, .052, .040, .030, .018), under=(0, -1., .2))
def raised(a, seed):
    L = a.cups(.12); rg = Rings(a.marks(np.random.default_rng(seed), .12, .6))
    def shapes(p): d, t, c = a.near(p); return [Shape(d, lambda k: skin(p[k], step(.05, .55, c[k]), rg), lambda k: pores(p[k]) * (1 - .8 * step(0, .5, c[k])), WET), cupped(p, L)]
    return shapes
def rusty(p): return lerp(beaten(p, IRON, .06, .5), RUST * (1 + .25 * speck(p, 30))[:, None], np.clip(bumps(p, 5, ) * 1.1 - .12 + .4 * speck(p, 17, 2), 0, .85))
def limpets(P, N, S):
    """Barnacles: small ribbed cones with a mouth."""
    from scipy.spatial import cKDTree
    P, N, S = np.asarray(P), np.asarray(N), np.asarray(S); T = cKDTree(P)
    def shape(p):
        _, j = T.query(p, k=min(3, len(P))); d = np.full(len(p), 9.); q = np.zeros(len(p)); a_ = np.zeros(len(p))
        for k in range(j.shape[1]):
            i = j[:, k]; v = p - P[i]; s = S[i]; n = N[i]; h = (v * n).sum(1) / s; r = np.sqrt(np.maximum((v * v).sum(1) - (h * s)**2, 0)) / s; e1 = unit(np.cross(n, [.3, .9, .2])); az = np.arctan2((v * np.cross(n, e1)).sum(1), (v * e1).sum(1)); R_ = 1.0 - .46 * np.clip(h, -.3, 1) + .05 * np.sin(az * 9); e = np.maximum(np.maximum(np.maximum((r - R_) * .85, h - .92), -.6 - h), -np.maximum(r - .30, .45 - h)) * s; f = e < d; d = np.where(f, e, d); q = np.where(f, r, q); a_ = np.where(f, az, a_)
        return Shape(d, lambda m: lerp(SHELL * (.88 + .14 * np.sin(a_[m] * 9))[:, None], (48, 44, 48), 1 - step(.22, .36, q[m])), lambda m: np.clip(.4 - .5 * np.sin(a_[m] * 9), 0, .7), (0, .8))
    return shape
def anchor_iron(q):
    x, y, z = q.T; a = np.abs(x); shank = np.maximum(np.maximum(box2(x, y, .046, .040, .014), -z), z - AT); arm, t = limb(np.stack([a, y, z], 1), [(0, 0, AT + .005), (.19, 0, AT - .03), (.36, 0, AT - .15), (.455, 0, AT - .33)], (.070, .062, .050, .034), 7); d = melt(shank, arm, .03)
    D = unit(np.array([.095, -.18 * 1.0])); u = (a - .405) * D[0] + (z - AT + .235) * D[1]; w = (a - .405) * D[1] - (z - AT + .235) * D[0]; fl = np.maximum(np.hypot(y / .125, (u + .01) / .150) - 1, 0) * .12; palm = np.maximum((np.hypot(y / .125, u / .150) - 1) * .115, np.abs(w + .022) - .017); return d, melt(d, palm, .012)
gb = np.random.default_rng(8); _P = np.c_[gb.uniform(-.40, .40, 34), gb.choice([-1, 1], 34) * .08, AT + gb.uniform(-.20, .06, 34)]; _P[:, 2] -= .55 * np.abs(_P[:, 0])**1.6; _P, _N = onto(lambda q: anchor_iron(q)[1], _P); _ok = np.abs(anchor_iron(_P)[1]) < .002; BA = limpets(_P[_ok], _N[_ok], gb.uniform(.016, .034, 34)[_ok])
def anchor(p):
    q = ain(p); x, y, z = q.T; d0, d = anchor_iron(q); st, _ = limb(q, [(0, -.30, .16), (0, 0, .16), (0, .30, .16)], (.026, .038, .026), 4); balls = np.linalg.norm(np.stack([x, np.abs(y) - .31, z - .16], 1), axis=1) - .046; band = np.min([np.maximum(box2(x, y, .060, .054, .016), np.abs(z - c) - .024) for c in (.16, .36, 1.02, AT - .10)], 0)
    rg = np.hypot(np.hypot(x, z + .075) - .085, y) - .019; link = np.full(len(p), 9.); c = np.array([0, 0, -.16]); down = AM.T @ np.array([0, -1., 0])
    for i in range(3): c0 = c + down * (.055 + .085 * i); v = q - c0; e = np.cross(down, [1., 0, 0]) if i % 2 else np.array([1., 0, 0]); e = unit(e - (e @ down) * down); a = v @ down; b = v @ e; n_ = v @ np.cross(down, e); link = np.minimum(link, np.hypot(np.hypot(np.maximum(np.abs(a) - .026, 0), b) - .032, n_) - .0125)
    return [Shape(d, lambda k: rusty(p[k]), lambda k: dents(p[k], .06) * .35, MI), Shape(np.minimum(st, link), lambda k: rusty(p[k]) * 1.05, lambda k: dents(p[k], .05) * .3, MI), Shape(np.minimum(np.minimum(balls, band), rg), lambda k: beaten(p[k], BRASS, .035, .5, .7), lambda k: dents(p[k], .035) * .3, MG), BA(q)]
def wheel(p):
    q = win(p); x, y, z = q.T; r = np.hypot(x, y); az = np.arctan2(y, x); s8 = (az / (2 * np.pi) * 8 + .5) % 1 - .5; side = np.sin(s8 / 8 * 2 * np.pi) * r; R0 = .315
    rim = np.maximum(np.abs(r - R0) - .043, np.abs(z) - .030); rim = np.maximum(rim, (np.abs(r - R0) + np.abs(z) - .060) * .707); hub = np.maximum(r - .098, np.abs(z) - .052); rad = np.interp(r, [.08, .12, .17, .23, .28, .36, .385, .41, .45, .475, .495], [.030, .020, .026, .018, .024, .021, .015, .021, .026, .022, .012]); sp = np.maximum(np.hypot(side, z) - rad, r - .497) * .9
    ring = np.maximum(np.abs(np.abs(r - R0) - .043) - .007, np.abs(z) - .034); cap = np.maximum(ellipsoid(q, (0, 0, .045), (.072, .072, .040)), -.04 - z); caps = np.sqrt((side)**2 + (r - R0)**2 + ((np.abs(z) - .032) * 1.4)**2) - .017; col = np.maximum(np.hypot(side, z) - rad - .008, np.abs(r - .378) - .010); star = poly(np.abs(((az / (2 * np.pi) * 8) % 1) - .5) * .0 + np.abs(side), r, [(0, .064), (.013, .028), (0, .0)])
    def wood(k): b = strands(p[k], unit(np.stack([-y[k], x[k], 0 * x[k]], 1) @ WM.T) if 0 else WM[:, 0], 26, 6); g = np.sin(r[k] * 210 + 3 * bumps(p[k], 7)) * (rim[k] < .004) + np.sin(z[k] * 260 + side[k] * 200) * (rim[k] >= .004); j = (np.abs(((az[k] / (2 * np.pi) * 8) % 1) - .5) < .012) & (rim[k] < .004); return OAK * (.92 + .13 * g + .12 * b - .45 * j)[:, None]
    return [Shape(rim, wood, lambda k: np.maximum(np.clip(.25 - .3 * np.sin(r[k] * 210 + 3 * bumps(p[k], 7)), 0, .5), (np.abs(((az[k] / (2 * np.pi) * 8) % 1) - .5) < .012) * 1.), (0, .50)), Shape(np.minimum(hub, sp), wood, None, (0, .50)), Shape(np.minimum.reduce([ring, cap, caps, col]), lambda k: beaten(p[k], BRASS, .03, .45, .45), lambda k: np.maximum(dents(p[k], .03) * .25, (r[k] < .066) * (1 - step(.0, .006, np.abs(star[k]))) * .9), MG)]

# ---- the head: a sack of a mantle, heavy brows over barred golden eyes
EC, ER = np.array([.225, 1.500, .285]), .100; ein, EM = frame(EC, (.42, -.04, 1))
def sac(m):
    d = ellipsoid(m, (0, 1.72, -.26), (.42, .44, .50)); d = melt(d, ellipsoid(m, (0, 1.42, .05), (.345, .31, .32)), .12); d = melt(d, ellipsoid(m, (0, 1.52, -.66), (.30, .36, .30)), .16); d = melt(d, limb(m, [(0, 1.06, -.02), (0, 1.22, 0), (0, 1.40, .02)], (.30, .32, .33), 4)[0], .08); return d
def face(m):
    d = melt(sac(m), ellipsoid(m, EC - [.015, 0, .03], (.128, .120, .120)), .05); d = melt(d, limb(m, [(.03, 1.535, .390), (.13, 1.575, .418), (.25, 1.655, .368), (.37, 1.640, .22)], (.040, .052, .054, .030), 6)[0], .035); d = melt(d, limb(m, [(.10, 1.40, .375), (.22, 1.375, .375), (.34, 1.42, .27)], (.022, .032, .020), 6)[0], .03); return -melt(-d, sphere(m, EC + EM[:, 2] * .03, ER * 1.03), .012)
_a = np.random.default_rng(11); _q = np.c_[_a.uniform(-.7, .7, 150), _a.uniform(1.25, 2.1, 150), _a.uniform(-1.1, .5, 150)]; _q, _ = onto(sac, _q); _k = []
for v in _q:
    if (v[2] < .16 or v[1] > 1.62) and all(np.linalg.norm(v - w) > .125 for w in _k): _k.append(v)
HRG = Rings([(v, _a.uniform(.036, .062)) for v in _k])
def head(p):
    m = fold(p); x, y, z = p.T; d = face(m); q = ein(m); u, v, w = q.T; le = np.linalg.norm(q, axis=1); eye = le - ER; op = v + .30 * u; lid = np.maximum(np.abs(le - ER - .006) - .012, -np.maximum(op - .034 + 2.2 * u * u, -.040 - v + 2.0 * u * u)); lid = np.maximum(lid, -w - .02)
    sp = limb(m, [(.27, 1.24, .02), (.40, 1.22, .06), (.50, 1.25, .16)], (.085, .070, .062), 6); tip = np.array([.50, 1.25, .16]); ax = unit(np.array([.10, .03, .10])); e = (m - tip) @ ax; ho = np.linalg.norm(m - tip - e[:, None] * ax, axis=1); siph = np.maximum(np.maximum(sp[0], e), -np.maximum(ho - .040, -e - .09)); low = step(1.40, 1.22, y) * step(-.1, .25, z)
    beak = np.minimum(ellipsoid(p, (0, 1.300, .355), (.055, .060, .060)), ellipsoid(p, (0, 1.255, .345), (.045, .035, .050)))
    def iris(k): a = np.arctan2(v[k], u[k]); r = np.hypot(u[k], v[k]) / ER; pu = np.maximum(np.abs(v[k]) - .0155 - .010 * step(.02, .045, np.abs(u[k])), np.abs(u[k]) - .056) < 0; c = ramp(np.clip(r * 1.25 + .10 * np.sin(a * 26) , 0, 1), (255, 226, 120), (250, 176, 48), (196, 96, 20), (60, 30, 20)); g = np.where(pu, 0, .75 * (1 - step(.6, .95, r))); return np.where(pu[:, None], (6, 8, 14), c), g
    return [Shape(d, lambda k: skin(p[k], .75 * low[k], HRG), lambda k: pores(p[k]), WET), Shape(eye, iris, None, (0, .10)), Shape(lid, lambda k: skin(p[k], np.zeros(len(np.atleast_1d(k))) + .10)[0] * .72, lambda k: wrinkle(p[k], .02, 3) * .6, WET), Shape(siph, lambda k: lerp(skin(p[k], .35 + 0 * e[k])[0], DEEP * .5, (ho[k] < .044) * (e[k] > -.12) * 1.), lambda k: pores(p[k]) * .7, WET), Shape(np.where(z > .2, beak, 9.), (44, 34, 34), None, (0, .3))]

# ---- a captain's beard: short arms round the mouth, and two for a moustache
def beard():
    g = np.random.default_rng(6); A = []
    for a, L in ((-1.02, .30), (-.70, .40), (-.40, .48), (-.13, .55), (.15, .53), (.42, .46), (.72, .41), (1.02, .29)):
        s, c = np.sin(a), np.cos(a); b = np.array([s * .235, 1.300 - .05 * abs(s), .10 + c * .260]); o = np.array([s, 0, c]); w = g.uniform(-.05, .05); sd = np.array([c, 0, -s]) * (1 if a > 0 else -1); A.append(Arm([b, b + o * .075 + [0, -L * .26, 0] + sd * w * .4, b + o * .085 + [0, -L * .62, 0] + sd * w, b + o * .105 + [0, -L * .90, 0] + sd * (.03 + w), b + o * .150 + [0, -L * .97, 0] + sd * (.075 + w), b + o * .165 + [0, -L * .84, 0] + sd * (.085 + w)], (.050, .046, .038, .029, .020, .011), under=-o, n=5))
    for s in (1, -1): f = np.array([s, 1, 1.]); A.append(Arm([f * k for k in ((.05, 1.345, .365), (.16, 1.318, .425), (.285, 1.225, .440), (.360, 1.080, .430), (.415, .955, .440), (.490, .900, .445), (.540, .945, .440))], (.046, .052, .043, .034, .025, .017, .010), under=(0, -1., -.3), n=5))
    def shapes(p):
        d = np.full(len(p), 9.); u = np.zeros(len(p)); t = np.zeros(len(p))
        for a in A: e, ti, c = a.near(p); f = e < d; d = np.where(f, e, d); u = np.where(f, c, u); t = np.where(f, ti, t)
        band = np.abs(np.sin(t * 22)); return [Shape(d, lambda k: (lambda c, tip: (lerp(c, RING, tip), tip * .9))(lerp(skin(p[k], step(.2, .7, u[k]))[0], DEEP, .55 * step(.75, .95, band[k]) * step(.4, -.2, u[k])), step(.90, 1.0, t[k])), lambda k: np.maximum(pores(p[k]) * .5, step(.80, .97, band[k]) * .5), WET)]
    return forge('beard', shapes, (-.6, .65, .1), (.6, 1.5, .75), .0066, 13000, 'jaw', detail=1.1, wear=(0, .15))

# ---- the drowned helmet
H0 = np.array([0, 1.835, -.215]); hin, HM = frame(H0, (0, .30, 1.)); DX, DY, DZ = .452, .435, .535
def bronze(p, s=.055): return beaten(p, BRONZE, s, .45, 1.05)
def brim(x, z): return .015 + .30 * np.abs(z / .74)**2.2 - .055 * (x / .57)**2
def helmet(p):
    q = hin(p); x, y, z = q.T; k = np.sqrt((x / DX)**2 + (y / DY)**2 + (z / DZ)**2); dm = (k - 1) * .44; cut = np.where(np.abs(z) < .5, brim(x, z), .1) - y; dome = np.maximum(np.abs(dm) - .017, cut + .012)
    e = np.hypot(x / .57, z / .74); eb = (e - 1) * .60; br = np.maximum.reduce([np.abs(y - brim(x, z)) * .86 - .0125, eb, -dm - .12]); az = np.arctan2(x, z); bead = np.hypot(eb, (y - brim(x, z)) * .9) - .0195 - .003 * np.sin(az * 64)
    kz = np.sqrt((y / DY)**2 + (z / DZ)**2); hi = .34 * np.clip(y / .43, 0, 1)**.8; top = (kz - 1 - hi) * .45; comb = np.maximum.reduce([np.abs(x) - .017 - .006 * np.clip(-top / .15, 0, 1), top, -y + brim(x, z), -dm - .01]); cb = np.maximum(np.hypot(top, x) - .024, -y + brim(x, z) + .03); band = np.maximum(np.abs(dm - .010) - .020, np.maximum(np.abs(y - brim(x, z) * .55 - .085) - .024, brim(x, z) + .012 - y)); n = 18; a = (np.arctan2(x / DX, z / DZ) / (2 * np.pi) * n) % 1 - .5; st = np.sqrt((a / n * 2 * np.pi * .47)**2 + (y - brim(x, z) * .55 - .085)**2 + (dm - .032)**2) - .017; st = np.maximum(st, brim(x, z) - y)
    wave = np.abs((kz - 1 - .16 * hi / .34 - .035 * np.sin(np.arctan2(z, y) * 13)) * .45); leaf = np.abs(np.hypot(np.abs(x) - .20, (y - .26) * .9) - .055 - .045 * np.abs(np.sin(2 * np.arctan2(y - .26, np.abs(x) - .20)))) * .7
    return [Shape(dome, lambda i: bronze(p[i]), lambda i: np.maximum(dents(p[i], .055) * .35, 1 - step(.003, .010, leaf[i])), MB), Shape(br, lambda i: bronze(p[i]), lambda i: np.maximum(dents(p[i], .055) * .35, 1 - step(.003, .009, np.abs(e[i] - .86) * .6)), MB), Shape(comb, lambda i: bronze(p[i], .045), lambda i: np.maximum(dents(p[i], .045) * .25, 1 - step(.004, .011, wave[i])), MB), Shape(np.minimum.reduce([bead, cb]), lambda i: beaten(p[i], BRASS, .03, .5, .6), None, MG), Shape(np.minimum(band, st), lambda i: beaten(p[i], BRASS, .035, .5, .7), lambda i: dents(p[i], .035) * .3, MG)]
def coral():
    """Red coral, grown out of the helmet's left side; barnacles about its foot."""
    g = np.random.default_rng(15); T = []; f = lambda *v: H0 + HM @ np.asarray(v, float)
    def grow(a, d, l, r, n):
        b = a + d * l * .55 + g.normal(0, .012, 3); c = a + d * l; T.append(([a, b, c], (r, r * .86, r * .78)))
        if n:
            for s in (1, -1)[:2 if n > 1 or g.random() < .8 else 1]: v = unit(np.cross(d, [0, .3, 1.]) + g.normal(0, .25, 3)); grow(c - d * r * .5, unit(d + v * s * g.uniform(.45, .75) + [0, .18, 0]), l * g.uniform(.70, .86), r * .76, n - 1)
    grow(f(.27, .30, .06), unit(HM @ np.array([.55, .85, .05])), .15, .034, 3); grow(f(.33, .22, -.14), unit(HM @ np.array([.85, .62, -.25])), .12, .030, 2)
    P = np.array([f(.40, .15, .12), f(.41, .13, -.02), f(.30, .28, -.10), f(.36, .20, -.28), f(.24, .34, .16), f(.42, .10, -.18), f(.37, .16, .24), f(-.38, .18, .05), f(-.40, .14, -.10), f(-.36, .20, -.22)]); N = unit((P - H0) @ HM / [DX**2, DY**2, DZ**2] @ HM.T); P = P + N * .012; ba = limpets(P, N, np.array([.040, .030, .034, .042, .028, .034, .026, .040, .032, .028]))
    def shapes(p):
        d = np.full(len(p), 9.); t = np.zeros(len(p))
        for c, r in T: e, k = limb(p, c, r, 4); d = melt(d, e, .012) if d.min() < 9 else e; t = np.where(e < d + .01, np.linalg.norm(p - T[0][0][0], axis=1), t)
        return [Shape(d, lambda k: lerp(CORAL * (.86 + .22 * bumps(p[k], 14))[:, None], (255, 196, 168), np.clip(pebbles(p[k], .018)[0] * 1.3 - .75, 0, 1) * .8 + .5 * step(.30, .42, t[k])), lambda k: 1 - pebbles(p[k], .018)[0], (0, .62)), ba(p)]
    return forge('coral', shapes, (.1, 1.85, -.7), (.95, 2.75, .4), .0072, 7500, 'head', detail=1.1, wear=(0, .2))

# ---- collar, belt and floats
def collar(p):
    """The collar of an old diving dress: bronze, bolted, a compass rose hung in front."""
    m = fold(p); x, y, z = p.T; s = torso(m); az = np.arctan2(m[:, 0], z); lo = 1.045 - .12 * np.cos(az)**2 - .10 * (np.abs(np.cos(az)) > .95) * 0; top = 1.225; d = np.maximum(np.maximum(np.abs(s - .055 - .03 * (y < 1.1)) - .020, lo - y), y - top); rol = np.hypot(np.hypot(x, z + .02) - .335, y - top) - .030; ed = np.maximum(np.abs(s - .060 - .03 * (y < 1.1)) - .030, np.abs(y - lo) - .018); n = 14; a = (np.arctan2(x, z) / (2 * np.pi) * n + .5) % 1 - .5; bolt = np.sqrt((a / n * 2 * np.pi * .41)**2 + (y - 1.155)**2 + (s - .080)**2) - .021
    c = np.array([0, .955, .478]); q = frame(c, (0, .06, 1))[0](p); r = np.hypot(q[:, 0], q[:, 1]); disc = np.maximum(r - .098, np.abs(q[:, 2]) - .018); rm = np.hypot(r - .098, q[:, 2]) - .017; b = np.arctan2(q[:, 0], q[:, 1]); k = np.abs(((b / (2 * np.pi) * 8 + .5) % 1) - .5) * 2; L = np.where(np.round(b / (2 * np.pi) * 8) % 2 == 0, .082, .054); st = np.maximum(r - L * (1 - .80 * np.sqrt(np.clip(k, 0, 1))), np.abs(q[:, 2] - .020) - .012) * .7
    return [Shape(np.minimum(d, 9), lambda i: bronze(p[i]), lambda i: np.maximum(dents(p[i], .055) * .4, 1 - step(.003, .009, np.abs(y[i] - lo[i] - .055))), MB), Shape(np.minimum(rol, ed), lambda i: beaten(p[i], BRASS, .04, .5, .7), lambda i: dents(p[i], .04) * .3, MG), Shape(bolt, lambda i: beaten(p[i], BRASS, .03, .5, .5), None, MG), Shape(disc, lambda i: bronze(p[i], .03) * .7, None, MB), Shape(np.minimum(rm, st), lambda i: beaten(p[i], BRASS * 1.08, .025, .4, .2), None, MG)]
def reach(a, y):
    """How far out the flesh goes at height y in direction a."""
    t = np.linspace(.2, .8, 121); q = np.c_[np.sin(a) * t, np.full(121, float(y)), np.cos(a) * t]; return t[np.flatnonzero(flesh(q)[0] < 0).max()]
_z = np.linspace(0, 2 * np.pi, 61)[:-1]; ROPES = []
for y0, dy, r in ((.880, .030, .036), (.818, -.014, .032)):
    Y = y0 + dy * np.cos(_z - .6); t = np.array([reach(a, y) for a, y in zip(_z, Y)]); t = np.max([np.roll(t, k) - .010 * abs(k) for k in range(-4, 5)], 0) + r * .55; ROPES.append(np.c_[np.sin(_z) * t, Y, np.cos(_z) * t])   # (stretched over the hollows between the arms)
FLOAT = [(a, r) for a, r in ((.02, .080), (-1.10, .078), (1.22, .084), (-2.25, .092), (2.55, .080))]; FC = []
for a, r in FLOAT:
    o = np.array([np.sin(a), 0, np.cos(a)]); b = o * reach(a, .80) + [0, .80, 0]; c = b + o * (r + .02) + [0, -.115, 0]
    while flesh(c[None])[0][0] < r * .97: c = c + o * .01
    FC.append((c, r, b + o * .06 + [0, .02, 0]))
def rope(p, C, r, tw=52):
    d, t = chain(p, np.r_[C, C[:1]], np.full(len(C) + 1, r)); return d, t
def twist(p, C, r):
    """A laid rope: three strands winding round each other; its distance and how deep its grooves are."""
    from scipy.spatial import cKDTree
    d, t = rope(p, C, r); n = len(C); i = np.minimum((t * n).astype(int), n - 1); A = C[i]; T = unit(C[(i + 1) % n] - A); o = p - A - ((p - A) * T).sum(1, keepdims=True) * T; U = unit(np.cross(T, [0, 1., 0])); a = np.arctan2((o * np.cross(T, U)).sum(1), (o * U).sum(1)); w = np.abs(np.sin(1.5 * a + t * n * 1.05 * np.pi)); return d - r * .22 * (w - .5), w
def belt(p):
    d1, w1 = twist(p, ROPES[0], .036); d2, w2 = twist(p, ROPES[1], .032); d = np.minimum(d1, d2); w = np.where(d1 < d2, w1, w2); gl = np.full(len(p), 9.); net = np.full(len(p), 9.); hang = np.full(len(p), 9.)
    for c, r, b in FC:
        v = p - c; l = np.linalg.norm(v, axis=1); gl = np.minimum(gl, l - r); n = v / np.maximum(l, 1e-6)[:, None]; th = np.arccos(np.clip(n[:, 1], -1, 1)); a = np.arctan2(n[:, 0], n[:, 2]); g = np.minimum(np.abs(np.sin(3 * a + th * 2.6)), np.abs(np.sin(3 * a - th * 2.6))) / 3 * np.maximum(np.sin(th), .12) * r; net = np.minimum(net, np.maximum(np.hypot(g, l - r - .003) - .0085, 0) if 0 else np.hypot(g, l - r - .003) - .0085); hang = np.minimum(hang, limb(p, [c + [0, r * .92, 0], (c + [0, r, 0] + b) / 2 + [0, .02, 0], b], (.017, .013, .016), 4)[0])
    fib = lambda k: ROPE * (.80 + .26 * w[k] + .14 * speck(p[k], 60))[:, None]
    return [Shape(d, fib, lambda k: 1 - step(0, .55, w[k]), (0, .85)), Shape(gl, lambda k: (np.array([44, 168, 150.]) * (.8 + .3 * bumps(p[k], 9))[:, None], .42 + .18 * bumps(p[k], 9)), None, (0, .08)), Shape(np.minimum(net, hang), lambda k: ROPE * (.72 + .2 * speck(p[k], 70))[:, None], lambda k: np.clip(speck(p[k], 90), 0, 1) * .6, (0, .85))]

BONES = Bones(dict(neck=(None, (0, 1.14, -.02), .45), head=('neck', (0, 1.34, -.06), .5), jaw=('head', (0, 1.33, .26), .5), leg_fl=(None, (.24, 1.00, .02), .55), leg_fr=(None, (-.24, 1.00, .02), .55), tail=(None, (0, .50, -.40), .4), tail_tip=('tail', (0, .08, -1.05), .5)))
def parts():
    P = [forge('hide', body, (-1.65, 0, -1.55), (1.65, 1.35, 1.0), .0115, 26000, bend, detail=.75, wear=(0, .10))]
    for n, a, f in (('front', G1, 4200), ('side', G2, 4200), ('back', G3, 4200)):
        for s in (1, -1): P.append(forge(f'cups_{n}{"l" if s > 0 else "r"}', cups(a, s), (0 if s > 0 else -1.6, 0, -1.5), (1.6 if s > 0 else 0, .8, 1.), .0072, f, bend, detail=.8, wear=(0, .15)))
    P += [forge('arm_r', raised(RA, 3), (-1.5, .7, -.3), (-.1, 1.6, .9), .0085, 13000, 'leg_fr', detail=.95, wear=(0, .12)), forge('arm_l', raised(LA, 5), (.1, .7, -.3), (1.4, 1.5, 1.), .0085, 11000, 'leg_fl', detail=.95, wear=(0, .12)), forge('anchor', anchor, (-1.85, .1, .1), (-.5, 2.2, 1.1), .0074, 12000, 'leg_fr', detail=1.1, wear=(.35, .35)), forge('wheel', wheel, (.3, .55, .3), (1.45, 1.7, 1.), .0068, 11000, 'leg_fl', detail=1.2, wear=(.25, .25)),
        forge('head', head, (-.68, 1.0, -1.05), (.68, 2.3, .55), .0088, 20000, lambda p: dict(head=step(1.16, 1.34, p[:, 1]), neck=1 - step(1.16, 1.34, p[:, 1])), detail=1.15, wear=(0, .12)), beard(), forge('helmet', helmet, (-.65, 1.6, -1.05), (.65, 2.7, .65), .0074, 14000, 'head', soft=.012, detail=1.25, wear=(.35, .35)), coral(), forge('collar', collar, (-.6, .8, -.6), (.6, 1.3, .6), .0074, 8000, 'body', detail=1.1, wear=(.35, .35)), forge('belt', belt, (-.75, .5, -.75), (.75, 1., .75), .0068, 11000, 'body', detail=1., wear=(0, .3))]
    return P
def standing():
    """As it stands in the game: the arm with the anchor drawn back, so the anchor does not hide its face from the side."""
    P = parts(); fitted(P); c = np.array([-.24, 1.00, .02]); R = np.array([[np.cos(.55), 0, -np.sin(.55)], [0, 1, 0], [np.sin(.55), 0, np.cos(.55)]]); m = Move(c, np.eye(3), c, R, 1.); return [carry(q, m, q.bone) if q.name in ('arm_r', 'anchor') else q for q in P]
if __name__ == '__main__': run(standing, BONES, (), 2.5, faces=124000)
