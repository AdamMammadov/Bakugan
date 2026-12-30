"""
Embral's ball, the game's own design. Closed: the fire wyvern curled up, its horned head laid on its gold chest plates,
black gauntlets cracked with lava in front, its wings folded down both sides and its burning tail wrapped round below.
Open: the ball stands on two broad legs, head up on its neck, wings spread, tail alight behind it.
"""
from beast import *
from plates import feather, rope

RED, DARK, SKIN = np.array([176, 26, 26.]), np.array([112, 16, 22.]), np.array([128, 16, 48.])
BLK, GOLD, BONE = np.array([34, 30, 34.]), np.array([232, 170, 50.]), np.array([228, 214, 190.])
HOT, SUN, EMB = np.array([255, 122, 22.]), np.array([255, 200, 66.]), np.array([214, 44, 14.])
R0 = .90
def flame(t): return ramp(t, SUN, [255, 160, 36], HOT, EMB, EMB * .85)
def lava(p, base=BLK, **k): return molten(p, base, HOT, **k)

def plates(S, x, y, z, opened):
    n = len(x); N = np.c_[x, y, z]; ax = np.abs(x); M = np.c_[ax, y, z]; lon = np.arctan2(x, z); lat = np.arcsin(np.clip(y, -1, 1)); tone = S.tone
    rho = np.arccos(np.clip(ax, -1, 1)); q = np.maximum(np.hypot(y, z), 1e-6); a, b = rho * z / q, rho * y / q; U, V = lon * np.cos(lat * .75), lat; W = np.abs(U); front = z > -.05
    if tone: lc, lg = lava(N * R0); lc_, lg_ = lc, lc * lg[:, None]
    def lavaplate(d, top, **k): S.put(d, top, lc_ if tone else BLK, **k); (S.g.__setitem__(d <= 0, lg_[d <= 0]) if tone else None)
    def cracks(m, w=.012):
        e, i = grain(.26, 3).at(N * R0); S.vein(e / (step(-.62, -.12, bumps(np.abs(N * R0) + 3.1, 3.2)) + .02), w, HOT, deep=.012, mask=m)
    # red hide under everything
    S.scales(lon * 1.0, lat, .150, .085, .046, RED * .92, np.ones(n, bool), alt=DARK)
    # gold plates down the chest and belly
    for i in range(9):
        c = -.02 - .135 * i; w = .345 - .012 * i; f = V - c + .10 * (U / .3)**2; S.put(np.maximum(np.abs(f) - .064, W - w), .088 + .002 * i, GOLD * (1.0 - .035 * i), bev=.035, low=.035, mask=front | (lat < -1)); S.line(W - w + .055, w=.005, deep=.008, mask=(np.abs(f) < .06) & front)
    if not opened: limbs(S, a, b, N, lavaplate, cracks)
    # the back: a ridge of black plates down the spine
    bl = np.arctan2(x, -z) * np.cos(lat); back = z < .15; bw = np.abs(bl)
    if not opened:
        # the wing folded down the side: five black fingers from the shoulder, dark red skin pleated between them
        jx, jy = -.10, .56; r = np.hypot(a - jx, b - jy); t = np.mod(np.arctan2(b - jy, a - jx), 2 * np.pi); B = np.array([2.72, 3.10, 3.50, 3.92, 4.36]); Ls = np.array([1.02, 1.34, 1.42, 1.30, 1.04])
        k = np.clip(np.searchsorted(B, t) - 1, 0, 3); f = np.clip((t - B[k]) / (B[k + 1] - B[k]), 0, 1); R = Ls[k] * (1 - f) + Ls[k + 1] * f - .24 * np.sin(np.pi * f)**.8
        d = np.maximum.reduce([r - R, (B[0] - t) * r, (t - B[-1]) * r]); c = 0
        if tone: c = ramp(r / 1.4, SKIN * .62, SKIN, SKIN * 1.25, EMB * .72); c = c * (1 - .35 * np.sin(np.pi * f)**2)[:, None]
        S.put(d, .084, c, bev=.02, low=.02, extra=.030 * (1 - np.sin(np.pi * f))); mm = d < -.01
        for o in (.33, .67): S.vein((f - o) * r * .38 + .012 * np.sin(r * 19 + k), .008, HOT, power=.8, deep=.004, mask=mm & (r > .55 + .2 * o))
        for j, (g, L) in enumerate(zip(B, Ls)): u, v = turn(a - jx, b - jy, g); S.tube(np.where(u > 0, np.abs(v), r), np.interp(u, [0, L], [.050, .016]) * (u < L + .02), .112 + .003 * j, BLK * 1.15, high=.7)
        S.put(r - .150, .150, BLK * 1.1, bev=.06, low=.05); S.gem(a - jx, b - jy, .070, .150, HOT, rim=GOLD, rimw=.026, power=.95)
    for i in range(9):
        c = 1.50 - .24 * i; cz = np.arctan2(y, -z); f = cz - c; w = .15 - .006 * i; S.put(np.maximum(np.abs(ax) - w * np.clip(1.15 - (f + .12) / .27, 0, 1)**.6, np.abs(f) - .135), .110 + .002 * i, BLK * 1.1, bev=.05, low=.05, extra=.045 * step(.14, 0, ax) * step(-.12, .08, f), mask=(z < .12) & (c > (-.6 if opened else -.9)))
    if not opened:
        # the tail, wrapped from the back round under the left side, alight at its end
        d, t = rope(N, [(0, -.45, -.95), (.42, -.70, -.72), (.74, -.80, -.12), (.46, -.92, .42), (-.10, -.88, .62)]); w = np.interp(t, [0, .06, .7, 1], [.03, .150, .092, .05]); c = 0
        if tone: c = np.where((np.abs((t * 22) % 1 - .5) < .10)[:, None], RED * .5, RED)
        S.tube(d, w * (t < .97), .074, c, high=.95)
        for i, (at, sz) in enumerate(((.66, .15), (.74, .19), (.82, .22), (.90, .23), (.97, .22))):
            pt = curve([(0, -.45, -.95), (.42, -.70, -.72), (.74, -.80, -.12), (.46, -.92, .42), (-.10, -.88, .62)], 30); j = min(int(at * (len(pt) - 1)), len(pt) - 2); o = unit(pt[j]); f = unit(pt[j + 1] - pt[j]); f = unit(f - (f @ o) * o); s_ = np.cross(o, f)
            for sg in (-1, 1): D = unit(f + sg * .75 * s_); E = np.cross(o, D); dd, tt, cc = feather(N @ D, sg * (N @ E), sz * 1.5, sz * .36, -1.1); S_flame(S, np.where(N @ o > .3, dd, 9), .124 + .007 * i, tt)
        head_plates(S, x, y, z, lon, lat)
    else:
        # neck seat, wing and arm sockets, the wells the legs come out of
        c = np.hypot(x / 1.05, z - .30); S.put(np.where(y > 0, c - .345, 9), .098, GOLD * .92, bev=.03, low=.03); S.put(np.where(y > 0, c - .285, 9), .110, BLK * 1.1, bev=.03, low=.03); S.put(np.where(y > 0, c - .22, 9), .060, DARK, bev=.02)
        for cx, cy, r, m in ((-.42, .52, .20, 0), (.30, .40, .17, 0), (.12, -.58, .30, 1)): h = np.hypot(a - cx, b - cy); S.put(h - r - .045, .112, GOLD if m == 0 else BLK * 1.2, bev=.025, low=.03); S.put(h - r, .070, BLK * .85, bev=.015)
        h = np.hypot(x, y + .30); S.put(np.where(z < 0, h - .27, 9), .110, BLK * 1.15, bev=.03, low=.03); S.put(np.where(z < 0, h - .22, 9), .070, DARK, bev=.02)
        # breast plates cracked with lava, gold at their edges, and black armour on the flanks between the sockets
        d = poly(W, V, [(.40, .62), (.70, .60), (.86, .34), (.82, .08), (.56, -.06), (.375, .04), (.375, .40)]); d = np.where(front, d, 9); S.put(d, .104, GOLD, bev=.03, low=.04); lavaplate(d + .026, .114, bev=.06, low=.04)
        for i in range(3): e = poly(W, V, [(.36, -.14 - .22 * i), (.86 - .05 * i, -.10 - .22 * i), (.84 - .06 * i, -.24 - .22 * i), (.36, -.31 - .22 * i)]); S.put(np.where(front, e, 9), .092 - .002 * i, BLK * 1.1, bev=.04, low=.04); cracks(np.where(front, e, 9) < -.02, .009)
        lavaplate(poly(a, b, [(-.86, .30), (-.66, .26), (-.42, .18), (-.30, -.10), (-.44, -.42), (-.80, -.52), (-1.10, -.30), (-1.08, .10)]), .098, bev=.05, low=.05)
        lavaplate(poly(a, b, [(-.50, -.60), (-.30, -.86), (-.40, -1.16), (-.86, -1.0), (-.98, -.66)]), .088, bev=.05, low=.045)

