"""
Leviathan Tidevane's ball, the game's own design. Closed: the sea serpent wound up into a ball, coil on coil, its head
and glowing frill laid over the top, steel and ivory horns at its shoulders. Open: it rears up out of its coils, the
frill spread round its head, trident in hand, its tail curling up behind with a broad fan at the end.
"""
from tidevane import *
from tidevane import INK, armpart, sea
from kit import STONE
STONE[0] = .46

IVORY, GLASS = np.array([232, 224, 206.]), np.array([30, 128, 214.])
R0 = .90; TALL = .40
def web(r, f, near, p):
    """The frill's skin: blue glass in cells, light running between them."""
    if PLAIN[0]: return np.zeros((len(p), 3)), np.zeros(len(p))
    d, _ = grain(.105, 12).at(p); k = 1 - step(.004, .012, d); c = ramp(r, DEEP, NAVY * 1.3, GLASS, GLASS * 1.15); return c * (1 - k[:, None]) + TIDE * k[:, None], .5 * k + .12 * step(.6, 1, r)
def wound(lon, lat): return (lat + 1.62 - lon * TALL / (2 * np.pi)) / TALL

def plates(S, x, y, z, opened):
    n = len(x); N = np.c_[x, y, z]; ax = np.abs(x); M = np.c_[ax, y, z]; lon = np.arctan2(x, z); lat = np.arcsin(np.clip(y, -1, 1)); tone = S.tone
    rho = np.arccos(np.clip(ax, -1, 1)); q = np.maximum(np.hypot(y, z), 1e-6); a, b = rho * z / q, rho * y / q; U, V = lon * np.cos(lat * .75), lat; W = np.abs(U); front = z > -.05
    # the coils: a blue back, a pale banded belly below it, one winding resting on the next
    w = wound(lon, lat); k = w - np.floor(w); dome = np.sqrt(np.clip(1 - (2 * k - 1)**2, 0, 1)); S.h = .030 + .088 * dome**.8; ring = np.floor(w); along = (lon + 2 * np.pi * ring) * np.cos(lat)
    if tone:
        c, g = sea(N * R0, NAVY * 1.1); S.c = c * (.45 + .6 * dome)[:, None]; S.g = FOAM * g[:, None]; deep = ramp(k, DEEP, NAVY, SEA * .9); S.c = np.where((g > .1)[:, None], S.c, deep * (.6 + .45 * dome)[:, None])
    e, i = grain(.060, 9).at(N * R0 * [1, 1.25, 1]); hide = (k > .40) & (k < .97); S.line(e, w=.006, deep=.006, mask=hide)
    band = (k <= .37) & (k > .04)
    if tone: S.c[band] = (PALE * (.62 + .42 * dome)[:, None])[band]; S.g[band] = 0
    cut = np.maximum(np.cos(lat), .2); m_ = np.round(34 * cut); S.line((np.mod(lon * m_ / (2 * np.pi), 1) - .5) / m_ * 2 * np.pi * cut, w=.007, deep=.012, mask=band); S.line((k - .385) * TALL, w=.010, deep=.012); S.vein((k - .60) * TALL + .012 * np.sin(lon * 17), .008, TIDE, power=.45, deep=.004, mask=(lat < .5) & (np.sin(lon * 3 + ring * 2) > .1))
    # small fins standing along the back of the windings
    f = np.mod(lon * 9 / np.pi + ring * .5, 1); S.put(np.maximum(np.abs(k - .70) * TALL - .050 * f, np.abs(f - .5) * .349 * np.cos(lat) - .115), .118, GLASS * .8, bev=.03, low=.04, extra=.028 * f, mask=(z < -.15) & (lat < .30) & (lat > -1.1) & (k > .5))
    # breast and shoulders in blue steel, tide lines on them, a stone set in the middle
    d = poly(W, V, [(0, .20), (.16, .30), (.46, .44), (.78, .40), (.86, .16), (.62, -.04), (.40, -.16), (.16, -.20), (0, -.28)]); S.put(d, .150, GOLD, bev=.03, low=.05, mask=front); S.put(d + .024, .160, STEEL, bev=.06, low=.045, mask=front); m = (d < -.05) & front
    for o in (.0, .11, .22): S.vein(np.hypot(W - .06, V - .66) - .50 - o + .016 * np.sin(W * 20 + o * 30), .009, TIDE, mask=m, deep=.008)
    S.line(U, mask=(d < -.02) & front & (np.abs(V) > .07)); S.gem(U, V - .02, .080, .176, FOAM, rim=GOLD, rimw=.028, power=.75)
    if not opened:
        # shoulder horns: ivory, curving round the sides from steel cups
        cx, cy = .16, .34; r = np.hypot(a - cx, b - cy)
        for i, rr in enumerate((.36, .27)): S.put(np.maximum(r - rr, -(b - cy) - .22 + .06 * i), .150 + .016 * i, STEEL * (1 - .1 * i), bev=.05, low=.05); S.vein(r - rr + .055, .008, TIDE, mask=(r < rr) & (b - cy > -.16), deep=.006)
        dd, t = rope(M, [(.97, .30, .16), (1.0, .08, .30), (.93, -.20, .34), (.88, -.38, .16)]); S.tube(dd, .088 * (1 - .88 * t**1.4) * (t < .995), .118, np.where(((np.abs((t * 13) % 1 - .5) < .09) & (t < .6))[:, None], IVORY * .55, ramp(t, IVORY * .75, IVORY, IVORY * 1.06)) if tone else 0, high=1.2)
        S.put(np.hypot(a - cx - .02, b - cy + .04) - .115, .196, GOLD, bev=.04, low=.04)
        crown(S, x, y, z, lon, lat, N, M)
        # the tail's fan spread at the back, low down
        bl = np.arctan2(x, -z) * np.cos(lat); u, v = bl - .10, lat + .22; r = np.hypot(u, v); t = np.arctan2(v, u); A = np.array([-2.75, -2.25, -1.75, -1.25, -.75, -.30]); L = np.array([.50, .64, .72, .72, .64, .48]); j = np.clip(np.searchsorted(A, t) - 1, 0, 4); f = np.clip((t - A[j]) / (A[j + 1] - A[j]), 0, 1); R = (L[j] * (1 - f) + L[j + 1] * f) * (1 - .18 * np.sin(np.pi * f)**.7)
        d = np.maximum.reduce([r - R, (A[0] - t) * r, (t - A[-1]) * r]); c, g = web(r / .72, f, 0, N * R0); S.put(d, .160, c if tone else 0, bev=.015, low=.02, glow=(c * g[:, None])[(d <= 0) & (z < 0)] if tone else None, mask=z < 0)
        for g_, l in zip(A, L): S.tube(np.where((np.cos(t - g_) > 0) & (r < l) & (z < 0), np.abs(np.sin(t - g_)) * r, 9), .026 * (1.15 - r / l), .160, STEEL, high=.9)
        S.put(np.where(z < 0, r - .12, 9), .200, STEEL, bev=.05, low=.05)
    else:
        c = np.hypot(x / 1.05, z - .22); up = y > 0
        for r, h, col in ((.385, .120, GOLD), (.350, .134, STEEL), (.275, .060, DEEP)): S.put(np.where(up, c - r, 9), h, col, bev=.03, low=.035)
        h = np.hypot(a - .26, b - .40); S.put(h - .235, .126, GOLD, bev=.028, low=.03); S.put(h - .185, .070, DEEP * .8, bev=.015); h = np.hypot(x, y + .55); S.put(np.where(z < 0, h - .30, 9), .120, STEEL, bev=.03, low=.03); S.put(np.where(z < 0, h - .24, 9), .070, DEEP, bev=.02)

