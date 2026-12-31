"""
Vesperoth, the bat that sleeps in the amethyst cave: it goes on its knuckles with its wings half furled round it like a cloak,
plum leather outside, and inside the whole night sky, stars, a moon and the lines men drew between them. A ruff of silver
hair, ears that hear a snowflake land, silver on its forearms with the faces of the moon, and the cave's crystals grown into
its back while it slept.
"""
from creature import *

FD, FC, FT = np.array([20, 14, 28.]), np.array([62, 48, 80.]), np.array([128, 112, 152.])   # its coat: root, length, tip
RD, RC, RT = np.array([40, 30, 56.]), np.array([176, 168, 194.]), np.array([252, 250, 255.])   # the ruff
SKIN, LEATHER, SILVER, MAUVE = np.array([70, 48, 82.]), np.array([84, 54, 98.]), np.array([196, 200, 214.]), np.array([104, 58, 104.])
VIOLET, STAR = np.array([170, 92, 255.]), np.array([236, 232, 255.]); MS, FUR = (.60, .28), (0, .86)

def scatter(sdf, lo, hi, n, seed, gap):
    g = np.random.default_rng(seed); q, w = onto(sdf, g.uniform(lo, hi, (n, 3))); ok = np.abs(sdf(q)) < .012; q, w = q[ok], w[ok]; ok = spaced(q, gap); return q[ok], w[ok], g
def coat(name, sdf, lo, hi, n, seed, gap, keep, lie, lens, rads, cols, bone, faces, tilt=.45, cell=.0092, curl=.22, detail=.9):
    q, w, g = scatter(sdf, lo, hi, n, seed, gap); ok = keep(q); q, w = q[ok], w[ok]; f = lie(q) + g.normal(0, .14, q.shape); f = unit(f - (f * w).sum(1, keepdims=True) * w) + w * tilt; m = len(q); K = Locks(q - w * .012, f, lens(q) * g.uniform(.72, 1.25, m), g.uniform(*rads, m), curl, w, seed); return forge(name, lambda p: [K.shape(p, *cols)], lo, hi, cell, faces, bone, detail=detail)

# ---- a sheet of skin stretched between lines
class Sheet:
    """Skin between the lines F (each from the wrist to a tip): hangs a little between them, its edge scooped. Which side is out: `out`."""
    def __init__(s, F, out, sag=.07, scoop=.20, nu=44, nv=120, sags=None):
        from scipy.spatial import cKDTree
        s.F = [curve(f, 16) for f in F]; s.n = len(F) - 1; s.sag, s.scoop, s.sags = sag, scoop, sags or [1] * s.n; s.out = np.asarray(out, float); u = np.linspace(0, s.n, s.n * nu + 1); v = np.linspace(0, 1, nv); U, V = np.meshgrid(u, v, indexing='ij'); P = s.on(U.ravel(), V.ravel()); e = 1e-3; s.Pu = (s.on(np.minimum(U.ravel() + e, s.n), V.ravel()) - s.on(np.maximum(U.ravel() - e, 0), V.ravel())) / (2 * e); s.Pv = (s.on(U.ravel(), V.ravel() + e) - s.on(U.ravel(), V.ravel() - e)) / (2 * e)
        N = np.cross(s.Pu, s.Pv); L = np.linalg.norm(N, axis=1); near = V.ravel() < .04; N = unit(N); N = N * np.sign((N * s.side(U.ravel())).sum(1))[:, None]; s.N, s.P, s.U, s.V = N, P, U.ravel(), V.ravel(); ok = ~near; s.P, s.N, s.U, s.V, s.Pu, s.Pv = (k[ok] for k in (s.P, s.N, s.U, s.V, s.Pu, s.Pv)); s.tree = cKDTree(s.P)
    def side(s, u): return np.tile(s.out, (len(u), 1)) if s.out.ndim == 1 else np.stack([np.interp(u, np.arange(len(s.out)), s.out[:, k]) for k in range(3)], 1)
    def on(s, u, v):
        i = np.clip(np.floor(u).astype(int), 0, s.n - 1); f = u - i; h = np.sin(np.pi * np.clip(f, 0, 1)); w = v * (1 - s.scoop * h**.8); o = np.zeros((len(u), 3))
        for k in range(s.n):
            m = i == k
            if not m.any(): continue
            A, B = s.F[k], s.F[k + 1]; at = lambda C, t: np.stack([np.interp(t, np.linspace(0, 1, len(C)), C[:, c]) for c in range(3)], 1); a, b = at(A, w[m]), at(B, w[m]); g = f[m][:, None]; o[m] = a * (1 - g) + b * g - s.side(u[m]) * (s.sags[k] * s.sag * h[m] * np.clip(v[m] * 1.6, 0, 1))[:, None]
        return o
    def at(s, p):
        """Distance to the middle of the skin (signed by side), how far past the edge, where on it."""
        _, j = s.tree.query(p); q = p - s.P[j]; n = (q * s.N[j]).sum(1); t = q - n[:, None] * s.N[j]; a, b = s.Pu[j], s.Pv[j]; aa, bb, ab = (a * a).sum(1), (b * b).sum(1), (a * b).sum(1); x, y = (t * a).sum(1), (t * b).sum(1); D = np.maximum(aa * bb - ab * ab, 1e-9); du = (x * bb - y * ab) / D; dv = (y * aa - x * ab) / D; u, v = s.U[j] + np.clip(du, -.06, .06), s.V[j] + np.clip(dv, -.02, .02); over = np.maximum(np.linalg.norm(t, axis=1) - .021, 0); return n, over, u, v

