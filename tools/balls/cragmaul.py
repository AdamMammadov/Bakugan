"""
Cragmaul's ball, the game's own design after the owner's own pictures. Closed: a shell of sand-coloured rock over a dark
body, amber crystals along its crown, the horned head drawn into its ring in front. Open: it stands on four thick legs,
the head comes out under its bone shield, the two halves of the shell swing up off a bed of crystals, the maul swings
out behind.
"""
from beast import *

SAND, HIDE, DARK = np.array([204, 170, 122.]), np.array([84, 60, 46.]), np.array([52, 38, 32.])
RUST, BONE, STONE = np.array([134, 78, 50.]), np.array([232, 226, 212.]), np.array([134, 132, 126.])
AMB, HONEY = np.array([236, 128, 18.]), np.array([255, 208, 96.])
R0 = .90
def rock(p, col=SAND, size=.17, seed=41, deep=.42):
    """Weathered rock: uneven colour, thin dark cracks."""
    if PLAIN[0]: return np.zeros((len(p), 3))
    d, i = grain(size, seed).at(p); h = np.sin(i * 12.9898) * 43758.5453; h = h - np.floor(h); k = (1 - step(.002, .009, d)) * step(-.3, .2, bumps(p, 4)); return np.asarray(col, float) * (.90 + .12 * h + .07 * bumps(p, 14))[:, None] * (1 - deep * k)[:, None]
CROWN = [((x, 1.0, z), r, h) for x, z, r, h in ((0, .10, .105, .12), (0, -.34, .125, .16), (.40, -.12, .100, .12), (.44, -.62, .115, .14))] + [((0, .72, -.80), .125, .15), ((.46, .52, -.80), .105, .12), ((0, .26, -1.0), .100, .11), ((.92, .55, -.34), .095, .11), ((.82, .40, -.64), .080, .09)]

