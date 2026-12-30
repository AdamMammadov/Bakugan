"""
Tidevane's ball, the game's own design. Closed: the sea dragon folded into a shell of deep blue scales, a spiral shell
on each side, its wide fins wrapped round it like a cloak and its trident laid down its back. Open: it stands on two
webbed feet, crested head up, the fins spread flat and wide, the trident upright in its right hand.
"""
from beast import *
from plates import feather, rope
from kit import STONE
STONE[0] = .36

NAVY, DEEP, SEA = np.array([22, 44, 116.]), np.array([12, 24, 70.]), np.array([26, 92, 158.])
STEEL, IRON = np.array([118, 146, 182.]), np.array([62, 82, 116.])
PALE, FOAM, GOLD = np.array([146, 214, 216.]), np.array([214, 244, 250.]), np.array([228, 172, 62.])
TIDE = np.array([92, 214, 255.])
R0 = .90
def sea(p, col=NAVY, glow=.45):
    """Smooth dark skin sprinkled with pale spots that shine."""
    if PLAIN[0]: return np.zeros((len(p), 3)), np.zeros(len(p))
    k = grain(.15, 8).dots(p, .021); c = np.asarray(col, float) * (1 + .12 * bumps(p, 5))[:, None]; return c * (1 - k[:, None]) + FOAM * k[:, None], k * glow
def swirl(a, b, turns=2.3):
    """A spiral: 0 to 1 across each whorl, the seam at 0."""
    r = np.maximum(np.hypot(a, b), 1e-4); return np.mod(np.log(r / .02) / np.log(turns) - np.arctan2(b, a) / (2 * np.pi), 1.)