def limbs(S, a, b, N, lavaplate, cracks):
    # hind leg folded up: thigh, black knee, shin, foot with blunt toes
    S.put(np.hypot((a + .10) / 1.12, b + .56) - .40, .082, RED, bev=.12, low=.07); th = np.hypot((a + .10) / 1.12, b + .56) - .40
    e, i = grain(.085, 5).at(N * R0); S.line(e, w=.006, deep=.008, mask=th < -.02)
    k = poly(a, b, [(.14, -.30), (.42, -.36), (.52, -.58), (.40, -.80), (.16, -.74), (.06, -.52)]); S.put(k, .118, BLK, bev=.05, low=.05); cracks(k < -.02)
    S.put(poly(a, b, [(-.44, -.80), (.06, -.92), (.44, -.92), (.62, -1.04), (.40, -1.20), (-.10, -1.18), (-.50, -1.0)]), .084, DARK, bev=.05, low=.045)
    for i, (cx, cy) in enumerate(((.66, -.93), (.70, -1.06), (.62, -1.19))): u, v = turn(a - cx, b - cy, -.30 - .1 * i); S.put(box2(u, v, .135, .056, .05), .104, RED * 1.02, bev=.05, low=.05); S.put(box2(u - .105, v, .050, .046, .04), .116, BLK * 1.3, bev=.03, low=.03)
    # shoulder: three black plates one under the other, cracked with lava
    for i in range(3):
        c, w, h = .02 + .175 * i, .40 - .045 * i, .30; e = np.abs(a - .30) / w; d = np.maximum(np.abs(a - .30) - w * np.clip((.98 - b) / .42, 0, 1)**.5, np.maximum(c + .16 * e**1.6 - .10 * (e < 9) - b, b - .92)) * .9
        S.put(d, .108 + .014 * i, GOLD, bev=.03, low=.04); lavaplate(d + .026, .114 + .014 * i, bev=.05, low=.03)
    # forearm: elbow, black gauntlet with gold edges, fist on the chest
    g = poly(a, b, [(.42, .16), (.98, .13), (1.05, -.06), (1.0, -.27), (.44, -.28), (.34, -.06)]); S.put(np.hypot(a - .42, b + .04) - .17, .090, RED, bev=.06, low=.05); lavaplate(g, .112, bev=.05, low=.05)
    for c in (.50, .93): S.put(np.maximum(np.abs(a - c + .04 * b) - .026, np.abs(b + .06) - .195), .128, GOLD, bev=.02, low=.022)
    for i in range(4): S.put(box2(a - 1.13, b - .070 + .090 * i, .125, .042, .038), .122 + .008 * (i in (1, 2)), RED * 1.08, bev=.042, low=.05); S.put(box2(a - 1.225, b - .070 + .090 * i, .034, .032, .028), .136 + .008 * (i in (1, 2)), BLK * 1.3, bev=.025, low=.025)

