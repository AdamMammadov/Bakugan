"""
Scarion's ball, the game's own design after the owner's own pictures. Closed: a scarab of pearl and gold rolled up, its
wing cases shut over its back, its great horns bent round its face, its legs drawn in. Open: it stands on six legs, the
wing cases swing off its back, wings of light unfold from under them and its twin horns rise.
"""
from beast import *
from kit import STONE
STONE[0] = .20

PEARL, SHADE, GOLD, DEEP = np.array([238, 233, 222.]), np.array([206, 200, 188.]), np.array([218, 166, 58.]), np.array([146, 102, 34.])
UMBER, NIGHT, CYAN, SUN = np.array([72, 50, 38.]), np.array([34, 24, 20.]), np.array([112, 232, 255.]), np.array([255, 214, 110.])
R0 = .90
def side(a, b): r = max(np.hypot(a, b), 1e-6); return (np.cos(r), b / r * np.sin(r), a / r * np.sin(r))
def at_(lon, lat): return (np.sin(lon) * np.cos(lat), np.sin(lat), np.cos(lon) * np.cos(lat))
CASE = [(-.30, -.3), (-.30, .52), (-.06, .90), (.55, 1.10), (1.35, 1.02), (1.95, .72), (2.30, .30), (2.40, -.3)]  # a wing case: back over the top, and out to its side
def over(N): return np.arctan2(-N[:, 2], N[:, 1]), np.arcsin(np.clip(np.abs(N[:, 0]), 0, 1))
def pearl(p, col=PEARL):
    """Polished shell: a slow shimmer, no grain."""
    if PLAIN[0]: return np.zeros((len(p), 3))
    k = bumps(p, 5)[:, None]; return np.clip(np.asarray(col, float) * (1 + .035 * k) + np.array([-3, 0, 6.]) * k, 0, 255)

