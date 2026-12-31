"""
Seraph Kaolith, what the porcelain guardian becomes: the windows of its lost temple have grown into wings on it, long feathers
of coloured glass in gold leading with the light coming through them. The mane has straightened into rays, the temple's rose
window hangs on its breast, and the lamp it used to guard under a paw now swings at the end of its tail.
"""
import os
from creature import *
L = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'kaolith.py'), 'lion'); HONEY, GOLD, WHITE, COBALT, LIGHT, GLAZE, MG = L.HONEY, L.GOLD, L.WHITE, L.COBALT, L.LIGHT, L.GLAZE, L.MG
A = {}
def mon(name):
    if not A: P = L.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]

# ---- glass
PALE, SUN, AMBER, BLUE, SKY, SEA_, ROSE = [np.array(c, float) for c in ((255, 240, 206), (255, 190, 78), (226, 116, 30), (34, 74, 186), (112, 168, 228), (104, 190, 150), (196, 62, 58))]
def glass(p, u, i, k):
    """Panes: u is how far out it is (0 to 1), i which pane; its own streaks and bubbles in each."""
    v = np.clip(u + .30 * (rnd(i, 3) - .5), 0, 1); r = rnd(i, 5); c = np.where((v < .24)[:, None], PALE, np.where((v < .58)[:, None], np.where((r < .55)[:, None], SUN, AMBER), np.where((v < .84)[:, None], np.where((r < .62)[:, None], BLUE, SKY), np.where((r < .6)[:, None], SEA_, SUN)))); c = np.where((r > .955)[:, None], ROSE, c)
    s = .5 * strands(p, k, 9, 5, 4) + .5 * bumps(p, 5.5); c = np.clip(c * (1 + .24 * s + .22 * (rnd(i, 7) - .5))[:, None], 0, 255); return c, .55 + .25 * s + .20 * (v < .24)
class Feathers:
    """Long panes set in gold: a spine down the middle, leads running off it like barbs, a rim. Each: base, tip, which way it faces, half its width, how it bends."""
    def __init__(s, B, T, N, W, bend, seed=0, P=.19):
        s.B, s.T, s.W, s.k = np.asarray(B, float), np.asarray(T, float), np.asarray(W, float), np.asarray(bend, float); s.L = np.linalg.norm(s.T - s.B, axis=1); s.X = unit(s.T - s.B); N = np.asarray(N, float); s.N = unit(N - (N * s.X).sum(1)[:, None] * s.X); s.Y = np.cross(s.N, s.X); s.seed, s.P = seed, P
    def local(s, i, p): q = p - s.B[i]; return q @ s.X[i], q @ s.Y[i], q @ s.N[i]
    def at(s, p):
        n = len(p); g = np.full(n, 9.); d = np.full(n, 9.); u = np.zeros(n); pane = np.zeros(n, int); w = np.zeros(n, int); rib = np.full(n, 9.)
        for i in range(len(s.B)):
            t, a, z = s.local(i, p); far = np.sqrt((t - np.clip(t, 0, s.L[i]))**2 + a**2 + z**2) - s.W[i] - .30; m = np.flatnonzero(far < .0); out = np.where(far < 0, 9, far + .16); g = np.minimum(g, out); d = np.minimum(d, out)
            if not len(m): continue
            t, a, z = t[m], a[m], z[m]; x = np.clip(t / s.L[i], 0, 1.1); a = a - s.k[i, 0] * x * x; z = z - s.k[i, 1] * x * x + .9 * a * a; b = np.abs(a); W = s.W[i] * np.minimum(1, .42 + 1.05 * x) * np.sqrt(np.clip(1 - (np.clip(x - .70, 0, .30) / .30)**2, 0, 1)); da = np.maximum((b - W) * .72, np.maximum(-t, t - s.L[i])); P = s.P * (.85 + .3 * rnd(i + s.seed, 2)); c = (t - .75 * b + .035 * np.sin(b * 31 + i)) / P + rnd(i, 1); j = np.floor(c); f = c - j; e = np.minimum(f, 1 - f) * P * .8; side = (a > 0) * 1; h = (j * 2 + side).astype(int) + 97 * (i + 7 * s.seed); split = rnd(h, 9) > .52; e = np.where(split, np.minimum(e, np.abs(b - .52 * W)), e); h = h * 2 + (split & (b > .52 * W))
            G = np.maximum(da, np.abs(z) - .011); r = np.minimum(np.minimum(np.hypot(np.maximum(da, -.2), z) - .0165, np.maximum(np.hypot(b, z) - (.034 - .018 * np.clip(x, 0, 1)), da - .004)), np.maximum(np.hypot(e, z) - .0115, da)); r = np.maximum(r, -t - .02); k = np.minimum(G, r) < np.minimum(g[m], d[m]); K = m[k]; g[m] = np.minimum(g[m], G); d[m] = np.minimum(d[m], r); u[K] = x[k]; pane[K] = h[k]; w[K] = i
        return g, d, u, pane, w
    def shapes(s, p, china_=False):
        g, d, u, i, w = s.at(p)
        def pot(m): r = rnd(i[m], 4); c = lerp(np.tile(WHITE, (len(m), 1)), L.SHADE, np.clip(.2 + .3 * bumps(p[m], 4), 0, .6)); c = np.where((r > .86)[:, None], L.CEL, np.where((r < .22)[:, None], COBALT * (1 + .3 * bumps(p[m], 14))[:, None], c)); return c, .10
        return [Shape(g, pot if china_ else lambda m: glass(p[m], u[m], i[m], s.X[w[m]]), None, GLAZE if china_ else (0, .06)), Shape(d, lambda m: (beaten(p[m], GOLD, .022, .2), .10), lambda m: dents(p[m], .022) * .25, MG)]