# ---- the sky on the inside
SKY = [np.array(c, float) for c in ((8, 10, 34), (26, 22, 78), (84, 40, 142), (150, 70, 176))]
SIGNS = (([(.20, .62), (.42, .50), (.62, .66), (.50, .84), (.78, .40)], [(0, 1), (1, 2), (2, 3), (3, 0), (1, 4)]), ([(1.18, .38), (1.40, .52), (1.34, .72), (1.60, .84), (1.80, .66), (1.62, .50)], [(0, 1), (1, 2), (2, 3), (3, 4), (4, 5), (5, 1)]),
         ([(2.16, .84), (2.30, .64), (2.52, .58), (2.70, .70), (2.86, .52), (2.44, .40)], [(0, 1), (1, 2), (2, 3), (3, 4), (2, 5)]), ([(3.20, .46), (3.44, .60), (3.70, .50), (3.52, .80)], [(0, 1), (1, 2), (1, 3)]))
class Sky:
    def __init__(s, sheet, signs=SIGNS, moon=(1.52, .30, .070), seed=3):
        from scipy.spatial import cKDTree
        L, S = [], []
        for pts, ways in signs:
            S += pts
            for a, b in ways: t = np.linspace(0, 1, 70); L.append(np.outer(1 - t, pts[a]) + np.outer(t, pts[b]))
        L = np.concatenate(L); S = np.array(S); s.lines = cKDTree(sheet.on(L[:, 0], L[:, 1])); s.stars = cKDTree(sheet.on(S[:, 0], S[:, 1])); s.dust = grain(.062, seed); s.fine = grain(.030, seed + 1); s.moon = None
        if moon: j = sheet.tree.query(sheet.on(np.array([moon[0]]), np.array([moon[1]])))[1][0]; X = unit(sheet.Pv[j]); s.moon = sheet.P[j], X, np.cross(sheet.N[j], X), moon[2]
    def paint(s, p):
        b = .5 * bumps(p, 1.9) + .3 * bumps(p[:, [2, 0, 1]], 3.7) + .14 * speck(p, 11, 2); c = ramp(np.clip(.30 + .55 * b, 0, 1), *SKY); g = .10 + .42 * np.clip(b, 0, 1); d, i = s.dust.near(p); r = rnd(i, 1); k = (1 - step(.0025, .0085 + .006 * r, d)) * (r > .42); d, i = s.fine.near(p); k = np.maximum(k, .75 * (1 - step(.0015, .0045, d)) * (rnd(i, 2) > .55))
        l = 1 - step(.0028, .0062, s.lines.query(p)[0]); q, _ = s.stars.query(p); big = 1 - step(.011, .020, q); halo = np.exp(-(q / .035)**2) * .5; c = lerp(c, (150, 156, 220), .75 * l); c = lerp(c, STAR, np.maximum(k, big)); c = lerp(c, (176, 130, 255), halo * (1 - big)); g = np.maximum(np.maximum(g, .55 * l), np.maximum(np.maximum(1.0 * k, 1.35 * big), halo))
        if s.moon: o, X, Y, R = s.moon; q = p - o; x, y = q @ X, q @ Y; m = (1 - step(R - .004, R, np.hypot(x, y))) * step(R * .96, R * 1.0, np.hypot(x - .42 * R, y - .16 * R)); c = lerp(c, np.array([232, 226, 246.]) * (.92 + .10 * bumps(p, 30))[:, None], m); g = np.maximum(g, 1.0 * m)
        return c, g
VEIN = grain(.17, 21); FINEV = grain(.062, 22)
def hidden(p, u, v, tone=LEATHER):
    """The outside: old leather, veins in it, thin and warm at the edge."""
    q = p + .02 * np.stack([speck(p, 12, 1), speck(p, 12, 2), speck(p, 12, 3)], 1); a = VEIN.at(q)[0]; b = FINEV.at(q)[0]; c = ramp(np.clip(.42 + .30 * bumps(p, 3.1) + .16 * speck(p, 24) + .30 * step(.72, 1., v), 0, 1), tone * .52, tone, tone * 1.32 + [22, 2, 10]); return lerp(c, tone * .40, np.maximum(.75 * (1 - step(.002, .009, a)), .32 * (1 - step(.001, .005, b))))
