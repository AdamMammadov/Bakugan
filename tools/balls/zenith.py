"""
Zenith Scarion's ball, the game's own design after the owner's own pictures. Closed: a great stag beetle rolled up in a
shell of six lapping plates, brown and gold like a tiger's coat, light in every joint, its jaws closed up round a pearl
mask. Open: the plates turn out one after another like the petals of a flower, a bed of light crystals stands up out of
its back, four high-kneed legs lift it and two broad digging arms are raised before it.
"""
from beast import *
from kit import STONE
STONE[0] = .26

COAT, DARK, AMBER, PEARL = np.array([84, 50, 28.]), np.array([40, 24, 16.]), np.array([226, 150, 54.]), np.array([234, 226, 208.])
BONE, NIGHT, CYAN, ICE = np.array([224, 212, 180.]), np.array([24, 16, 12.]), np.array([96, 226, 255.]), np.array([206, 250, 255.])
R0 = .90
def side(a, b): r = max(np.hypot(a, b), 1e-6); return (np.cos(r), b / r * np.sin(r), a / r * np.sin(r))
def at_(lon, lat): return (np.sin(lon) * np.cos(lat), np.sin(lat), np.cos(lon) * np.cos(lat))
def over(N): return np.arctan2(-N[:, 2], N[:, 1]), np.arcsin(np.clip(np.abs(N[:, 0]), 0, 1))
BANDS = [[(-.24, -.3), (-.26, .42), (-.02, .90), (.34, 1.13), (.66, 1.02), (.60, .52), (.70, -.3)], [(.52, -.3), (.50, .60), (.46, 1.14), (.96, 1.17), (1.30, 1.00), (1.28, .50), (1.42, -.3)], [(1.22, -.3), (1.18, .62), (1.12, 1.12), (1.56, 1.06), (2.00, .78), (2.32, .36), (2.46, -.3)]]
def coat(p, u, v, seed, base=COAT, lit=AMBER, size=.23):
    """A tiger's coat: dark horn with gold stripes that fork, thin out and end anywhere."""
    if PLAIN[0]: return np.zeros((len(p), 3))
    w = u + .055 * np.sin(v * 5.1 + seed) + .030 * np.sin(v * 12.7 + 2.3 * seed + u * 8); i = np.floor(w / size); f = np.abs(w / size - i - .5) * 2; h = np.sin(i * 12.9898 + seed * 7.1) * 43758.5453; h = h - np.floor(h); fork = .16 * np.sin(v * 9 + h * 6.3) + .10 * np.sin(v * 23 + h * 11)
    k = step(.02, .12, .42 + .20 * h - f + fork - .75 * np.clip(np.abs(v - .30 - .5 * h) - .30, 0, 1)); g = bumps(p, 7)[:, None]; fine = np.sin(v * 60 + 3 * np.sin(u * 9))[:, None]
    d = base * (1 + .08 * g + .035 * fine); l = lit * (1 + .05 * g - .05 * fine); c = d * (1 - k[:, None]) + l * k[:, None]; edge = k * (1 - k) * 4; return c * (1 - .30 * edge)[:, None]
def pearl(p, col=PEARL):
    if PLAIN[0]: return np.zeros((len(p), 3))
    k = bumps(p, 6)[:, None]; return np.clip(np.asarray(col, float) * (1 + .05 * k), 0, 255)

def plate(S, p, cz, sx, k, every=True):
    """One of the shell's plates, lapping over the one behind it: striped, a pearl lip along its hind edge, a spike lying at its side."""
    f = poly(cz, sx, BANDS[k]); top = .176 - .026 * k; hind = cz - (.60, 1.20, 9)[k]; S.put(f, top, coat(p, cz + .25 * sx**2, sx, 3 + k), bev=.05, low=.05, mask=every); S.put(np.maximum(f, .030 - hind - .10 * np.cos(sx * 9)) if k < 2 else np.maximum(f, .22 - np.maximum(cz - 1.9, 0) * 2), top + .012, pearl(p), bev=.02, low=.02, mask=every)
    S.line(np.where((f < -.05) & every, f + .10, 9), w=.007, deep=.012); g = grain(.034, 80 + k).dots(p, .010) * (f < -.02) * every; S.h = S.h - .004 * g
    for c, o, a in ((((.22, .86, 1.2), (.44, .60, 1.35)), ((.80, .92, 1.45), (1.00, .64, 1.5)), ((1.42, .86, 1.8), (1.70, .60, 1.9)))[k]):
        u, v = turn(cz - c, sx - o, a - 1.2); t = np.clip((u + .02) / .24, 0, 1); S.put(np.where(every, np.hypot(u / 1.2, v) - .062, 9), top + .022, AMBER * .8, bev=.03, low=.03); S.tube(np.where(every & (u > -.02) & (u < .235), np.abs(v), 9), .048 * (1 - .62 * t**1.3), top + .030, BONE * (1 - .30 * (1 - step(0, .3, t)))[:, None] if S.tone else 0, high=1.3)

