"""
Aeryx, the eagle that brings the wind: emerald above, going to sea green at the ends of its great feathers, breast the white
of cloud with a leaf of light set in it. Every feather is its own, laid row over row as on a real wing: the long quills,
three rows of coverts over them, down on the arm. A crest of pale plumes stands up from its crown.
"""
from creature import *

NIGHT, LEAF, EMER, JADE, MINT = np.array([12, 58, 40.]), np.array([18, 92, 60.]), np.array([28, 128, 84.]), np.array([86, 186, 136.]), np.array([194, 238, 210.])
TEAL, SEA, CLOUD, CREAM = np.array([20, 112, 104.]), np.array([52, 158, 144.]), np.array([232, 234, 222.]), np.array([214, 200, 160.])
HORN, SHANK, GLOW = np.array([96, 78, 66.]), np.array([222, 188, 116.]), np.array([128, 255, 214.])

# ---- feathers
def plume(o, k, n, L, w, curl=0., sway=0., m=22, tip=.80):
    """Feathers: foot o, the way k each points, the way n its face looks, length, half width; bent along `n` and sideways."""
    o, k, n = (np.asarray(a, float) for a in (o, k, n)); L, w = np.asarray(L, float), np.asarray(w, float); k = unit(k); n = unit(n - (n * k).sum(1, keepdims=True) * k); s = np.cross(n, k); t = np.linspace(0, 1, m)[None, :, None]; cu, sw = (np.broadcast_to(np.asarray(a, float), L.shape)[:, None, None] for a in (curl, sway)); l = L[:, None, None]
    C = o[:, None] + k[:, None] * l * t + n[:, None] * l * cu * t * t + s[:, None] * l * sw * t * t; T = t[0, :, 0]; H = w[:, None] * np.interp(T, [0, .06, .16, .34, tip * .9, tip + .07, .97, 1.], [.12, .20, .66, .96, 1., .84, .44, .12])[None]; return C, np.repeat(s[:, None], m, 1), H
class Coat:
    """Many feathers and what colours each has: foot, middle, tip."""
    def __init__(s, sets, thick=.0062, near=8):
        """sets: (plume(...), colours at foot, middle and tip: each one colour or one for every feather)"""
        s.K = [Strips(*a[0], thick) for a in sets]; s.near = near; s.c = [np.concatenate([np.broadcast_to(np.asarray(a[1 + j], float), (len(a[0][0]), 3)) for a in sets]) for j in range(3)]; s.L = np.concatenate([np.linalg.norm(np.diff(a[0][0], axis=1), axis=2).sum(1) for a in sets]); s.W = np.concatenate([a[0][2].max(1) for a in sets])
    def at(s, p):
        o = 0; B = None
        for K in s.K:
            d, t, v, i = K.at(p, s.near); i = i + o; o += K.n
            if B is None: B = [d, t, v, i]
            else: f = d < B[0]; B = [np.where(f, a, b) for a, b in zip((d, t, v, i), B)]
        return B
    def shape(s, p, glow=0., bars=.0, fine=.040):
        d, t, v, i = s.at(p); a = np.abs(v); barb = np.sin((t * s.L[i] + a * s.W[i] * .8) * 2 * np.pi / fine); slit = (np.abs(((t * s.L[i] + a * s.W[i] * .7) / .11 + rnd(i, 8)) % 1 - .5) < .035) * (a > .45 + .4 * rnd(i + np.floor(t * 9), 3)) * (t > .2) * (rnd(i, 12) > .55) * (s.W[i] > .055); u = np.clip(t + .06 * speck(p, 16), 0, 1)
        def paint(m):
            j = i[m]; f = u[m][:, None]; c = np.where(f < .5, s.c[0][j] * (1 - 2 * f) + s.c[1][j] * 2 * f, s.c[1][j] * (2 - 2 * f) + s.c[2][j] * (2 * f - 1)); edge = step(.66, .95, np.maximum(a[m], step(.86, 1.02, t[m]))); c = c * (.88 + .20 * rnd(j) + .025 * barb[m] + .16 * edge - .20 * slit[m] - .22 * step(.30, .0, t[m]) + .05 * bumps(p[m], 5))[:, None]
            if bars: c = c * (1 - bars * step(.2, .7, np.sin(t[m] * s.L[j] * 34 + a[m] * 1.4 + j)) * step(.25, .4, t[m]))[:, None]
            c = lerp(c, c * .62 + np.array([92, 92, 74.]), .70 * (1 - step(.03, .09, a[m])) * step(1., .75, t[m])); return (c, glow * step(.35, 1., t[m]) * (1 - .3 * a[m])) if glow else c
        return Shape(d, paint, lambda m: np.maximum(np.maximum(.12 + .12 * barb[m], .7 * slit[m]), .55 * step(.05, .0, np.abs(a[m] - .11))), (0, .60))