def plates(S, x, y, z, opened):
    n = len(x); N = np.c_[x, y, z]; ax = np.abs(x); M = np.c_[ax, y, z]; lon = np.arctan2(x, z); lat = np.arcsin(np.clip(y, -1, 1)); tone = S.tone
    rho = np.arccos(np.clip(ax, -1, 1)); q = np.maximum(np.hypot(y, z), 1e-6); a, b = rho * z / q, rho * y / q; U, V = lon * np.cos(lat * .75), lat; W = np.abs(U); front = z > -.05; every = np.ones(n, bool)
    S.scales(lon, lat, .1745, .095, .046, ramp((lat + 1.2) / 2.2, DEEP, NAVY, NAVY * 1.15) if tone else 0, every, bev=.022, tip=.018, alt=SEA, point=0.)
    if tone: k = grain(.15, 8).dots(N * R0, .024); S.c = S.c * (1 - k[:, None]) + FOAM * k[:, None]; S.g = FOAM * .5 * k[:, None]; sc, sg = sea(N * R0, DEEP * 1.15)
    # belly bands, pale as foam underneath
    for i in range(8):
        c = -.10 - .150 * i; w = .40 - .020 * i; f = V - c - .05 * (U / .35)**2; S.put(np.maximum(np.abs(f) - .070, W - w), .084 + .002 * i, PALE * (1.0 - .05 * i), bev=.04, low=.04, mask=front | (lat < -1)); S.line(f + .030, w=.005, deep=.008, mask=(np.abs(f) < .066) & (W < w) & front)
    # breast armour: two blue steel plates with tide lines, a round stone between them
    d = poly(W, V, [(0, .36), (.20, .42), (.50, .50), (.62, .30), (.52, .06), (.30, -.10), (.10, -.12), (0, -.06)]); S.put(d, .104, STEEL, bev=.06, low=.05, mask=front); m = (d < -.03) & front
    for k in (.0, .10): S.vein(np.hypot(W - .10, V - .72) - .52 + k + .018 * np.sin(W * 22), .009, TIDE, mask=m, deep=.008)
    S.line(U, mask=(d < 0) & front); S.gem(U, V - .10, .078, .118, TIDE, rim=GOLD, rimw=.028, power=.8)
    if not opened: cloak(S, a, b, N, sc if tone else 0, sg if tone else 0, M)
    # the shell on each side: a spiral of blue steel, a line of light along its groove
    if not opened:
        cx, cy, R = .02, .08, .47; u, v = a - cx, b - cy; r = np.hypot(u, v); s = swirl(u, v); t = np.arctan2(v, u); S.put(r - R - .035, .108, GOLD, bev=.03, low=.035)
        whorl = np.sin(np.pi * np.clip(s, 0, 1))**.6; S.put(r - R, .100, (ramp(s, IRON, STEEL, STEEL * 1.2, STEEL * .9) * (1 - .22 * (np.abs(np.sin(t * 9 + s * 1.2)) < .16))[:, None]) if tone else 0, bev=.02, low=.02, extra=(.022 + .060 * np.clip(1 - r / R, 0, 1)) * whorl + .035 * np.clip(1 - r / R, 0, 1)); m = r < R - .02
        S.line(np.sin(t * 9 + s * 1.2) * r * .11, w=.006, deep=.007, mask=m & (s > .12) & (s < .95) & (r > .06)); S.vein(np.minimum(s, 1 - s) * r * .75, np.clip(.05 * r + .004, .005, .020), TIDE, deep=.010, mask=m & (r > .03))
        S.gem(u, v, .042, .190, FOAM, rim=GOLD, rimw=.014, power=.6)
        back(S, x, y, z, N, lat)
        head_plates(S, x, y, z, lon, lat)
    else:
        c = np.hypot(x / 1.05, z - .26); up = y > 0
        for r, h, col in ((.345, .098, STEEL), (.285, .112, IRON), (.225, .060, DEEP)): S.put(np.where(up, c - r, 9), h, col, bev=.03, low=.03)
        for cx, cy, r, col in ((.28, .42, .19, STEEL), (-.42, .46, .22, IRON), (.10, -.62, .28, STEEL)): h = np.hypot(a - cx, b - cy); S.put(h - r - .045, .108, col, bev=.028, low=.03); S.put(h - r, .070, DEEP * .8, bev=.015)
        h = np.hypot(x, y + .34); S.put(np.where(z < 0, h - .27, 9), .108, IRON, bev=.03, low=.03); S.put(np.where(z < 0, h - .22, 9), .070, DEEP, bev=.02)
        # side plates with tide lines, and a fin's seat down the back
        d = poly(a, b, [(.62, .10), (.70, -.16), (.52, -.34), (.10, -.24), (-.30, -.26), (-.70, -.10), (-.86, .14), (-.62, .20), (-.20, .16), (.10, .12)]); S.put(d, .098, STEEL, bev=.05, low=.05)
        for k in (.0, .13): S.vein(b + .16 - k - .05 * np.sin(a * 7), .009, TIDE, mask=d < -.03, deep=.008)
        bw = np.abs(np.arctan2(x, -z) * np.cos(lat))
        for i in range(6): e = lat - .98 + .20 * i; S.put(np.maximum(bw - .15 * np.clip(1 - e / .17, 0, 1)**.5 - .01, np.abs(e) - .125), .100 + .003 * i, STEEL * (1 - .04 * i), bev=.04, low=.045, mask=z < .1); S.vein(bw - .001, .010, TIDE, mask=(np.abs(e) < .07) & (z < 0), power=.5)

def cloak(S, a, b, N, sc, sg, M):
    """The wide fins folded round the ball: from behind the shell down and forward, one long steel edge, tide lines across."""
    tone = S.tone
    for i, (pts, top) in enumerate((([(-.30, .74), (-.72, .60), (-1.20, .40), (-1.46, .02), (-1.34, -.46), (-.98, -.84), (-.40, -1.10), (.24, -1.18), (.62, -1.02), (.18, -.86), (-.22, -.62), (-.46, -.30), (-.48, .10)], .078), ([(.20, .66), (.62, .52), (.98, .22), (1.10, -.16), (1.06, -.56), (.96, -.98), (.76, -.70), (.62, -.36), (.52, .0), (.30, .34)], .086))):
        d = poly(a, b, pts); S.put(d, top, sc, bev=.03, low=.035); m = d < -.012
        if tone: S.g[d <= 0] = (FOAM * sg[:, None])[d <= 0]
        cx, cy = (-.30, .74) if i == 0 else (.20, .66); r = np.hypot(a - cx, b - cy); t = np.arctan2(b - cy, a - cx)
        for k in (.62, .90, 1.18, 1.46) if i == 0 else (.50, .78, 1.06, 1.34): S.vein((r - k - .035 * np.sin(t * 7 + k * 9)), .010, TIDE, power=.5, mask=m, deep=.006)
        for k in np.linspace(-3.0, -1.2, 9): S.line(np.sin(t - k) * r, w=.006, deep=.008, mask=m & (np.cos(t - k) > 0))
        S.put(np.maximum(np.abs(d + .030) - .024, 0 * d - 1), top + .024, STEEL, bev=.02, low=.022, mask=(d < .01) & (((a < -.9) | (b < -.75)) if i == 0 else (a > .72)))