def plates(S, x, y, z, opened, parted=False):
    n = len(x); N = np.c_[x, y, z]; p = N * R0; ax = np.abs(x); M = np.c_[ax, y, z]; lon = np.arctan2(x, z); lat = np.arcsin(np.clip(y, -1, 1)); tone = S.tone; every = np.ones(n, bool)
    rho = np.arccos(np.clip(ax, -1, 1)); q = np.maximum(np.hypot(y, z), 1e-6); a, b = rho * z / q, rho * y / q; bl = np.arctan2(x, -z) * np.cos(lat); bw = np.abs(bl)
    # the dark hide below
    S.rocks(p, grain(.125, 42), .056, HIDE, every, bev=.03, low=.022, rough=.008, gap=.006)
    if not opened: shell(S, x, y, z, N, p, M, lon, lat, a, b, bw, parted)
    else:
        # the bed of crystals under the shell: dark rock, amber showing through it
        S.rocks(p, grain(.21, 44), .058, DARK, lat > .02, bev=.04, low=.035, rough=.010, seam=AMB, power=.6, gap=.016)
    # a rust-red belt round the middle with a line of light in it
    S.put(np.abs(lat - .045) - .062, .104, RUST, bev=.03, low=.04); S.vein(lat - .045, .014, AMB, power=.6, deep=.016); S.line(np.sin(lon * 14) * np.cos(lat) / 14, w=.007, deep=.012, mask=np.abs(lat - .045) < .055)
    # belly plate
    U, V = lon * np.cos(lat * .75), lat; W = np.abs(U)
    for i in range(4): c = -.52 - .165 * i; w = .40 - .045 * i; f = V - c + .06 * (U / .3)**2; S.put(np.maximum(np.abs(f) - .080, W - w), .092 + .002 * i, rock(p, SAND * (.96 - .05 * i)) if tone else 0, bev=.04, low=.04, mask=(z > -.05) | (lat < -1))
    if not opened:
        # legs drawn in: the front one's foot with blunt pale nails, the hind one's knee
        for cx, cy, s in ((.68, -.42, 1.), (-.62, -.46, .96)):
            d = poly((a - cx) / s, (b - cy) / s, [(-.25, .24), (.14, .28), (.30, .12), (.28, -.16), (.10, -.34), (-.20, -.30), (-.32, -.05)]) * s; S.put(d - .035, .086, RUST * .85, bev=.03, low=.03); S.put(d, .118, HIDE * 1.15, bev=.10, low=.075); e, i = grain(.085, 43).at(p); S.line(e, w=.006, deep=.008, mask=d < -.03)
            for i in range(3): u, v = turn(a - cx + .02, b - cy + .16, -.25 + .25 * i); S.put(box2(u - .02 - .02 * i, v + .10 - .012 * i, .040, .075, .036), .150, BONE * .96, bev=.035, low=.04, mask=np.abs(a - cx + .11 - .13 * i) < .07)
        # the round amber stone on each side
        cx, cy = .03, -.34; r = np.hypot(a - cx, b - cy); t = np.arctan2(b - cy, a - cx); S.put(r - .330, .120, rock(p) if tone else 0, bev=.045, low=.05); S.put(r - .238, .138, RUST, bev=.02, low=.025)
        for k in range(10): u, v = turn(a - cx, b - cy, k * np.pi / 5 + .1); S.line(np.where(u > 0, v, 9), mask=(r > .245) & (r < .33))
        k = np.floor(np.mod(t / (2 * np.pi) * 8 + .2, 8)); f = np.max([(a - cx) * np.cos(i * np.pi / 4 + .32) + (b - cy) * np.sin(i * np.pi / 4 + .32) for i in range(8)], 0)
        if tone: c = np.clip(ramp(f / .19, HONEY, AMB * 1.1, AMB * .8) * (.80 + .36 * np.abs(np.sin(k * 2.1)))[:, None], 0, 255)
        S.put(f - .190, .140, c if tone else 0, bev=.004, low=.004, extra=.050 * np.clip((.19 - f) / .10, 0, 1), glow=(c * .42)[f <= .190] if tone else None)
        # behind: grey stones set along the belt, crystals under them
        for i, (u, v, r) in enumerate(((0, -.17, .115), (.27, -.20, .098), (.50, -.17, .085), (.15, -.42, .10), (.42, -.44, .09))): d = np.hypot((bw - u) / 1.06, lat - v) - r; S.put(np.where(z < 0, d, 9), .112 + .006 * (i % 3), rock(p, STONE * (1.05 - .05 * i)) if tone else 0, bev=.06, low=.055)
        for u, v, r in ((0, -.68, .085), (.36, -.72, .078), (.70, -.52, .070)): at = [np.sin(u / np.cos(v)) * np.cos(v), np.sin(v), -np.cos(u / np.cos(v)) * np.cos(v)]; S.crystal(M, at, r, .10, .080, AMB, HONEY)
        face(S, x, y, z, N, M, lon, lat, p)
    else:
        S.put(np.where(z > 0, np.hypot(x / 1.12, y + .04) - .435, 9), .122, RUST, bev=.035, low=.05); S.put(np.where(z > 0, np.hypot(x / 1.12, y + .04) - .365, 9), .060, DARK * .8, bev=.02)
        for cx, cy in ((.62, -.52), (-.62, -.52)): h = np.hypot(a - cx, b - cy); S.put(h - .325, .106, rock(p) if tone else 0, bev=.04, low=.04); S.put(h - .255, .064, DARK * .8, bev=.02)
        S.put(np.where(z < 0, np.hypot(x, y + .22) - .27, 9), .112, RUST, bev=.03, low=.04); S.put(np.where(z < 0, np.hypot(x, y + .22) - .205, 9), .066, DARK * .8, bev=.02)