def skinned(sheet, sky, th=.0095, tone=LEATHER):
    def shapes(p):
        n, over, u, v = sheet.at(p); h = th + .006 * step(.955, 1., v); d = np.sqrt(np.maximum(np.abs(n) - h, 0)**2 + over**2) + np.minimum(np.abs(n) - h, 0) * (over <= 0)
        def paint(m): c, g = sky.paint(p[m]); o = n[m] > 0; e = (step(.965, .985, v[m]))[:, None]; c = c * (1 - e) + SILVER * .8 * e; g = g * (1 - e[:, 0]); k = hidden(p[m], u[m], v[m], tone); return np.where(o[:, None], k, c), np.where(o, 0, g)
        return [Shape(d, paint, lambda m: np.where(n[m] > 0, .7 * (1 - step(.002, .010, VEIN.at(p[m])[0])), 0), (0, .46))]
    return shapes

# ---- the body
def torso(p):
    m = fold(p); d = melt(ellipsoid(p, (0, 1.36, .22), (.44, .47, .42)), ellipsoid(p, (0, 1.00, -.22), (.34, .38, .40)), .22); d = melt(d, ellipsoid(p, (0, .74, -.52), (.29, .29, .29)), .16); d = melt(d, limb(p, [(0, 1.50, .34), (0, 1.74, .56), (0, 1.86, .72)], (.34, .28, .24), 5)[0], .14); return melt(d, ellipsoid(m, (.30, 1.46, .26), (.20, .24, .22)), .10)
SH, EL, WR = np.array([.36, 1.48, .28]), np.array([.80, 1.04, -.04]), np.array([.74, .16, .74]); HIP = ((.22, .74, -.48), (.44, .62, -.30), (.38, .20, -.62))
def arm(m): return limb(m, [SH, (.60, 1.32, .08), EL], (.185, .150, .110), 5)[0]
def fore(m): return limb(m, [EL, (.80, .62, .32), WR], (.110, .088, .076), 6)
def hind(m): return limb(m, HIP, (.20, .125, .070), 6)[0]
def flesh(p): m = fold(p); return melt(melt(torso(p), arm(m), .10), hind(m), .08)
def toes(q, L, r, n=4, spread=.30):
    d = np.full(len(q), 9.); c = np.full(len(q), 9.)
    for i in range(n): a = (i - (n - 1) / 2) * spread; o = np.array([np.sin(a), 0, np.cos(a)]); l = L * (1 - .08 * abs(i - (n - 1) / 2)); d = melt(d, limb(q, [(0, .05, 0), o * l * .55 + [0, .075, 0], o * l + [0, r, 0]], (r * 1.3, r * 1.12, r), 5)[0], .012); c = np.minimum(c, ellipsoid(q, o * (l + r * .9) + [0, r * .95, 0], (r * .80, r * .74, r * 1.0)))
    return d, c
def body(p):
    m = fold(p); t = torso(p); a = arm(m); f, ft = fore(m); h = hind(m); fur = melt(t, melt(a, h, .02), .10); w, wn = toes((m - [WR[0], 0, WR[2]]) @ np.array([[np.cos(.25), 0, np.sin(.25)], [0, 1, 0], [-np.sin(.25), 0, np.cos(.25)]]).T, .13, .042, 2, .55); pad = ellipsoid(m, (WR[0], .105, WR[2] - .01), (.105, .105, .120)); F, fn = toes(m - [HIP[2][0], 0, HIP[2][2] + .02], .17, .036); heel = ellipsoid(m, (HIP[2][0], .085, HIP[2][2]), (.080, .085, .095)); bare = np.minimum(melt(melt(f, pad, .05), w, .03), melt(heel, F, .03)); y = p[:, 1]
    return [Shape(np.maximum(fur, -y), lambda k: furry(p[k], unit(np.array([0, -.75, -.5])), FD, FC, FT), lambda k: .5 - .5 * hair(p[k], unit(np.array([0, -.75, -.5]))), FUR), Shape(np.maximum(bare, -y), lambda k: hide(p[k], SKIN, .034), lambda k: creases(p[k], .034), (0, .55)), Shape(np.maximum(np.minimum(wn, fn), .003 - y), lambda k: beaten(p[k], SILVER * .62, .02, .2), None, (.4, .35))]