def back(S, x, y, z, N, lat):
    """Down the back: a steel channel with the trident lying in it, points up, and the tail fin spread over its foot."""
    bl = np.arctan2(x, -z) * np.cos(lat); v = np.arctan2(y, -z); w = np.abs(bl); m = z < .35
    S.put(np.maximum(w - .150, np.abs(v - .30) - 1.05), .098, IRON, bev=.04, low=.04, mask=m); S.put(np.maximum(w - .085, np.abs(v - .30) - .98), .078, DEEP, bev=.015, low=.015, mask=m)
    S.tube(np.where(m & (v < .95) & (v > -.72), w, 9), .034, .092, GOLD, high=1.0)
    for k in (-.5, -.05, .4, .80): S.put(np.maximum(w - .056, np.abs(v - k) - .034), .118, GOLD * .88, bev=.02, low=.02, mask=m)
    for o in (0, .150): e = np.abs(np.where(o == 0, bl, w - o * step(.92, 1.10, v))); S.tube(np.where(m & (v > .92) & (v < 1.56), e, 9), .030 * np.clip((1.56 - v - o * .5) / .22, .25, 1), .112, np.where((v > 1.36 - o * .4)[:, None], FOAM, GOLD) if S.tone else 0, glow=None, high=1.0)
    S.put(np.maximum(w - .190, np.abs(v - .955) - .034), .120, GOLD, bev=.02, low=.022, mask=m)
    # the tail fin
    r = np.hypot(bl, v + .52); t = np.arctan2(-(v + .52), bl) - np.pi / 2; f = np.abs(t); R = .56 * (1 - .10 * np.cos(f * 9)) * (1 + .25 * f); d = np.maximum(r - R, (f - 1.15) * r); S.put(d, .120, ramp(r / .6, NAVY, SEA, TIDE * .8) if S.tone else 0, bev=.02, low=.03, mask=z < .3)
    for k in (-1.05, -.70, -.35, 0, .35, .70, 1.05): S.tube(np.where((d < .01) & (z < .3), np.abs(np.sin(t - k)) * r, 9), .018, .124, STEEL, high=.7)
    S.put(np.where(z < .3, r - .13, 9), .150, STEEL, bev=.05, low=.05); S.gem(bl, np.where(z < .3, v + .52, 9), .055, .150, TIDE, rim=GOLD, rimw=.02)