# ---- the wing
ARM = curve([(.20, 1.98, -.02), (.44, 2.38, -.30), (.74, 2.74, -.40), (1.10, 2.98, -.36), (1.42, 3.00, -.46)], 12); AT = np.linspace(0, 1, len(ARM))
def arm(s): return np.stack([np.interp(s, AT, ARM[:, k]) for k in range(3)], -1)
def fan(s, ang, back, ln, wide, z, seed, bend):
    s, ang = np.asarray(s, float), np.radians(ang); X = unit(np.stack([np.cos(ang), np.sin(ang), -np.asarray(back, float)], 1)); B = arm(s) + [0, 0, z] - np.outer(np.arange(len(s)) * .010, [0, 0, 1.]); return Feathers(B, B + X * np.asarray(ln)[:, None], np.tile([-.18, .10, 1.], (len(s), 1)), wide, np.stack([np.full(len(s), bend), np.full(len(s), -.10)], 1), seed, .19 if seed else .21)
FLIGHT = fan(np.linspace(1., .16, 11), [44, 31, 18, 6, -6, -18, -30, -41, -51, -60, -68], np.linspace(.16, .62, 11), [1.02, 1.16, 1.22, 1.20, 1.14, 1.06, 1.00, .96, .90, .82, .70], np.linspace(.118, .135, 11), -.03, 0, .12)
COVER = fan(np.linspace(.95, .20, 10), [36, 23, 10, -2, -14, -26, -37, -47, -56, -64], np.linspace(.10, .5, 10), [.50, .56, .58, .57, .54, .52, .50, .47, .43, .38], np.linspace(.082, .098, 10), .035, 1, .05)
def bones_(p):
    d, t = chain(p, ARM, thick(len(ARM), .150, .125, .105, .092, .078, .058)); S = L.china(d, p, None, None, .8); tip = np.minimum(ellipsoid(p, ARM[-1] + [.02, 0, 0], (.085, .075, .085)), np.min([np.abs(np.linalg.norm(p - arm(s), axis=1) - r) * .9 - .016 for s, r in ((.30, .112), (.60, .094), (.80, .080))], 0) + 9 * 0); hug = np.maximum(tip, d - .024); o = arm(.60) + [0, .0, .085]; boss = ellipsoid(p, o, (.070, .070, .040)); rim = np.hypot(np.linalg.norm((p - o)[:, :2], axis=1) - .070, (p - o)[:, 2] - .008) - .014
    return S + [Shape(np.minimum(np.minimum(hug, rim), ellipsoid(p, ARM[-1] + [.02, 0, 0], (.085, .075, .085))), lambda m: beaten(p[m], GOLD, .024, .25), lambda m: dents(p[m], .024) * .3, MG), Shape(boss, lambda m: (np.tile(LIGHT, (len(m), 1)), 1.1), None, (0, .08))]