def plates(S, x, y, z, opened, only=None):
    n = len(x); N = np.c_[x, y, z]; p = N * R0; ax = np.abs(x); M = np.c_[ax, y, z]; lon = np.arctan2(x, z); lat = np.arcsin(np.clip(y, -1, 1)); tone = S.tone; every = np.ones(n, bool); near = np.cos(lon) > 0; cz, sx = over(N); W = ax * 0 + np.abs(lon) * np.cos(lat); H = lat - .02
    rho = np.arccos(np.clip(ax, -1, 1)); q = np.maximum(np.hypot(y, z), 1e-6); a, b = rho * z / q, rho * y / q
    if only is not None: plate(S, p, cz, sx, only); return
    # the core: horn plates with light between them
    S.rocks(p, grain(.36, 81), .070, DARK * 1.25, every, bev=.05, low=.03, rough=.008, seam=CYAN, power=.55, gap=.012); 
    if tone: S.c = np.where((S.g.max(1) < 8)[:, None], S.c * (.8 + .4 * coat(p, lat * 1.1, np.abs(lon) * .5, 9, base=np.array([150, 150, 150.]), lit=np.array([255, 235, 180.])) / 255), S.c)
    # the belly: lapping striped bands
    for i in range(6): c = -.56 - .15 * i; w = .60 - .055 * i; g = lat - c + .07 * (W / .4)**2; S.put(np.where(near | (lat < -1), np.maximum(np.abs(g) - .070, W - w), 9), .128 - .004 * i, coat(p, W * 1.2, .3 + g, 20 + i, size=.30), bev=.03, low=.035)
    if opened:
        # the bed of the crystals, the rings the pieces come out of
        m = np.hypot(x / .98, z + .22); S.put(np.where(y > 0, m - .60, 9), .102, PEARL * .92, bev=.03, low=.05); S.put(np.where(y > 0, m - .53, 9), .050, NIGHT * 1.4, bev=.02); d, _ = grain(.13, 82).at(p); S.vein(np.where((y > 0) & (m < .50), d, 9), .022, CYAN, power=.85, deep=.01)
        S.put(np.where(z > 0, np.hypot(x / 1.12, y + .06) - .44, 9), .118, PEARL, bev=.035, low=.05); S.put(np.where(z > 0, np.hypot(x / 1.12, y + .06) - .375, 9), .056, NIGHT, bev=.02)
        for cx, cy, r in ((.62, -.16, .215), (-.02, -.40, .200), (-.72, -.36, .200)): h = np.hypot(a - cx, b - cy); S.put(h - r - .045, .112, AMBER * .9, bev=.03, low=.04); S.put(h - r, .056, NIGHT, bev=.02)
        return
    # the folded limbs: the digging arm across the front of the side, two striped legs behind it
    for i, (hx, hy, kx, ky, fx, fy) in enumerate(((-.30, -.08, -.80, -.52, -.62, -1.00), (.12, -.14, -.14, -.74, -.08, -1.12))):
        d, t = rope(M, [side(kx, ky), side(fx, fy)]); S.tube(d, .092 * (1 - .15 * t), .120, coat(p, t * .8, .4 + d, 30 + i), high=.8); S.put(np.maximum(d - .098, np.abs(t - .86) - .10), .176, PEARL, bev=.02, low=.03)
        for j in (-1, 0, 1): r = np.hypot((a - fx - .066 * j) / .040, (b - fy + .065) / .062); S.put((r - 1) * .04, .190, BONE, bev=.03, low=.03)
        d, t = rope(M, [side(hx, hy), side((hx + kx) / 2 - .06, (hy + ky) / 2), side(kx, ky)]); S.tube(d, .118, .136, coat(p, t * .9, .4 + d, 34 + i), high=.85); r = np.hypot(a - kx, b - ky); S.put(r - .118, .200, DARK * 1.5, bev=.06, low=.06); S.put(np.abs(r - .070) - .010, .214, AMBER, bev=.012, low=.012)
    d, t = rope(M, [side(.02, .06), side(.40, -.06), side(.70, -.28)]); S.tube(d, .125, .146, coat(p, t * .9, .4 + d, 40), high=.85); u, v = turn(a - .62, b + .34, -1.95); f = poly(u, v, [(-.10, -.10), (.10, -.17), (.40, -.23), (.52, -.20), (.50, -.10), (.58, -.07), (.60, .02), (.52, .06), (.56, .13), (.50, .20), (.36, .20), (.08, .14), (-.10, .10)]); S.put(f - .018, .172, PEARL, bev=.02, low=.05); S.put(f, .190, coat(p, u, v + .3, 41, size=.17), bev=.05, low=.05); r = np.hypot(a - .66, b + .26); S.put(r - .120, .212, DARK * 1.5, bev=.06, low=.06); S.put(np.abs(r - .072) - .010, .226, AMBER, bev=.012, low=.012)
    for k in (2, 1, 0): plate(S, p, cz, sx, k)
    S.vein(np.where((cz > -.2) & (cz < 2.4), x, 9), .020, CYAN, deep=.03, power=.8)
    # crystals breaking through behind the brow
    for i, (l, r, h) in enumerate(((0, .075, .150), (.17, .062, .125), (-.17, .062, .125), (.33, .050, .095), (-.33, .050, .095))): S.crystal(N, at_(l * 1.5, 1.02 - .5 * abs(l)), r, h, .190, CYAN, ICE, spin=i * .7, lean=(0, 0))
    mask(S, lon, lat, N, M, W, H, near, p)