def S_flame(S, d, top, t):
    m = d <= 0
    if S.tone: c = flame(t)
    S.put(d, top, c if S.tone else 0, bev=.03, low=.03)
    if S.tone: S.g[m] = c[m] * .5

def head_plates(S, x, y, z, lon, lat):
    """The head laid down on the chest: a long snout between two cheek plates, black brow, gold horns over the crown."""
    N = np.c_[x, y, z]; ax = np.abs(x); W = np.abs(lon * np.cos(lat) * .92); H = (lat - .60) * .90; near = z > .05; n = len(x)
    # flames between the horns, laid back over the crown
    cz = np.arctan2(-z, y)
    for i, (o, L, w, y0) in enumerate(((.30, .62, .085, -.10), (.17, .82, .100, -.16), (.0, 1.02, .115, -.24))):
        d, t, c = feather(cz - y0, (ax - o) if o else x, L, w, .30 if o else 0.); S_flame(S, np.where(y > 0, d, 9), .118 + .016 * i, t)
    M = np.c_[ax, y, z]
    for i, (pts, r0, top, m) in enumerate((([(.36, .74, .58), (.56, .76, .30), (.70, .70, -.06), (.72, .62, -.36)], .050, .128, 5), ([(.20, .88, .44), (.33, .95, .10), (.44, .88, -.24), (.46, .74, -.56)], .074, .140, 6))):
        d, t = rope(M, pts); r = r0 * (1 - .86 * t**1.6); S.tube(d, r * (t < .995), top - .040, (np.where(((np.abs((t * m * 1.6) % 1 - .5) < .10) & (t < .7))[:, None], GOLD * .5, ramp(t, GOLD * .8, GOLD, GOLD * 1.12))) if S.tone else 0, high=1.25)
    # jaw, cheeks, face
    S.put(poly(W, H, [(0, -.52), (.10, -.50), (.17, -.32), (.25, -.10), (.20, .06), (0, .06)]), .112, DARK, bev=.05, low=.05, mask=near)
    f = poly(W, H, [(0, .26), (.17, .24), (.24, .06), (.185, -.10), (.125, -.24), (.115, -.40), (.07, -.465), (0, -.475)]); snout = np.clip(1 - (W / .115)**2, 0, 1) * step(.16, -.16, H)
    S.put(f, .128, RED * 1.06, bev=.055, low=.05, extra=.052 * snout + .02 * step(.12, .02, W) * step(-.1, .2, H), mask=near); m = (f < 0) & near
    e, i = grain(.07, 5).at(N * R0); S.line(e, w=.005, deep=.006, mask=m & (H > -.24) & (f < -.02)); S.line(W - .018, w=.006, deep=.008, mask=m & (H < .02) & (H > -.36))
    S.line(f + .034, w=.007, deep=.016, mask=m & (H < -.13)); S.dye(near & (np.hypot((W - .050) / 1.0, (H + .405) / 1.5) < .020), BLK * .4)
    c = poly(W, H, [(.19, .06), (.32, .16), (.36, -.04), (.28, -.22), (.17, -.30), (.15, -.17)]); S.put(c, .134, BLK * 1.1, bev=.04, low=.04, mask=near); e, i = grain(.26, 3).at(N * R0); S.vein(W - .235 - .10 * (H + .1), .010, HOT, mask=near & (c < -.03))
    # eyes: slanted, burning, under a black brow
    S.put(poly(W, H, [(.060, -.030), (.115, .018), (.205, .072), (.215, .020), (.150, -.050), (.085, -.062)]), .146, BLK * .6, bev=.01, low=.02, mask=near)
    e = poly(W, H, [(.080, -.030), (.125, .006), (.196, .048), (.196, .018), (.145, -.036), (.095, -.046)]); S.put(e, .150, SUN, bev=.012, low=.01, glow=SUN * .95, mask=near)
    b = poly(W, H, [(0, .02), (.045, -.03), (.11, .024), (.23, .095), (.33, .22), (.28, .27), (.17, .20), (.08, .14), (0, .22)]); S.put(b, .172, BLK * 1.15, bev=.03, low=.035, mask=near)
    S.put(poly(W, H, [(0, .16), (.045, .09), (.030, -.02), (0, -.07)]), .190, GOLD, bev=.025, low=.025, mask=near)