def plates(S, x, y, z, opened, parted=False):
    n = len(x); N = np.c_[x, y, z]; p = N * R0; ax = np.abs(x); M = np.c_[ax, y, z]; lon = np.arctan2(x, z); lat = np.arcsin(np.clip(y, -1, 1)); tone = S.tone; every = np.ones(n, bool); hue = lambda c: pearl(p, c) if tone else 0
    rho = np.arccos(np.clip(ax, -1, 1)); q = np.maximum(np.hypot(y, z), 1e-6); a, b = rho * z / q, rho * y / q; U, V = lon * np.cos(lat * .75), lat; W = np.abs(U); front = z > -.05; cz, sx = over(N)
    f = poly(cz, sx, CASE)
    # the hard dark body: rings of plate, finely pitted like a real beetle's
    S.put(np.full(n, -1.), .062, UMBER * (.92 + .12 * bumps(p, 6))[:, None] if tone else 0); S.line(np.abs((cz + .4) / .27 % 1 - .5) * .27 - .135, w=.012, deep=.026); S.line(np.where(np.abs((cz + .4) / .27 % 1 - .5) < .42, np.abs((sx + .1) / .34 % 1 - .5) * .34 - .17, 9), w=.007, deep=.012); k = grain(.036, 64).dots(p, .015); S.h = S.h - .007 * k
    if tone: S.c = S.c * (1 - .35 * k)[:, None]
    # belly bands, pearl edged with gold
    for i in range(5): c = -.50 - .165 * i; w = .52 - .055 * i; g = V - c + .05 * (U / .3)**2; S.put(np.maximum(np.abs(g) - .078, W - w), .104, GOLD * .95, bev=.03, low=.04, mask=front | (lat < -1)); S.put(np.maximum(np.abs(g) - .052, W - w + .045), .124, hue(PEARL), bev=.035, low=.03, mask=front | (lat < -1))
    if opened:
        # what the wing cases hide: dark bands with light between them
        S.put(f - .02, .092, GOLD, bev=.03, low=.04)
        for i in range(8): c = -.16 + .325 * i; S.put(np.maximum(f + .05, np.abs(cz - c) - .130), .100, UMBER * 1.25, bev=.05, low=.045); S.put((np.hypot((sx - .30) / (.24 - .02 * abs(i - 3)), (cz - c + .10 * (sx - .30)) / .052) - 1) * .05, .110, GOLD * .82, bev=.03, low=.02); S.vein(np.where(f < -.07, cz - c - .1625, 9), .020, CYAN, deep=.012, power=.7)
        S.put(np.where(z > 0, np.hypot(x / 1.1, y + .04) - .43, 9), .128, GOLD, bev=.035, low=.05); S.put(np.where(z > 0, np.hypot(x / 1.1, y + .04) - .365, 9), .056, NIGHT, bev=.02)
        for c in (.70, .0, -.70): h = np.hypot(a - c, b + .42 + .04 * abs(c)); S.put(h - .245, .118, GOLD, bev=.03, low=.04); S.put(h - .185, .058, NIGHT, bev=.02)
        prono(S, lon, lat, N, M, hue, False); return
    # the wing cases: polished shells split down the middle, edged and inlaid with gold, light in the seam
    S.put(f - .035, .112, GOLD, bev=.03, low=.04); S.put(np.maximum(f, .022 - sx), .152, hue(PEARL), bev=.07, low=.055)
    for i in range(7): S.line(np.where((f < -.07) & (cz > .02 + .05 * i), sx - (.10 + .145 * i) * (1 - .34 * step(.7, 2.3, cz)), 9), w=.010, deep=.013)   # (fine furrows along the shell)
    t = np.clip((cz + .02) / 1.75, 0, 1); S.put(np.maximum(np.abs(sx - .172 * (1 - .34 * step(.7, 2.3, cz))) - .040 * np.sqrt(np.clip(1 - np.abs(2 * t - .62)**2.4, 0, 1)), np.maximum(-.02 - cz, cz - 1.385)), .162, GOLD, bev=.02, low=.024); k = grain(.030, 65).dots(p, .009) * (f < -.03); S.h = S.h - .004 * k
    if not parted: S.vein(np.where((cz > -.28) & (cz < 2.36), x, 9), .016, CYAN, deep=.02, power=.7)
    for c, o, r in ((.10, .86, .085),): h = np.hypot(cz - c, sx - o * .84); S.put(h - r - .028, .172, GOLD, bev=.02, low=.03); S.put(h - r, .176, CYAN, bev=.004, low=.004, extra=.4 * np.sqrt(np.clip(r**2 - h**2, 0, 1)), glow=CYAN * .45)
    if parted: return
    # the sun on its side, its legs drawn in below
    h = np.hypot(a, b + .10); t = np.arctan2(b + .10, a)
    for i, (c, kx, ky, fx, fy) in enumerate(((.40, .80, -.46, .62, -.90), (-.02, .06, -.62, .10, -1.04), (-.44, -.82, -.46, -.56, -.92))):
        d, t_ = rope(M, [side(fx, fy), side(kx, ky)]); S.tube(d, .092, .120, hue(PEARL), high=.7); S.put(np.maximum(d - .096, np.abs(t_ - .30) - .09), .190, GOLD, bev=.03, low=.04, extra=.02); d, t_ = rope(M, [side(kx, ky), side(c, -.12)]); S.tube(d, .104, .132, hue(PEARL), high=.75); S.line(np.where(d < .10, d - .055, 9), w=.007, deep=.012)
        r = np.hypot(a - kx, b - ky); S.put(r - .098, .205, GOLD, bev=.05, low=.06); S.put(r - .050, .212, UMBER, bev=.02, low=.02); r = np.hypot((a - fx) / 1.1, b - fy); S.put(r - .100, .190, UMBER * 1.1, bev=.07, low=.08)
    S.put(h - .215, .190, GOLD, bev=.04, low=.05)
    for k in range(8): u, v = turn(a, b + .10, k * np.pi / 4 + .39); S.put(np.where(u > 0, np.maximum(np.abs(v) - .045 * np.clip((.36 - u) / .16, 0, 1), np.maximum(.17 - u, u - .345)), 9), .200, GOLD * 1.06, bev=.02, low=.03)
    S.put(h - .150, .208, hue(PEARL), bev=.03, low=.03); S.gem(a, b + .10, .085, .220, CYAN, rim=DEEP, rimw=.018, power=.55)
    prono(S, lon, lat, N, M, hue, True); face(S, lon, lat, N, M, hue)