def mask(S, lon, lat, N, M, W, H, near, p):
    """The face: a long pearl mask, light burning in deep sockets, a gold horn forked at its end, the great toothed jaws round it."""
    tone = S.tone; put = lambda d, *a, **k: S.put(np.where(near, d, 9), *a, **k)
    # jaws: out from under the face, up round it, their points crossing over the brow
    J = [(.09, -.60), (.40, -.63), (.74, -.36), (.83, .06), (.64, .42), (.36, .57), (.07, .60)]; d, t = rope(M, [at_(*q) for q in J]); w = (.074 + .050 * np.sin(np.clip(t / .62, 0, 1) * np.pi)) * (1 - .60 * step(.45, 1, t)); c = pearl(p)
    # its teeth, as on a real stag beetle: one great one low down, a stub under it, a saw of small ones toward the point
    for q, o, r in (((.70, -.40), (.615, -.285), .046), ((.82, -.09), (.545, -.115), .078), ((.80, .17), (.665, .150), .043), ((.745, .29), (.638, .245), .030), ((.66, .40), (.560, .335), .040), ((.55, .49), (.475, .420), .026)):
        e, u = rope(M, [at_(*q), at_(*((q[0] + o[0]) / 2, (q[1] + o[1]) / 2 + .10 * r)), at_(*o)]); S.tube(np.where(near, e, 9), r * (1 - .66 * u**.8), .166, AMBER * .92 * (1 - .45 * step(.45, 1, u))[:, None] if tone else 0, high=1.15)
    if tone:  # old horn: dark at its root, pale along the back, gold where it wears on the inside, ridges of growth
        e, _ = rope(M, [at_(a_ * .90, b_ * .90) for a_, b_ in J]); g = bumps(p, 9); k = 1 - step(.030, .075, e + .018 * g); c = c * (1 - k[:, None]) + AMBER * .96 * k[:, None]; k = step(.20, .02, t + .03 * g)[:, None]; c = c * (1 - k) + DARK * 1.5 * k; k = step(.78, .97, t + .03 * g)[:, None]; c = c * (1 - k) + AMBER * .62 * k; c = c * (1 - .16 * step(.55, 1, np.sin(t * 95 + 2 * g)) * step(.75, .30, t))[:, None]
    S.tube(np.where(near & (t < .998), d, 9), w, .182, c, high=1.15)
    # the mask
    f = poly(W, H, [(0, .44), (.13, .46), (.27, .38), (.36, .22), (.32, .06), (.235, -.07), (.20, -.26), (.13, -.44), (0, -.50)]); put(f - .022, .150, AMBER * .85, bev=.02, low=.05); put(f, .176, pearl(p), bev=.06, low=.05, extra=.05 * np.clip(-f / .2, 0, 1))
    put(np.maximum(poly(W, H, [(0, -.20), (.10, -.20), (.13, -.34), (.07, -.46), (0, -.48)]), -9), .226, coat(p, H, W, 50, size=.12), bev=.03, low=.03)
    for o in (.05, .105): S.line(np.where(near & (H > .24) & (H < .42), W - o - .25 * (H - .24), 9), w=.007, deep=.014)
    # sockets: deep, slanted, the light far inside, a small second eye above each
    e = poly(W, H, [(.070, -.050), (.110, .055), (.235, .165), (.300, .170), (.270, .070), (.170, -.030)]); put(e - .020, .214, DARK * 1.2, bev=.03, low=.03); put(e, .150, NIGHT, bev=.02, low=.02); u, v = turn(W - .185, H - .068, .72); r = np.hypot(u / .082, v / .034); put((r - 1) * .034, .172, CYAN if not tone else ramp(np.clip(r, 0, 1), ICE, CYAN, CYAN * .5), bev=.01, low=.008, glow=CYAN * .55); r = np.hypot((W - .235) / 1.3, H - .262); put(r - .036, .216, DARK * 1.2, bev=.02, low=.02); put(r - .022, .218, CYAN, bev=.01, low=.008, glow=CYAN * .5)
    # the horn: up from the muzzle, ringed, forked at its end
    d, t = rope(N, [at_(0, -.16), at_(0, .02), at_(0, .22), at_(0, .37)]); w = .080 - .034 * t; g = (AMBER * np.where((np.abs((t * 8) % 1 - .5) < .10) & (t < .8), .55, 1)[:, None]) if tone else 0; put(np.hypot(W, H + .15) - .108, .218, AMBER * .8, bev=.05, low=.05); S.tube(np.where(near, d, 9), w, .212, g, high=1.7); d, t = rope(M, [at_(.0, .34), at_(.075, .44), at_(.095, .56)]); S.tube(np.where(near, d, 9), .046 * (1 - .60 * t), .236, AMBER * 1.04, high=1.3)