def head_plates(S, x, y, z, lon, lat):
    """The head: broad and smooth, a pale jaw, a steel crown running back into a tall crest, webbed fins swept to the sides."""
    N = np.c_[x, y, z]; ax = np.abs(x); W = np.abs(lon * np.cos(lat) * .95); H = (lat - .60) * .92; near = z > .02; cz = np.arctan2(-z, y); tone = S.tone
    # ear fins
    u, v = W - .22, H - .10; r = np.hypot(u, v); t = np.arctan2(v, u); A = np.array([-.10, .34, .78, 1.20]); L = np.array([.56, .72, .76, .66]); k = np.clip(np.searchsorted(A, t) - 1, 0, 2); f = np.clip((t - A[k]) / (A[k + 1] - A[k]), 0, 1); R = (L[k] * (1 - f) + L[k + 1] * f) * (1 - .20 * np.sin(np.pi * f)**.7)
    d = np.maximum.reduce([r - R, (A[0] - t) * r, (t - A[-1]) * r]); S.put(d, .124, ramp(r / .72, NAVY, SEA, SEA * 1.2, TIDE) if tone else 0, bev=.015, low=.02, mask=z > -.6)
    for j in range(3): S.vein(r - (.34 + .13 * j) - .02 * np.sin(f * 6), .007, TIDE, power=.45, deep=.004, mask=(d < -.01) & (z > -.6))
    for g, l in zip(A, L): S.tube(np.where((np.cos(t - g) > 0) & (r < l) & (z > -.6), np.abs(np.sin(t - g)) * r, 9), .026 * (1.1 - r / l), .128, STEEL, high=.8)
    # face
    S.put(poly(W, H, [(0, -.56), (.12, -.54), (.215, -.38), (.26, -.12), (.20, .04), (0, .04)]), .108, PALE, bev=.06, low=.05, mask=near)
    f = poly(W, H, [(0, .24), (.18, .22), (.25, .08), (.225, -.10), (.170, -.26), (.150, -.38), (.09, -.455), (0, -.47)]); mz = np.clip(1 - (W / .15)**2, 0, 1) * step(.14, -.20, H); S.put(f, .126, SEA * .95, bev=.07, low=.055, extra=.040 * mz, mask=near); m = near & (f < -.01)
    if tone: q = grain(.075, 9).dots(N * R0, .013) * m; S.c = S.c * (1 - q[:, None]) + FOAM * q[:, None]; S.g = np.maximum(S.g, FOAM * .4 * q[:, None])
    S.line(f + .042, w=.007, deep=.016, mask=m & (H < -.14)); S.dye(near & (np.hypot((W - .066) / 1.0, (H + .390) / 1.7) < .017), DEEP * .6); S.vein(W - .045 - .04 * np.sin(H * 9), .007, TIDE, mask=m & (H < .0) & (H > -.32), power=.5, deep=.006)
    # eyes, long and shining, a steel lid over each
    S.put(poly(W, H, [(.075, -.045), (.13, .015), (.225, .050), (.250, .0), (.18, -.070), (.10, -.085)]), .148, DEEP * .7, bev=.012, low=.02, mask=near); e = poly(W, H, [(.095, -.045), (.14, .000), (.216, .030), (.228, .004), (.17, -.052), (.11, -.066)]); S.put(e, .152, FOAM, bev=.012, low=.01, glow=TIDE * .85, mask=near)
    c = poly(W, H, [(0, -.06), (.045, -.05), (.12, .035), (.25, .070), (.30, .16), (.22, .27), (.10, .34), (0, .36)]); S.put(c, .166, STEEL, bev=.045, low=.045, mask=near | (y > .8)); m = c < -.02; S.vein(W - .075 - .30 * np.maximum(H - .05, 0), .008, TIDE, mask=m & (H > .02) & near); S.gem(U_(lon, lat), H - .055, .034, .176, TIDE, rim=GOLD, rimw=.014)
    # the crest over the crown
    for i, (z0, L, w) in enumerate(((-.26, .62, .080), (.02, .70, .090), (.32, .66, .085))):
        d, t, c = feather(cz - z0, x, L, w, 0.); S.put(np.where(y > .1, d, 9), .124 + .010 * (2 - i), ramp(t, STEEL, SEA, TIDE * .9) if tone else 0, bev=.03, low=.035, extra=.055 * np.clip(1 - np.abs(c), 0, 1) * step(0, .3, t)); S.line(x, mask=(d < -.01) & (y > .1))
def U_(lon, lat): return lon * np.cos(lat) * .95