def laid(p, d, U, V, pal, high=.010, wide=.62):
    """Small feathers lying close: U counts them across, V their rows (tips towards greater V). pal(m, which) gives foot, middle and tip."""
    who, y, x, e = scales(U, V, wide); a = np.abs(x); on = step(0, .05, e); up = y**1.3 * on; rib = 1 - step(.03, .10, a); fr = np.maximum(step(.60, .95, a), step(.82, .97, y))
    def paint(m):
        g = rnd(who[m], 2); A, B, C = pal(m, g); f = np.clip((y[m] - .30) / .66, 0, 1)[:, None]; c = np.where(f < .5, A * (1 - 2 * f) + B * 2 * f, B * (2 - 2 * f) + C * (2 * f - 1)); c = c * (.90 + .18 * rnd(who[m], 7) + .12 * fr[m] + .05 * bumps(p[m], 6) + .04 * speck(p[m], 34))[:, None]; return lerp(c, c * .62 + np.array([92, 92, 74.]) * .9, .45 * rib[m] * step(.98, .8, y[m]))
    return Shape(d - high * up, paint, lambda m: np.maximum(.55 * (1 - step(.0, .07, e[m])), .22 * step(.1, .8, np.sin((y[m] * 9 - a[m] * 1.8) * 2 * np.pi)) * (a[m] > .12)), (0, .62))
def down(p, d, col, flow): return Shape(d, lambda m: furry(p[m], flow if np.ndim(flow) == 1 else flow[m], col[0], col[1], col[2]), lambda m: np.clip(.5 - .5 * hair(p[m], flow if np.ndim(flow) == 1 else flow[m]), 0, 1) * .6, (0, .8))

# ---- the body
BODY = Tube([(0, .900, -.520), (0, 1.000, -.260), (0, 1.140, -.030), (0, 1.320, .180), (0, 1.500, .320), (0, 1.660, .420)], (.110, .195, .265, .270, .180, .130), [(0, 1, -.3), (0, 1, -.5), (0, 1, -.6), (0, .8, -.8), (0, .7, -.9), (0, .8, -.7)], 12)
SHO = np.array([.215, 1.430, .080]); HIP = np.array([.130, 1.020, -.060]); LG = [(.130, 1.020, -.060), (.175, .850, .085), (.170, .640, -.010), (.180, .520, .070)]
def flesh(p): m = fold(p); d = melt(BODY.at(p)[0], ellipsoid(p, (0, 1.290, .265), (.215, .235, .190)), .08); d = melt(d, ellipsoid(m, (.165, 1.420, .100), (.140, .145, .160)), .07); return melt(d, limb(m, LG[:2], (.145, .085), 5)[0], .06)
def head_at(q): return np.asarray(q, float)
GB = tuple(a[0] for a in onto(flesh, [[0, 1.300, .60]])); LP, LN = GB
def breast(q): m = fold(q); return step(.035, -.02, m[:, 0] - np.interp(q[:, 1], [.86, 1.0, 1.2, 1.4, 1.56, 1.64], [.05, .13, .205, .200, .120, .0]) + .025 * bumps(q, 7)) * step(-.02, .06, q[:, 2] - np.interp(q[:, 1], [.9, 1.1, 1.3], [-.20, .02, .10])) * step(.86, .93, q[:, 1])
def body(p):
    d, u, a, v = BODY.at(p); w = breast(p)[:, None]; return [laid(p, flesh(p) + .004, a / (2 * np.pi) * 22, -v / .215, lambda m, g: (LEAF * .62 * (1 - w[m]) + CLOUD * .88 * w[m], (LEAF * (1 - g[:, None]) + EMER * .92 * g[:, None]) * (1 - w[m]) + CLOUD * .98 * w[m], (EMER * (1 - .5 * g[:, None]) + JADE * .5 * g[:, None]) * (1 - w[m]) + CLOUD * 1.05 * w[m]), .012)]
