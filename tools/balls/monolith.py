"""
Monolith Cragmaul's ball, the game's own design after the owner's own pictures. Closed: slabs of black basalt with amber
light in the gaps between them, a crown of tall crystals, the ram-horned head bowed in front, a round slab shield on each
side. Open: a giant on four pillars, its shields pushed out on shafts of crystal off its burning core, its crown grown,
its tail ending in a burst of crystals.
"""
from beast import *
from kit import SCRATCH, STONE
SCRATCH[0] = .05; STONE[0] = 1.

BAS, DEEP, GRAN = np.array([66, 58, 55.]), np.array([34, 29, 28.]), np.array([176, 152, 120.])
LIT, AMB, HONEY = np.array([255, 168, 52.]), np.array([240, 134, 20.]), np.array([255, 214, 104.])
R0 = .90
def stone(p, col=BAS, size=.24, seed=52, w=.010, power=.55, patch=-.75): return molten(p, col, LIT, size=size, w=w, seed=seed, power=power, patch=patch)
def rough(p, col, size=.20, seed=53):
    if PLAIN[0]: return np.zeros((len(p), 3))
    d, i = grain(size, seed).at(p); h = np.sin(i * 12.9898) * 43758.5453; h = h - np.floor(h); return np.asarray(col, float) * (.86 + .18 * h + .08 * bumps(p, 15))[:, None] * (1 - .45 * (1 - step(.002, .010, d)))[:, None]