# ---- the pieces of the open form
HEAD = np.array([0, 1.38, .60]); INK = lambda r, f, near: (ramp(r, NAVY, SEA, SEA * 1.25, TIDE), .32 * step(.70, 1.0, r) + .30 * (np.abs((r * 5 + .25 * np.sin(f * 6)) % 1 - .5) < .07))
def head(p):
    q = p - HEAD; x, y, z = q.T; m = np.c_[np.abs(x), y, z]; n = len(p); hide, hg = sea(p * 1.7, SEA * .95)
    skull = ellipsoid(q, (0, .02, -.04), (.175, .155, .22)); snout = ellipsoid(q, (0, -.02, .19), (.135, .076, .225)); nose = ellipsoid(q, (0, .005, .345), (.085, .050, .075)); top = melt(melt(skull, snout, .10), nose, .05); hide[np.hypot(m[:, 0] - .052, y - .030) + .5 * (z < .3) < .015] = DEEP * .6
    u, w = turn(z + .02, y + .070, -.16); jaw = ellipsoid(np.c_[x, w, u], (0, -.030, .16), (.118, .042, .215)); mouth = ellipsoid(q, (0, -.062, .15), (.10, .050, .17))
    eu, ev = turn(z - .135, y - .050, -.25); eye = ellipsoid(np.c_[m[:, 0], ev, eu], (.142, 0, 0), (.040, .032, .070)); sock = ellipsoid(np.c_[m[:, 0], ev, eu], (.130, 0, 0), (.044, .046, .092)); lid, _ = limb(m, [(.075, .060, .245), (.150, .095, .15), (.180, .110, .0), (.17, .12, -.12)], (.022, .032, .036, .018))
    crown = np.maximum(np.abs(ellipsoid(q, (0, .035, -.04), (.178, .165, .235))) - .020, np.maximum(.105 + .25 * np.abs(x) - y, 0 * x - 1)); cc = np.tile(STEEL, (n, 1)); k = np.abs(np.abs(x) - .070 - .10 * (z + .1)) < .008; cc[k] = TIDE
    gem = ellipsoid(q, (0, .150, .115), (.040, .046, .030)); gs = np.maximum(np.hypot(x, (y - .150) * .9) - .056, np.abs(z - .100) - .03)
    crest = fan(p, HEAD + [0, .06, .04], (0, .25, 1), (0, 1, 0), np.array([.86, 1.30, 1.74, 2.16, 2.58]), np.array([.36, .58, .66, .62, .50]), INK, STEEL, .010, .018, .16); ear = fan(np.c_[m[:, 0], p[:, 1], p[:, 2]], HEAD + [.13, .02, -.06], (1, .10, -.55), (0, 1, 0), np.array([-.42, -.06, .30, .68]), np.array([.34, .48, .56, .50]), INK, STEEL, .009, .016, .18)
    nk, t = limb(p, [(0, .70, .22), (0, .92, .42), (0, 1.14, .44), (0, 1.33, .50)], (.27, .200, .158, .145)); lead = p[:, 2] - np.interp(t, [0, .33, .66, 1], [.22, .42, .44, .50]); g = (lead > .03) & (np.abs(x) < .125); nk = nk - .016 * step(0, .05, lead) * np.abs(np.sin(np.pi * 10 * t))**.6 * (np.abs(x) < .13); nc, ng = sea(p); nc[g] = PALE; nc[g & (np.abs(np.sin(np.pi * 10 * t)) < .17)] = PALE * .45; ng = np.where(g, 0, ng)
    torc = np.maximum(np.abs(np.linalg.norm((p - [0, .98, .435]) * [1, .8, 1], axis=1) - .195) - .026, np.abs(p[:, 1] - .98 - .25 * (p[:, 2] - .43)) - .045); tc = np.tile(STEEL, (n, 1)); tc[np.abs(p[:, 1] - .98 - .25 * (p[:, 2] - .43)) < .008] = TIDE
    return [(top, hide, hg), (jaw, PALE), (mouth, np.array([20, 40, 80.])), (sock, DEEP * .8), (eye, FOAM, .75), (lid, STEEL), (crown, cc, np.where(k, .5, 0.)), (gs, GOLD), (gem, TIDE, .6), crest, ear, (nk, nc, ng), (torc, tc)]