def bend(p):
    x, y, z = p.T; m = fold(p); a = np.minimum(arm(m), fore(m)[0]); a = np.minimum(a, ellipsoid(m, (WR[0], .1, WR[2]), (.2, .2, .2))); t = torso(p); s = step(-.10, .08, t - a) * step(.30, .42, np.abs(x)); h = step(-.05, .05, t - np.minimum(hind(m), ellipsoid(m, (.38, .1, -.58), (.16, .16, .26)))) * (z < .02) * (y < .95); s = s * (1 - h); o = dict(leg_fl=s * (x > 0), leg_fr=s * (x <= 0), leg_bl=h * (x > 0), leg_br=h * (x <= 0)); r = 1 - s - h; k = step(.40, .70, z + .6 * (y - 1.6)) * step(1.42, 1.66, y) * r; n = step(1.66, 1.88, y + .4 * (z - .7)); o['neck'] = k * (1 - n); o['head'] = k * n; return o
def cuffs(p):
    """Silver on its forearms: a beaten plate with the moon's faces on it."""
    m = fold(p); d, t = fore(m); a = EL + (WR - EL) * .54; v = unit(WR - EL); s = (m - EL) @ v / np.linalg.norm(WR - EL); on = np.maximum(.30 - s, s - .80) * .95; sh = np.maximum(np.abs(d - .014) - .016, on); rim = np.min([np.hypot(d - .026, (s - k) * .95) - .017 for k in (.30, .80)], 0); X = unit(np.array([.30, .0, 1.]) - (np.array([.30, .0, 1.]) @ v) * v); r = np.full(len(p), 9.); lit = np.zeros(len(p))
    for i, k in enumerate((.37, .46, .55, .64, .73)): o = curve([EL, (.80, .62, .32), WR], 6); c = np.array([np.interp(k, np.linspace(0, 1, len(o)), o[:, j]) for j in range(3)]) + X * .11; q = m - c; y_, x_ = q @ v, q @ np.cross(v, X); e = np.hypot(x_, y_); f = (e < r) & (q @ X > -.06); r = np.where(f, e, r); ph = (i - 2) * .030; lit = np.where(f, (np.hypot(x_ - ph, y_) > .032) if i != 2 else 1., lit)
    disc = step(.040, .036, r)
    return [Shape(np.minimum(sh, rim), lambda k: (lerp(beaten(p[k], SILVER, .024, .35), np.where((lit[k] > .5)[:, None], np.array([240, 236, 255.]), np.array([26, 20, 48.])), disc[k]), disc[k] * lit[k] * .75), lambda k: np.maximum(dents(p[k], .024) * .3 * (1 - disc[k]), (1 - step(.0, .005, np.abs(r[k] - .042)))), MS)]
cuff_bone = lambda p: dict(leg_fl=(p[:, 0] > 0) * 1., leg_fr=(p[:, 0] <= 0) * 1.)

# ---- the wings, half furled
F1 = [WR, (.98, .84, .44), (1.22, 1.54, .02), (1.30, 2.26, -.50)]; F2 = [WR, (1.10, .72, .24), (1.42, 1.28, -.36), (1.46, 1.72, -1.16)]; F3 = [WR, (1.10, .50, .18), (1.36, .80, -.54), (1.28, 1.02, -1.46)]; F4 = [WR, (.98, .30, .18), (1.10, .42, -.52), (.94, .52, -1.34)]; F5 = [WR, (.76, .56, .24), (.50, .82, -.20), (.36, .34, -.60)]
OUT = np.array([(1., .1, .3), (1., .1, .2), (1., -.2, 0), (.60, -.75, 0), (.2, -.9, .3)])
SHEET = Sheet([F1, F2, F3, F4, F5], OUT, .085, .20, sags=[1, 1, .8, .3]); NIGHT = Sky(SHEET)
def fingers(p, F=(F1, F2, F3, F4), r=(.050, .036, .026, .020)):
    d = np.full(len(p), 9.); j = np.full(len(p), 9.); t = np.zeros(len(p))
    for f in F:
        c = curve(f, 9); e, u = chain(p, c, thick(len(c), *r)); k = e < d; d = np.where(k, e, d); t = np.where(k, u, t)
        for i, s in ((1, 1.35), (2, 1.5)): q = np.array(f[i]); R = np.interp(i / 3, [0, .33, .66, 1], r) * s; T = unit(np.array(f[i + 1]) - np.array(f[i - 1])); x = (p - q) @ T; j = np.minimum(j, np.maximum(np.linalg.norm(p - q, axis=1) - R, np.abs(x) - R * .55))
        j = np.minimum(j, np.linalg.norm(p - c[-1], axis=1) - r[-1] * 1.45)
    return [Shape(d, lambda k: hide(p[k], SKIN * 1.12, .03), lambda k: creases(p[k], .03) * .6, (0, .5)), Shape(j, lambda k: beaten(p[k], SILVER, .018, .25), None, MS)]