def at_(lon, lat): return (np.sin(lon) * np.cos(lat), np.sin(lat), np.cos(lon) * np.cos(lat))
CAP = .60  # how wide the side shields are
def plates(S, x, y, z, opened, parted=False):
    n = len(x); N = np.c_[x, y, z]; p = N * R0; ax = np.abs(x); M = np.c_[ax, y, z]; lon = np.arctan2(x, z); lat = np.arcsin(np.clip(y, -1, 1)); tone = S.tone; every = np.ones(n, bool)
    rho = np.arccos(np.clip(ax, -1, 1)); q = np.maximum(np.hypot(y, z), 1e-6); a, b = rho * z / q, rho * y / q; U, V = lon * np.cos(lat * .75), lat; W = np.abs(U); front = z > -.05
    # slabs of basalt, light between them, fine cracks across them
    S.rocks(p, grain(.42, 51), .098, BAS, every, bev=.065, low=.055, rough=.014, seam=LIT, power=.7, gap=.018); e, i = grain(.42, 51).at(p); f, i = grain(.16, 53).at(p); S.line(np.where(e > .035, f / (step(-.1, .3, bumps(p, 4)) + .02), 9), w=.005, deep=.008)
    for i in range(4):
        c = -.55 - .17 * i; w = .42 - .05 * i; f = V - c + .10 * (U / .3)**2; S.put(np.maximum(np.abs(f) - .074, W - w), .116 + .002 * i, rough(p, GRAN * (.80 - .05 * i)) if tone else 0, bev=.045, low=.045, mask=front | (lat < -1)); S.vein(np.where(W < w, f - .086, 9), .008, LIT, mask=front, deep=.004)
    cx, cy = .0, .02; r = np.hypot(a - cx, b - cy); t = np.arctan2(b - cy, a - cx)
    if opened:
        # the burning core under each shield, a ring of cut crystals round it
        if tone:
            d, i = grain(.105, 54).at(p); k = step(.10, .40, d / .105) * (np.sin(i * 7.7) > -.5); c = ramp(step(0, .4, d / .105), HONEY, LIT, AMB); c = c * (1 - k[:, None]) + DEEP * 1.6 * k[:, None]; g = c * ((1 - k) * .55)[:, None]
        S.put(r - CAP - .035, .108, rough(p, GRAN * .8) if tone else 0, bev=.03, low=.04); S.put(r - CAP + .05, .030, DEEP, bev=.01, low=.01); S.put(r - .27, .062, c if tone else 0, bev=.02, low=.02, glow=g[r <= .27] if tone else None)
        for k in range(10): w = k * np.pi / 5 + .2; ra = .415; u, v = ra * np.cos(w), ra * np.sin(w); S.crystal(M, (np.cos(ra), v * np.sin(ra) / ra, u * np.sin(ra) / ra), .088, .085, .050, AMB, HONEY, spin=k * .5)
        S.put(np.where(z > 0, np.hypot(x / 1.15, y + .02) - .43, 9), .128, rough(p, GRAN * .8) if tone else 0, bev=.035, low=.05); S.put(np.where(z > 0, np.hypot(x / 1.15, y + .02) - .355, 9), .050, DEEP, bev=.02)
        for cx, cy, s in ((.72, -.62, .27), (-.72, -.62, .25)): h = np.hypot(a - cx, b - cy); S.put(h - s - .05, .116, BAS * 1.2, bev=.04, low=.04); S.put(h - s, .060, DEEP, bev=.02)
        S.put(np.where(z < 0, np.hypot(x, y + .20) - .30, 9), .122, BAS * 1.2, bev=.03, low=.04); S.put(np.where(z < 0, np.hypot(x, y + .20) - .235, 9), .062, DEEP, bev=.02); return
    # the round shield on each side: broken slabs in rings round one great crystal
    f = r - CAP; S.put(f, .132, BAS * .9, bev=.05, low=.05); k = np.floor(t / (2 * np.pi) * 9); u, v = turn(a - cx, b - cy, 0.); ring = r > .36; s1 = np.abs(np.sin(t * 3.5 + .4)) * r / 3.5; s2 = np.abs(np.sin(t * 2.5 + 1.1)) * r / 2.5; seam = np.minimum(np.abs(r - .37), np.where(ring, s1, s2)); h = np.sin(np.floor(t * 3.5 / np.pi + .4 / np.pi) * 5.1 + ring * 2.) * .5
    S.put(np.maximum(f + .025, .020 - seam), .170, (rough(p, BAS * 1.12) * (1 + .16 * h)[:, None]) if tone else 0, bev=.045, low=.050, extra=.012 * h); S.vein(np.where(f < -.03, seam, 9), .017, LIT, deep=.004, power=.7)
    S.put(r - .215, .190, rough(p, GRAN * .85) if tone else 0, bev=.03, low=.04); S.crystal(M, (np.cos(cy), np.sin(cy), 0), .165, .085, .186, AMB, HONEY, spin=.3, power=.45)
    if parted: return
    # pillars folded in below: knee slab and blunt nails, in front and behind
    for cx, cy in ((.72, -.62), (-.72, -.62)):
        d = poly(a - cx, b - cy, [(-.27, .12), (-.10, .28), (.16, .26), (.30, .06), (.24, -.22), (-.05, -.32), (-.26, -.18)]); S.put(d, .150, rough(p, BAS * 1.25) if tone else 0, bev=.08, low=.07); S.vein(np.where(d < -.05, np.abs(b - cy - .04 - .3 * (a - cx)), 9), .010, LIT, deep=.012)
        for i in range(3): S.put(np.hypot((a - cx + .13 - .13 * i) / .056, (b - cy + .25 - .03 * (i == 1)) / .070) * .056 - .056, .172, GRAN * 1.1, bev=.035, low=.04)
    # the tail laid up the back under rings of stone
    d, t = rope(N, [(0, -.80, -.60), (.10, -.45, -.90), (-.10, .0, -1.0), (0, .42, -.92)]); w = np.interp(t, [0, 1], [.170, .085]); S.tube(np.where(t < .995, d, 9), w, .118, DEEP * 1.5, high=.6); j = np.abs((t * 6) % 1 - .5); S.put(np.maximum(d - w * 1.04, .055 - (.5 - j) * .28 - .02) * (t < .99) + 9 * (t >= .99), .176, rough(p, BAS * 1.25) if tone else 0, bev=.04, low=.05, extra=.05 * np.sqrt(np.clip(1 - (d / w)**2, 0, 1)))
    for i, k in enumerate((-.62, -.24, .14)): S.crystal(N, (.03 * (-1)**i, k, -np.sqrt(1 - k * k)), .075, .06, .205, AMB, HONEY, spin=i)
    face(S, x, y, z, N, M, lon, lat, p)