def leafgem(p):
    """The light in its breast: a cut leaf, a small one over it, a sliver at each side."""
    into = frame(LP + LN * .008, LN, (1., 0, 0))[0]; q = into(p); a, b, h = q.T; a = np.abs(a); out = 9.
    for x, y, w, l0, l1, H in ((0, -.015, .070, .092, .150, .054),): u, v = a - x, b - y; L = np.where(v > 0, l0, l1); e = np.clip(1 - np.abs(v) / L, 0, 1); k = np.sqrt((u / (w * np.sin(np.pi * .5 * e**.75) + 1e-3))**2 * .999 + np.clip(np.abs(v) / L, 0, 2)**6); k = np.where(np.abs(v) > L, np.abs(v) / L + np.abs(u) / w, k); out = np.minimum(out, np.maximum((k - 1) * w * .72, np.maximum(h - H * (1 - .75 * k), -.05 - h) * .8))
    f = np.where(q[:, 0] > 0, 1.0, .74) * (1 - .35 * (1 - step(.0, .008, a))) * (1 - .14 * (np.abs(((q[:, 1] + a * .9) / .040) % 1 - .5) < .07)); return [Shape(out, lambda m: (ramp(np.clip(.35 + .5 * f[m] + .2 * bumps(p[m], 14), 0, 1), (40, 170, 130), GLOW, (226, 255, 244)), .55 + .4 * f[m]), None, (0, .06))]