ROOT = np.array([.62, .58, -.40])
def fin(p):
    """A broad fin like a ray's: thick steel edge in front, thin behind, glowing lines following its trailing edge."""
    x, y, z = (p - ROOT).T; w = z + .26 * np.maximum(x, 0); v = y - .20 * x - .10 * np.sin(np.clip(x, 0, 2) * 1.7); n = len(p)
    lead = curve([(-.05, .16), (.50, .44), (1.05, .46), (1.62, .20), (1.98, -.18)], 6); trail = curve([(1.98, -.18), (1.50, -.10), (1.10, -.24), (.66, -.52), (.20, -.72), (-.05, -.50)], 6); d = poly(x, v, [tuple(t) for t in np.vstack([lead, trail[1:]])])
    e = np.full(n, 9.); t = np.zeros(n); e, t = chain(np.c_[x, v, w], np.c_[lead, 0 * lead[:, 0]], thick(len(lead), .080, .066, .054, .038, .016)); inn = np.clip(-d, 0, .4); half = .012 + .05 * np.clip(1 - np.maximum(e, 0) / .4, 0, 1)**2
    c, g = sea(p, NAVY * 1.05); tr, _ = chain(np.c_[x, v, 0 * x], np.c_[trail, 0 * trail[:, 0]], np.zeros(len(trail))); r = np.hypot(x, v)
    for k in (.075, .19, .32): m = np.abs(tr - k - .018 * np.sin(x * 13)) < .010; c[m] = TIDE; g = np.where(m, .5, g)
    m = tr < .035; c[m] = SEA * 1.2; ray = np.abs(np.sin(np.arctan2(v, x) * 11)) < .05; c[ray & (r > .3) & (g == 0)] *= .6
    ec = np.tile(STEEL, (n, 1)); ec[np.abs((t * 7) % 1 - .5) < .035] = IRON * .6; hub = np.maximum(np.linalg.norm(np.c_[x, y, z], axis=1) - .165, np.abs(z) - .125)
    return [(slab(d, w, half, .006) * .8, c, g), (e, ec), (hub, IRON), (ellipsoid(np.c_[x, y, np.abs(z)], (0, 0, .118), (.075, .075, .035)), TIDE, .6)]
SH = np.array([.80, .50, .34])
def shell(p):
    """The spiral shell, now the shoulder's armour."""
    n_ = unit(np.array([.88, .44, .20])); e1 = unit(np.array([0, -.42, .91]) - n_ * (n_ @ np.array([0, -.42, .91]))); e2 = np.cross(n_, e1); q = p - SH; u, v, w = q @ e1, q @ e2, q @ n_; r = np.hypot(u, v); s = swirl(u, v); t = np.arctan2(v, u); R = .335; k = np.clip(1 - (r / R)**2, 0, 1)
    top = .035 + .150 * np.sqrt(k) + (.012 + .030 * np.sqrt(k)) * np.sin(np.pi * s)**.6; d = np.maximum(np.maximum((w - top) * .55, r - R), -.06 - w + .30 * np.sqrt(np.clip(1 - (r / .30)**2, 0, 1)) * .2)
    c = ramp(s, IRON, STEEL, STEEL * 1.22, STEEL * .9); c[(np.abs(np.sin(t * 9 + s * 1.2)) < .10) & (s > .12)] *= .6; seam = np.minimum(s, 1 - s) * r * .75 < np.clip(.05 * r, .004, .012); c[seam & (r < R - .02)] = TIDE; c[r > R - .022] = GOLD
    return [(d, c, np.where(seam & (r < R - .02), .5, 0)), (sphere(p, SH + n_ * .195, .036), FOAM, .5)]