def face(S, x, y, z, N, M, lon, lat, p):
    """The bowed head: a wide stone muzzle with tusks, ram's horns curling round the cheeks, light under the brow."""
    tone = S.tone; W = np.abs(lon) * np.cos(lat); H = lat - .02; near = z > .1
    f = poly(W, H, [(0, -.46), (.24, -.42), (.38, -.24), (.40, .04), (.30, .24), (0, .30)]); S.put(f, .150, rough(p, BAS * 1.15) if tone else 0, bev=.10, low=.08, mask=near); e, i = grain(.12, 53).at(p); S.line(e, w=.005, deep=.008, mask=near & (f < -.03))
    S.vein(np.where(near & (f < -.02) & (W > .05), H + .245 + .45 * (W - .16)**2 - .35 * np.maximum(W - .22, 0), 9), .017, LIT, deep=.020, power=.75)
    m = poly(W, H, [(0, -.20), (.15, -.19), (.23, -.08), (.17, .10), (0, .16)]); S.put(m, .205, rough(p, BAS * 1.3) if tone else 0, bev=.07, low=.06, mask=near); S.dye(near & (np.hypot((W - .085) / 1.3, H + .105) < .026), DEEP * .4)
    # tusks: a great one at each corner of the jaw, bent out and up like a boar's, a lesser one beside it
    for q, w, k in (([(.262, -.330), (.342, -.235), (.362, -.115), (.325, -.020)], .056, 30), ([(.140, -.335), (.172, -.262), (.158, -.182)], .034, 16)):
        d, t = rope(M, [at_(u / np.cos(h + .02), h + .02) for u, h in q]); S.tube(np.where(near & (t < .995), d, 9), w * (1 - .68 * t**1.3), .178, (GRAN * (.72 + .42 * step(0, .4, t) - .16 * step(.4, 1, np.sin(t * k)) * step(.7, .1, t))[:, None]) if tone else 0, high=1.5)
    S.put(poly(W, H, [(.150, .035), (.20, .100), (.345, .150), (.350, .070), (.25, .010)]), .172, DEEP * .5, bev=.012, low=.02, mask=near); S.put(poly(W, H, [(.180, .045), (.215, .086), (.325, .125), (.328, .084), (.245, .032)]), .182, HONEY, bev=.012, low=.01, glow=LIT * .9, mask=near)
    S.put(poly(W, H, [(0, .10), (.12, .085), (.20, .125), (.38, .185), (.40, .27), (.20, .30), (0, .27)]), .222, rough(p, BAS * 1.35) if tone else 0, bev=.045, low=.06, mask=near); S.vein(np.where(near & (H > .12) & (H < .27), np.abs(W - .10 - .4 * (H - .2)), 9), .009, LIT)
    d, t = rope(M, [at_(*q) for q in ((.13, .36), (.33, .47), (.55, .42), (.68, .22), (.62, .0), (.47, -.04), (.42, .09))]); w = .098 * (1 - .72 * t); S.tube(np.where(t < .998, d, 9), w, .150, (ramp(t, GRAN * .85, GRAN, GRAN * 1.2) * np.where(np.abs((t * 13) % 1 - .5) < .11, .55, 1)[:, None]) if tone else 0, high=1.15)

def crown(L, seeds=((0, .97, .20, .10, .30), (0, .98, -.12, .155, .40), (0, .80, -.55, .130, .36), (.26, .90, .04, .115, .33), (.30, .82, -.34, .130, .37), (.52, .76, -.06, .090, .25), (.22, .62, -.72, .095, .27), (.55, .62, -.42, .095, .27))):
    """The crown of crystals, `L` times as long as in the closed ball."""
    def f(p):
        res = []
        for i, (x, y, z, r, l) in enumerate(seeds):
            for s in ((1,) if x == 0 else (1, -1)):
                o = unit(np.array([x * s, y, z])); k = 1 + .10 * np.sin(i * 2.3 + s); res.append(shard(p, o * .86, unit(o + [.10 * s * (x > 0), .30, -.12]), r, l * L * k, AMB, HONEY, 6, i * .7 + s, .38))
                for j in range(2): e = unit(np.cross(o, [np.sin(i + j * 3), .3, np.cos(i + j * 3)])); res.append(shard(p, (o + e * r * 1.05) * .87, unit(o + e * .75), r * .45, l * .55 * (.8 + .2 * L), AMB, HONEY, 6, i + j, .38))
        return res
    return f