# ---- the wing: an arm, and what hangs on it
ARM = curve([(.190, 1.430, .070), (.560, 1.760, -.120), (1.000, 1.990, .040), (1.420, 1.930, -.050)], 10); AU = np.linspace(0, 1, len(ARM)); WT = Tube([(.190, 1.430, .070), (.560, 1.760, -.120), (1.000, 1.990, .040), (1.420, 1.930, -.050)], (.115, .082, .062, .034), [(0, 1, 0)] * 4, 10)
def on_arm(u): return np.stack([np.interp(u, AU, ARM[:, c]) for c in range(3)], 1)
def hang(u): a = np.radians(np.interp(u, [0, .33, .60, .72, .86, 1.], [-108, -97, -84, -70, -46, -17])); z = np.interp(u, [0, .33, .66, 1.], [-.62, -.46, -.30, -.10]); return np.stack([np.cos(a), np.sin(a), z], 1)
BACKN = np.array([.10, .34, -.93])
def wingset():
    r = np.random.default_rng(5); U = np.concatenate([np.linspace(.05, .32, 6), np.linspace(.36, .64, 9), np.linspace(.675, 1.0, 11)]); n = len(U); N = np.tile(BACKN, (n, 1)); j = np.arange(n); RW = lambda u: np.interp(u, np.linspace(0, 1, 4), [.115, .082, .062, .034]); L = np.interp(U, [0, .2, .36, .64, .72, .86, .95, 1.], [.46, .60, .74, .90, 1.10, 1.30, 1.26, 1.08]) * r.uniform(.97, 1.03, n); W = np.interp(U, [0, .4, .66, 1.], [.070, .076, .070, .050]); g = r.uniform(0, 1, (n, 1)); hand_ = step(.6, .75, U)[:, None]
    S = [(plume(on_arm(U) + BACKN * (.004 * (j % 2) - .002 + .014 * (j - n / 2) / n)[:, None], hang(U) + r.normal(0, .012, (n, 3)), N, L, W, np.interp(U, [0, .6, 1.], [-.06, -.10, -.16]), np.interp(U, [0, .6, 1.], [.02, .06, .13]), 30, .84), LEAF, EMER * (1 - hand_) + TEAL * 1.15 * hand_, (EMER * 1.25 * (1 - g) + JADE * .95 * g) * (1 - hand_) + (SEA * 1.12 * (1 - .3 * g)) * hand_)]
    for side in (1, -1):
        for cnt, l, w, off, c in ((25, .47, .068, .35, (LEAF, EMER * 1.05, JADE)), (27, .32, .059, .68, (LEAF, EMER * 1.15, JADE * 1.12)), (29, .20, .048, .95, (LEAF * .8, EMER * .9, EMER * 1.25))):
            V = np.clip(np.linspace(.03, 1.0, cnt) + r.uniform(-.006, .006, cnt), 0, 1); l_ = l * np.interp(V, [0, .3, .66, .9, 1.], [.70, .85, 1.0, 1.05, .85]) * r.uniform(.92, 1.08, cnt); g = r.uniform(0, 1, (cnt, 1)); k = 1. if side > 0 else .74; pale = step(.45, .80, V)[:, None] * (.6 if side > 0 else .1); tip = (c[2] * (1 - .35 * g) + c[1] * .35 * g) * (1 - pale) + MINT * .96 * pale; S.append((plume(on_arm(V) + BACKN * side * (off * RW(V) + .008)[:, None] + [0, .010, 0], hang(V) + r.normal(0, .02, (cnt, 3)) + BACKN * side * .10, np.tile(BACKN * side, (cnt, 1)), l_, np.full(cnt, w), -.10 - .55 * off * RW(V) / l_, r.uniform(-.03, .06, cnt), 14, .74), c[0] * k, c[1] * k, tip * k))
    return Coat(S, .0072, 9)
WG = wingset()
def wing(p): d, u, a, v = WT.at(p); f = np.pi - np.abs(a); G = lambda g: g[:, None]; return [laid(p, d - .004, a / (2 * np.pi) * 12 + .35 * v, v / .42, lambda m, g: (LEAF * .62, LEAF * (1 - G(g)) + EMER * G(g), EMER * (1.1 - .4 * G(g)) + JADE * .4 * G(g)), .009), WG.shape(p)]

# ---- the tail
def tailset():
    r = np.random.default_rng(9); n = 13; a = np.linspace(-1, 1, n) * .72; o = np.array([0, .915, -.500]); k = np.stack([np.sin(a), -.44 * np.cos(a), -.90 * np.cos(a)], 1); N = np.stack([.0 * a, 0 * a + .90, 0 * a - .44], 1); L = 1.02 - .16 * np.abs(a / .72)**1.5; O = o + k * .02 + N * (.020 - .032 * np.abs(a / .72))[:, None]; g = rnd(np.arange(n), 4)[:, None]; S = [(plume(O, k, N, L, np.full(n, .080), .10, a * .10, 26, .86), LEAF, EMER, SEA * (1 - g) + JADE * .9 * g)]
    for cnt, l, w, off, sg in ((14, .46, .062, .030, 1), (14, .27, .052, .050, 1), (12, .40, .060, .030, -1), (12, .24, .050, .050, -1)): b = np.linspace(-1, 1, cnt) * .66 + r.uniform(-.02, .02, cnt); kk = np.stack([np.sin(b), -.44 * np.cos(b), -.90 * np.cos(b)], 1); pale = CLOUD if sg < 0 else JADE; S.append((plume(o + N[0] * off * sg + kk * .01, kk, np.tile(N[0] * sg, (cnt, 1)), l * r.uniform(.93, 1.07, cnt), np.full(cnt, w), -.03, b * .06, 14, .74), LEAF if sg > 0 else CLOUD * .75, EMER if sg > 0 else CLOUD * .92, pale))
    return Coat(S, .0072, 9)