def prono(S, lon, lat, N, M, hue, horns):
    """The shield over the neck: a broad pearl plate with two small eyes and, in the closed ball, the great horns."""
    tone = S.tone; W = np.abs(lon) * np.cos(lat); near = np.cos(lon) > 0; f = poly(W, lat, [(0, .40), (.30, .38), (.50, .26), (.74, .30), (.80, .56), (.62, .86), (.36, 1.10), (0, 1.20)]); S.put(f - .035, .134, GOLD, bev=.03, low=.05, mask=near); S.put(f, .168, hue(PEARL), bev=.07, low=.06, mask=near); S.line(np.where(near & (f < -.03), f + .085, 9), w=.007, deep=.012)
    S.put(np.where(near, np.maximum(W - .050 - .05 * step(.5, 1.1, lat), np.abs(lat - .80) - .33), 9), .186, GOLD, bev=.025, low=.03); g = poly(W, lat, [(.150, .520), (.225, .535), (.400, .660), (.415, .720), (.280, .665), (.175, .600)]); S.put(np.where(near, g - .032, 9), .188, GOLD, bev=.025, low=.035); S.put(np.where(near, g, 9), .184, CYAN * .9, bev=.012, low=.012, glow=CYAN * .30)
    if not horns: return
    d, t = rope(M, [at_(*q) for q in ((.55, .92), (.78, .72), (.92, .36), (.88, -.04), (.66, -.36), (.38, -.54))]); w = .108 * (1 - .66 * t**1.3); c = hue(PEARL)
    if tone: c = np.where(((np.abs(t - .16) < .030) | (np.abs(t - .27) < .018) | (t > .80))[:, None], GOLD, c)
    S.put(d - .150 * (t < .10), .176, GOLD, bev=.04, low=.05, mask=near & (t < .10)); S.tube(np.where(t < .998, d, 9), w, .168, c, high=1.15); S.line(np.where((d < w * .9) & (t > .3) & (t < .78), d - w * .45, 9), w=.006, deep=.008)