def nose(p): return [shard(p, (0, .12, 1.00), (0, .50, 1), .074, .24, AMB, HONEY, 6, .3, .4)]

HEAD = np.array([0, .16, 1.20])
def head(p):
    q = p - HEAD; x, y, z = q.T; m = np.c_[np.abs(x), y, z]; n = len(p); hide = rough(p, BAS * 1.05); sc, sg = stone(p, BAS * 1.2, .20)
    skull = ellipsoid(q, (0, .02, -.04), (.300, .245, .28)); muz = box(q - [0, -.035, .22], (.165, .105, .20), .07); top = melt(skull, muz, .10); u, w = turn(z + .02, y + .13, -.16); jaw = box(np.c_[x, w + .055, u - .17], (.170, .058, .225), .05); mouth = ellipsoid(q, (0, -.15, .17), (.150, .065, .21)); hide = np.array(hide); hide[np.hypot((m[:, 0] - .085) / 1.2, y - .005) + .5 * (z < .40) < .026] = DEEP * .4
    cap = np.maximum(melt(ellipsoid(q, (0, .045, -.03), (.325, .262, .30)), box(q - [0, .0, .20], (.150, .100, .19), .06), .08), .085 - y - .4 * np.clip(z - .08, 0, .3)); eu, ev = turn(z - .185, y - .045, -.32); eye = ellipsoid(np.c_[m[:, 0], ev, eu], (.250, 0, 0), (.055, .038, .076)); sock = ellipsoid(np.c_[m[:, 0], ev, eu], (.232, 0, 0), (.060, .056, .100)); brow, _ = limb(m, [(.09, .135, .32), (.21, .150, .235), (.31, .165, .07), (.33, .17, -.10)], (.044, .058, .060, .04))
    tusk = [horn(m, [(.185, -.16, .24), (.245, -.13, .32), (.265, -.02, .39), (.250, .09, .42)], (.056, .052, .038, .014), GRAN * 1.15, 4), horn(m, [(.095, -.17, .37), (.115, -.09, .435), (.105, -.01, .445)], (.036, .030, .012), GRAN * 1.2, 3)]
    ram = horn(m, [(.16, .22, -.02), (.32, .36, -.12), (.52, .36, -.20), (.64, .18, -.16), (.62, -.04, -.02), (.50, -.12, .12), (.42, -.04, .22), (.44, .06, .26)], (.105, .112, .110, .098, .082, .062, .042, .016), GRAN, 14); teeth = np.min([ellipsoid(m, (xx, -.135, zz), (.024, .038, .026)) for xx, zz in ((.150, .13), (.150, .30), (.05, .40))], 0)
    cr = [shard(q, (0, .07, .34), (0, 1, .45), .085, .34, AMB, HONEY, 6, .2, .42), shard(q, (0, .24, .12), (0, 1, .1), .070, .26, AMB, HONEY, 6, .8, .42)] + [shard(q, (.11 * s, .22, .02), (.35 * s, 1, -.2), .052, .20, AMB, HONEY, 6, 1.4, .42) for s in (1, -1)]
    nk, t = limb(p, [(0, .02, .64), (0, .08, .90), (0, .14, 1.08)], (.345, .290, .245)); return [(top, hide), (jaw, sc, sg), (mouth, LIT, .4), (teeth, GRAN * 1.2), (sock, DEEP * .5), (eye, HONEY, .9), (cap, sc, sg), (brow, rough(p, BAS * 1.5))] + tusk + [ram] + cr + [(nk, *stone(p, BAS, .17))]