TL = tailset()
def tail(p): return [TL.shape(p), down(p, ellipsoid(p, (0, .915, -.505), (.095, .070, .090)), (NIGHT * .7, NIGHT, LEAF), np.array([0, -.4, -.9]))]

# ---- the legs: feathered to the shank, scaled below it
TR = Tube([LG[0], LG[1], (.172, .735, .040)], (.135, .098, .052), [(0, .3, 1)] * 3, 8)
def leg(p):
    K = np.asarray(LG, float); d = limb(p, [K[1] * .5 + K[2] * .5, K[2], K[3]], (.044, .042, .046), 6)[0]; d = melt(d, ellipsoid(p, K[3] + [0, -.005, .012], (.058, .040, .060)), .02); n = np.full(len(p), 9.); nu = np.zeros(len(p)); T = []
    for a, l in ((-.55, .150), (.05, .175), (.62, .150), (np.pi + .1, .115)):
        e = np.array([np.sin(a), 0, np.cos(a)]); P = [K[3] + e * .035, K[3] + e * l * .60 + [0, .022, 0], K[3] + e * l + [0, -.020, 0], K[3] + e * (l + .012) + [0, -.055, 0]]; d = melt(d, limb(p, P, (.031, .032, .028, .023), 5)[0], .010); C = [P[3] + [0, .012, 0], P[3] + e * .018 + [0, -.022, 0], P[3] + e * .006 + [0, -.056, 0]]; b, u = limb(p, C, (.024, .021, .012), 5); f = b < n; n = np.where(f, b, n); nu = np.where(f, u, nu)
    ax = K[2] - K[1]; y = p[:, 1]; sc = np.abs((y / .021 + .12 * bumps(p, 14)) % 1 - .5) * 2; top = y > .555; g, i = grain(.022, 4).at(p); ln = np.where(top, 1 - step(.0, .25, sc), 1 - step(.0, .005, g)); back = 1 - step(0, .006, g); return [Shape(d - .0025 * np.where(top, step(0, .5, sc), step(0, .01, g)), lambda m: ramp(np.clip(.5 + .28 * bumps(p[m], 9) + .14 * (rnd(i[m]) - .5) - .5 * ln[m], 0, 1), SHANK * .5, SHANK * .85, SHANK, (246, 222, 162)), lambda m: .75 * ln[m], (0, .55)), Shape(n, lambda m: ramp(np.clip(nu[m] + .12 * speck(p[m], 30), 0, 1), HORN * .6, HORN, HORN * 1.5), None, (0, .30)), (lambda q: laid(p, q[0] + .02 * step(.10, .0, q[1]), q[2] / (2 * np.pi) * 14, q[3] / .26, lambda m, g: (LEAF * .62, LEAF * (1 - g[:, None]) + EMER * .9 * g[:, None], EMER * (1 - .4 * g[:, None]) + JADE * .4 * g[:, None]), .011))(TR.at(p))]

