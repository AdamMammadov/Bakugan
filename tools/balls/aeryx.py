"""
Aeryx's ball, the game's own design after the owner's own pictures. Closed: a great eagle with its wings drawn round it
like a cloak, feather over feather, its head bowed in front under a pale crest, a leaf of light in its breast. Open: it
stands on its talons, head high, the wings thrown up and wide, its tail fanned out behind.
"""
from beast import *

NIGHT, LEAF, EMER, JADE, MINT = np.array([10, 52, 34.]), np.array([18, 96, 56.]), np.array([26, 138, 76.]), np.array([84, 198, 132.]), np.array([196, 246, 214.])
CREAM, BRONZE, BEAK, GLOW = np.array([238, 224, 186.]), np.array([182, 134, 76.]), np.array([112, 88, 76.]), np.array([120, 255, 214.])
R0 = .90
from kit import SCRATCH
SCRATCH[0] = 0
BARS = [0.]  # how strongly feathers are barred across, as a hawk's are
def vane(t, s, *cols):
    """The colour of a feather: along it, with fine barbs slanting off its quill."""
    if PLAIN[0]: return np.zeros((len(t), 3))
    c = ramp(t, *cols); b = np.sin((t * 1.0 - np.abs(s) * .22) * 85); c = c * (1 - BARS[0] * step(.25, .75, np.sin(t * 34 + np.abs(s) * 1.6)) * step(.18, .3, t))[:, None] if BARS[0] else c; return c * (1 - .16 * step(.2, .9, b) - .30 * step(.80, 1, np.abs(s)) * (t < .97) - .35 * (np.abs(s) < .06))[:, None]
def plume(p, o, k, n, L, w, bend=0., curl=0., th=.013, cup=.30):
    """One feather in space: from `o` along `k`, its face towards `n`: distance, how far along and across it."""
    o = np.asarray(o, float); k = unit(np.asarray(k, float)); n = np.asarray(n, float); n = unit(n - (n @ k) * k); d = np.linalg.norm(p - o - k * L / 2, axis=1) - L * .56 - w; t = np.zeros(len(p)); s = np.zeros(len(p)); m = d < .16
    if m.any():
        b = np.cross(n, k); q = p[m] - o; x, y, z = q @ k, q @ b, q @ n; z = z - curl * x**2 + cup * y**2 / w; f, tt, ss = feather(x, y, L, w, bend); d[m] = slab(f, z, th * np.clip(1.25 - .6 * tt, .4, 1.25) + .010 * np.clip(1 - np.abs(ss) * w / .022, 0, 1), .005) * .8; t[m] = tt; s[m] = ss
    return d, np.clip(t, 0, 1), np.clip(s, -1, 1)
def plumes(p, rows, *cols, glow=0.):
    """Many feathers as one shape."""
    d = np.full(len(p), 9.); t = np.zeros(len(p)); s = np.zeros(len(p)); v = np.ones(len(p))
    for i, r in enumerate(rows): e, tt, ss = plume(p, *r[:5], **(r[5] if len(r) > 5 else {})); m = e < d; d = np.where(m, e, d); t[m] = tt[m]; s[m] = ss[m]; v[m] = 1 + .12 * np.sin(i * 2.4)
    return (d, np.clip(vane(t, s, *cols) * v[:, None], 0, 255), glow * step(.5, 1, t)) if glow else (d, np.clip(vane(t, s, *cols) * v[:, None], 0, 255))
def ruff(q, y0, r0, r1, L, n, col, phase=0., th=.014, wide=1.25):
    """A collar of feathers hanging round the y axis."""
    x, y, z = q.T; h = y0 - y; R = r0 + (r1 - r0) * h / L; rr = np.hypot(x, z); c = L / np.hypot(L, r1 - r0); a = np.arctan2(x, z) * n / (2 * np.pi) + phase; i = np.floor(a); s = (a - i - .5) * 2 * np.pi / n * np.maximum(R, .03); t = h / L; half = np.pi / n * wide * np.maximum(R, .03) * np.sqrt(np.clip(1 - np.clip((t - .55) / .45, 0, 1)**2, 0, 1))
    d = slab(np.maximum(np.abs(s) - half, np.maximum(-h, h - L) * c), (rr - R) * c + .35 * np.abs(s)**2 / np.maximum(R, .05), th, .005) * .75; return d, vane(np.clip(t, 0, 1), np.clip(s / np.maximum(half, 1e-3), -1, 1), *col)