# ---- the head
HO = np.array([0, 1.98, .90]); JO = np.array([0, -.10, .02]); JA = .30; JM = np.array([[1, 0, 0], [0, np.cos(JA), np.sin(JA)], [0, -np.sin(JA), np.cos(JA)]]).T
def skull(m):
    d = melt(ellipsoid(m, (0, .03, -.04), (.30, .275, .30)), ellipsoid(m, (0, -.060, .230), (.165, .115, .195)), .09); d = melt(d, ellipsoid(m, (.165, -.05, .08), (.135, .125, .150)), .06); return melt(d, ellipsoid(m, (.130, .135, .185), (.120, .055, .095)), .05)
EC = np.array([.150, .055, .232]); ein, EM = frame(EC, unit(np.array([.42, .04, .90]))); ear, EA = frame((.180, .195, -.03), unit(np.array([.46, .06, .88])), np.array([.62, .78, -.20])); EL_ = .74
ES = 1.   # which way the ear's outer edge lies in its own frame
def lipline(x, z): return -.118 - .030 * np.cos(np.clip(np.abs(x) / .15, 0, 1) * np.pi) * step(.08, .28, z)
def leafnose(m):
    q = (m - [0, -.030, .418]); z = q[:, 2] - .30 * q[:, 1] * -1 * .0; ring_ = np.hypot(np.hypot(q[:, 0] / 1.15, q[:, 1] / .95) - .056, q[:, 2] + .25 * q[:, 1]) - .017; t = np.clip((q[:, 1] - .02) / .25, 0, 1); w = .062 * np.clip(np.sin(np.pi * (.26 + .68 * t)), 0, 1); c = q[:, 2] - .012 + .42 * np.clip(q[:, 1] - .02, 0, 1) + .9 * m[:, 0]**2 * 6; blade = np.maximum(np.maximum((np.abs(q[:, 0]) - w) * .8, np.maximum(-q[:, 1], q[:, 1] - .272)), np.abs(c) - .013); rib = np.maximum(np.hypot(q[:, 0], c - .012) - .011, q[:, 1] - .25) + 9 * (q[:, 1] < 0); hole = np.linalg.norm((q - [.028, -.004, .004]) * [1, .75, .8], axis=1) - .015; return melt(np.minimum(ring_, blade), rib, .012), hole, t
def head(p):
    q0 = p - HO; m = fold(q0); x, y, z = q0.T; d = skull(m); lip = lipline(x, z); cave = np.maximum(ellipsoid(m, (0, -.145, .210), (.125, .060, .205)), y - lip); d = np.maximum(d, np.where(z > .02, lip - y, -9) * .9); q = ein(m); le = np.linalg.norm(q, axis=1); d = -melt(-d, le - .072, .014); nose, hole, t = leafnose(m); d = melt(d, 9 + 0 * d, .001); nose = np.maximum(nose, -hole); r = np.hypot(q[:, 0], q[:, 1]) / .062
    lids = np.maximum(np.abs(le - .076) - .011, -np.maximum(q[:, 1] - .024 - .50 * q[:, 0], -.034 - q[:, 1])); lids = np.maximum(lids, -q[:, 2] - .02); roof = np.maximum(ellipsoid(m, (0, -.095, .19), (.120, .045, .19)), y - lip - .012)
    th = np.min([chain(m, [(a, -.108, b), (a, -.108 - L, b + .004)], np.array([R, R * .62]))[0] for a, b, L, R in ((.022, .395, .026, .015), (.082, .368, .110, .026), (.118, .300, .036, .018), (.128, .240, .030, .017), (.132, .180, .026, .016))], 0)
    e = ear(m); s = e[:, 0] / EL_; w = (.205 * np.sin(np.pi * np.clip(.15 + .80 * np.clip(s, 0, 1)**.72, 0, 1))**.9 * np.sqrt(np.clip(1 - np.clip(s, 0, 1)**9, 0, 1)) + .004) * (1 - .10 * np.exp(-((s - .55) / .05)**2) * (e[:, 1] * ES < 0)); c = e[:, 2] - 4.2 * e[:, 1]**2 - .16 * np.clip(s, 0, 1)**2 + .05; ed = np.maximum(np.maximum(np.abs(e[:, 1]) - w, np.maximum(-e[:, 0] - .02, e[:, 0] - EL_)) * .8, (np.abs(c) - .017) * .62); rim = np.hypot(np.maximum(np.abs(e[:, 1]) - w, -.5) * .8, c * .7) - .016; rim = np.maximum(rim, np.maximum(-e[:, 0], e[:, 0] - EL_)); inner = c > 0; rib = np.abs((s * 9 + 1.6 * (e[:, 1] / .2)**2) % 1 - .5) * 2
    hoop = np.min([np.hypot(np.linalg.norm((e - o)[:, [0, 1]], axis=1) - .046, (e - o)[:, 2]) - .0095 for o in ([.27, -.200 * ES, .15], [.36, -.196 * ES, .17])], 0)
    def pelt(k): f = unit(np.stack([.4 * np.sign(x[k]), .35 + 0 * x[k], -1 + 0 * x[k]], 1)); bare = step(.18, .34, z[k] + .3 * np.abs(y[k])) * .55; return lerp(furry(p[k], f, FD, FC, FT), hide(p[k], SKIN * 1.2, .03), bare)
    def iris(k): pu = (np.abs(q[k, 0]) < .012 + .004 * np.sin(q[k, 1] * 60)) & (r[k] < .75); return np.where(pu[:, None], (24, 6, 40), ramp(np.clip(r[k], 0, 1), (255, 226, 255), (222, 130, 255), (146, 48, 240), (48, 12, 90))), np.where(pu, 0, 1.35 * (1 - step(.75, 1.05, r[k])))
    def earcol(k): sk = ramp(np.clip(.35 + .5 * s[k] + .2 * bumps(p[k], 8) - .30 * (1 - step(.0, .35, rib[k])), 0, 1), (30, 14, 38), (80, 38, 88), (128, 70, 128)); return np.where(inner[k][:, None], sk, furry(p[k], unit(np.array([.4, .9, -.1])), FD, FC, FT))
    return [Shape(d, pelt, lambda k: (.5 - .5 * hair(p[k], unit(np.array([0, .3, -1.])))) * .8, FUR), Shape(le - .061, iris, None, (0, .08)), Shape(lids, lambda k: hide(p[k], SKIN * .8, .02), None, (0, .5)), Shape(nose, lambda k: ramp(np.clip(.35 + .6 * t[k] + .2 * bumps(p[k], 12), 0, 1), MAUVE * .55, MAUVE, MAUVE * 1.35 + 10), lambda k: .5 * creases(p[k], .02), (0, .42)), Shape(roof, lambda k: np.array([112, 34, 70.]) * (1 + .2 * bumps(p[k], 12))[:, None], None, (0, .3)), Shape(th, lambda k: np.tile(np.array([238, 230, 222.]), (len(k), 1)), None, (0, .2)), Shape(np.minimum(ed, rim), earcol, lambda k: np.where(inner[k], .8 * (1 - step(.0, .30, rib[k])), .3), (0, .62)), Shape(hoop, lambda k: beaten(p[k], SILVER, .02, .2), None, MS)]