def crown(S, x, y, z, lon, lat, N, M):
    """The head on top, facing forward, a frill of glowing skin fanned out behind it over the crown."""
    W = np.abs(lon * np.cos(lat) * .92); H = (lat - .66) * .90; near = z > .0; tone = S.tone; cz = np.arctan2(-z, y); u, v = x, cz + .16; r = np.hypot(u, v); t = np.arctan2(np.abs(u), v)   # t: 0 straight back, growing to each side
    A = np.array([-.01, .42, .84, 1.26, 1.66, 2.02]); L = np.array([.92, .94, .92, .88, .80, .66]); j = np.clip(np.searchsorted(A, t) - 1, 0, 4); f = np.clip((t - A[j]) / (A[j + 1] - A[j]), 0, 1); R = (L[j] * (1 - f) + L[j + 1] * f) * (1 - .15 * np.sin(np.pi * f)**.7)
    d = np.where(y > .05, np.maximum(r - R, (t - A[-1]) * r), 9); c, g = web(r / .9, f, 0, N * R0); S.put(d, .150, c if tone else 0, bev=.015, low=.02, glow=(c * g[:, None])[d <= 0] if tone else None)
    for g_, l in zip(A, L): S.tube(np.where((np.cos(t - g_) > 0) & (r < l) & (y > .05), np.abs(np.sin(t - g_)) * r, 9), .028 * (1.2 - r / l), .152, STEEL, high=.9)
    # the head: long jaws, a steel mask, ivory horns swept back over the frill
    S.put(poly(W, H, [(0, -.60), (.11, -.58), (.20, -.42), (.255, -.12), (.20, .04), (0, .04)]), .160, PALE, bev=.06, low=.05, mask=near)
    f = poly(W, H, [(0, .24), (.18, .22), (.25, .08), (.215, -.10), (.155, -.28), (.140, -.42), (.085, -.505), (0, -.52)]); mz = np.clip(1 - (W / .145)**2, 0, 1) * step(.14, -.20, H); S.put(f, .180, NAVY * 1.35, bev=.07, low=.055, extra=.045 * mz, mask=near); m = near & (f < -.01)
    e, i = grain(.060, 9).at(N * R0); S.line(e, w=.006, deep=.006, mask=m & (f < -.03)); S.line(f + .042, w=.008, deep=.016, mask=m & (H < -.14)); S.dye(near & (np.hypot((W - .062) / 1.0, (H + .44) / 1.7) < .017), DEEP * .5)
    for q, L, w, a in ((-.440, .062, .019, -1.05), (-.392, .092, .025, -.62), (-.330, .056, .019, -.42), (-.276, .082, .023, -.36), (-.218, .060, .019, -.30), (-.170, .044, .015, -.26)):  # teeth lapping over the lower lip, long and short by turns
        u, v = turn(W - .132 - .05 * (q + .4), H - q, a); t = np.clip(u / L, 0, 1); ww = w * (1 - .62 * t**1.3); S.put(np.maximum(np.hypot(np.maximum(u - L + w * .4, 0), v) - ww, -u), .172, IVORY * (.74 + .32 * t)[:, None] if tone else 0, bev=.010, low=.015, extra=.9 * np.sqrt(np.clip(1 - (v / ww)**2, 0, 1)) * ww, mask=near)
    S.put(poly(W, H, [(.075, -.045), (.13, .015), (.225, .050), (.250, .0), (.18, -.070), (.10, -.085)]), .200, DEEP * .7, bev=.012, low=.02, mask=near); S.put(poly(W, H, [(.095, -.045), (.14, .000), (.216, .030), (.228, .004), (.17, -.052), (.11, -.066)]), .204, FOAM, bev=.012, low=.01, glow=TIDE * .85, mask=near)
    c = poly(W, H, [(0, -.16), (.035, -.10), (.05, -.05), (.12, .035), (.26, .070), (.34, .17), (.26, .24), (.16, .22), (.10, .34), (0, .30)]); S.put(c, .218, STEEL, bev=.045, low=.045, mask=near | (y > .8)); m = c < -.02; S.vein(W - .070 - .45 * np.maximum(H - .05, 0), .008, TIDE, mask=m & (H > .02) & (near | (y > .8))); S.gem(U_(lon, lat), np.where(near | (y > .8), H - .06, 9), .036, .226, FOAM, rim=GOLD, rimw=.015)
    for pts, r0 in (([(.22, .84, .46), (.40, .90, .14), (.58, .80, -.16), (.62, .68, -.44)], .070), ([(.36, .70, .62), (.60, .66, .40), (.76, .52, .24)], .046)):
        dd, t = rope(M, pts); S.tube(dd, r0 * (1 - .88 * t**1.5) * (t < .995), .170, np.where(((np.abs((t * 9) % 1 - .5) < .09) & (t < .6))[:, None], IVORY * .55, ramp(t, IVORY * .75, IVORY, IVORY * 1.06)) if tone else 0, high=1.1)