OUT = .40; TIP = .22
def place(s):
    """The shield pushed out sideways and leant a little: back to where it lies on the closed ball."""
    def f(p): q = p * [s, 1, 1] - [R0 + OUT, .02, 0]; u, v = turn(q[:, 0], q[:, 1], -TIP); return (np.c_[u + R0, v + .02, q[:, 2]]) * [s, 1, 1]
    return f
def cap(s):
    """What belongs to the shield, seen from the closed ball."""
    def f(q): r = np.maximum(np.linalg.norm(q, axis=1), 1e-6); return (np.arccos(np.clip(s * q[:, 0] / r, -1, 1)) - CAP - .004) * np.minimum(r, 1.1)
    return f
def shafts(s):
    def f(q): return [shard(q, (s * .84, .02 + .20 * np.sin(i * 2.09 + .5), .20 * np.cos(i * 2.09 + .5)), (-s, .10, 0), .062, .62, HONEY, AMB, 6, i, .42) for i in range(3)]
    return f
def leg(front):
    s = 1 if front else -1; foot = np.array([.74, -1.24, .74 if front else -.66]); big = 1.12 if front else .94
    def f(p):
        q = p - foot; x, y, z = q.T; r = np.hypot(x, z); t = np.arctan2(z, x); hip = np.array([.62, -.52, .56 * s]); sh = limb(p, [hip, (foot + hip) / 2 + [.05, .08, .03 * s], foot + [0, .20, 0]], (.255 * big, .205 * big, .190 * big))[0]; c1, g1 = stone(p, BAS, .15, w=.009)
        res = [(np.maximum(sh, -y), c1, g1)]; c2, g2 = stone(p, BAS * 1.35, .30, w=.012)
        for i, (yy, rr, h) in enumerate(((.60, .295, .115), (.34, .265, .095))):  # slabs of rock stacked down the leg
            k = np.floor(t / (2 * np.pi) * 6 + i * .5); e = np.abs(((t / (2 * np.pi) * 6 + i * .5) % 1) - .5); d = np.maximum(np.maximum(r - (rr + .022 * np.sin(k * 2.6 + i)) * big, np.abs(y - yy * (.95 if front else .9) - .018 * np.sin(k * 1.7)) - h), (e - .465) * r); res.append((d * .85, c2, g2))
        fx = turn(z * s, x, .20 if front else .0); fq = np.c_[fx[1], y, fx[0]] if front else np.c_[turn(z, x, .12)[1], y, turn(z, x, .12)[0]]; res += hewn(fq / big, (c2 * .92, g2), AMB)
        for i, (dx, yy, dz, rr, L) in enumerate(((.24, .66, .08 * s, .085, .30), (.20, .60, -.14 * s, .062, .22), (.16, .68, .20 * s, .060, .20))): res.append(shard(p, foot + [dx * big * .8, yy, dz], (1, .75, dz * 2.5), rr, L, AMB, HONEY, 6, i, .4))
        return res
    return f
TAIL = [(0, -.18, -.78), (0, -.34, -1.14), (0, -.44, -1.50), (0, -.30, -1.84), (0, -.02, -2.02)]
def tail(p):
    c = curve(TAIL, 9); rad = (.265, .230, .185, .150, .125); d, t = chain(p, c, thick(len(c), *rad)); res = [(d, *stone(p, BAS, .15, w=.009))]; T = np.gradient(c, axis=0); c2, g2 = stone(p, BAS * 1.35, .30, w=.012)
    for i, k in enumerate((.14, .34, .54, .74)):
        j = int(k * (len(c) - 1)); f = unit(T[j]); s = (p - c[j]) @ f; w = p - c[j] - s[:, None] * f; rr = np.linalg.norm(w, axis=1); r0 = np.interp(k, np.linspace(0, 1, 5), rad); res.append((np.maximum(rr - r0 - .048, np.abs(s) - .082) * .9, c2, g2)); up = unit(np.array([0, 1., 0]) - f[1] * f)
        for a in (0, .75, -.75): res.append(shard(p, c[j] + (up * np.cos(a) + [np.sin(a), 0, 0]) * r0 * .9, up * np.cos(a) + [np.sin(a), 0, 0] - f * .25, .058 if a else .080, (.20 if a else .30) * (1 - .25 * k), AMB, HONEY, 6, i + a, .4))
    e = c[-1] + [0, .10, -.03]; g, _ = grain(.20, 47).at(p); res.append(((np.linalg.norm(p - e, axis=1) - .205 - .022 * step(0, .035, g)) * .85, c2, g2))
    for i, u in enumerate(((0, 1, -.1), (.55, .85, .2), (-.55, .85, .2), (.75, .55, -.5), (-.75, .55, -.5), (0, .55, -1), (.95, .05, .1), (-.95, .05, .1), (0, .5, .9), (.6, -.1, -.9), (-.6, -.1, -.9), (0, -.45, -1))): u = unit(np.array(u, float)); res.append(shard(p, e + u * .13, u, .088 - .02 * (i % 3 == 2), (.50, .38, .38, .34, .34, .38, .30, .30, .28, .28, .28, .26)[i], AMB, HONEY, 6, i * .6, .4))
    return res