# ---- the pieces of the open form
def rz(x, y, A): return x * np.cos(A) - y * np.sin(A), x * np.sin(A) + y * np.cos(A)
H0 = [np.array([.76, .30, .16]), np.array([.80, .26, -.26]), np.array([.62, .30, -.62])]; OPEN = [np.array([.98, .42, .34]), np.array([1.04, .34, -.26]), np.array([.80, .30, -.84])]; ANG = [1.42, 1.72, 2.02]
def place(k, s):
    def f(p): q = p * [s, 1, 1] - OPEN[k]; x, y = rz(q[:, 0], q[:, 1], ANG[k]); return (np.c_[x, y, q[:, 2]] + H0[k]) * [s, 1, 1]
    return f
def cut(k, s):
    def f(q): r = np.maximum(np.linalg.norm(q, axis=1), 1e-6); cz, sx = over(q / r[:, None]); return np.maximum((poly(cz, sx, BANDS[k]) - .020) * np.minimum(r, 1.1), .012 - s * q[:, 0])
    return f
HEAD = np.array([0, -.02, 1.04])
def head(p):
    """The mask, long and narrow, on a ringed neck; the great jaws reach forward, toothed with gold."""
    q = p - HEAD; x, y, z = q.T; m = np.c_[np.abs(x), y, z]; n = len(p); ax = m[:, 0]; c = pearl(p)
    sk = melt(ellipsoid(q, (0, .08, -.02), (.285, .235, .25)), ellipsoid(q, (0, -.12, .14), (.165, .200, .19)), .10); res = [(sk, c), (np.maximum(np.abs(sk - .008) - .016, np.abs(z + .07 - .4 * y) - .028), AMBER * .9)]
    muz = ellipsoid(q, (0, -.21, .20), (.115, .115, .150)); res.append((muz, coat(p, y, ax, 50, size=.10)))
    o = unit(np.array([.55, .10, .83])); e = m - np.array([.150, .080, .195]); u, v = e @ unit(np.array([.75, .62, -.25])), e @ unit(np.cross(o, unit(np.array([.75, .62, -.25])))); h = e @ o
    r = np.hypot(u / .115, v / .058); res[0] = (np.maximum(sk, -np.maximum((r - 1) * .058, -.04 - h)), np.where((r < 1.02)[:, None], NIGHT, c) if not PLAIN[0] else 0); res.append((np.maximum(np.abs(r - 1.12) * .058 - .010, np.abs(h - .008) - .034), DARK * 1.3)); res.append((np.hypot(np.maximum(r - .70, 0) * .058, h + .022) - .014, CYAN, .6)); res.append((sphere(m, (.205, .215, .10), .034), CYAN, .5)); res.append((np.maximum(np.linalg.norm(m - np.array([.205, .215, .10]), axis=1) - .052, .088 - z), DARK * 1.3))
    b, t = limb(m, [(.045, .055, .30), (.140, .175, .275), (.270, .250, .13)], (.026, .036, .020)); res.append((b, c))
    res += [horn(q, [(0, -.09, .30), (0, -.04, .47), (0, .14, .62), (0, .32, .63)], (.090, .078, .060, .050), AMBER, 8), horn(m, [(.0, .29, .63), (.065, .40, .62), (.105, .53, .55)], (.050, .038, .015), AMBER, 0), (ellipsoid(q, (0, -.09, .28), (.115, .090, .100)), AMBER * .82)]
    # jaws
    J = [(.12, -.27, .10), (.36, -.33, .30), (.50, -.33, .62), (.42, -.29, .92), (.16, -.24, 1.08)]; d, t = limb(m, J, (.085, .108, .092, .066, .020), 10); cj = curve(J, 10); g = bumps(p, 9); jc = np.array(c)
    if not PLAIN[0]: e, _ = chain(m, cj * [.86, 1, 1] + [0, .01, 0], thick(len(cj), .0, .0)); k = (1 - step(.050, .095, e + .015 * g))[:, None]; jc = jc * (1 - k) + AMBER * .96 * k; k = step(.20, .02, t + .03 * g)[:, None]; jc = jc * (1 - k) + DARK * 1.5 * k; k = step(.80, .97, t + .03 * g)[:, None]; jc = jc * (1 - k) + AMBER * .62 * k; jc = jc * (1 - .16 * step(.55, 1, np.sin(t * 95 + 2 * g)) * step(.75, .30, t))[:, None]
    res.append((d, jc))
    for f, rr in ((.40, .056), (.54, .064), (.67, .052), (.79, .040)): o = cj[int(f * (len(cj) - 1))]; w = unit(np.array([-.95, .10, -.10 - .3 * (f - .5)])); res.append((limb(m, [o, o + w * .13, o + w * (.13 + rr * .9)], (rr * .8, rr, rr * .8))[0], AMBER))
    # feelers with a comb at the end
    d, t = limb(m, [(.20, -.06, .16), (.42, .02, .24), (.54, .16, .26)], (.022, .018, .018)); res.append((d, DARK * 1.6))
    for i in range(4): o = np.array([.48 + .025 * i, .085 + .035 * i, .25]); res.append((limb(m, [o, o + [.10 - .01 * i, -.035 + .01 * i, .09]], (.013, .018))[0], AMBER * .9))
    nk, t = limb(p, [(0, -.06, .58), (0, -.02, .94)], (.35, .27)); nc = np.tile(DARK * 1.2, (n, 1)); g = np.abs((p[:, 2] * 11) % 1 - .5) < .10; nc[g] = CYAN * .7; return res + [(nk + .012 * g, nc, .35 * g)]