# ---- the body: taller than it was, striding
def torso(p):
    m = fold(p); d = melt(ellipsoid(p, (0, 1.68, .42), (.41, .50, .43)), ellipsoid(p, (0, 1.58, -.76), (.34, .36, .37)), .28); d = melt(d, ellipsoid(p, (0, 1.60, -.18), (.31, .31, .66)), .16); d = melt(d, limb(p, [(0, 1.84, .46), (0, 2.20, .60), (0, 2.50, .78)], (.36, .30, .25), 5)[0], .14); d = melt(d, ellipsoid(m, (.26, 1.66, .42), (.18, .36, .27)), .10); return melt(d, ellipsoid(m, (.23, 1.44, -.74), (.19, .34, .31)), .10)
FL = {1: ((.27, 1.66, .46), (.34, 1.18, .38), (.35, .64, .50), (.36, .17, .50)), -1: ((-.27, 1.64, .48), (-.40, 1.32, .84), (-.41, 1.02, 1.08), (-.41, .94, 1.34))}
HL = {1: ((.25, 1.50, -.74), (.37, 1.04, -.52), (.35, .62, -.92), (.36, .16, -.82)), -1: ((-.25, 1.50, -.74), (-.37, 1.02, -.68), (-.35, .60, -1.10), (-.36, .16, -1.04))}
def limbs(p):
    d = np.full(len(p), 9.); n = np.full(len(p), 9.); r = np.full(len(p), 9.)
    for s in (1, -1):
        w = p[:, 0] * s > -.12
        for J, R in ((FL[s], (.21, .165, .125, .112)), (HL[s], (.22, .165, .112, .112))):
            q = p[w]; J = np.array(J); a = limb(q, J, R, 7)[0]; b, c = L.paw(q, J[3] - [0, .02, 0]); d[w] = np.minimum(d[w], melt(a, b, .07)); n[w] = np.minimum(n[w], c); v = unit(J[3] - J[2])
            for f, W in ((.34, .020), (.50, .038), (.66, .020)): h = (q - J[2] - (J[3] - J[2]) * f) @ v; r[w] = np.minimum(r[w], np.maximum(np.abs(h) - W, np.abs(a - .008) - .022 + .0 * h) + 9 * (np.linalg.norm(q - J[2] - (J[3] - J[2]) * f, axis=1) > .24))
    return d, n, r
def flesh(p): return melt(torso(p), limbs(p)[0], .07)
SPOTS = []
for s in (1, -1):
    for q, R, h, t in (((s * .55, 1.56, .44), .17, s, (0, .10, -1.)), ((s * .52, 1.42, -.72), .175, -s, (0, .25, 1.)), ((s * .42, 1.44, -.24), .09, s, (0, -.1, -1.))): v, w = onto(flesh, [q]); SPOTS.append((v[0], w[0], R, h, t))
def lit(S):
    """The light is stronger now: it burns along the seams."""
    was = S[1].col
    def col(m): c, g = was(m); return c, 2.2 * g
    S[1].col = col; return S
def body(p):
    t = torso(p); l, n, r = limbs(p); d = melt(t, l, .07); y = p[:, 1]
    return lit(L.china(np.maximum(d, -y), p, L.scroll(p, SPOTS), step(.20, .0, y) * .5)) + [Shape(np.maximum(np.minimum(n, r), .004 - y), lambda k: beaten(p[k], GOLD, .024, .2), lambda k: dents(p[k], .024) * .3, MG)]
def bend(p):
    x, y, z = p.T; low = step(1.44, 1.14, y); o = {}; o['leg_fl'] = low * (x > 0) * (z > -.08); o['leg_bl'] = low * (x > 0) * (z <= -.08); o['leg_br'] = low * (x <= 0) * (z <= -.08); o['leg_fr'] = (x <= 0) * np.maximum(low * (z > -.08), step(.66, .86, z) * step(1.62, 1.44, y)); k = step(.30, .66, z + .5 * (y - 1.95)) * step(1.80, 2.12, y) * (1 - o['leg_fr']); h = step(2.24, 2.46, y + .3 * (z - .8)); o['neck'] = k * (1 - h); o['head'] = k * h; return o