def jaw(p):
    q0 = (p - HO - JO) @ JM; m = fold(q0); x, y, z = q0.T; d = melt(ellipsoid(m, (0, -.062, .185), (.122, .056, .180)), limb(m, [(.155, .02, -.03), (.125, -.030, .12)], (.050, .050), 4)[0], .05); d = np.maximum(d, y + .010 - .025 * np.clip(np.abs(x) / .13, 0, 1)**2); d = melt(d, ellipsoid(m, (.140, .010, .075), (.030, .062, .075)), .03); d = -melt(-d, ellipsoid(m, (0, -.010, .185), (.086, .032, .14)), .012); tg = np.maximum(limb(q0, [(0, -.026, .03), (0, .006, .16), (0, .008, .27)], (.046, .050, .034), 5)[0], np.abs(y - .004 + .3 * np.abs(x)) - .019); th = np.min([chain(m, [(a, -.024, b), (a, -.024 + L, b + .003)], np.array([R, R * .62]))[0] for a, b, L, R in ((.020, .342, .034, .014), (.066, .320, .088, .022), (.098, .265, .038, .016), (.108, .205, .034, .016))], 0)
    return [Shape(d, lambda k: lerp(furry(p[k], unit(np.array([0, -.2, -1.])), FD, FC, FT), hide(p[k], SKIN * 1.2, .03), .5 * step(.10, .28, z[k])), lambda k: .4 - .4 * hair(p[k], unit(np.array([0, -.2, -1.]))), FUR), Shape(tg, lambda k: np.array([176, 66, 120.]) * (1 + .2 * bumps(p[k], 12) - .3 * step(.010, 0, np.abs(x[k])))[:, None], None, (0, .25)), Shape(th, lambda k: np.tile(np.array([238, 230, 222.]), (len(k), 1)), None, (0, .2))]
def headfur():
    f = lambda p: skull(fold(p - HO)); keep = lambda q: (lambda m: ((m[:, 2] < .10) | (m[:, 1] > .16) & (m[:, 2] < .22)) & (np.linalg.norm(ear(m)[:, :2], axis=1) > .13) & (m[:, 1] > -.20))(fold(q - HO)); lie = lambda q: np.stack([.7 * np.sign(q[:, 0]) * (np.abs(q[:, 0]) > .06), .25 - .6 * (np.abs(q[:, 0]) > .2), -1 + 0 * q[:, 0]], 1); return coat('headfur', f, (-.5, 1.6, .45), (.5, 2.5, 1.3), 5200, 5, .042, keep, lie, lambda q: .15 + .10 * step(1., .7, q[:, 2]), (.013, .020), (FD, FC * 1.1, FT * 1.12), 'head', 12000)