# ---- the pieces of the open form
HEAD = np.array([0, 1.36, .66])
def head(p):
    q = p - HEAD; x, y, z = q.T; m = np.c_[np.abs(x), y, z]; n = len(p); hide = scaly(p, RED)
    skull = ellipsoid(q, (0, .02, -.03), (.170, .165, .21)); snout = ellipsoid(q, (0, -.03, .20), (.110, .088, .215)); nose = ellipsoid(m, (.040, .008, .355), (.052, .046, .058)); top = melt(melt(skull, snout, .09), nose, .04)
    u, w = turn(z + .02, y + .075, -.20); jaw = ellipsoid(np.c_[x, w, u], (0, -.035, .17), (.092, .044, .215)); mouth = ellipsoid(q, (0, -.075, .15), (.082, .055, .17))
    c = hide.copy(); c[np.hypot(m[:, 0] - .040, y - .036) < .016] = BLK * .5
    eu, ev = turn(z - .150, y - .062, -.42); eye = ellipsoid(np.c_[m[:, 0], ev, eu], (.128, 0, 0), (.046, .036, .066)); sock = ellipsoid(np.c_[m[:, 0], ev, eu], (.116, 0, -.005), (.050, .052, .088))
    brow, _ = limb(m, [(.035, .085, .245), (.112, .128, .185), (.178, .180, .04), (.215, .245, -.10)], (.028, .036, .042, .018)); ridge, _ = limb(q, [(0, .055, .30), (0, .115, .16), (0, .175, 0), (0, .19, -.14)], (.022, .036, .044, .03))
    cheek = np.maximum(ellipsoid(m, (.135, -.030, -.010), (.066, .115, .150)), -.02 - m[:, 0]); cc, cg = lava(p, size=.16, w=.009)
    h1, c1 = horn(m, [(.095, .15, -.08), (.17, .30, -.20), (.26, .39, -.42), (.27, .52, -.62)], (.062, .056, .036, .010), GOLD); h2, c2 = horn(m, [(.15, .02, -.12), (.26, .08, -.26), (.33, .20, -.40)], (.046, .034, .009), GOLD, 7)
    fl = np.full(n, 9.); ft = np.zeros(n)
    for o, a, L, w0 in ((0, .10, .50, .060), (0, -.04, .56, .064), (0, -.17, .48, .058), (.075, .02, .38, .046), (.075, -.12, .40, .048)):
        d, t = limb(m if o else q, [(o, .12, a), (o * 1.5, .12 + L * .45, a - .05), (o * 1.4, .12 + L * .78, a - .20), (o * 1.9, .12 + L, a - .22)], (w0, w0 * .95, w0 * .55, .008)); ft = np.where(d < fl, t, ft); fl = np.minimum(fl, d)
    nk, t = limb(p, [(0, .72, .26), (0, .92, .46), (0, 1.12, .48), (0, 1.32, .56)], (.262, .200, .158, .140)); lead = p[:, 2] - np.interp(t, [0, .33, .66, 1], [.26, .46, .48, .56]); under = lead > .03; nk = nk - .016 * step(.0, .05, lead) * np.abs(np.sin(np.pi * 11 * t))**.6 * (np.abs(x) < .125); nc = scaly(p, RED); g = under & (np.abs(x) < .120); band = np.abs(np.sin(np.pi * 11 * t)) < .16; nc[g] = GOLD; nc[g & band] = GOLD * .4; nc[(np.abs(np.abs(x) - .115) < .007) & under] = DARK * .4
    sp = np.min([limb(p, [(0, yy, zz), (0, yy + .10, zz - .15), (0, yy + .22, zz - .20)], (.055, .036, .008))[0] for yy, zz in ((.90, .28), (1.05, .34), (1.20, .40))], 0)
    return [(top, c), (jaw, hide * .92), (mouth, np.array([92, 10, 18.])), (sock, BLK * .8), (eye, SUN, .95), (brow, BLK * 1.25), (ridge, GOLD), (cheek, cc, cg), (h1, c1), (h2, c2), (fl, flame(ft), .5), (nk, nc), (sp, BLK * 1.2)]