def quill(S, x, y, L, w, bend, top, cols, mask=True, low=.030, lift=.030, glow=0., line=True):
    """A feather lying on the ball."""
    d, t, s = feather(x, y, L, w, bend); d = np.where(mask, d, 9); c = np.clip(vane(np.clip(t, 0, 1), np.clip(s, -1, 1), *cols), 0, 255) if S.tone else 0
    S.put(d, top, c, bev=.030, low=low, extra=lift * np.clip(t, 0, 1), glow=(c * (glow * step(.3, 1, t))[:, None])[d <= 0] if glow and S.tone else None); S.line(np.where(d < -.006, s * w, 9), w=.007, deep=.010) if line else None

def plates(S, x, y, z, opened):
    n = len(x); N = np.c_[x, y, z]; p = N * R0; ax = np.abs(x); M = np.c_[ax, y, z]; lon = np.arctan2(x, z); lat = np.arcsin(np.clip(y, -1, 1)); tone = S.tone; every = np.ones(n, bool)
    rho = np.arccos(np.clip(ax, -1, 1)); q = np.maximum(np.hypot(y, z), 1e-6); a, b = rho * z / q, rho * y / q; U, V = lon * np.cos(lat * .75), lat; W = np.abs(U); front = z > -.05; bl = np.arctan2(x, -z) * np.cos(lat); v = np.arctan2(y, -z); bl0 = np.arctan2(x, -z)
    S.scales(np.where(z < 0, bl0, lon) * np.cos(lat * .92), lat, .155, .115, .070, LEAF, every, bev=.022, tip=.030, alt=EMER, point=.7)
    # the breast: pale down, a leaf of light in it
    br = np.maximum(W - .52 + .30 * np.maximum(V, 0), np.maximum(V - .10 - .55 * W, -1.25 - V)); S.scales(U, V, .135, .098, .100, CREAM, front & (br < 0), bev=.022, tip=.028, alt=CREAM * [.86, .94, .84], point=.75)
    for i in range(7):  # (feathers framing it, down from the shoulders)
        f = i / 6; u, w_ = turn(W - .60 - .05 * np.sin(f * 3.1) + .10 * f, V - .46 + .16 * i, -1.86 + .10 * f); quill(S, u, w_, .40, .090, -.30, .128 - .002 * i, (NIGHT, EMER * .9, JADE, MINT * .95), mask=front, low=.035)
    g = poly(W, V, [(0, -.05), (.045, -.12), (.105, -.22), (.110, -.32), (.055, -.46), (0, -.58)]); S.put(g - .038, .160, BRONZE, bev=.025, low=.04, mask=front); k = np.clip(-g / .10, 0, 1); c = np.clip(ramp(k, JADE, GLOW, MINT), 0, 255) if tone else 0; S.put(g, .150, c, bev=.02, low=.015, extra=.040 * np.sqrt(np.clip(k, 0, 1)), glow=(c * .55)[(g <= 0) & front] if tone else None, mask=front)
    S.line(np.where(front & (g < -.01), W, 9), w=.007, deep=.010); S.line(np.where(front & (g < -.012), np.abs((V + .30 + W * .9) * 9 % 1 - .5) / 9, 9), w=.005, deep=.006)
    if not opened:
        # the wings drawn round: long flight feathers, two rows of coverts over them, bronze at the shoulder
        jx, jy = .30, .60
        for tier, (m, a0, a1, L0, L1, w, top, cols) in enumerate(((10, 168, 286, 1.78, 1.18, .165, .104, (NIGHT, LEAF, EMER, JADE * .9)), (9, 160, 292, 1.10, .82, .150, .130, (NIGHT, EMER * .9, EMER, JADE)), (7, 150, 300, .62, .52, .140, .156, (LEAF, EMER, JADE, MINT * .92)))):
            for i in range(m): f = i / (m - 1); g_ = np.radians(a0 + (a1 - a0) * f); u, w_ = turn(a - jx, b - jy, g_); quill(S, u - .06, w_, L0 + (L1 - L0) * f, w, .10 * (1 - 1.6 * f), top + .0022 * i, cols, mask=(u > -.1))
        r = np.hypot(a - jx, b - jy); S.put(r - .215, .186, EMER * .9, bev=.05, low=.05); S.put(np.abs(r - .165) - .024, .205, BRONZE, bev=.02, low=.03); S.gem(a - jx, b - jy, .085, .200, GLOW, rim=BRONZE * .7, rimw=.02, power=.6)
        # the tail folded down the back
        for i in (3, -3, 2, -2, 1, -1, 0): u, w_ = turn(-(v - .55), bl, .150 * i); quill(S, u, w_, 1.62 - .10 * abs(i), .150, 0, .160 - .006 * abs(i), (NIGHT, LEAF, EMER, JADE, MINT), mask=(z < .2) & (u > -.1)); e = np.where((z < .2) & (u > 0), np.hypot((u - 1.28 + .10 * abs(i)) / 1.5, w_), 9); S.put(e - .040, .200 - .006 * abs(i), GLOW * .8, bev=.012, low=.012, glow=GLOW * .3)
        S.put(np.where(z < .2, np.hypot(bl, v - .62) - .14, 9), .185, BRONZE, bev=.04, low=.05); S.gem(np.where(z < .2, bl, 9), v - .62, .070, .190, GLOW, rim=BRONZE * .7, rimw=.02, power=.5)
        # talons drawn up under the breast
        for i, c in enumerate((.12, .27, .42)):
            f = np.where(front | (lat < -.9), np.hypot((W - c) / .075, (V + .98 - .05 * i) / .15) * .075 - .075, 9); S.put(f, .150, CREAM * (.80 + .05 * i), bev=.055, low=.06); S.line(np.where(f < -.01, np.abs((V + .98) * 16 % 1 - .5) / 16, 9), w=.005, deep=.008); S.put(np.where(front | (lat < -.9), np.hypot((W - c) / .052, (V + 1.10 - .05 * i) / .060) * .052 - .052, 9), .172, NIGHT * 1.3, bev=.04, low=.04)
        face(S, x, y, z, N, M, lon, lat, p)
    else:
        c = np.hypot(x / 1.05, z - .30); S.put(np.where(y > 0, c - .365, 9), .110, BRONZE, bev=.03, low=.04); S.put(np.where(y > 0, c - .295, 9), .060, NIGHT, bev=.02)
        for cx, cy, r_ in ((-.46, .67, .19), (.24, -.62, .29)): h = np.hypot(a - cx, b - cy); S.put(h - r_ - .050, .118, BRONZE, bev=.03, low=.04); S.put(h - r_, .066, NIGHT, bev=.015)
        h = np.hypot(x, y + .16); S.put(np.where(z < 0, h - .31, 9), .118, BRONZE, bev=.03, low=.04); S.put(np.where(z < 0, h - .25, 9), .066, NIGHT, bev=.02)
        for i in range(7): f = i / 6; u, w_ = turn(a - .16, b - .34, np.radians(200 + 86 * f)); quill(S, u, w_, .74 - .12 * f, .120, .05, .106 + .002 * i, (NIGHT, EMER * .9, EMER, JADE))   # (the flank under the wing)