# ---- head: the same face, crowned
H2 = np.array([0, 2.66, 1.06]); _c, _s = np.cos(.10), np.sin(.10); TILT = np.array([[1, 0, 0], [0, _c, -_s], [0, _s, _c]]); HEAD = Move(L.HO, np.eye(3), H2, TILT, .98)
CB = unit(np.array([0, 1., -.06])); PET = [(0, .30, .064), (.115, .25, .056), (.215, .19, .048)]; PV, PW = onto(L.skull, [[0, .30, .22], [.13, .285, .18], [.24, .24, .08]])
def crown(p):
    q0 = p - L.HO; m = fold(q0); s = L.skull(m); h = m @ CB - (PV[0] @ CB) + .42 * np.clip(m[:, 0] - .08, 0, 1); band = np.maximum(np.abs(s - .016) - .022, np.abs(h) - .034); cord = np.hypot(s - .036, np.abs(h) - .034) - .011; g = np.full(len(p), 9.); r = np.full(len(p), 9.); b = np.full(len(p), 9.); u = np.zeros(len(p))
    for i, (x, H, w) in enumerate(PET):
        up = unit(PW[i] * .35 + [0, 1., -.12]); f, M = frame(PV[i] + PW[i] * .018, unit(np.array([.9 * i * .4, .1, 1.]) - up * ((np.array([.9 * i * .4, .1, 1.])) @ up)), np.cross(up, [0, 0, 1.])); q = f(m); t = (m - PV[i]) @ up; a = np.linalg.norm(np.cross(m - PV[i], up), axis=1); z = q[:, 2]; a = np.sqrt(np.clip(a * a - z * z, 0, 9)); x_ = np.clip(t / H, 0, 1); W = w * np.sqrt(np.clip(np.sin(np.pi * (.16 + .84 * x_)), 0, 1)); da = np.maximum((a - W) * .8, np.maximum(-t, t - H)); gg = np.maximum(da, np.abs(z) - .013); rr = np.minimum(np.hypot(np.maximum(da, -.3), z) - .015, np.maximum(np.hypot(a, z) - .010, da)); u = np.where(gg < g, i + 3. * (x_ > .5), u); g = np.minimum(g, gg); r = np.minimum(r, rr); b = np.minimum(b, ellipsoid(m, PV[i] + PW[i] * .040, (.030, .030, .030)))
    return [Shape(np.minimum(np.minimum(band, cord), r), lambda k: beaten(p[k], GOLD, .022, .25), lambda k: dents(p[k], .022) * .3, MG), Shape(g, lambda k: (np.where((u[k] >= 3)[:, None], BLUE * (1.1 + .3 * bumps(p[k], 9))[:, None], SUN * (1 + .2 * bumps(p[k], 9))[:, None]), .6), None, (0, .06)), Shape(b, lambda k: (np.tile(LIGHT, (len(k), 1)), 1.1), None, (0, .08))]
def beard(p):
    m = fold((p - L.HO - L.JO) @ L.JM); return [L.tongues(m, [([(0, -.09, .33), (.0, -.28, .40), (0, -.50, .35), (0, -.64, .40), (0, -.66, .46)], (.075, .078, .060, .036, .024)), ([(.09, -.09, .28), (.12, -.25, .32), (.12, -.42, .27), (.15, -.51, .31)], (.066, .062, .044, .024)), ([(.16, -.07, .18), (.19, -.20, .19), (.20, -.34, .14), (.24, -.41, .17)], (.060, .055, .040, .023)), ([(.205, -.03, .06), (.245, -.12, .05), (.27, -.24, .0), (.31, -.29, .02)], (.060, .054, .040, .023))])]