def face(S, lon, lat, N, M, hue):
    """The head: a dark mask, a short gold horn, round eyes of light in gold rings, gold jaws."""
    tone = S.tone; W = np.abs(lon) * np.cos(lat); H = lat + .02; near = np.cos(lon) > 0; e = np.hypot(W / 1.12, H * 1.02) - .375; S.put(np.where(near, e - .045, 9), .120, GOLD, bev=.03, low=.05); S.put(np.where(near, e, 9), .128, UMBER * 1.1, bev=.10, low=.06, extra=.045 * np.clip(-e / .3, 0, 1)); S.line(np.where(near & (e < -.02), W - .10 - .5 * np.maximum(-H - .05, 0), 9), w=.007, deep=.014)
    # jaws like a stag beetle's: out, down and in, a tooth on each
    d, t = rope(M, [at_(.17, -.30), at_(.33, -.42), at_(.34, -.62), at_(.14, -.80)]); S.tube(np.where(near, d, 9), .066 * (1 - .78 * t**1.4), .168, (UMBER * 1.6 * (1 - t)[:, None] + GOLD * t[:, None]) if tone else 0, high=1.2); d, t = rope(M, [at_(.33, -.52), at_(.24, -.52), at_(.17, -.48)]); S.tube(np.where(near, d, 9), .034 * (1 - .8 * t), .166, GOLD, high=1.1)
    # feelers folded back under the horns
    d, t = rope(M, [at_(.26, -.18), at_(.46, -.24), at_(.60, -.10), at_(.66, .10)]); S.tube(np.where(near, d, 9), .022 + .020 * (t > .74), .128, GOLD * .85, high=.8)
    # faceted eyes out at the sides, no lids: a net of small cells
    u, v = turn(W - .335, H - .055, .30); r = np.hypot(u / .078, v / .118); S.put(np.where(near, (r - 1.34) * .085, 9), .166, GOLD * .9, bev=.03, low=.04); S.put(np.where(near, (r - 1) * .085, 9), .172, ramp(np.clip(r, 0, 1), CYAN, CYAN * .85, CYAN * .45) if tone else 0, bev=.006, low=.006, glow=CYAN * .26, extra=.055 * np.sqrt(np.clip(1 - r**2, 0, 1))); e, _ = grain(.024, 66).at(N * R0); S.line(np.where(near & (r < .98), e, 9), w=.0045, deep=.005)
    # the head shield: broad above, narrowing to a flared lip, a ridge along each side running up over the eye
    f = poly(W, H, [(0, .34), (.20, .33), (.27, .22), (.235, .05), (.175, -.12), (.215, -.26), (.12, -.335), (0, -.35)]); S.put(np.where(near, f - .020, 9), .180, GOLD, bev=.02, low=.04); S.put(np.where(near, f, 9), .200, UMBER * 1.5, bev=.05, low=.04); k = grain(.030, 67).dots(N * R0, .012) * (near & (f < -.04)); S.h = S.h - .006 * k
    d, t = rope(M, [at_(.185, -.24), at_(.150, -.10), at_(.215, .08), at_(.33, .235), at_(.45, .28)]); S.tube(np.where(near, d, 9), .030 * (1 - .4 * t), .206, hue(PEARL), high=1.); S.line(np.where(near & (W < .12), H + .20, 9), w=.007, deep=.014)
    # the horn on it: broad at its root, ridged, drawn out to a point laid back against the neck shield
    d, t = rope(N, [at_(0, -.10), at_(0, .08), at_(0, .27), at_(0, .47)]); w = .088 * (1 - .84 * np.clip(t, 0, 1)**1.1); S.put(np.where(near, np.hypot(W / 1.1, H + .06) - .115, 9), .216, GOLD * .85, bev=.05, low=.05); S.tube(np.where(near, d, 9), w, .214, (GOLD * np.where((np.abs((t * 9) % 1 - .5) < .10) & (t < .7), .62, 1)[:, None]) if tone else 0, high=1.9)

# ---- the pieces of the open form
YAW = 1.02; H0 = np.array([.46, .40, .46]); OPEN = np.array([.60, .56, .30])
def place(s):
    """From a wing case swung out back to where it lies on the closed ball."""
    def f(p): q = p * [s, 1, 1] - OPEN; u, v = turn(q[:, 2], q[:, 0], -YAW); return (np.c_[v, q[:, 1], u] + H0) * [s, 1, 1]
    return f
def cut(s):
    def f(q): r = np.maximum(np.linalg.norm(q, axis=1), 1e-6); cz, sx = over(q / r[:, None]); return np.maximum((poly(cz, sx, CASE) - .032) * np.minimum(r, 1.1), .010 - s * q[:, 0])
    return f
def gauze(p, o, k, n, L, w, bend, seed):
    """A wing of light: a thin leaf of net veins, glowing towards its edge."""
    k = unit(np.asarray(k, float)); n = np.asarray(n, float); n = unit(n - (n @ k) * k); b = np.cross(n, k); q = p - o; x, y, z = q @ k, q @ b, q @ n; z = z + .05 * x**2; f, t, s = feather(x, y, L, w, bend); d = slab(f, z, .010 + .012 * np.clip(1 - np.abs(s) * w / .03, 0, 1) + .012 * step(-.035, -.01, f), .004) * .8
    if PLAIN[0]: return d, 0
    # veins as an insect has them: long ones fanning out from the root, short ones across between them, no two in line
    LONG = np.array([-1.2, -.58, -.22, .12, .44, .76, 1.2]) + (seed % 2) * .06; sb = s + .10 * np.sin(t * 5 + 1); k = np.clip(np.searchsorted(LONG, sb) - 1, 0, 5); main = np.min(np.abs(sb[:, None] - LONG[None, 1:-1]), 1) * w; m = 6. + (k * 7 + seed) % 4; u = t * m + .37 * k + .10 * np.sin(k * 3 + t * 9); cross = np.abs(u % 1 - .5) / m * L + 9 * (t < .16)
    v = np.maximum(np.maximum(1 - step(.004, .010, main), .8 * (1 - step(.003, .008, cross))), np.maximum(1 - step(.012, .022, np.abs(s) * w), step(-.045, -.035, f))); c = ramp(np.clip(t, 0, 1), SUN * .92, np.array([236, 222, 180.]), np.array([186, 224, 226.]), CYAN * .85); c = c * (1 - v[:, None]) + GOLD * v[:, None]; return d, c * (1 + .05 * np.sin(u * 2.1 + k))[:, None], .20 * (1 - v) * step(0, .5, t)