ROOT = np.array([.62, .66, -.42])
def skin(u, v, near, r, a, w):
    c = ramp(np.hypot(u, v) / 1.9, SKIN * .62, SKIN, SKIN * 1.22, EMB * .82); c = c * (1 - .30 * np.clip(near / .2, 0, 1))[:, None]; k = np.zeros(len(u))
    for f in (-.62, -.28, .10, .42): k = np.maximum(k, (1 - step(.003, .010, np.abs((a - f + .9 - .05 * np.sin(r * 14)) * r))) * step(.35, .6, r))
    return c * (1 - k[:, None]) + HOT * k[:, None], k * .8
def wing(p):
    bone = lambda q, t: lava(q, BLK * 1.1, size=.20, w=.008)
    R = batwing(p, ROOT, (.74, .70), [(1.66, .92), (1.72, .22), (1.36, -.34), (.80, -.62)], (.10, -.30), skin, bone, knuckle=GOLD); q = p - ROOT
    d, c = horn(np.c_[q[:, 0], q[:, 1], q[:, 2] + .34 * np.maximum(q[:, 0], 0)], [(.72, .72, 0), (.70, .88, .03), (.60, .99, .05)], (.056, .040, .012), BONE, 0); return R + [(d, c), (sphere(q, (0, 0, 0), .15), BLK * 1.2)]