# ---- the mane, straightened into rays
def rays():
    g = np.random.default_rng(12); F = TILT @ np.array([0, .05, 1.]); X = np.array([1., 0, 0]); Y = np.cross(F, X); O = []
    for c, r0, n, ln, r, back, off in (((-.02), .30, 15, .40, .060, .25, 0.), (-.17, .29, 17, .58, .070, .45, .5), (-.34, .27, 17, .74, .078, .75, .2)):
        for i in range(n):
            a = 2 * np.pi * (i + off + g.uniform(-.16, .16)) / n; e = np.sin(a) * X + np.cos(a) * Y; low = np.clip(-np.cos(a), 0, 1)
            if c > -.1 and low > .72: continue
            l = ln * (1 + .28 * low + g.uniform(-.14, .14)); sd = np.cos(a) * X - np.sin(a) * Y; sd *= (1 if np.sin(a) > 0 else -1) * (1 if i % 3 else -.7); o = H2 + F * c + Y * .02; b = F * -back * (1 - .75 * low) * l
            O.append(([o + e * r0 * .8, o + e * (r0 + .30 * l) + sd * .07 * l + b * .3, o + e * (r0 + .66 * l) - sd * .05 * l + b * .75, o + e * (r0 + .92 * l) + sd * .06 * l + b, o + e * (r0 + l) + sd * .16 * l + b * 1.02], np.array([.92, 1., .82, .55, .34]) * r * g.uniform(.88, 1.12)))
    for k, (y, z) in enumerate(((2.52, .50), (2.36, .36), (2.20, .24), (2.05, .10))):
        for x in (-.20, 0, .20):
            l = .50 - .05 * k; o = np.array([x, y - .5 * abs(x), z]); O.append(([o + [0, -.08, .10], o + [x * .3, .10, -.10], o + [x * .5, .06, -.10 - .5 * l], o + [x * .6, .10, -.06 - .8 * l], o + [x * .55, .18, -.06 - .9 * l]], np.array([.085, .085, .065, .042, .026]) * g.uniform(.9, 1.1)))
    return O
RAYS = rays(); RC = np.array([np.mean(P, 0) for P, _ in RAYS]); RR = np.array([np.linalg.norm(np.array(P) - c, axis=1).max() + .16 for (P, _), c in zip(RAYS, RC)])
def near_tongues(p, T, C, R):
    """As `tongues`, each worked out only where it is near."""
    D = [(np.linalg.norm(p - c, axis=1) - r) for c, r in zip(C, R)]; d = np.min([np.where(e < .02, 9, e + .07) for e in D], 0); t = np.zeros(len(p)); g = np.ones(len(p)); w = np.zeros(len(p), int)
    for i, (t_, e) in enumerate(zip(T, D)):
        m = np.flatnonzero(e < .02)
        if not len(m): continue
        S = L.tongues(p[m], [t_], HONEY); dd, uu, gg = S.d, *S.more; k = dd < d[m]; K = m[k]; d[K] = dd[k]; t[K] = uu[k]; g[K] = gg[k]; w[K] = i
    return Shape(d, lambda m: ramp(np.clip(.12 + .66 * t[m] + .28 * g[m] - .12 + .10 * bumps(p[m], 8) + .14 * (rnd(w[m]) - .5), 0, 1), *HONEY), lambda m: 1 - step(.0, .35, g[m]), GLAZE)
def mane(p): return [near_tongues(p, RAYS, RC, RR)]