def face(S, x, y, z, N, M, lon, lat, p):
    """The bowed head: a hooked beak of bronze grey, hard bright eyes, a pale crest swept back over the crown."""
    tone = S.tone; W = np.abs(lon) * np.cos(lat); H = lat - .42; near = z > .05; cz = np.arctan2(-z, y); ax = np.abs(x)
    for i, (o, L, w, y0) in enumerate(((.46, 1.14, .100, -.36), (.31, 1.36, .108, -.46), (.155, 1.56, .112, -.56), (0, 1.70, .115, -.64))): quill(S, np.where(y > .1, cz - y0, -9), (ax - o) if o else x, L, w, .10 if o else 0., .124 + .010 * i, (JADE, MINT, MINT, np.array([240, 255, 246.])), low=.035, lift=.030, glow=.12)
    # cheeks: feathers sweeping down and out
    for i, (u0, h0, g_, L, w, col) in enumerate(((.20, .10, -.30, .46, .085, LEAF), (.18, .00, -.62, .46, .085, EMER), (.14, -.10, -.98, .42, .080, JADE), (.09, -.18, -1.30, .32, .070, MINT))): u, v = turn(W - u0, H - h0, g_); quill(S, u, v, L, w, -.25, .172 + .004 * i, (NIGHT, col * .8, col, col * 1.1), mask=near, low=.04)
    f = poly(W, H, [(0, -.14), (.12, -.12), (.24, -.02), (.33, .10), (.30, .24), (.16, .33), (0, .35)]); S.put(f, .200, EMER * .95, bev=.07, low=.06, mask=near); S.scales(lon * np.cos(lat), H + .3, .075, .055, .190, EMER, near & (f < -.05), bev=.012, tip=.016, alt=JADE)
    # eyes and brow
    S.put(poly(W, H, [(.085, -.055), (.13, .030), (.285, .110), (.290, .030), (.20, -.055)]), .206, NIGHT * .5, bev=.012, low=.02, mask=near); S.put(poly(W, H, [(.112, -.040), (.145, .018), (.268, .083), (.270, .034), (.195, -.036)]), .214, GLOW * .92, bev=.014, low=.012, glow=GLOW * .45, mask=near)
    S.put(poly(W, H, [(.055, .020), (.12, .048), (.31, .140), (.355, .210), (.22, .195), (.10, .130), (.045, .085)]), .240, MINT, bev=.03, low=.04, mask=near)
    # the beak: a pale brow plate, the ridge, the hook
    k = np.clip(1 - (W / .125)**2, 0, 1) * step(.16, -.10, H); S.put(poly(W, H, [(0, .13), (.055, .10), (.110, .0), (.118, -.10), (.085, -.24), (.040, -.36), (0, -.42)]), .206, ramp(step(.0, -.40, H), BEAK * 1.35, BEAK, BEAK * .55) if tone else 0, bev=.045, low=.05, extra=.080 * k, mask=near)
    S.line(np.where(near & (W > .03) & (H < -.05), W - .098 - .06 * (H + .1), 9), w=.009, deep=.022); S.dye(near & (np.hypot((W - .058) / .8, (H - .005) / 1.5) < .016), NIGHT * .4); S.put(poly(W, H, [(0, .30), (.050, .20), (.038, .05), (0, -.02)]), .262, MINT, bev=.025, low=.03, glow=MINT * .12, mask=near)