def ball(faces, node, parted=False): return body('body', lambda S, *n: plates(S, *n, False, parted), R0, faces, node=node, col=DEEP, rim=GRAN)
def closed_parts(faces=56000): c = crown(1.35); return [ball(faces, 'all'), P('crown', lambda p: c(p) + nose(p), (-.90, -.04, -1.16), (.90, 1.46, 1.30), .010, 9000, 'all')]
def open_parts(faces=36000):
    whole = ball(9, '', True); sides = [peel(f'shield_{k}', whole, cap(s), place(s), (.90, -.72, -.66) if s > 0 else (-1.72, -.72, -.66), (1.72, .74, .66) if s > 0 else (-.90, .74, .66), 9000, f'shield_{k}', DEEP * 1.3, deep=.10) for k, s in (('l', 1), ('r', -1))]
    out = [body('body', lambda S, *n: plates(S, *n, True), R0, faces, node='body', col=DEEP, rim=GRAN), P('crown', crown(1.9), (-1.10, .10, -1.46), (1.10, 1.92, .62), .012, 9000, 'crown'), P('head', head, (-.80, -.38, .26), (.80, .82, 1.80), .011, 15000, 'head')] + sides
    for k, s in (('l', 1), ('r', -1)): sh = shafts(s); out.append(P(f'shaft_{k}', (lambda sh, pl: lambda p: sh(pl(p)))(sh, place(s)), (.52, -.34, -.34) if s > 0 else (-1.36, -.34, -.34), (1.36, .44, .34) if s > 0 else (-.52, .44, .34), .011, 700, f'shield_{k}'))
    for nm, fr in (('f', True), ('b', False)): z = (.14, 1.32) if fr else (-1.16, -.16); f = leg(fr); out += [P(f'leg_{nm}l', f, (.26, -1.27, z[0]), (1.42, -.20, z[1]), .012, 6500, f'leg_{nm}l'), P(f'leg_{nm}r', mirror(f), (-1.42, -1.27, z[0]), (-.26, -.20, z[1]), .012, 6500, f'leg_{nm}r')]
    return out + [P('tail', tail, (-.64, -.76, -2.62), (.64, .72, -.44), .012, 11000, 'tail')]
F = np.array([-1, 1, 1]); SHIELD = np.array([R0 + OUT, .02, 0])
MOVES = dict(crown=dict(at=(0, 0, 0), fold=(0, -.20, .04)), head=dict(at=HEAD, fold=HEAD - [0, .06, .66]), shield_l=dict(at=SHIELD, fold=(R0, .02, 0), turn=(2, TIP)), shield_r=dict(at=SHIELD * F, fold=(-R0, .02, 0), turn=(2, -TIP)), tail=dict(at=(0, -.18, -.78), fold=(0, .06, .56)),
    **{f'leg_{k}{s}': dict(at=(sx * .62, -.52, sz * .56), fold=(sx * .28, -.02, sz * .26)) for k, sz in (('f', 1), ('b', -1)) for s, sx in (('l', 1), ('r', -1))})
LIFT = 1.24 - .944
if __name__ == '__main__': run(closed_parts, open_parts, MOVES, LIFT, metal=.03, rough=.80)