# ---- the rose window on its breast
CN = unit(np.array([0, .86, .52])); CO = np.array([0, 1.70, .80]); RV, RW = onto(torso, [[0, 1.66, 1.1]]); rin, RM = frame(RV[0] + RW[0] * .052, unit(RW[0] + [0, .06, 0]), (1., 0, 0))
def rose(p):
    h = (p - CO) @ CN; s = torso(p); band = np.maximum(np.abs(s - .012) - .020, np.abs(h) - .050); cords = np.hypot(s - .030, np.abs(h) - .050) - .014; a = np.arctan2(p[:, 0], p[:, 2] - .40); n = 36; k = (a / (2 * np.pi) * n + .5) % 1 - .5; bead = np.sqrt((k / n * 2 * np.pi * .47)**2 + h**2 + (s - .032)**2) - .022
    q = rin(p); r = np.hypot(q[:, 0], q[:, 1]); an = np.arctan2(q[:, 0], q[:, 1]) / (2 * np.pi); z = q[:, 2]; N = 12; f = np.abs((an * N + .5) % 1 - .5) / N * 2 * np.pi * r; f2 = np.abs((an * N) % 1 - .5) / N * 2 * np.pi * r; R = .255; pane = np.maximum(r - R, np.abs(z) - .020); lead = np.minimum.reduce([np.abs(r - .070), np.abs(r - .155), np.where((r > .070) & (r < .155), f, 9), np.where(r > .155, f2, 9), np.where(r > .155, np.abs(np.hypot(r - .205, f) - .030), 9)]); came = np.maximum(np.hypot(lead, z - .018) - .010, r - R); rim = np.minimum(np.hypot(r - R, z - .006) - .026, np.hypot(r - R - .030, z) - .015); st = np.sqrt((np.abs((an * 24) % 1 - .5) / 24 * 2 * np.pi * (R + .030))**2 + (r - R - .030)**2 + (z - .006)**2) - .021; back = np.maximum(r - R - .01, np.abs(z + .045) - .034)
    i = (np.where(r < .070, 0, np.where(r < .155, 1 + np.floor(an * N % N), 20 + np.floor((an * N + .5) % N))) + 60 * ((r > .155) & (np.hypot(r - .205, f) < .030))).astype(int); C = np.where((i == 0)[:, None], PALE, np.where((i < 20)[:, None], np.where((i % 2 == 0)[:, None], SUN, AMBER), np.where((i < 60)[:, None], BLUE, np.where((i % 2 == 0)[:, None], SEA_, ROSE))))
    return [Shape(band, lambda k: beaten(p[k], COBALT * .75, .03, .2), None, (.35, .35)), Shape(np.minimum.reduce([cords, bead, came, rim, st, back]), lambda k: beaten(p[k], GOLD, .024, .25), lambda k: dents(p[k], .024) * .25, MG), Shape(pane, lambda k: (np.clip(C[k] * (1 + .25 * bumps(p[k], 13) + .2 * (rnd(i[k], 2) - .5))[:, None], 0, 255), .95 + .35 * (i[k] == 0)), None, (0, .06))]

# ---- the tail, and the lamp on the end of it
TB = np.array([0, 1.70, -1.04]); TL = curve([TB + [0, 0, .06], (.03, 1.62, -1.40), (.16, 1.34, -1.72), (.40, 1.22, -2.02), (.62, 1.44, -2.20), (.68, 1.74, -2.12)], 10); LP = np.array([.68, 2.00, -2.08])
def tail(p):
    d, t = chain(p, TL, thick(len(TL), .150, .118, .100, .086, .074, .062)); j = t * 11; f = np.abs(j % 1 - .5) * 2; d = d - .012 * (1 - f**2.5); S = lit(L.china(d, p, None, None, .7)); ring_ = np.maximum(d - .012, (1 - f) * .10 - .012) + 9 * (t > .985) + 9 * (t < .03); cap = np.minimum(ellipsoid(p, TL[-1], (.085, .070, .085)), np.maximum(np.linalg.norm(p - LP, axis=1) - .262, p[:, 1] - LP[1] + .17) + 9 * (np.linalg.norm(p - TL[-1], axis=1) > .20)); return S + [Shape(np.minimum(ring_, cap), lambda k: beaten(p[k], GOLD, .024, .25), lambda k: dents(p[k], .024) * .3, MG)]
def plume(p): return [L.tongues(p - TB, [([(s * .05, .02, .02), (s * .16, .18, -.16), (s * (.26 + .1 * k), .36 - .10 * k, -.34 - .04 * k), (s * (.30 + .12 * k), .56 - .14 * k, -.40 - .05 * k), (s * (.24 + .14 * k), .66 - .16 * k, -.36 - .04 * k)], np.array([.085, .085, .066, .042, .025]) * (1 - .1 * k)) for s in (1, -1) for k in (0, 1)] + [([(0, .02, .02), (0, .20, -.16), (0, .46, -.28), (0, .68, -.24), (0, .74, -.16)], (.09, .09, .07, .044, .026))])]
def wisps(p):
    T = []
    for s in (1, -1):
        f, h = np.array(FL[s]), np.array(HL[s])
        for o, k in ((f[1] + [s * .04, .02, -.10], 1.15), (h[2] + [s * .02, .06, -.02], 1.05)):
            for dx, dy, dz, r in ((.02, .0, 0, 1.), (.05, .11, .02, .84), (.0, -.11, .02, .76)): T.append(([o + [s * dx, dy, dz + .05], o + [s * (dx + .03), dy + .02 * k, dz - .13 * k], o + [s * (dx + .05), dy + .12 * k * r, dz - .28 * k * r], o + [s * (dx + .04), dy + .24 * k * r, dz - .33 * k * r]], np.array([.060, .060, .044, .024]) * r))
    return [L.tongues(p, T, k=6)]