# ---- the head
HO = np.array([0, 1.735, .470]); EC = np.array([.088, .028, .074]); ein, EM = frame(EC, unit(np.array([.86, .12, .50])), (0, -.12, 1.))
UB = Tube([(0, .000, .080), (0, .016, .180), (0, .004, .280), (0, -.054, .345), (0, -.112, .350)], (.066, .056, .043, .029, .016), [(0, 1, 0), (0, 1, .1), (0, 1, .5), (0, .4, 1), (0, 0, 1)], 10)
def skull(m): d = melt(ellipsoid(m, (0, .012, -.030), (.122, .116, .150)), ellipsoid(m, (0, -.012, .080), (.082, .070, .085)), .05); return melt(d, limb(m, [(.050, .072, .125), (.098, .078, .060), (.112, .058, -.030)], (.018, .024, .018), 5)[0], .025)
HT = Tube([(0, .012, .110), (0, .012, .020), (0, .000, -.090), (0, -.050, -.190)], (.080, .115, .125, .120), [(0, 1, 0), (0, 1, 0), (0, 1, -.1), (0, .9, -.4)], 8)
CX = [(.000, 30, .58, .052), (.024, 48, .60, .050), (-.024, 54, .58, .050), (.044, 70, .52, .046), (-.044, 76, .50, .046), (.054, 92, .42, .040), (-.054, 96, .41, .040), (.004, 86, .46, .044), (-.020, 12, .38, .042), (.022, 8, .34, .040)]
def crestset():
    X = np.array(CX); f = np.radians(X[:, 1] + 24); o = HO + np.c_[X[:, 0], .108 - 4 * X[:, 0]**2 - .020 * np.clip(f, 0, 2), .010 - .080 * np.clip(f, -.4, 2)]; k = np.c_[X[:, 0] * 6.5, np.cos(f), -np.sin(f)]; n = np.c_[X[:, 0] * 3, np.sin(f), np.cos(f)]; return Coat([(plume(o, k, n, X[:, 2], X[:, 3], .52, np.sign(X[:, 0] + 1e-4) * .14, 26, .46), JADE * .7, MINT * .90, MINT * 1.06)], .0072, 9)
CS = crestset()
def crest(p): return [CS.shape(p, .30)]
def head(p):
    q = p - HO; m = fold(q); d = skull(m); _, _, ta, tv = HT.at(q); low = step(-.02, -.075, q[:, 1] + .10 * q[:, 2])[:, None]; crown = laid(p, np.maximum(d - .001, np.maximum(q[:, 2] - .070, .064 - np.linalg.norm((m - EC) * [1, 1.1, .9], axis=1))), ta / (2 * np.pi) * 24, tv / .22, lambda k, g: (NIGHT * (1 - low[k]) + CLOUD * .74 * low[k], (LEAF * (1 - g[:, None]) + EMER * .9 * g[:, None]) * (1 - low[k]) + CLOUD * .92 * low[k], (EMER * (1 - .4 * g[:, None]) + JADE * .4 * g[:, None]) * (1 - low[k]) + CLOUD * 1.05 * low[k]), .007); e = ein(m); a, b, c = e.T; le = np.sqrt((a / .044)**2 + (b / .034)**2 + (c / .030)**2); d = -melt(-d, (le - 1.18) * .030, .006); face = down(p, d + .001, (NIGHT * .6, NIGHT, LEAF * .9), np.array([0, -.1, -1.])); r = np.hypot(a / .044, b / .034); eye = Shape((le - 1) * .030, lambda k: (np.where((r[k] < .36)[:, None], (8, 34, 30), ramp(np.clip(r[k] + .06 * speck(p[k], 70), 0, 1), (210, 255, 238), GLOW, GLOW * .72, (20, 96, 78))), np.where(r[k] < .36, 0, .80)), None, (0, .05)); lid = np.hypot((r - 1.12) * .036, c - .004) - .008; brow = limb(m, [(.036, .058, .158), (.082, .054, .122), (.116, .062, .050), (.122, .064, -.030)], (.012, .019, .021, .013), 5)[0]
    bd, u, an, v = UB.at(q); keel = .006 * step(.80, 1., np.cos(an)); bd = bd - keel; bd = np.maximum(bd, -.044 + .10 * np.clip(.12 - q[:, 2], 0, 1) - q[:, 1] - 9 * (q[:, 2] > .300)); nos = np.linalg.norm((m - [.046, .024, .148]) * [1, 1.6, .9], axis=1) - .014; bd = -melt(-bd, nos, .005); cere = step(.30, .24, u); gl = np.abs((v * 2.2) % 1 - .5) * 2
    beak = Shape(bd, lambda k: lerp(ramp(np.clip(1.05 - u[k] * 1.0 + .16 * bumps(p[k], 12) + .10 * speck(p[k] * [1, 1, .4], 34), 0, 1), HORN * .42, HORN * .8, HORN * 1.25, (172, 146, 112)), SHANK * .95, .85 * cere[k]) * (1 - .7 * (1 - step(0, .008, nos[k])))[:, None], lambda k: .30 * (1 - step(0, .2, gl[k])) * (1 - cere[k]) + .12 * step(0, .8, speck(p[k], 40)), (0, .30)); mouth = np.maximum(ellipsoid(m, (0, -.050, .120), (.050, .020, .095)), q[:, 1] + .038); return [face, crown, eye, Shape(lid, HORN * .5, None, (0, .5)), down(p, brow, (NIGHT * .5, NIGHT * .9, LEAF * .8), np.array([.3, 0, -1.])), beak, Shape(mouth, np.array([92, 40, 44.]), None, (0, .4))]