def shell(S, x, y, z, N, p, M, lon, lat, a, b, bw, parted):
    """The shell: great sand-coloured plates fitted together, cracked, crystals growing out of them."""
    grown = [c for c in CROWN if c[0][0] or not parted]; tone = S.tone; up = lat > .045; ax = np.abs(x); cz = np.arctan2(-z, y); S.rocks(p * [1, 1, 1], grain(.40, 47), .108, rock(p) if tone else 0, up, bev=.045, low=.05, rough=.010, gap=.011)
    e, i = grain(.17, 41).at(p); S.line(e / (step(-.3, .2, bumps(p, 4)) + .02), w=.006, deep=.008, mask=up)
    S.line(x, w=.014, deep=.03, mask=up); S.put(np.maximum(np.abs(np.hypot(a + .12, b - .34) - .50) - .030, .045 - lat), .124, rock(p, SAND * .92) if tone else 0, bev=.028, low=.03)
    for at, r, h in grown: S.put(np.arccos(np.clip(M @ (np.array(at) / np.linalg.norm(at)), -1, 1)) - r * 1.35, .118, RUST * .9, bev=.02, low=.03, mask=up)
    for i, (at, r, h) in enumerate(grown): S.crystal(M, at, r, h, .122, AMB, HONEY, spin=i * .7)
    for pts in ([(.67, .45, .55), (.74, .53, .36), (.77, .60, .12)],): d, t = rope(M, pts); S.tube(np.where(t < .995, d, 9), .070 * (1 - .9 * t**1.3), .120, BONE if tone else 0, high=1.5)

def face(S, x, y, z, N, M, lon, lat, p):
    """The head in its ring, chin down: a sand-coloured helmet with a great nose horn, dark cheeks, amber eyes."""
    tone = S.tone; W = np.abs(lon) * np.cos(lat); U = lon * np.cos(lat); H = lat - .12; near = z > .1; r = np.hypot(U / 1.02, H)
    S.put(np.where(near, r - .500, 9), .134, RUST, bev=.04, low=.06); S.line(np.where(near, r - .462, 9)); S.put(np.where(near, r - .430, 9), .058, DARK * .8, bev=.02)
    # jaw and cheeks
    f = poly(W, H, [(0, -.40), (.17, -.38), (.30, -.24), (.37, -.02), (.30, .10), (0, .10)]); S.put(f, .100, HIDE * .92, bev=.09, low=.05, mask=near); e, i = grain(.075, 43).at(p); S.line(e, w=.005, deep=.006, mask=near & (f < -.02))
    S.put(poly(W, H, [(0, -.30), (.10, -.30), (.20, -.22), (.24, -.12), (.12, -.17), (0, -.18)]), .112, DARK * .7, bev=.01, low=.01, mask=near)
    for u, h, s in ((.055, -.225, .9), (.135, -.205, 1.1), (.205, -.150, .9)): S.put(np.hypot((W - u) / (.026 * s), (H - h) / (.050 * s)) * .03 - .03, .130, BONE, bev=.02, low=.025, mask=near)
    # helmet
    c = poly(W, H, [(0, -.16), (.10, -.15), (.18, -.08), (.23, .0), (.38, .04), (.42, .16), (.36, .30), (.20, .40), (0, .42)]); mz = np.clip(1 - (W / .20)**2, 0, 1) * step(.30, -.10, H); S.put(c, .150, rock(p) if tone else 0, bev=.07, low=.07, extra=.050 * mz, mask=near); m = near & (c < -.02); e, i = grain(.15, 41).at(p); S.line(e, w=.005, deep=.008, mask=m)
    S.line(W - .15 - .3 * np.maximum(H - .05, 0), w=.008, deep=.014, mask=m & (H > .02)); S.dye(near & (np.hypot(W - .075, H + .105) < .020), DARK * .6)
    # eyes
    S.put(poly(W, H, [(.155, -.030), (.20, .025), (.325, .055), (.330, -.005), (.25, -.060), (.18, -.065)]), .172, DARK * .6, bev=.012, low=.02, mask=near); S.put(poly(W, H, [(.180, -.030), (.215, .008), (.305, .034), (.308, .004), (.245, -.040), (.195, -.045)]), .180, HONEY, bev=.012, low=.01, glow=AMB * .9, mask=near)
    S.put(poly(W, H, [(.13, .015), (.20, .050), (.36, .085), (.40, .14), (.26, .15), (.14, .085)]), .200, rock(p, SAND * 1.05) if tone else 0, bev=.03, low=.04, mask=near)
    # horns: one tall on the nose, a pair over the brow, a small one behind each eye
    for i, (u, h, r0, hh) in enumerate(((0, .02, .085, .185), (.125, .22, .062, .150), (.30, .20, .050, .110), (0, .235, .050, .085))):
        d = np.hypot(W - u, (H - h)) ; k = np.clip(1 - d / r0, 0, 1); S.put(d - r0 * 1.22, .200, RUST * .9, bev=.02, low=.03, mask=near); S.put(d - r0, .190, (BONE * (.72 + .30 * k)[:, None]) if tone else 0, bev=.004, low=.006, extra=hh * k**.80, mask=near)