W0 = np.array([.34, .66, -.30])
def wing(p): return [gauze(p, W0, (1, .62, -.42), (.45, .1, 1), 1.72, .34, .10, 62), gauze(p, W0 + [.04, -.16, -.08], (1, .06, -.62), (.6, .1, 1), 1.38, .30, -.12, 63), (sphere(p, W0 + [0, -.06, -.02], .135), GOLD)]
HEAD = np.array([0, .02, 1.02])
def head(p):
    """The same face as the closed ball's: a broad head shield with a horn on it, netted eyes at the sides, stag jaws, feelers."""
    q = p - HEAD; x, y, z = q.T; ax = np.abs(x); m = np.c_[ax, y, z]; n = len(p); sk = melt(ellipsoid(q, (0, -.02, .0), (.27, .185, .27)), ellipsoid(q, (0, -.07, .22), (.17, .10, .17)), .10); c = np.tile(UMBER * 1.1, (n, 1)); k = grain(.050, 71).dots(p, .016); c = c * (1 - .3 * k)[:, None]
    # shield: laid over the brow, waisted before the eyes, flaring to a lip in front
    w = np.interp(z, [-.26, -.05, .14, .26, .38, .46], [.24, .275, .185, .155, .215, .13]); top = .215 - .62 * np.maximum(z - .02, 0) - .55 * x**2; f = np.maximum(ax - w, np.maximum(-.24 - z, z - .455)); sh = np.maximum(np.abs(y - top) - .024, f) * .75 + .004 * k; sc = np.tile(UMBER * 1.75, (n, 1)); sc[f > -.022] = GOLD; res = [(sk, c), (sh, sc)]
    for a, b in (((.13, .06, .36), (.155, .195, .12)), ((.155, .195, .12), (.25, .245, -.12))): res.append((limb(m, [a, b], (.030, .034))[0], PEARL))
    g, _ = grain(.030, 72).at(p); net = 1 - step(.002, .006, g); ec = CYAN * (.86 - .50 * net)[:, None]; res += [(ellipsoid(m, (.235, .025, .105), (.052, .125, .115)), GOLD * .9), (ellipsoid(m, (.258, .025, .110), (.062, .098, .088)) + .002 * net, ec, .24)]
    res += [horn(q, [(0, .11, .16), (0, .20, .36), (0, .38, .50), (0, .60, .47)], (.105, .080, .050, .013), GOLD, 9), (ellipsoid(q, (0, .13, .15), (.135, .080, .130)), GOLD * .85)]
    d, t = limb(m, [(.10, -.10, .26), (.23, -.14, .40), (.235, -.17, .57), (.085, -.19, .68)], (.060, .056, .040, .017), 7); res.append((d, UMBER * 1.6 * (1 - step(.45, 1, t))[:, None] + GOLD * step(.45, 1, t)[:, None])); res.append(horn(m, [(.225, -.155, .50), (.165, -.165, .50), (.115, -.17, .47)], (.036, .028, .012), GOLD, 0))
    d, t = limb(m, [(.17, -.05, .28), (.35, -.02, .40), (.46, .08, .42), (.50, .16, .44)], (.024, .019, .019, .017), 6); res.append((d - .004 * (np.abs((t * 9) % 1 - .5) < .3), GOLD * .8))
    for a in (-.55, 0, .55): b = np.array([.62 * np.cos(a) + .1, .75, .55 * np.sin(a) + .2]); b = b / np.linalg.norm(b); o = np.array([.50, .16, .44]); res.append((limb(m, [o, o + b * .10, o + b * .17], (.014, .024, .020))[0], GOLD))
    nk, t = limb(p, [(0, .0, .60), (0, .0, .90)], (.33, .26)); c = np.tile(NIGHT * 1.4, (n, 1)); c[np.abs((p[:, 2] * 12) % 1 - .5) < .12] = DEEP; return res + [(nk, c)]