def garden(p):
    """The crystals on its back: a tall one, others crowding round it, each leaning its own way."""
    res = []
    for i, (x, z, r, L, lx, lz) in enumerate(((0, -.20, .150, .80, .02, -.10), (.20, -.06, .115, .60, .34, .16), (-.21, -.10, .120, .54, -.40, .08), (.13, -.42, .110, .62, .26, -.42), (-.14, -.44, .115, .68, -.22, -.40), (.0, .08, .095, .44, -.05, .42), (.36, -.24, .085, .40, .66, -.10), (-.37, -.28, .090, .42, -.62, -.16), (.30, .10, .066, .28, .55, .45), (-.28, .12, .070, .30, -.52, .42), (.02, -.60, .080, .40, .05, -.78), (.30, -.52, .062, .26, .55, -.6), (-.32, -.52, .060, .28, -.55, -.62))):
        res.append(shard(p, (x, .58 - .25 * (x * x + (z + .2)**2), z), (lx, 1, lz), r * 1.08, L * 1.55 + .04, CYAN * .92, ICE, 6, i * .8, .42))
    return res
def leg(k):
    """A leg like a harvester's: out of a round hip, up to a high knee, a long thin shin down to a small foot of beads."""
    g = (-.08, -.92)[k]; o = np.array([np.cos(g), 0, np.sin(g)]); n = np.array([-o[2], 0, o[0]]); root, knee, ankle, heel, tip = o * .70 + [0, -.33, 0], o * (1.34, 1.40)[k] + [0, (.50, .40)[k], 0], o * (1.72, 1.80)[k] + [0, -.88, 0], o * (1.75, 1.83)[k] + [0, -1.12, 0], o * (1.92, 2.0)[k] + [0, -1.195, 0]
    def f(p):
        v = (p - root) @ n; w = p - root; flat = p + (w @ n)[:, None] * n * .40; fem, t = limb(flat, [root, (root + knee) / 2 + [0, .07, 0] - o * .04, knee], (.120, .165, .080)); tib, t2 = limb(p, [knee, (knee + ankle) / 2 + o * .07, ankle], (.078, .080, .058)); fc = coat(p, t * 1.0 + .3 * v, .35 + v, 60 + k, size=.19); tc = coat(p, t2 * 1.5 + .4 * v, .35 + v, 64 + k, size=.21); tc = np.where((t2 > .90)[:, None], pearl(p), tc) if not PLAIN[0] else tc
        res = [(ellipsoid(p, o * .76 + [0, -.33, 0], (.235, .225, .235)), DARK * 1.6 * (1 + .25 * np.sin(p[:, 1] * 70))[:, None] if not PLAIN[0] else 0), (fem, fc), (tib - .008 * step(.5, .9, np.sin(t2 * 60)) * (t2 > .86), tc), (np.linalg.norm(p - knee, axis=1) - .098, DARK * 1.7)]
        res.append((limb(p, [root + o * .10 + [0, .16, 0], (root + knee) / 2 + [0, .235, 0] - o * .05, knee + [0, .085, 0] - o * .02], (.020, .040, .030))[0], pearl(p)))
        ft, t3 = limb(p, [ankle, heel, (heel + tip) / 2 + [0, -.015, 0], tip], (.052, .056, .054, .046), 5); e = np.abs((t3 * 5) % 1 - .5); ft = ft + .020 * step(.30, .5, e); res.append((ft, DARK * 1.7))
        for s_ in (1, -1): res.append((limb(p, [tip, tip + o * .08 + n * s_ * .045 + [0, .025, 0], tip + o * .14 + n * s_ * .095 + [0, -.015, 0]], (.036, .034, .026))[0], BONE))
        return [(np.maximum(s[0], -1.24 - p[:, 1]),) + tuple(s[1:]) for s in res]
    return f, root, o