# ---- the pieces of the open form
HEAD = np.array([0, 1.32, .60])
def head(p, tones=(NIGHT, LEAF, EMER, JADE), crest=((EMER, JADE, MINT * .96, MINT), ((0, .05, .74, .088, .06), (.07, -.10, .70, .084, .22), (.11, -.32, .60, .078, .40), (.13, -.58, .46, .068, .56))), beak=BEAK, eye=GLOW, brow=MINT):
    q = p - HEAD; x, y, z = q.T; m = np.c_[np.abs(x), y, z]; n = len(p); hide = scaly(p, tones[2], .055)
    skull = ellipsoid(q, (0, .01, -.02), (.205, .185, .23)); front = ellipsoid(q, (0, .0, .15), (.135, .125, .13)); top = melt(skull, front, .08)
    u, _ = limb(q * [1.25, 1, 1], [(0, .035, .14), (0, .055, .29), (0, .0, .41), (0, -.125, .435)], (.118, .104, .070, .016)); up = np.maximum(u * .85, -.055 - y - .9 * np.maximum(z - .34, 0) * 1.6); low, _ = limb(q * [1.2, 1, 1], [(0, -.075, .10), (0, -.105, .24), (0, -.115, .335)], (.080, .062, .022)); bc = ramp(step(.18, .44, z), beak * 1.35, beak, beak * .55); bc[np.hypot(m[:, 0] - .062, (y - .062) / .7) + .5 * np.abs(z - .235) < .026] = NIGHT * .3
    eu, ev = turn(z - .105, y - .045, -.42); ey = ellipsoid(np.c_[m[:, 0], ev, eu], (.168, 0, 0), (.040, .032, .064)); sock = ellipsoid(np.c_[m[:, 0], ev, eu], (.152, 0, 0), (.046, .050, .088)); br, t = limb(m, [(.050, .115, .225), (.140, .105, .165), (.195, .155, .03), (.225, .215, -.12)], (.026, .038, .036, .010))
    rows = []
    for o, a, L, w, out in crest[1]:
        for s in ((1, -1) if o else (1,)): rows.append(((o * s, .10 + .06 * (1 - o * 5), -.02 - .02 * o), (out * s, np.cos(a) * .72 + .04, -.74 - .34 * np.sin(-a)), (0, .62, .85), L, w, dict(curl=-.35, th=.014)))
    cr = plumes(q, rows, *crest[0], glow=.18); ch = []
    for i, (h, g, L) in enumerate(((.02, -.10, .30), (-.06, -.45, .32), (-.13, -.85, .28))): ch += [((.150 * s, h, .02), (.42 * s, np.sin(g) * .8, -.72), (s, .1, .3), L, .066, dict(curl=.2)) for s in (1, -1)]
    nk, t = limb(p, [(0, .66, .24), (0, .92, .42), (0, 1.14, .46), (0, 1.30, .52)], (.300, .225, .180, .165)); res = [(top, hide), (up, bc), (np.maximum(low, y + .062), beak * .9), (sock, NIGHT * .5), (ey, eye, .5), (br, brow), cr, plumes(q, ch, tones[0], tones[1], tones[2], tones[3]), (nk, scaly(p, tones[1], .055))]
    for i, (yy, zz, r0, r1, L, m_) in enumerate(((1.24, .50, .150, .245, .22, 11), (1.10, .46, .175, .290, .24, 12), (.95, .39, .205, .350, .26, 13), (.80, .31, .250, .410, .26, 14))): c = p - [0, yy, zz]; b1, b2 = turn(c[:, 2], c[:, 1], -.30); res.append(ruff(np.c_[c[:, 0], b2, b1], .0, r0, r1, L, m_, (tones[1], tones[2], tones[3] if i % 2 else tones[2] * 1.15), phase=.5 * (i % 2)))
    return res