def armpart(p, hand):
    s, e, w = np.array([.80, .40, .36]), np.array([1.08, .08, .50]), np.asarray(hand, float); ax = unit(w - e); L = np.linalg.norm(w - e); t = (p - e) @ ax; r = np.linalg.norm(p - e - t[:, None] * ax, axis=1); sd = unit(np.cross([0, 1., 0], ax)); up = np.cross(ax, sd); h = p - w; q = np.c_[h @ sd, h @ up, h @ ax]; c, g = sea(p)
    G = np.maximum(r - np.interp(t, [0, L * .7, L], [.120, .140, .108]), np.maximum(-.02 - t, t - L + .03)); gc = np.tile(STEEL, (len(p), 1)); gg = np.zeros(len(p)); m = np.abs(t - L * .45 - .05 * np.sin(np.arctan2(q[:, 1], q[:, 0]) * 3)) < .010; gc[m] = TIDE; gg[m] = .5
    res = [(limb(p, [s, (s + e) / 2 + [.05, .01, 0], e], (.125, .105, .096))[0], c, g), (G * .95, gc, gg), (fan(p, e + ax * L * .45 + [.06, -.02, 0], (.75, .1, -.65), (0, 1, 0), np.array([-.9, -.35, .2, .7]), np.array([.17, .27, .28, .19]), INK, STEEL, .008, .012, .2))]
    for k in (-.01, L - .045): res.append((np.maximum(r - np.interp(k, [0, L], [.134, .124]), np.abs(t - k) - .020) - .004, GOLD))
    res.append((ellipsoid(q, (0, 0, .055), (.100, .088, .085)), c, g))
    for i in range(4): f = limb(q, [(-.074 + .049 * i, .045, .10), (-.076 + .050 * i, .032, .172), (-.072 + .048 * i, -.045, .186)], (.033, .033, .029)); res.append((f[0], np.where((f[1] > .74)[:, None], GOLD, NAVY * 1.25)))
    f = limb(q, [(-.082, -.02, .05), (-.112, -.055, .12), (-.052, -.076, .160)], (.035, .033, .027)); res.append((f[0], np.where((f[1] > .74)[:, None], GOLD, NAVY * 1.25))); return res
HL, HR = (.98, -.02, .90), (.98, .06, .92)
def arm_l(p): return armpart(p, HL) + shell(p)
def arm_r(p): return armpart(p, HR) + shell(p)
GRIP = np.array([-.98, .06, .92]) + np.array([.065, -.02, .13])
def trident(p):
    q = p - GRIP; x, y, z = q.T; r = np.hypot(x, z); n = len(p); shaft = np.maximum(r - .026, np.maximum(-1.12 - y, y - .92)); rings = np.maximum(r - .042, np.min([np.abs(y - k) for k in (-.80, -.30, .30, .62)], 0) - .022); foot, _ = limb(q, [(0, -1.02, 0), (0, -1.12, 0), (0, -1.20, 0)], (.044, .040, .014), 4); m = np.c_[np.abs(x), y, z]
    hub = ellipsoid(q, (0, .90, 0), (.075, .070, .050)); mid, tm = limb(q, [(0, .90, 0), (0, 1.15, 0), (0, 1.33, 0), (0, 1.48, 0)], (.036, .040, .034, .008)); side, ts = limb(m, [(0, .90, 0), (.13, .92, 0), (.185, 1.03, 0), (.165, 1.18, 0), (.150, 1.34, 0)], (.036, .036, .034, .030, .008)); mc = np.where((tm > .55)[:, None], FOAM, GOLD); sc = np.where((ts > .68)[:, None], FOAM, GOLD)
    return [(shaft, GOLD * .92), (rings, GOLD * 1.05), (foot, GOLD), (hub, STEEL), (ellipsoid(np.c_[x, y, np.abs(z)], (0, .90, .046), (.036, .036, .02)), TIDE, .6), (mid, mc, .35 * (tm > .55)), (side, sc, .35 * (ts > .68))]
def hold(p): return arm_r(fold(p)) + trident(p)
FOOT = np.array([.56, -1.26, .28])
def leg(p):
    q = p - FOOT; u, w = turn(q[:, 2], q[:, 0], .34); f = np.c_[w, q[:, 1], u]; c, g = sea(p); th = ellipsoid(p, (.52, -.54, .16), (.25, .34, .30)); sh = limb(p, [(.54, -.74, .28), (.57, -.96, .18), FOOT + [0, .12, 0]], (.155, .118, .110))[0]; kn = np.maximum(ellipsoid(p, (.545, -.68, .36), (.165, .180, .125)), .30 - p[:, 2]); kc = np.tile(STEEL, (len(p), 1)); m = np.abs(p[:, 1] + .68 + .06 * np.sin(p[:, 0] * 18)) < .010; kc[m] = TIDE
    y = q[:, 1]; r = np.hypot(q[:, 0], q[:, 2] + .02); gr = np.maximum(r - .140, np.abs(y - .22) - .044) - .006; web = np.maximum(np.maximum(np.abs(q[:, 1] - .030) - .022, np.hypot(f[:, 0], f[:, 2]) - .335), .55 * np.abs(f[:, 0]) - f[:, 2] * .62)
    calf = fan(p, FOOT + [.04, .30, -.05], (.25, .1, -.9), (0, 1, 0), np.array([-.3, .2, .7]), np.array([.22, .32, .30]), INK, STEEL, .008, .012, .2)
    return [(th, c, g), (sh, c, g), (kn, kc, np.where(m, .5, 0)), (gr, GOLD), (web * .9, SEA), calf] + digits(f, scaly(p, NAVY * 1.3, .04), GOLD, 4, .33, .30, .046, .080, .060)