def arm(p):
    s, e, w = np.array([.70, .46, .44]), np.array([.98, .12, .60]), np.array([.86, .04, 1.02]); ax = unit(w - e); L = np.linalg.norm(w - e); t = (p - e) @ ax; r = np.linalg.norm(p - e - t[:, None] * ax, axis=1); n = len(p); res = []
    sd = unit(np.cross([0, 1., 0], ax)); up = np.cross(ax, sd); h = p - w; q = np.c_[h @ sd, h @ up, h @ ax]
    for i, (rr, o) in enumerate(((.250, 0), (.205, .075), (.150, .135))): b = p - s - np.array([.35, .85, 0]) * o; a_ = b @ unit(np.array([.55, .83, 0])); res.append((np.maximum(np.abs(np.linalg.norm(b, axis=1) - rr) - .022, .02 - a_ + .04 * i), *lava(p, BLK * 1.1, size=.18, w=.010)))
    res += [(limb(p, [s, (s + e) / 2 + [.04, 0, 0], e], (.120, .108, .100))[0], scaly(p, RED))]; g = np.maximum(r - np.interp(t, [0, L], [.142, .108]), np.maximum(-.05 - t, t - L + .03)); res.append((g * .95, *lava(p, BLK * 1.1, size=.18, w=.010)))
    for k in (-.03, L - .05): res.append((np.maximum(r - np.interp(k, [0, L], [.156, .124]), np.abs(t - k) - .024) - .004, GOLD))
    res.append((ellipsoid(q, (0, 0, .055), (.105, .090, .085)), scaly(p, RED)))
    for i in range(4): f = limb(q, [(-.078 + .052 * i, .045, .10), (-.080 + .053 * i, .030, .175), (-.076 + .051 * i, -.045, .190)], (.034, .034, .030)); c = np.where((f[1] > .72)[:, None], BLK * 1.3, RED * 1.02); res.append((f[0], c))
    f = limb(q, [(-.085, -.02, .05), (-.115, -.055, .12), (-.055, -.075, .165)], (.036, .034, .028)); res.append((f[0], np.where((f[1] > .72)[:, None], BLK * 1.3, RED * 1.02))); return res
FOOT = np.array([.62, -1.26, .34])
def leg(p):
    q = p - FOOT; u, w = turn(q[:, 2], q[:, 0], .30); f = np.c_[w, q[:, 1], u]; hide = scaly(p, RED); th = ellipsoid(p, (.56, -.52, .20), (.265, .335, .33)); sh = limb(p, [(.58, -.72, .34), (.62, -.94, .22), FOOT + [0, .12, .0]], (.165, .125, .120))[0]
    kn = np.maximum(ellipsoid(p, (.60, -.66, .44), (.190, .185, .130)), .36 - p[:, 2] + .3 * np.abs(p[:, 0] - .6)); c, g = lava(p, BLK * 1.1, size=.18, w=.010); y = q[:, 1]; r = np.hypot(q[:, 0], q[:, 2] + .02)
    gr = np.maximum(r - .150, np.abs(y - .235) - .050) - .006; shin = np.maximum(ellipsoid(p, (.62, -.90, .315), (.120, .165, .085)), .26 - p[:, 2])
    return [(th, hide), (sh, hide), (kn, c, g), (shin, c, g), (gr, GOLD)] + [(d * .9, c_) for d, c_ in toes(f, RED, BLK * 1.3, 3, .46, 1.18)]