# ---- the cave's crystals
GO = np.array([0, 1.60, -.20]); GN = unit(np.array([0, .80, -.60]))
class Crystals:
    """Six-sided crystals, white at the foot and darkest towards the end, each end cut low and a little to one side."""
    def __init__(s, B, D, R, L, seed=2):
        g = np.random.default_rng(seed); s.B, s.D, s.R, s.L = np.asarray(B, float), unit(np.asarray(D, float)), np.asarray(R, float), np.asarray(L, float); X = unit(np.cross(s.D, unit(g.normal(0, 1, s.D.shape)))); s.X, s.Y = X, np.cross(s.D, X); s.cut = g.uniform(.30, .75, (len(s.B), 6)); s.sq = g.uniform(.78, 1., (len(s.B), 3)); A = np.arange(6) * np.pi / 3; s.c, s.s = np.cos(A), np.sin(A)
    def at(s, p):
        d = np.full(len(p), 9.); t = np.zeros(len(p)); w = np.zeros(len(p), int); f = np.zeros(len(p), int); e = np.zeros(len(p))
        for i in range(len(s.B)):
            q = p - s.B[i]; h = q @ s.D[i]; far = np.sqrt((h - np.clip(h, 0, s.L[i]))**2 + np.maximum((q * q).sum(1) - h * h, 0)) - s.R[i] * 1.2; m = np.flatnonzero(far < np.minimum(d, .25))
            if not len(m): continue
            x, y, h = q[m] @ s.X[i], q[m] @ s.Y[i], h[m]; k = np.outer(x, s.c) + np.outer(y, s.s); R = s.R[i] * (1 - .10 * np.clip(h / s.L[i], 0, 1))[:, None] * np.tile(s.sq[i], 2); side = k - R; top = (k * s.cut[i] + (h - s.L[i])[:, None] + s.R[i] * .30) * .80; a = np.concatenate([side, top, (h - s.L[i] + s.R[i] * .12)[:, None]], 1); srt = np.sort(a, 1); D = np.maximum(srt[:, -1], -h - .02); b = D < d[m]; K = m[b]; d[K] = D[b]; t[K] = (h / s.L[i])[b]; w[K] = i; f[K] = a.argmax(1)[b]; e[K] = (srt[:, -1] - srt[:, -2])[b]
        d = np.where(d > 8, np.linalg.norm(p - s.B.mean(0), axis=1) - .1, d); return d, t, w, f, e
    def shape(s, p, cols=((232, 224, 246), (186, 140, 236), (122, 58, 204), (74, 26, 150)), glow=.34):
        d, t, w, f, e = s.at(p)
        def paint(k): c = ramp(np.clip(t[k] * 1.05 - .05 + .10 * bumps(p[k], 9) + .10 * (rnd(w[k], 2) - .5), 0, 1), *cols) * (.74 + .46 * rnd(f[k] * 7 + w[k], 3))[:, None]; v = 1 - step(.0, .010, np.abs(speck(p[k], 13, 6) * .05)); return np.clip(lerp(c, (244, 236, 255), .16 * v), 0, 255), glow * (.5 + .7 * rnd(f[k] + w[k] * 3, 4)) * np.clip(.3 + t[k], 0, 1)
        return Shape(d, paint, lambda k: .7 * (1 - step(.0, .005, e[k])), (.02, .10))
def cluster():
    g = np.random.default_rng(9); X = np.array([1., 0, 0]); Y = np.cross(GN, X); B, D, R, L = [], [], [], []
    for r, n, l, w, off in ((0, 1, .78, .098, 0), (.13, 5, .60, .076, .3), (.25, 9, .40, .058, .1), (.345, 13, .22, .040, .5)):
        for i in range(n): a = 2 * np.pi * (i + off + g.uniform(-.25, .25)) / n; o = np.cos(a) * X + np.sin(a) * Y; k = g.uniform(.72, 1.22); B.append(GO + o * r * .85 + GN * (.02 - .10 * r)); D.append(GN + o * (r * 2.5 + g.uniform(-.12, .12)) + g.normal(0, .05, 3)); R.append(w * g.uniform(.82, 1.15)); L.append(l * k)
    return Crystals(B, D, R, L)