JO = np.array([0, -.055, .030])
def jaw(p):
    q = p - HO; m = fold(q); d = limb(q, [(0, -.066, .055), (0, -.076, .160), (0, -.084, .262)], (.050, .038, .020), 6)[0]; d = np.maximum(d, q[:, 1] + .058 + .10 * np.clip(q[:, 2] - .08, 0, 1)); tg = np.maximum(limb(q, [(0, -.066, .07), (0, -.062, .19)], (.026, .014), 4)[0], np.abs(q[:, 1] + .064) - .010); return [Shape(d, lambda k: ramp(np.clip(1.1 - q[k, 2] * 4.2 + .16 * bumps(p[k], 12), 0, 1), HORN * .5, HORN * .85, HORN * 1.3, SHANK * .9), lambda k: .15 * step(0, .8, speck(p[k], 40)), (0, .30)), Shape(tg, np.array([168, 88, 88.]), None, (0, .3))]

BONES = Bones(dict(neck=(None, (0, 1.480, .300), .4), head=('neck', (0, 1.660, .420), .5), jaw=('head', tuple(HO + JO), .5), wing_l=(None, tuple(SHO), 1.), wing_r=(None, tuple(SHO * [-1, 1, 1]), 1.), tail=(None, (0, .930, -.470), .6), leg_bl=(None, tuple(HIP), .5), leg_br=(None, tuple(HIP * [-1, 1, 1]), .5)))
def bend(p): u = BODY.at(p)[1]; t = step(.10, .0, u) * (np.abs(p[:, 0]) < .12); return dict(neck=step(.70, .92, u), tail=t)
def parts():
    P = [forge('body', body, (-.5, .7, -.75), (.5, 1.85, .65), .0086, 42000, bend, soft=.002, detail=1.05, wear=(0, 0)), forge('light', leafgem, tuple(LP - .2), tuple(LP + .2), .0066, 1800, 'body', soft=.001, detail=1.1, wear=(0, 0)), forge('tail', tail, (-.9, .2, -1.6), (.9, 1.1, -.35), .0088, 15000, 'tail', soft=.002, detail=1.1, wear=(0, 0)), forge('head', head, (-.2, 1.55, .15), (.2, 1.95, .85), .0060, 19000, 'head', soft=.002, detail=1.5, wear=(0, .05)), forge('jaw', jaw, (-.08, 1.6, .5), (.08, 1.72, .75), .0060, 2200, 'jaw', soft=.003, detail=1.2, wear=(0, .05)), forge('crest', crest, (-.4, 1.75, -.3), (.4, 2.45, .6), .0076, 7000, 'head', soft=.002, detail=1.2, wear=(0, 0))]
    w = forge('wing_l', wing, (.05, .4, -1.), (2.7, 2.2, .3), .0092, 36000, 'wing_l', soft=.002, detail=1.05, wear=(0, 0)); l = forge('leg_l', leg, (.0, .35, -.25), (.4, 1.15, .35), .0072, 9000, 'leg_bl', soft=.002, detail=1.1, wear=(0, .05)); return P + [w, mirrored(w, 'wing_r', 'wing_r'), l, mirrored(l, 'leg_r', 'leg_br')]
if __name__ == '__main__': run(parts, BONES, (), 2.2, faces=178000)