TAIL = [(0, -.28, -.78), (0, -.56, -1.16), (.10, -.94, -1.42), (.36, -1.10, -1.66), (.74, -.98, -1.78), (.98, -.62, -1.72)]
def tail(p):
    c = curve(TAIL, 9); d, t = chain(p, c, thick(len(c), .225, .185, .150, .115, .085, .050)); hide = scaly(p, RED); n = len(p); band = (np.abs((t * 24) % 1 - .5) < .06); hide[band] *= .55; res = [(d, hide)]; fl = np.full(n, 9.); ft = np.zeros(n); sp = np.full(n, 9.)
    T = np.gradient(c, axis=0)
    for k in np.linspace(.08, .60, 7): j = int(k * (len(c) - 1)); f = unit(T[j]); o = unit(np.cross(np.cross(f, [0, 1., 0]), f)); r0 = np.interp(k, [0, 1], [.21, .06]); sp = np.minimum(sp, limb(p, [c[j] + o * r0 * .6, c[j] + o * (r0 + .07) + f * .05, c[j] + o * (r0 + .13) + f * .13], (.060, .040, .010), 5)[0])
    for i, (k, s, L) in enumerate(((.70, 1, .34), (.74, -1, .30), (.80, 1, .42), (.84, -1, .36), (.90, 1, .50), (.92, -1, .38), (.985, .5, .60), (.985, -.7, .44), (.96, 0, .50))):
        j = int(k * (len(c) - 1)); f = unit(T[j]); o = unit(np.cross(np.cross(f, [0, 1., 0]), f)) * s; D = unit(o * .9 + f * .75); e = c[j]; g, a = limb(p, [e, e + D * L * .5 + [0, .03, 0], e + D * L * .8 + [0, .12, 0], e + D * L + [0, .24, 0]], (.080, .072, .042, .008), 6); ft = np.where(g < fl, a, ft); fl = np.minimum(fl, g)
    return res + [(sp, BLK * 1.2), (fl, flame(ft), .5)]

def closed_parts(faces=56000): return [body('body', lambda S, *n: plates(S, *n, False), R0, faces, node='all', col=DARK * .5, rim=GOLD)]
def open_parts(faces=40000):
    fr = furrow(.06)
    return [body('body', lambda S, *n: plates(S, *n, True), R0, faces, node='body', col=DARK * .5, rim=GOLD),
        P('head', head, (-.52, .42, -.32), (.52, 2.08, 1.16), .010, 15000, 'head'),
        P('wing_l', wing, (.40, -.10, -1.20), (2.46, 1.76, -.18), .0115, 9000, 'wing_l'), P('wing_r', mirror(wing), (-2.46, -.10, -1.20), (-.40, 1.76, -.18), .0115, 9000, 'wing_r'),
        P('arm_l', arm, (.40, -.18, .12), (1.24, .84, 1.30), .010, 7000, 'arm_l'), P('arm_r', mirror(arm), (-1.24, -.18, .12), (-.40, .84, 1.30), .010, 7000, 'arm_r'),
        P('leg_l', leg, (.24, -1.29, -.20), (.98, -.12, .94), .011, 6000, 'leg_l'), P('leg_r', mirror(leg), (-.98, -1.29, -.20), (-.24, -.12, .94), .011, 6000, 'leg_r'),
        P('tail', tail, (-.36, -1.34, -2.20), (1.60, .20, -.50), .012, 10000, 'tail')]
MOVES = dict(head=dict(at=HEAD, fold=HEAD - [0, .78, .52]), wing_l=dict(at=ROOT, fold=(.40, .40, -.30), turn=(1, 1.25)), wing_r=dict(at=ROOT * [-1, 1, 1], fold=(-.40, .40, -.30), turn=(1, -1.25)),
    arm_l=dict(at=(.70, .46, .44), fold=(.30, .20, .02)), arm_r=dict(at=(-.70, .46, .44), fold=(-.30, .20, .02)), leg_l=dict(at=(.56, -.52, .20), fold=(.30, -.05, .05)), leg_r=dict(at=(-.56, -.52, .20), fold=(-.30, -.05, .05)), tail=dict(at=(0, -.28, -.78), fold=(-.15, .20, .55)))
LIFT = 1.26 - .944
if __name__ == '__main__': run(closed_parts, open_parts, MOVES, LIFT)