HORN = np.array([.40, .74, .50])
def tusk(p):
    """One of the twin horns: pearl, bound with gold, sweeping forward and up."""
    pts = [HORN + [0, -.10, -.06], HORN + [.05, .20, .10], HORN + [.10, .52, .42], HORN + [.06, .66, .86], HORN + [-.08, .58, 1.20]]; d, t = limb(p, pts, (.150, .128, .108, .076, .022), 10); c = pearl(p); b = (np.abs(t - .17) < .022) | (np.abs(t - .25) < .012) | (np.abs(t - .52) < .014) | (t > .84); c = np.array(c); c[b] = GOLD; d = d - .010 * step(.6, 1, b.astype(float)); base = np.linalg.norm(p - HORN, axis=1) - .165
    s, _ = limb(p, [HORN + [.09, .50, .36], HORN + [.15, .70, .36], HORN + [.17, .84, .46]], (.062, .044, .014), 5); return [(d, c), (base, GOLD), (s, GOLD)]
def leg(k):
    """A beetle's leg: a thick upper piece laid out from the body, a straight ridged shin with blunt spurs, a foot of beads."""
    g = (.74, .0, -.74)[k]; o = np.array([np.cos(g), 0, np.sin(g)]); n = np.array([-o[2], 0, o[0]]); root, knee, ankle, heel, tip = o * .70 + [0, -.38, 0], o * 1.26 + [0, -.06, 0], o * 1.44 + [0, -.92, 0], o * 1.47 + [0, -1.10, 0], o * 1.68 + [0, -1.19, 0]
    def f(p):
        c = pearl(p); w = p - root; ax = unit(knee - root); up = np.cross(n, ax); flat = p + (w @ n)[:, None] * n * .35; fem, t = limb(flat, [root, (root + knee) / 2 + [0, .05, 0], knee], (.120, .150, .085)); fc = np.array(c); fc[np.abs(t - .16) < .03] = GOLD; fc[t > .93] = GOLD; seam = np.abs((w @ up)) < .007; fc[seam & (t > .2) & (t < .9)] *= .35
        ax2 = unit(ankle - knee); sh, t2 = limb(p, [knee, (knee + ankle) / 2, ankle], (.068, .078, .108)); r = p - knee; r = r - (r @ ax2)[:, None] * ax2; ang = np.arctan2(r @ n, r @ o); sh = sh + .010 * step(.6, .95, np.abs(np.sin(ang * 2.5))) * (t2 > .12) * (t2 < .93); tc = np.array(c); tc[np.abs(t2 - .13) < .02] = GOLD; tc[t2 > .90] = GOLD
        res = [(ellipsoid(p, o * .74 + [0, -.37, 0], (.215, .205, .215)), scaly(p, UMBER * 1.15, .07)), (fem, fc), (sh, tc), (np.linalg.norm(p - knee, axis=1) - .108, UMBER * 1.3)]
        for i, u in enumerate((.30, .50, .70)): b = knee + (ankle - knee) * u; res.append(horn(p, [b + o * .05, b + o * .125 + ax2 * .02, b + o * .165 + ax2 * .07], (.036, .028, .015), GOLD, 0))
        for s_ in (1, -1): res.append(horn(p, [ankle + n * s_ * .06, ankle + n * s_ * .12 + [0, -.08, 0], ankle + n * s_ * .13 + [0, -.15, 0]], (.036, .028, .015), GOLD, 0))
        ft, t3 = limb(p, [ankle, heel, (heel + tip) / 2 + [0, -.02, 0], tip], (.068, .066, .060, .052), 5); ft = ft + .020 * (1 - step(.02, .16, np.abs((t3 * 5) % 1 - .5) * -1 + .5)); res.append((ft, UMBER * 1.25))
        for s_ in (1, -1): res.append(horn(p, [tip, tip + o * .09 + n * s_ * .06 + [0, .03, 0], tip + o * .17 + n * s_ * .11 + [0, -.015, 0]], (.040, .034, .024), DEEP * 1.2, 0))
        return [(np.maximum(s_[0], -1.24 - p[:, 1]),) + tuple(s_[1:]) for s_ in res]
    return f, root, o