ARM = np.array([.62, -.13, .50])
def arm(p):
    """A digging arm raised in front: a short thick upper piece, a broad blade like a mole cricket's, its four blunt tines worn pale."""
    el, wr = np.array([1.12, .20, .86]), np.array([1.04, .02, 1.46]); fem, t = limb(p, [ARM, (ARM + el) / 2 + [.05, -.10, 0], el], (.160, .190, .125)); res = [(sphere(p, ARM, .225), DARK * 1.6 * (1 + .25 * np.sin(p[:, 1] * 70))[:, None] if not PLAIN[0] else 0), (fem, coat(p, t, .4 + (p - ARM)[:, 1], 74)), (sphere(p, el, .150), DARK * 1.7)]
    k = unit(wr - el); n = unit(np.array([.35, 1., .20]) - (np.array([.35, 1., .20]) @ k) * k); b = np.cross(n, k); q = p - el; u, v, h = q @ k, q @ b, q @ n; h = h + .55 * v**2 + .22 * np.maximum(u - .2, 0)**2
    f = poly(u, v, [(-.02, -.085), (.12, -.17), (.30, -.265), (.46, -.285), (.54, -.20), (.57, 0), (.54, .19), (.44, .265), (.28, .235), (.12, .155), (-.02, .085)]); d = slab(f, h, .040 + .055 * step(.02, -.16, f), .022) * .8; ridge = np.min([np.abs(v - k_ * (u - .02)) for k_ in (-.36, -.11, .12, .36)], 0); res.append((d + .009 * (1 - step(.004, .016, ridge)) * (u > .10), coat(p, u + .9 * v**2, v + .4, 75, size=.17)))
    Q = np.c_[u, v, h]
    for u0, v0, a, L, r in ((.42, -.215, -.62, .23, .078), (.50, -.080, -.20, .25, .086), (.50, .070, .16, .22, .082), (.41, .200, .60, .19, .070)):  # (broad and short, grown together at their roots)
        o = np.array([u0, v0, 0]); d_ = np.array([np.cos(a), np.sin(a), 0]); e, t = limb(Q * [1, 1, 1.35], [o - d_ * .10, o + d_ * L * .45, o + d_ * L + [0, 0, -.040]], (r, r * .86, r * .42)); w = step(.35, .85, t + .06 * bumps(p, 9))[:, None]; res.append((e * .8, DARK * 1.7 * (1 - w) + BONE * w))
    e = np.hypot(u - .16, v); res += [(np.maximum(np.abs(e - .078) - .018, np.abs(h) - .108), PEARL), (np.sqrt(np.maximum(e, 0)**2 + (np.abs(h) - .070)**2) - .062, CYAN, .5)]; return res