# ---- the pieces of the open form
HEAD = np.array([0, .10, 1.16])
def head(p):
    q = p - HEAD; x, y, z = q.T; m = np.c_[np.abs(x), y, z]; n = len(p); hide = scaly(p, HIDE, .07, 43); r_ = rock(p)
    skull = ellipsoid(q, (0, .03, -.02), (.265, .215, .27)); snout = ellipsoid(q, (0, -.05, .24), (.185, .135, .22)); top = melt(skull, snout, .10); u, w = turn(z + .02, y + .11, -.18); jaw = ellipsoid(np.c_[x, w, u], (0, -.050, .16), (.165, .065, .25)); mouth = ellipsoid(q, (0, -.13, .17), (.140, .065, .19))
    helm = np.maximum(melt(ellipsoid(q, (0, .05, -.01), (.285, .230, .285)), ellipsoid(q, (0, -.02, .23), (.170, .140, .235)), .10), .055 - .35 * np.clip(z - .10, 0, .3) + .10 * (np.abs(x) > .2) - y); g = np.minimum(np.abs(np.abs(x) - .15 - .2 * np.maximum(y - .1, 0)), 9) < .007; hc = np.array(r_); hc[g & (z < .25)] *= .5; hc[np.hypot(m[:, 0] - .075, y - .035) + .5 * (z < .38) < .020] = DARK * .5
    eu, ev = turn(z - .175, y - .040, -.30); eye = ellipsoid(np.c_[m[:, 0], ev, eu], (.222, 0, 0), (.050, .036, .070)); sock = ellipsoid(np.c_[m[:, 0], ev, eu], (.205, 0, 0), (.055, .052, .092)); brow, _ = limb(m, [(.120, .110, .290), (.215, .130, .200), (.275, .135, .06), (.300, .16, -.10)], (.032, .044, .046, .03))
    teeth = np.full(n, 9.)
    for xx, zz, s in ((.150, .20, 1.), (.128, .30, 1.15), (.070, .375, .9)): teeth = np.minimum(teeth, ellipsoid(m, (xx, -.125, zz), (.026 * s, .050 * s, .026 * s)))
    hs = [horn(q, [(0, .06, .36), (0, .19, .41), (0, .36, .38), (0, .50, .28)], (.082, .068, .042, .010), BONE, 6), horn(m, [(.125, .19, .12), (.17, .36, .17), (.22, .55, .12), (.24, .70, .0)], (.070, .058, .036, .010), BONE, 6), horn(m, [(.265, .02, .0), (.38, .0, .10), (.47, .05, .22)], (.056, .042, .012), BONE, 5), horn(q, [(0, .235, .10), (0, .33, .12), (0, .42, .06)], (.048, .034, .010), BONE, 4)]
    # the bone shield behind the head, its edge set with stubby spikes
    s = q - [0, .16, -.20]; s = np.c_[s[:, 0], *turn(s[:, 1], s[:, 2], -.42)]; R = np.hypot(s[:, 0] / 1.05, s[:, 1]); t = np.arctan2(s[:, 1], s[:, 0]); R0_ = .455 + .030 * np.abs(np.sin(t * 5)); w = s[:, 2] - .30 * R**2; sd = np.maximum(slab(np.maximum(R - R0_, -.16 - s[:, 1]), w, .040, .02), -9) * .85; sc = np.array(rock(p, SAND * .96)); ed = R > R0_ - .055; sc[ed] = np.array(rock(p, RUST))[ed]; rad = np.abs(np.sin(t * 5 + np.pi / 2)) * R < .010; sc[rad & ~ed & (R > .2)] *= .55
    sp = np.full(n, 9.)
    for k in np.linspace(.12, np.pi - .12, 7): o = np.array([1.05 * .47 * np.cos(k), .47 * np.sin(k), .30 * .47**2]); e = np.array([1.05 * .62 * np.cos(k), .62 * np.sin(k), .30 * .62**2 + .02]); d, _ = limb(s, [o, (o + e) / 2, e], (.050, .036, .012), 4); sp = np.minimum(sp, d)
    nk, t = limb(p, [(0, .02, .66), (0, .06, .90), (0, .10, 1.06)], (.330, .265, .220)); return [(top, hide), (jaw, hide * .9), (mouth, np.array([70, 26, 20.])), (teeth, BONE), (sock, DARK * .7), (eye, HONEY, .85), (helm, hc), (brow, np.array(rock(p, SAND * 1.05)))] + hs + [(sd, sc), (sp, BONE), (nk, scaly(p, HIDE, .07, 43))]