# ---- the pieces of the open form
HEAD = np.array([0, 1.56, .78]); NECK = [(0, .62, .10), (0, .92, .16), (0, 1.22, .22), (0, 1.44, .40), (0, 1.52, .64)]
def head(p):
    q = p - HEAD; x, y, z = q.T; m = np.c_[np.abs(x), y, z]; n = len(p); hide = scaly(p, NAVY * 1.4, .055, 9); _, hg = sea(p * 1.7)
    skull = ellipsoid(q, (0, .02, -.04), (.175, .150, .23)); snout = ellipsoid(q, (0, -.01, .21), (.125, .078, .245)); nose = ellipsoid(q, (0, .020, .385), (.080, .048, .070)); top = melt(melt(skull, snout, .10), nose, .05); hide = np.array(hide); hide[np.hypot(m[:, 0] - .050, y - .046) + .5 * (z < .33) < .015] = DEEP * .5
    u, w = turn(z + .04, y + .070, -.30); jaw = ellipsoid(np.c_[x, w, u], (0, -.026, .18), (.108, .042, .235)); mouth = ellipsoid(q, (0, -.070, .15), (.095, .060, .19)); teeth = np.full(n, 9.)
    for k in np.linspace(.13, .37, 5): teeth = np.minimum(teeth, np.minimum(ellipsoid(m, (.098 - .16 * max(k - .27, 0), -.070, k), (.016, .034, .016)), 9))
    eu, ev = turn(z - .135, y - .052, -.25); eye = ellipsoid(np.c_[m[:, 0], ev, eu], (.140, 0, 0), (.040, .032, .070)); sock = ellipsoid(np.c_[m[:, 0], ev, eu], (.128, 0, 0), (.044, .046, .092)); lid, _ = limb(m, [(.060, .070, .265), (.145, .100, .16), (.185, .125, .0), (.20, .17, -.14)], (.022, .034, .040, .016))
    mask = np.maximum(np.abs(ellipsoid(q, (0, .035, -.04), (.178, .160, .245))) - .022, .095 + .30 * np.abs(x) - y); cc = np.tile(STEEL, (n, 1)); k = np.abs(np.abs(x) - .070 - .10 * (z + .1)) < .008; cc[k] = TIDE; gem = ellipsoid(q, (0, .148, .125), (.040, .046, .030)); gs = np.maximum(np.hypot(x, (y - .148) * .9) - .056, np.abs(z - .110) - .03)
    h1, c1 = horn(m, [(.10, .13, -.10), (.19, .26, -.24), (.30, .32, -.44), (.36, .44, -.60)], (.060, .054, .036, .008), IVORY); h2, c2 = horn(m, [(.155, .0, -.10), (.27, .02, -.22), (.36, .10, -.34)], (.042, .032, .008), IVORY, 6)
    A = np.linspace(-.72, np.pi + .72, 10); L = np.array([.46, .60, .70, .76, .80, .80, .76, .70, .60, .46]); fr = fan(p, HEAD + [0, .04, -.22], (1, 0, 0), (0, 1, 0), A, L, lambda r, f, nr: web(r, f, nr, p), STEEL, .010, .022, .14, bow=.42)
    c = curve(NECK, 9); nk, t = chain(p, c, thick(len(c), .285, .225, .185, .165, .150)); j = np.clip((t * (len(c) - 1)).astype(int), 0, len(c) - 2); T = unit(c[j + 1] - c[j]); o = p - c[j]; o = o - (o * T).sum(1)[:, None] * T; fwd = np.cross([1., 0, 0], T); lead = (o * fwd).sum(1); bands = np.abs(np.sin(np.pi * 14 * t)); g = (lead > .03) & (np.abs(x) < .135); nk = nk - .016 * step(0, .05, lead) * bands**.6 * (np.abs(x) < .145); nc, ng = sea(p); nc = np.array(scaly(p, NAVY * 1.15, .055, 9)); nc[ng > .2] = FOAM; nc[g] = PALE; nc[g & (bands < .17)] = PALE * .45; ng = np.where(g, 0, ng)
    tq = np.maximum(np.abs(np.linalg.norm((p - [0, .97, .17]) * [1, .7, 1], axis=1) - .235) - .028, np.abs(p[:, 1] - .97) - .055); tc = np.tile(STEEL, (n, 1)); tc[np.abs(p[:, 1] - .97) < .009] = TIDE; sf = np.full(n, 9.)
    return [(top, hide), (jaw, PALE), (mouth, np.array([16, 34, 74.])), (teeth, IVORY), (sock, DEEP * .8), (eye, FOAM, .75), (lid, STEEL), (mask, cc, np.where(k, .5, 0.)), (gs, GOLD), (gem, FOAM, .6), (h1, c1), (h2, c2), fr, (nk, nc, ng), (tq, tc)]