def ball(faces, node, parted=False): return body('body', lambda S, *n: plates(S, *n, False, parted), R0, faces, node=node, col=NIGHT, rim=GOLD)
def closed_parts(faces=60000): return [ball(faces, 'all')]
def legs(make, cell=.012, n=3600):
    out = []
    for k in range(3):
        f, root, o = make(k); lo = np.minimum(root, o * 1.86) - [.24, 0, .26]; hi = np.maximum(root, o * 1.86) + [.20, 0, .26]; lo[1], hi[1] = -1.27, .40; out += [P(f'leg_{k}l', f, lo, hi, cell, n, f'leg_{k}l'), P(f'leg_{k}r', mirror(f), (-hi[0], lo[1], lo[2]), (-lo[0], hi[1], hi[2]), cell, n, f'leg_{k}r')]
    return out
def open_parts(faces=34000):
    whole = ball(9, '', True); rim = (.030, .120, GOLD); lo, hi = np.array([.36, -.66, -1.16]), np.array([1.98, 1.60, .72]); R = lambda f: (np.array([-hi[0], lo[1], lo[2]]), np.array([-lo[0], hi[1], hi[2]]))
    return [body('body', lambda S, *n: plates(S, *n, True), R0, faces, node='body', col=NIGHT, rim=GOLD), P('head', head, (-.72, -.46, .18), (.72, .80, 1.78), .0105, 12000, 'head'),
        peel('case_l', whole, cut(1), place(1), lo, hi, 11000, 'case_l', DEEP, rim=rim), peel('case_r', whole, cut(-1), place(-1), *R(0), 11000, 'case_r', DEEP, rim=rim),
        P('wing_l', wing, (.18, .06, -1.46), (2.14, 1.90, .12), .0125, 7000, 'wing_l'), P('wing_r', mirror(wing), (-2.14, .06, -1.46), (-.18, 1.90, .12), .0125, 7000, 'wing_r'),
        P('horn_l', tusk, (.18, .36, .20), (.88, 1.72, 1.80), .0115, 6000, 'horn_l'), P('horn_r', mirror(tusk), (-.88, .36, .20), (-.18, 1.72, 1.80), .0115, 6000, 'horn_r')] + legs(leg)
F = np.array([-1, 1, 1])
def leg_moves(): return {f'leg_{k}{s}': dict(at=np.array([sx, 1, 1]) * leg(k)[1], fold=np.array([sx * .42, .6, .42]) * leg(k)[1]) for k in range(3) for s, sx in (('l', 1), ('r', -1))}
MOVES = dict(head=dict(at=HEAD, fold=HEAD - [0, .02, .62]), case_l=dict(at=OPEN, fold=H0, turn=(1, YAW)), case_r=dict(at=OPEN * F, fold=H0 * F, turn=(1, -YAW)), wing_l=dict(at=W0, fold=(.20, .36, -.22), turn=(1, 1.35)), wing_r=dict(at=W0 * F, fold=(-.20, .36, -.22), turn=(1, -1.35)),
    horn_l=dict(at=HORN, fold=(.22, .36, .20), turn=(0, -1.1)), horn_r=dict(at=HORN * F, fold=(-.22, .36, .20), turn=(0, -1.1)), **leg_moves())
LIFT = 1.24 - .944
if __name__ == '__main__': run(closed_parts, open_parts, MOVES, LIFT, metal=.16, rough=.40)