HINGE = np.array([.90, .10, -.06]); LEAN = -.92
def back_(p, s=1):
    """From the raised half of the shell back to where it lies on the closed ball."""
    q = p * [s, 1, 1] - HINGE; u, v = turn(q[:, 0], q[:, 1], LEAN); return (np.c_[u, v, q[:, 2]] + HINGE) * [s, 1, 1]
def half(s):
    def region(q): return np.maximum.reduce([.016 - s * q[:, 0], .115 - q[:, 1], q[:, 2] - .68 - .10 * np.maximum(q[:, 1] - .3, 0), -.98 - q[:, 2]])
    return region
def bed(p):
    """What the shell hides: a ridge of crystals on the dark body."""
    res = []
    for i, (x, y, z, r, L, lx, lz) in enumerate(((0, .82, .20, .130, .44, 0, .10), (0, .88, -.12, .160, .62, 0, -.10), (0, .78, -.44, .140, .52, 0, -.45), (.24, .78, .06, .115, .40, .40, .05), (.27, .76, -.28, .125, .46, .45, -.30), (-.24, .78, .02, .115, .38, -.42, .10), (-.27, .76, -.24, .125, .48, -.45, -.25), (.47, .64, -.08, .090, .28, .8, 0), (-.47, .64, -.10, .090, .28, -.8, 0), (0, .60, -.68, .110, .34, 0, -1.0))): res.append(shard(p, (x, y, z), (lx, 1, lz), r, L, AMB, HONEY, 6, i * .5))
    return res
def leg(front):
    s = 1 if front else -1; foot = np.array([.66, -1.24, .60 * s])
    def f(p):
        q = p - foot; u, w = turn(q[:, 2] * s, q[:, 0], .22); f_ = np.c_[w, q[:, 1], u * s] if front else np.c_[q[:, 0], q[:, 1], q[:, 2]]; hide = scaly(p, HIDE, .075, 43); r = np.hypot(q[:, 0], q[:, 2]); y = q[:, 1]
        th = ellipsoid(p, (.58, -.52, .50 * s), (.285, .310, .285)); sh = limb(p, [(.62, -.62, .55 * s), (.66, -.90, .59 * s), foot + [0, .14, 0]], (.225, .200, .205))[0]; guard = np.maximum(ellipsoid(p, (.64, -.70, .56 * s), (.275, .200, .275)), -.76 - p[:, 1] + .06 * np.sin(np.arctan2(p[:, 2] - .56 * s, p[:, 0] - .64) * 6)); band = np.maximum(r - .236, np.abs(y - .19) - .035) - .006
        res = [(th, hide), (np.maximum(sh, -y), hide), (guard, rock(p)), (band, RUST)] + stump(f_ if front else np.c_[turn(q[:, 2], q[:, 0], .10)[1], q[:, 1], turn(q[:, 2], q[:, 0], .10)[0]], scaly(p, HIDE, .06, 43), BONE)
        for i, (dx, dz, rr, L) in enumerate(((.20, .06, .075, .24), (.17, -.10, .055, .17), (.14, .18, .055, .16))): res.append(shard(p, (.64 + dx * .75, -.66, .56 * s + dz * s), (dx * 4, .55, dz * 2 * s), rr, L, AMB, HONEY, 6, i))
        return res
    return f