SH = np.array([.82, .52, .30])
def pad(p):
    """A shoulder of three steel plates, an ivory horn rising from it."""
    q = p - SH; k = unit(np.array([.72, .69, .05])); w = q @ k; r = np.linalg.norm(q, axis=1); n = len(p); res = []
    for i, (rr, lo) in enumerate(((.305, -.03), (.255, .085), (.195, .190))):
        c = np.tile(STEEL * (1.06 - .08 * i), (n, 1)); e = np.abs(w - lo - .055 - .012 * np.sin(np.arctan2(q[:, 2], q[:, 0] - q[:, 1]) * 5)) < .009; c[e] = TIDE; ed = w < lo + .022; c[ed] = GOLD; s = q - k * (.088 * i); res.append((np.maximum(np.abs(np.linalg.norm(s, axis=1) - rr) - .022, lo - w), c, np.where(e & ~ed, .5, 0)))
    h, c = horn(p, [SH + k * .30, SH + k * .42 + [.04, 0, -.02], SH + k * .52 + [.10, .08, -.05], SH + k * .56 + [.10, .24, -.08]], (.075, .066, .044, .008), IVORY, 8); return res + [(h, c), (np.maximum(np.linalg.norm(q - k * .345, axis=1) - .098, np.abs(w - .345) - .035), GOLD)]