def ball(faces, node, only=None): return body('body', lambda S, *n: plates(S, *n, False, only), R0, faces, node=node, col=NIGHT, rim=AMBER)
def closed_parts(faces=62000): return [ball(faces, 'all')]
def box(f, lo, hi, cell, n, name): lo, hi = np.array(lo, float), np.array(hi, float); return [P(name + 'l', f, lo, hi, cell, n, name + 'l'), P(name + 'r', mirror(f), (-hi[0], lo[1], lo[2]), (-lo[0], hi[1], hi[2]), cell, n, name + 'r')]
def open_parts(faces=34000):
    out = [body('body', lambda S, *n: plates(S, *n, True), R0, faces, node='body', col=NIGHT, rim=AMBER), P('head', head, (-.80, -.62, .20), (.80, .64, 2.20), .0115, 15000, 'head'), P('garden', garden, (-1.12, .30, -1.40), (1.12, 2.06, .80), .012, 6000, 'garden')]
    for k in range(3):
        whole = ball(9, '', k); lo, hi = [((.10, -.25, -.66), (2.10, 1.50, .90)), ((.10, -.65, -1.16), (2.16, 1.25, .62)), ((-.14, -.95, -1.64), (1.96, 1.40, .24))][k]
        for s, nm in ((1, 'l'), (-1, 'r')): L, U = np.array(lo), np.array(hi); L[0], U[0] = (lo[0], hi[0]) if s > 0 else (-hi[0], -lo[0]); out.append(peel(f'petal_{k}{nm}', whole, cut(k, s), place(k, s), L, U, 7000, f'petal_{k}{nm}', COAT * .8, deep=.052, rim=(.014, .066, DARK * 1.7)))
    for k in range(2): f, root, o = leg(k); lo = np.minimum(root, o * 2.14) - [.28, 0, .28]; hi = np.maximum(root, o * 2.14) + [.16, 0, .28]; lo[1], hi[1] = -1.27, .72; out += box(f, lo, hi, .012, 5000, f'leg_{k}')
    return out + box(arm, (.36, -.44, .24), (1.72, .62, 1.98), .0115, 7000, 'arm_')
F = np.array([-1, 1, 1]); MOVES = dict(head=dict(at=HEAD, fold=HEAD - [0, 0, .66]), garden=dict(at=(0, .60, -.2), fold=(0, .08, -.1)))
for s, nm in ((1, 'l'), (-1, 'r')):
    X = np.array([s, 1, 1]); MOVES['arm_' + nm] = dict(at=ARM * X, fold=np.array([.20, -.05, .05]) * X, turn=(1, -.5 * s))
    for k in range(3): MOVES[f'petal_{k}{nm}'] = dict(at=OPEN[k] * X, fold=H0[k] * X, turn=(2, ANG[k] * s))
    for k in range(2): MOVES[f'leg_{k}{nm}'] = dict(at=leg(k)[1] * X, fold=leg(k)[1] * X * [.30, .5, .30])
LIFT = 1.24 - .944
if __name__ == '__main__': run(closed_parts, open_parts, MOVES, LIFT, metal=.10, rough=.42)