ROCK = cluster()
def geode(p):
    q = p - GO; h = q @ GN; r = np.linalg.norm(q - np.outer(h, GN), axis=1); a = np.arctan2(q[:, 0], q @ np.cross(GN, [1., 0, 0])); R = .40 + .030 * np.sin(3 * a + 1) + .020 * np.sin(7 * a); b = np.hypot(r - R, (h + .03) * .85) - .085 - .018 * bumps(p, 6); band = (r - R) * 1.0 + .012 * bumps(p, 7); inside = r - R * .95; bed_ = np.maximum(np.abs(h + .02 + .25 * r * r) - .05, r - R); k = np.clip((band + .085) / .17, 0, 1)
    agate = lambda m: np.where((k[m] > .66)[:, None], hide(p[m], (92, 82, 86), .03), ramp((k[m] * 5.2 + .06 * speck(p[m], 20)) % 1, (232, 226, 238), (150, 150, 182), (92, 80, 132), (214, 204, 226)))
    return [ROCK.shape(p), Shape(b, agate, lambda m: np.where(k[m] > .66, creases(p[m], .03), .3 * (1 - step(.0, .1, (k[m] * 5.2) % 1))), (0, .34)), Shape(bed_, lambda m: np.array([206, 190, 232.]) * (1 + .3 * speck(p[m], 40))[:, None], lambda m: .5 + .5 * speck(p[m], 46), (0, .2))]

BONES = Bones(dict(neck=(None, (0, 1.58, .40), .30), head=('neck', (0, 1.84, .68), .5), jaw=('head', tuple(HO + JO), .6), leg_fl=(None, tuple(SH), .34), leg_fr=(None, tuple(SH * [-1, 1, 1]), .34), leg_bl=(None, (.22, .74, -.46), .3), leg_br=(None, (-.22, .74, -.46), .3), wing_l=('leg_fl', tuple(WR), .16), wing_r=('leg_fr', tuple(WR * [-1, 1, 1]), .16)))
def ruff():
    keep = lambda q: (q[:, 1] > .98 + .5 * np.clip(.20 - q[:, 2], 0, 1)) & (q[:, 2] > -.02 + .1 * (q[:, 1] > 1.6)) & (np.linalg.norm(fold(q - HO) * [1, 1, .9], axis=1) > .27) & (np.linalg.norm(q - GO, axis=1) > .40); lie = lambda q: np.stack([.9 * q[:, 0], -.75 + .5 * step(1.5, 1.9, q[:, 1]), .35 - 1.0 * step(1.35, 1.9, q[:, 1])], 1); return coat('ruff', torso, (-.85, .55, -.4), (.85, 2.35, 1.1), 14000, 7, .047, keep, lie, lambda q: .25 + .17 * step(1.1, 1.5, q[:, 1]), (.017, .026), (RD, RC, RT), bend, 34000, .40, .0090, .22)
def pelt():
    keep = lambda q: (np.linalg.norm(q - GO, axis=1) > .43) & ~((q[:, 1] > 1.10) & (q[:, 2] > .16)) & (q[:, 1] > .24) & (fore(fold(q))[0] > .05); lie = lambda q: np.stack([.35 * np.sign(q[:, 0]) * step(.1, .4, np.abs(q[:, 0])), -.8 + 0 * q[:, 0], -.55 + 0 * q[:, 0]], 1); return coat('pelt', flesh, (-1.05, .15, -1.), (1.05, 1.8, .7), 15000, 8, .048, keep, lie, lambda q: .23 + 0 * q[:, 0], (.014, .021), (FD, FC, FT), bend, 30000, .26)
def parts():
    W = [forge('sail', skinned(SHEET, NIGHT), (.2, 0, -1.7), (1.8, 2.6, .9), .0100, 17000, 'wing_l', detail=1.25, wear=(0, .05)), forge('fingers', fingers, (.5, 0, -1.7), (1.8, 2.6, .95), .0084, 7000, 'wing_l', soft=.004, detail=.95)]
    return [forge('body', body, (-1.1, 0, -1.1), (1.1, 2.1, 1.15), .0104, 30000, bend, soft=.005, detail=.9), pelt(), ruff(), forge('head', head, (-.85, 1.5, .4), (.85, 3.1, 1.5), .0078, 27000, 'head', soft=.004, detail=1.3), headfur(), forge('jaw', jaw, (-.3, 1.5, .8), (.3, 2.1, 1.4), .0074, 5500, 'jaw', soft=.004, detail=1.2), forge('cuffs', cuffs, (-1.1, .1, -.3), (1.1, 1.2, 1.), .0078, 6000, cuff_bone, detail=1.3, wear=(.2, .25)), forge('geode', geode, (-.8, 1.2, -1.2), (.8, 2.6, .4), .0084, 17000, 'body', soft=.003, detail=1.1, wear=(0, .05))] + W + [mirrored(q, q.name + '_r', 'wing_r') for q in W]
if __name__ == '__main__': run(parts, BONES, (), 2.5, faces=172000)