HL, HR = (.96, .02, .94), (1.02, .10, .94)
def arm_l(p): return armpart(p, HL) + pad(p)
GRIP = np.array([-1.02, .10, .94]) + np.array([.060, -.02, .13])
def hold(p):
    q = p - GRIP; c, s = np.cos(-.14), np.sin(-.14); r = np.c_[q[:, 0] * c + q[:, 1] * s, -q[:, 0] * s + q[:, 1] * c, q[:, 2]]; import tidevane as t0
    return armpart(fold(p), HR) + pad(fold(p)) + t0.trident(r + t0.GRIP)
# the tail: out from under the body, once round it on the ground, and up behind
def path():
    t = np.linspace(0, 1, 60); a = -np.pi / 2 - t * 2 * np.pi * 1.02; r = np.interp(t, [0, .16, .55, 1], [.72, .90, .92, 1.0]); P_ = np.c_[r * np.cos(a), np.interp(t, [0, .07, .16, 1], [-.56, -.84, -1.02, -1.06]), -r * -np.sin(a)]
    up = curve([P_[-1], P_[-1] + [-.42, .02, -.14], P_[-1] + [-.80, .30, -.20], P_[-1] + [-.84, .78, -.26], P_[-1] + [-.62, 1.20, -.36]], 9); return np.vstack([P_, up[1:]])