BONES = Bones(dict(neck=(None, (0, 1.96, .42), .28), head=('neck', (0, 2.50, .78), .45), jaw=('head', tuple(HEAD.on(L.HO + L.JO)), .55), leg_fl=(None, (.28, 1.58, .44), .5), leg_fr=(None, (-.28, 1.58, .48), .5), leg_bl=(None, (.27, 1.44, -.72), .3), leg_br=(None, (-.27, 1.44, -.74), .3), tail=(None, tuple(TB), .45), tail_tip=('tail', (.16, 1.34, -1.72), .5), wing_l=(None, (.22, 2.00, -.04), .6), wing_r=(None, (-.22, 2.00, -.04), .6)))
def parts():
    up = lambda p: (lambda e: dict(tail=1 - e, tail_tip=e))(step(-1.50, -1.85, p[:, 2])); leg = lambda p: {n: ((p[:, 0] * s > 0) & ((p[:, 2] > -.06) == f)) * 1. for n, s, f in (('leg_fl', 1, True), ('leg_fr', -1, True), ('leg_bl', 1, False), ('leg_br', -1, False))}
    mb = lambda p: (lambda h: dict(head=h, neck=(1 - h) * step(1.9, 2.1, p[:, 1])))(step(.36, .62, p[:, 2] + .5 * (p[:, 1] - 2.4))); w = dict(wear=(0, .10))
    W = [forge('wing_glass', FLIGHT.shapes, (.2, .9, -1.4), (2.8, 4.1, .1), .0100, 21000, 'wing_l', soft=.003, detail=1.1, **w), forge('wing_cover', lambda p: COVER.shapes(p, True), (.2, 1.4, -.9), (2.1, 3.5, .2), .0092, 9500, 'wing_l', soft=.003, detail=1., **w), forge('wing_arm', bones_, (0, 1.7, -.7), (1.7, 3.2, .2), .0088, 6000, 'wing_l', soft=.004, detail=1., **w)]
    return [forge('body', body, (-.8, 0, -1.6), (.8, 2.8, 1.75), .0104, 38000, bend, soft=.004, detail=1.05, **w), carry(mon('head'), HEAD, 'head', faces=18000), carry(forge('brows', lambda p: L.brows(p)[:1], (-.6, 2., .8), (.6, 2.6, 1.55), .0076, 5000, 'head', detail=1.1, **w), HEAD, 'head'), carry(mon('jaw'), HEAD, 'jaw', faces=7000), carry(forge('beard', beard, (-.5, 1.1, .7), (.5, 2., 1.7), .0082, 5000, 'jaw', detail=1., **w), HEAD, 'jaw'), carry(forge('crown', crown, (-.45, 2., .7), (.45, 2.7, 1.5), .0070, 6500, 'head', soft=.004, detail=1.3, wear=(.2, .2)), HEAD, 'head'),
        forge('mane', mane, (-1.2, 1.6, -.6), (1.2, 3.8, 1.5), .0092, 30000, mb, detail=.95, **w), forge('rose', rose, (-.65, 1.2, -.3), (.65, 2.3, 1.2), .0074, 11000, 'body', soft=.004, detail=1.3, wear=(.2, .2)), forge('tail', tail, (-.3, 1., -2.5), (1., 2.1, -.9), .0092, 9000, up, soft=.004, detail=1., **w), forge('plume', plume, (-.6, 1.4, -1.7), (.6, 2.6, -.8), .0088, 5000, 'tail', detail=.95, **w), carry(mon('lamp'), Move(L.LO, np.eye(3), LP, np.eye(3), .78), 'tail_tip', faces=9000), forge('wisps', wisps, (-.8, .3, -1.7), (.8, 2., 1.), .0088, 7000, leg, detail=.95, **w)] + W + [mirrored(q, q.name + '_r', 'wing_r') for q in W]
if __name__ == '__main__': run(parts, BONES, (), 3.4, faces=205000)