TAIL = [(0, -.20, -.80), (0, -.40, -1.14), (0, -.62, -1.46), (0, -.62, -1.80), (0, -.48, -2.02)]
def tail(p):
    c = curve(TAIL, 9); d, t = chain(p, c, thick(len(c), .240, .205, .165, .130, .115)); hide = scaly(p, HIDE, .07, 43); res = [(d, hide)]; T = np.gradient(c, axis=0); n = len(p)
    for k in (.16, .34, .52, .70): j = int(k * (len(c) - 1)); f = unit(T[j]); s = (p - c[j]) @ f; rr = np.linalg.norm(p - c[j] - s[:, None] * f, axis=1); r0 = np.interp(k, [0, .25, .5, .75, 1], [.240, .205, .165, .130, .115]); res.append((np.maximum(np.maximum(rr - r0 - .045 - .10 * s, np.abs(s) - .070), -.05 - (p[:, 1] - c[j][1])) - .006, rock(p)))
    e = np.array([0, -.40, -2.16]); g, i = grain(.20, 47).at(p); res.append(((np.linalg.norm(p - e, axis=1) - .215 - .022 * step(0, .035, g)) * .85, rock(p, SAND * .95)))
    for i, u in enumerate(((0, 1, -.1), (.8, .62, 0), (-.8, .62, 0), (1, -.10, -.2), (-1, -.10, -.2), (0, .5, -1), (.62, .10, -.85), (-.62, .10, -.85), (0, -.35, -1), (.55, -.75, -.2), (-.55, -.75, -.2))): u = unit(np.array(u, float)); res.append(shard(p, e + u * .15, u, .078, .27 if i % 3 else .32, AMB, HONEY, 6, i * .6))
    return res

def ball(faces, node, parted=False): return body('body', lambda S, *n: plates(S, *n, False, parted), R0, faces, node=node, col=DARK * .5, rim=RUST)
def closed_parts(faces=60000): return [ball(faces, 'all')]
def open_parts(faces=38000):
    whole = ball(9, '', True); rim = (.034, .122, RUST); out = [body('body', lambda S, *n: plates(S, *n, True), R0, faces, node='body', col=DARK * .5, rim=RUST), P('bed', bed, (-.92, .40, -1.12), (.92, 1.56, .52), .012, 3500, 'body'), P('head', head, (-.76, -.42, .30), (.76, 1.04, 1.76), .011, 14000, 'head')]
    out += [peel('shell_l', whole, half(1), lambda p: back_(p, 1), (.02, -.06, -1.16), (2.02, 1.72, .78), 11000, 'shell_l', DARK * 1.1, rim=rim), peel('shell_r', whole, half(-1), lambda p: back_(p, -1), (-2.02, -.06, -1.16), (-.02, 1.72, .78), 11000, 'shell_r', DARK * 1.1, rim=rim)]
    for nm, fr in (('f', True), ('b', False)): z = (.08, 1.12) if fr else (-1.02, -.02); f = leg(fr); out += [P(f'leg_{nm}l', f, (.24, -1.27, z[0]), (1.16, -.14, z[1]), .012, 5000, f'leg_{nm}l'), P(f'leg_{nm}r', mirror(f), (-1.16, -1.27, z[0]), (-.24, -.14, z[1]), .012, 5000, f'leg_{nm}r')]
    return out + [P('tail', tail, (-.58, -1.0, -2.72), (.58, .16, -.50), .012, 9000, 'tail')]
F = np.array([-1, 1, 1])
MOVES = dict(head=dict(at=HEAD, fold=HEAD - [0, .02, .62]), shell_l=dict(at=HINGE, fold=HINGE, turn=(2, -LEAN)), shell_r=dict(at=HINGE * F, fold=HINGE * F, turn=(2, LEAN)), tail=dict(at=(0, -.2, -.8), fold=(0, .10, .50)),
    **{f'leg_{k}{s}': dict(at=(sx * .58, -.52, sz * .50), fold=(sx * .30, -.06, sz * .28)) for k, sz in (('f', 1), ('b', -1)) for s, sx in (('l', 1), ('r', -1))})
LIFT = 1.24 - .944
if __name__ == '__main__': run(closed_parts, open_parts, MOVES, LIFT, metal=.04, rough=.62)