R1 = np.array([.58, .60, -.40])
def birdwing(p, root, arm, prim, sec, tones, lean=.30, armour=BRONZE, gem=GLOW, cov=1.):
    """A wing of real feathers: flight feathers off its hand and forearm, two rows of coverts over them on both sides."""
    A = [root + np.array([x, y, -lean * x + z]) for x, y, z in arm]; n = np.array([lean, 0, 1.]); L = curve(A, 8); at = lambda f: L[int(round(f * (len(L) - 1)))]; way = lambda g: np.array([np.cos(g), np.sin(g), -lean * np.cos(g)]); res = []; P1 = []
    for i, (f, g, l, w) in enumerate(prim + sec): P1.append((at(f) - unit(n) * .0055 * i, way(np.radians(g)), n, l, w, dict(curl=-.05, bend=-.10 if i < len(prim) else -.05)))
    res.append(plumes(p, P1, tones[0], tones[1], tones[2], tones[3])); al = prim + sec
    for k, (sc, cols, off) in enumerate(((.56, (tones[0], tones[2], tones[3]), .020), (.33, (tones[2], tones[3], tones[4]), .036))):
        rows = []
        for i in range(len(al) - 1):
            f, g, l, w = (np.array(al[i]) + np.array(al[i + 1])) / 2 if k == 0 else np.array(al[i]); rows += [(at(f) + unit(n) * (s * off - .0045 * i * (s < 0) - .0055 * i * (s > 0)), way(np.radians(g)), n, l * sc * cov, w * .95, dict(cup=.30 * s)) for s in (1, -1)]
        res.append(plumes(p, rows, *cols))
    d, t = chain(p, L, thick(len(L), .100, .082, .070, .058)); res.append((d, scaly(p, tones[2], .06))); j = at(.58); res += [(np.maximum(np.linalg.norm(p - j, axis=1) - .115, -9), armour), (np.linalg.norm(p - j - unit(n) * .085, axis=1) - .062, gem, .5), (np.linalg.norm(p - j + unit(n) * .085, axis=1) - .062, gem, .5), (sphere(p, root, .200), scaly(p, tones[1], .06))]
    e = L[-1]; res.append((np.linalg.norm(p - e, axis=1) - .078, armour)); return res