COIL = path(); RAD = np.interp(np.linspace(0, 1, len(COIL)), [0, .12, .5, .8, 1], [.26, .23, .20, .13, .055])
def tail(p):
    d, t = chain(p, COIL, RAD); m = len(COIL) - 1; j = np.clip((t * m).astype(int), 0, m - 1); T = unit(COIL[j + 1] - COIL[j]); o = p - COIL[j]; side = np.where(t < .62, -p[:, 1] + COIL[j][:, 1], ((p - COIL[j]) * [1, .3, .9]).sum(1)) / np.maximum(RAD[j], .05); n = len(p); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(COIL, axis=0), axis=1))]; s = np.interp(t * m, np.arange(m + 1), L); bands = np.abs(np.sin(np.pi * s / .085))
    c, g = sea(p); c = np.array(scaly(p, NAVY * 1.15, .06, 9)); c[g > .2] = FOAM; b = side > .35; c[b] = PALE; c[b & (bands < .16)] = PALE * .45; res = [(d, c, np.where(b, 0, g))]; sp = np.full(n, 9.)
    for k in np.linspace(.10, .88, 17):
        i = int(k * m); f = unit(COIL[i + 1] - COIL[i]); up = unit(np.array([0, 1., 0]) - f * f[1]) if k < .62 else unit(np.array([-1., .2, -.5]) - f * (f @ np.array([-1., .2, -.5]))); r0 = RAD[i]; sp = np.minimum(sp, limb(p, [COIL[i] + up * r0 * .7, COIL[i] + up * (r0 + .07) - f * .03, COIL[i] + up * (r0 + .15) - f * .11], (.052, .036, .009), 5)[0])
    e = COIL[-1]; f = unit(COIL[-1] - COIL[-3]); res += [(sp, GLASS, .15), fan(p, e - f * .05, f, (.75, 0, .66), np.linspace(-1.25, 1.25, 7), np.array([.40, .56, .66, .70, .66, .56, .40]), lambda r, u, nr: web(r, u, nr, p), STEEL, .010, .020, .15)]; k = (p - e + f * .05); w = k @ f
    return res + [(np.maximum(np.linalg.norm(k - w[:, None] * f, axis=1) - .088, np.abs(w) - .045), GOLD)]

def closed_parts(faces=60000): return [body('body', lambda S, *n: plates(S, *n, False), R0, faces, node='all', col=DEEP * .6, rim=GOLD)]
def open_parts(faces=40000):
    lo, hi = COIL.min(0) - .34, COIL.max(0) + .34; lo[1] = -1.30; lo[0] -= .42; hi[0] += .10; hi[1] += .45; lo[2] -= .35
    return [body('body', lambda S, *n: plates(S, *n, True), R0, faces, node='body', col=DEEP * .6, rim=GOLD),
        P('head', head, (-.92, .28, -.30), (.92, 2.52, 1.34), .0105, 20000, 'head'),
        P('arm_l', arm_l, (.42, -.30, -.10), (1.62, 1.34, 1.20), .010, 10000, 'arm_l'), P('arm_r', hold, (-1.78, -1.22, -.10), (-.42, 1.72, 1.22), .010, 14000, 'arm_r'),
        P('tail', tail, tuple(lo), tuple(hi), .013, 20000, 'tail')]
MOVES = dict(head=dict(at=HEAD, fold=HEAD - [0, 1.02, .62]), arm_l=dict(at=SH, fold=(.34, .26, .0)), arm_r=dict(at=SH * [-1, 1, 1], fold=(.12, .42, -.72)), tail=dict(at=(0, -.95, 0), fold=(0, -.50, 0)))
LIFT = 1.27 - .944
if __name__ == '__main__': run(closed_parts, open_parts, MOVES, LIFT, metal=.05, rough=.54)