TAIL = [(0, -.32, -.76), (0, -.62, -1.10), (0, -.98, -1.34), (0, -1.10, -1.72), (0, -.90, -2.02)]
def tail(p):
    c = curve(TAIL, 9); d, t = chain(p, c, thick(len(c), .225, .185, .140, .095, .055)); col, g = sea(p); m = np.c_[np.abs(p[:, 0]), p[:, 1], p[:, 2]]; res = [(d, col, g)]
    for k in (.18, .36, .54, .72): j = int(k * (len(c) - 1)); f = unit(c[j + 1] - c[j]); s = (p - c[j]) @ f; rr = np.linalg.norm(p - c[j] - s[:, None] * f, axis=1); res.append((np.maximum(rr - np.interp(k, [0, 1], [.235, .070]) - .012, np.abs(s) - .030) - .004, STEEL))
    fl = fan(m, np.array([0, -.94, -1.96]), (.35, .30, -.88), (1, 0, .1), np.array([-.25, .22, .70, 1.15]), np.array([.36, .52, .60, .50]), INK, STEEL, .010, .018, .2); up = fan(p, np.array([0, -.94, -1.96]), (0, .30, -.88), (0, 1, .1), np.array([.30, .72, 1.15]), np.array([.36, .46, .36]), INK, STEEL, .010, .018, .2); return res + [fl, up]

def closed_parts(faces=56000): return [body('body', lambda S, *n: plates(S, *n, False), R0, faces, node='all', col=DEEP * .6, rim=GOLD)]
def open_parts(faces=40000):
    return [body('body', lambda S, *n: plates(S, *n, True), R0, faces, node='body', col=DEEP * .6, rim=GOLD),
        P('head', head, (-.68, .38, -.52), (.68, 2.16, 1.10), .010, 15000, 'head'),
        P('fin_l', fin, (.40, -.30, -1.10), (2.72, 1.46, -.16), .0115, 7000, 'fin_l'), P('fin_r', mirror(fin), (-2.72, -.30, -1.10), (-.40, 1.46, -.16), .0115, 7000, 'fin_r'),
        P('arm_l', arm_l, (.42, -.30, -.04), (1.44, .92, 1.16), .010, 8500, 'arm_l'), P('arm_r', hold, (-1.44, -1.22, -.04), (-.42, 1.62, 1.18), .010, 12500, 'arm_r'),
        P('leg_l', leg, (.22, -1.29, -.24), (.94, -.14, .82), .011, 6500, 'leg_l'), P('leg_r', mirror(leg), (-.94, -1.29, -.24), (-.22, -.14, .82), .011, 6500, 'leg_r'),
        P('tail', tail, (-.72, -1.36, -2.70), (.72, .02, -.46), .012, 8500, 'tail')]
MOVES = dict(head=dict(at=HEAD, fold=HEAD - [0, .80, .46]), fin_l=dict(at=ROOT, fold=(.38, .36, -.28), turn=(1, 1.25)), fin_r=dict(at=ROOT * [-1, 1, 1], fold=(-.38, .36, -.28), turn=(1, -1.25)),
    arm_l=dict(at=SH, fold=(.36, .30, .02)), arm_r=dict(at=SH * [-1, 1, 1], fold=(.10, .42, -.70)), leg_l=dict(at=(.52, -.54, .16), fold=(.28, -.06, .02)), leg_r=dict(at=(-.52, -.54, .16), fold=(-.28, -.06, .02)), tail=dict(at=(0, -.32, -.76), fold=(0, .22, .50)))
LIFT = 1.26 - .944
if __name__ == '__main__': run(closed_parts, open_parts, MOVES, LIFT, metal=.06, rough=.50)