PRIM = [(1., 74, .92, .110), (1., 58, 1.08, .118), (1., 42, 1.16, .122), (.98, 26, 1.16, .122), (.94, 10, 1.10, .122), (.88, -6, 1.02, .120)]; SEC = [(.80, -22, .94, .120), (.70, -36, .88, .118), (.60, -48, .82, .116), (.48, -60, .76, .112), (.36, -72, .68, .106), (.24, -84, .58, .100)]
def wing(p): return birdwing(p, R1, [(0, 0, 0), (.34, .40, 0), (.70, .62, 0), (.98, .92, 0)], PRIM, SEC, (NIGHT, LEAF, EMER, JADE, MINT))
FOOT = np.array([.56, -1.26, .20])
def leg(p):
    """An eagle's leg: a full feathered thigh, a scaled shank with a bronze ring, long banded toes gripping the ground."""
    skin = np.array([206, 164, 82.]); q = p - FOOT; res = [(ellipsoid(p, (.55, -.52, .20), (.300, .350, .315)), scaly(p, LEAF, .06))]
    for i, (yy, r0, r1, L, n) in enumerate(((-.44, .290, .325, .25, 14), (-.60, .260, .305, .25, 12), (-.75, .190, .245, .22, 10), (-.88, .115, .165, .17, 9))): res.append(ruff(p - [.553 + .003 * i, yy, .20 + .004 * i], 0, r0, r1, L, n, (LEAF, EMER, JADE), phase=.5 * (i % 2)))
    c = scaly(p, skin, .042); sh, t = limb(p, [(.56, -.80, .20), (.56, -1.0, .17), FOOT + [0, .10, 0]], (.110, .088, .096)); c1 = np.array(c); c1[(np.abs((p[:, 1] * 15) % 1 - .5) < .09) & (p[:, 2] > .19)] *= .55; res.append((sh, c1)); r = np.hypot(p[:, 0] - .56, p[:, 2] - .175); res.append((np.maximum(np.abs(r - .100) - .018, np.abs(p[:, 1] + 1.045) - .022) - .004, BRONZE))
    for a, L, r in ((.16, .33, 1.), (.82, .28, .94), (-.50, .28, .94), (np.pi + .16, .20, .95)):
        o = np.array([np.sin(a), 0, np.cos(a)]); tip = FOOT + o * L + [0, .058, 0]; d, t = limb(p, [FOOT + [0, .100, 0], FOOT + o * L * .52 + [0, .118, 0], tip], (.082 * r, .066 * r, .060 * r), 6); k = np.abs((t * 6) % 1 - .5); d = d + .007 * (1 - step(.02, .14, k)); tc = np.array(c); tc[(k < .07) & (p[:, 1] > FOOT[1] + .07)] *= .55; res.append((d, tc)); res.append(horn(p, [tip - o * .02 + [0, .01, 0], tip + o * .075 + [0, .034, 0], tip + o * .145 + [0, -.022, 0]], (.055, .045, .026), NIGHT * 1.5, 0))
    return [(np.maximum(s_[0], -q[:, 1]),) + tuple(s_[1:]) for s_ in res]
RT = np.array([0, -.20, -.80])
def tail(p):
    k0 = unit(np.array([0, .58, -1.])); up = np.array([0, 1., .58]); rows = lambda angs, L, w, off, c: [(RT + up * (off - .008 * abs(i)) + [.05 * i, 0, 0], unit(k0 * np.cos(g) + np.array([np.sin(g), 0, 0])), up, l, w, dict(curl=c)) for i, g, l in zip(np.arange(len(angs)) - len(angs) // 2, angs, L)]
    A = np.radians([-54, -40, -27, -13, 0, 13, 27, 40, 54]); long_ = rows(A, 1.24 - .28 * np.abs(A), .150, 0, .10); res = [plumes(p, long_, NIGHT, NIGHT, LEAF, EMER, JADE)]
    for s in (1, -1): res.append(plumes(p, rows(A[1:-1] * .9, .66 - .15 * np.abs(A[1:-1]), .125, .028 * s, .12), NIGHT, LEAF, EMER, JADE * .95))
    for o, k, _, l, *_ in long_: e = o + k * l * .80 + up * .10 * (l * .8)**2; w = p - e; h = w @ unit(up); res.append((np.maximum(np.linalg.norm(w - h[:, None] * unit(up), axis=1) - .050, np.abs(h) - .024) * .9, GLOW * .85, .35))
    st, t = limb(p, [(0, -.14, -.60), RT + [0, .01, -.10], RT + [0, 0, -.30]], (.235, .215, .080)); return res + [(st, scaly(p, EMER, .06))]

def closed_parts(faces=60000): return [body('body', lambda S, *n: plates(S, *n, False), R0, faces, node='all', col=NIGHT, rim=BRONZE)]
def open_parts(faces=38000):
    return [body('body', lambda S, *n: plates(S, *n, True), R0, faces, node='body', col=NIGHT, rim=BRONZE), P('head', head, (-.54, .30, -.52), (.54, 2.12, 1.10), .010, 17000, 'head'),
        P('wing_l', wing, (.36, -.06, -1.30), (2.86, 2.72, -.12), .0125, 15000, 'wing_l'), P('wing_r', mirror(wing), (-2.86, -.06, -1.30), (-.36, 2.72, -.12), .0125, 15000, 'wing_r'),
        P('leg_l', leg, (.12, -1.29, -.40), (1.02, -.08, .84), .011, 8000, 'leg_l'), P('leg_r', mirror(leg), (-1.02, -1.29, -.40), (-.12, -.08, .84), .011, 8000, 'leg_r'), P('tail', tail, (-1.12, -.62, -2.16), (1.12, 1.10, -.36), .012, 10000, 'tail')]
F = np.array([-1, 1, 1])
MOVES = dict(head=dict(at=HEAD, fold=HEAD - [0, .74, .42]), wing_l=dict(at=R1, fold=(.36, .36, -.28), turn=(1, 1.25)), wing_r=dict(at=R1 * F, fold=(-.36, .36, -.28), turn=(1, -1.25)), leg_l=dict(at=(.50, -.56, .10), fold=(.24, -.06, .0)), leg_r=dict(at=(-.50, -.56, .10), fold=(-.24, -.06, .0)), tail=dict(at=RT, fold=(0, .10, .56)))
LIFT = 1.26 - .944
if __name__ == '__main__': run(closed_parts, open_parts, MOVES, LIFT, metal=.06, rough=.5)
