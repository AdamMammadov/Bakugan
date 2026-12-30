"""
Pyroclast Embral's ball, the game's own design: Embral grown into a volcano. Closed: a shell of broken obsidian with
fire showing between its plates, a crater on each side, the masked head under six horns and the burning heart in the
chest. Open: a heavy beast on two legs, four wings, craters on its shoulders, a molten mace at the end of its tail.
"""
from embral import *
from embral import flame, lava, skin
from kit import PLAIN

OBS, CRUST, WHITE = np.array([40, 34, 38.]), np.array([24, 18, 20.]), np.array([255, 226, 140.])
R0 = .90
def pool(p, size=.10, seed=21, heat=1.):
    """Molten rock with dark crust afloat on it."""
    if PLAIN[0]: return np.zeros((len(p), 3)), np.zeros(len(p))
    d, i = grain(size, seed).at(p); h = np.sin(i * 12.9898) * 43758.5453; h = h - np.floor(h); k = step(.10, .34, d / size) * (h > .30); c = ramp(step(0, .30, d / size), SUN, HOT, EMB); return c * (1 - k[:, None]) + CRUST * 1.5 * k[:, None], (1 - k) * .5 * heat

def plates(S, x, y, z, opened):
    n = len(x); N = np.c_[x, y, z]; ax = np.abs(x); M = np.c_[ax, y, z]; lon = np.arctan2(x, z); lat = np.arcsin(np.clip(y, -1, 1)); tone = S.tone; p = N * R0; every = np.ones(n, bool)
    rho = np.arccos(np.clip(ax, -1, 1)); q = np.maximum(np.hypot(y, z), 1e-6); a, b = rho * z / q, rho * y / q; U, V = lon * np.cos(lat * .75), lat; W = np.abs(U); front = z > -.05; bl = np.arctan2(x, -z) * np.cos(lat); bw = np.abs(bl); v = np.arctan2(y, -z)
    # the shell: broken obsidian, fire in the cracks
    S.rocks(p, grain(.30, 31), .096, OBS, every, bev=.05, low=.045, rough=.010, seam=HOT, power=.6, gap=.016)
    # belly: gold bands, heavier than before
    for i in range(6):
        c = -.30 - .165 * i; w = .36 - .020 * i; f = V - c + .14 * (U / .3)**2; S.put(np.maximum(np.abs(f) - .080, W - w), .118 + .002 * i, GOLD * (1.0 - .05 * i), bev=.045, low=.045, mask=front | (lat < -1)); S.line(f + .040, w=.006, deep=.010, mask=(np.abs(f) < .075) & (W < w) & front)
    # the heart: molten, in a gold ring, black ribs clamped round it
    hy = -.06; r = np.hypot(U, V - hy); t = np.arctan2(V - hy, U)
    d = poly(W, V, [(0, .34), (.24, .40), (.58, .36), (.66, .12), (.52, -.12), (.32, -.26), (.12, -.24), (0, -.20)]); S.put(d, .134, OBS * 1.15, bev=.07, low=.06, mask=front); e, i = grain(.20, 6).at(p); S.vein(e, .011, HOT, mask=front & (d < -.03) & (r > .20), deep=.012)
    for i in range(3): u, w_ = turn(W, V - hy, -.62 + .62 * i); S.put(np.maximum(np.abs(w_) - .040 * (1.35 - u), np.abs(u - .30) - .13), .160, OBS * 1.35, bev=.03, low=.035, mask=front)
    S.put(r - .190, .166, GOLD, bev=.035, low=.05, mask=front); c, g = pool(p, .075, 23) if tone else (0, 0); S.put(r - .142, .140, c, bev=.02, low=.01, extra=.050 * np.sqrt(np.clip(1 - (r / .142)**2, 0, 1)), glow=(c * g[:, None])[(r <= .142) & front] if tone else None, mask=front)
    # the crater on each side
    cx, cy = .04, .16; u, w = a - cx, b - cy; r = np.hypot(u, w); t = np.arctan2(w, u)
    if not opened:
        S.put(r - .545 - .02 * np.sin(t * 5 + 1), .112, OBS * 1.2, bev=.06, low=.05)
        for k in range(9):
            g_ = k * 2 * np.pi / 9 + .15; uu, ww = turn(u, w, g_); wide = .5 + .12 * np.sin(k * 2.4); d = np.maximum(np.abs(ww) - uu * np.tan(np.pi / 9) + .012, np.maximum(.225 - uu, uu - .50 - .04 * np.sin(k * 1.9))); S.put(np.where(uu > 0, d, 9), .150 + .012 * np.sin(k * 3.1), OBS * (1.25 + .12 * np.sin(k * 5)), bev=.05, low=.05, extra=.075 * np.clip(1 - (uu - .225) / .28, 0, 1)); S.vein(np.where(uu > 0, ww + .015 * np.sin(uu * 40 + k), 9), .010, HOT, mask=(d < -.02), deep=.010, power=.5)
        S.put(np.abs(r - .235) - .022, .222, GOLD, bev=.02, low=.03); c, g = pool(p, .085, 22) if tone else (0, 0); S.put(r - .215, .120, c, bev=.02, low=.01, glow=(c * g[:, None])[r <= .215] if tone else None, extra=.018 * np.sin(np.clip(r / .215, 0, 1) * np.pi))
        # forearm of stone with a heavy fist, held under the crater
        g_ = poly(a, b, [(.34, -.36), (.90, -.28), (1.10, -.34), (1.08, -.62), (.86, -.70), (.36, -.70), (.26, -.52)]); S.put(g_, .150, OBS * 1.3, bev=.06, low=.06); e, i = grain(.20, 6).at(p); S.vein(e, .010, HOT, mask=g_ < -.03, deep=.010)
        for c in (.40, .90): S.put(np.maximum(np.abs(a - c - .05 * b) - .034, np.abs(b + .50) - .205), .172, GOLD, bev=.025, low=.03)
        for i in range(4): S.put(box2(a - 1.12, b + .655 - .105 * i, .125, .049, .044), .160 + .010 * (i in (1, 2)), RED * 1.05, bev=.045, low=.05); S.put(box2(a - 1.215, b + .655 - .105 * i, .040, .040, .034), .178 + .010 * (i in (1, 2)), OBS * 1.4, bev=.03, low=.03)
        # the four wings folded down the back: two tiers, black fingers, dark skin lit by its veins
        for tier, (jx, jy, B, Ls, top) in enumerate(((-.30, -.10, (2.70, 3.05, 3.42, 3.82), (.86, 1.02, 1.02, .84), .118), (-.22, .62, (2.62, 2.94, 3.28, 3.64, 4.02), (.90, 1.20, 1.30, 1.22, .92), .136))):
            B, Ls = np.array(B), np.array(Ls); rr = np.hypot(a - jx, b - jy); t = np.mod(np.arctan2(b - jy, a - jx), 2 * np.pi); k = np.clip(np.searchsorted(B, t) - 1, 0, len(B) - 2); f = np.clip((t - B[k]) / (B[k + 1] - B[k]), 0, 1); R = Ls[k] * (1 - f) + Ls[k + 1] * f - .20 * np.sin(np.pi * f)**.8; d = np.maximum.reduce([rr - R, (B[0] - t) * rr, (t - B[-1]) * rr])
            S.put(d, top, ramp(rr / 1.3, CRUST * 1.4, DARK * .8, DARK * 1.3, EMB * .7) if tone else 0, bev=.02, low=.02, extra=.028 * (1 - np.sin(np.pi * f))); e, i = grain(.17, 14).at(p); S.vein(e, .009 * np.clip(rr / 1.0, .3, 1), HOT, mask=(d < -.015) & (rr > .30), deep=.004, power=.55)
            for j, (g_, L) in enumerate(zip(B, Ls)): uu, ww = turn(a - jx, b - jy, g_); S.tube(np.where(uu > 0, np.abs(ww), rr), np.interp(uu, [0, L], [.056, .018]) * (uu < L + .02), top + .026 + .003 * j, OBS * 1.2, high=.8)
            S.put(rr - .120, top + .070, OBS * 1.3, bev=.05, low=.05); S.gem(a - jx, b - jy, .058, top + .070, HOT, rim=GOLD, rimw=.022, power=.7)
    # two rows of spines down the back with a glowing trench between them
    f = np.where(z < .15, np.maximum(bw - .055, np.abs(v - .45) - .95), 9); c, g = pool(p, .070, 24) if tone else (0, 0); S.put(f, .080, c, bev=.01, low=.01, glow=(c * g[:, None])[f <= 0] if tone else None)
    for i in range(8):
        c = 1.42 - .27 * i; f = v - c; w = .125 - .005 * i; S.put(np.maximum(np.abs(bw - .125) - w * .62 * np.clip(1.1 - (f + .13) / .30, 0, 1)**.6, np.abs(f) - .150), .172 + .002 * i, OBS * 1.25, bev=.05, low=.06, extra=.050 * step(-.14, .05, f), mask=(z < .15) & (c > -.55))
    if not opened:
        # the tail comes round under the left side; the mace at its end glows
        T = [(0, -.55, -.90), (.40, -.76, -.62), (.68, -.86, -.05), (.44, -.95, .40)]; d, t = rope(N, T); S.tube(d, np.interp(t, [0, .06, 1], [.03, .150, .105]), .090, np.where((np.abs((t * 14) % 1 - .5) < .10)[:, None], RED * .5, RED * .9) if tone else 0, high=.95)
        c0 = unit(np.array([.20, -.93, .56])); rr = np.arccos(np.clip(N @ c0, -1, 1)); c, g = lava(p, OBS * 1.2, size=.13, w=.013) if tone else (0, 0); S.put(rr - .235, .110, c, bev=.05, low=.05, glow=(c * g[:, None])[rr <= .235] if tone else None, extra=.050 * np.sqrt(np.clip(1 - (rr / .235)**2, 0, 1)))
        mask_(S, x, y, z, lon, lat, N, M)
    else:
        c = np.hypot(x / 1.05, z - .30); up = y > 0
        for r_, h, col in ((.375, .134, GOLD), (.315, .148, OBS * 1.3), (.245, .070, DARK)): S.put(np.where(up, c - r_, 9), h, col, bev=.03, low=.04)
        for cx, cy, r_, col in ((-.40, .56, .17, GOLD), (-.52, .10, .15, GOLD), (.26, .36, .24, OBS * 1.4), (.10, -.62, .31, OBS * 1.4)): h = np.hypot(a - cx, b - cy); S.put(h - r_ - .050, .138, col, bev=.03, low=.04); S.put(h - r_, .078, CRUST, bev=.015)
        h = np.hypot(x, y + .32); S.put(np.where(z < 0, h - .29, 9), .134, OBS * 1.3, bev=.03, low=.04); S.put(np.where(z < 0, h - .235, 9), .074, DARK, bev=.02)

def mask_(S, x, y, z, lon, lat, N, M):
    """The head: a black mask with a red muzzle under it, six gold horns in a crown, burning eyes."""
    W = np.abs(lon * np.cos(lat) * .88); H = (lat - .62) * .88; near = z > .02; tone = S.tone; cz = np.arctan2(-z, y); ax = np.abs(x)
    for i, (o, L, w, y0) in enumerate(((.26, .60, .080, .02), (.0, .80, .100, -.08))): d, t, c = feather(cz - y0, (ax - o) if o else x, L, w, .25 if o else 0.); S_flame(S, np.where(y > 0, d, 9), .150 + .016 * i, t)
    for pts, r0, top in (([(.14, .92, .42), (.24, .99, .08), (.32, .93, -.28), (.32, .78, -.60)], .076, .150), ([(.33, .80, .52), (.54, .82, .18), (.66, .74, -.16), (.66, .62, -.44)], .066, .146), ([(.44, .58, .70), (.68, .58, .46), (.86, .50, .18)], .050, .140)):
        d, t = rope(M, pts); r = r0 * (1 - .88 * t**1.6); S.tube(d, r * (t < .995), top, (np.where(((np.abs((t * 11) % 1 - .5) < .10) & (t < .7))[:, None], GOLD * .5, ramp(t, GOLD * .8, GOLD, GOLD * 1.1))) if tone else 0, high=1.2)
    S.put(poly(W, H, [(0, -.50), (.13, -.48), (.22, -.30), (.27, -.08), (.2, .04), (0, .04)]), .164, OBS * 1.2, bev=.05, low=.05, mask=near)
    f = poly(W, H, [(0, .20), (.18, .18), (.24, .04), (.21, -.12), (.165, -.25), (.155, -.36), (.10, -.43), (0, -.445)]); mz = np.clip(1 - (W / .16)**2, 0, 1) * step(.10, -.18, H); S.put(f, .184, RED * 1.08, bev=.06, low=.05, extra=.050 * mz, mask=near); m = near & (f < -.01)
    e, i = grain(.065, 5).at(N * R0); S.line(e, w=.006, deep=.007, mask=m & (f < -.03) & (H > -.30)); S.line(f + .040, w=.008, deep=.018, mask=m & (H < -.13)); S.dye(near & (np.hypot((W - .070) / 1.1, (H + .365) / 1.5) < .022), BLK * .4)
    # the mask: brow, cheeks and a blade down the middle, lit from within
    c = poly(W, H, [(0, -.12), (.04, -.06), (.055, -.01), (.12, .030), (.24, .085), (.255, -.02), (.225, -.16), (.30, -.24), (.40, -.10), (.42, .10), (.34, .27), (.18, .33), (0, .36)]); S.put(c, .222, OBS * 1.2, bev=.045, low=.05, mask=near); m = near & (c < -.025); S.vein(np.abs(W - .10 - .9 * np.maximum(H - .10, 0)), .010, HOT, mask=m & (H > .08) & (H < .30)); S.vein(W - .325 - .12 * H, .010, HOT, mask=m & (H < .14))
    S.put(poly(W, H, [(0, .30), (.052, .18), (.030, -.02), (0, -.10)]), .240, GOLD, bev=.03, low=.03, mask=near)
    S.put(poly(W, H, [(.066, -.040), (.12, .012), (.235, .066), (.238, -.005), (.165, -.070), (.09, -.080)]), .208, BLK * .5, bev=.01, low=.02, mask=near); S.put(poly(W, H, [(.086, -.040), (.13, .000), (.222, .044), (.224, .004), (.16, -.052), (.10, -.062)]), .214, WHITE, bev=.012, low=.01, glow=SUN * .8, mask=near)

# ---- the pieces of the open form
HEAD = np.array([0, 1.34, .70])
def head(p):
    q = p - HEAD; x, y, z = q.T; m = np.c_[np.abs(x), y, z]; n = len(p); hide = scaly(p, RED, .055)
    skull = ellipsoid(q, (0, .01, -.04), (.195, .170, .22)); snout = ellipsoid(q, (0, -.030, .19), (.140, .100, .21)); nose = ellipsoid(m, (.052, .012, .345), (.060, .052, .060)); top = melt(melt(skull, snout, .09), nose, .04); hide = np.array(hide); hide[np.hypot(m[:, 0] - .054, y - .044) + .5 * (z < .32) < .018] = BLK * .5
    u, w = turn(z + .02, y + .085, -.24); jaw = ellipsoid(np.c_[x, w, u], (0, -.040, .16), (.128, .058, .215)); jw = np.maximum(ellipsoid(np.c_[x, w, u], (0, -.050, .15), (.142, .066, .225)), w + .050); mouth = ellipsoid(q, (0, -.080, .14), (.112, .070, .18)); teeth = np.full(n, 9.)
    for k, xx in ((.10, .118), (.17, .114), (.24, .100), (.30, .074)): teeth = np.minimum(teeth, ellipsoid(m, (xx, -.092, k), (.019, .034, .019)))
    eu, ev = turn(z - .150, y - .056, -.40); eye = ellipsoid(np.c_[m[:, 0], ev, eu], (.150, 0, 0), (.046, .034, .070)); sock = ellipsoid(np.c_[m[:, 0], ev, eu], (.136, 0, -.005), (.052, .054, .094))
    cap = np.maximum(np.abs(ellipsoid(q, (0, .02, -.05), (.205, .190, .245))) - .026, np.maximum(.090 + .35 * np.abs(x) - y, z - .20)); cc, cg = lava(p, OBS * 1.2, size=.15, w=.010); brow, _ = limb(m, [(.030, .085, .270), (.120, .130, .200), (.205, .190, .05), (.255, .275, -.10)], (.032, .044, .050, .018)); blade, _ = limb(q, [(0, .045, .33), (0, .135, .20), (0, .215, .02), (0, .23, -.16)], (.022, .040, .050, .03))
    cheek = np.maximum(ellipsoid(m, (.165, -.045, .010), (.070, .125, .170)), -.03 - m[:, 0]); hs = []
    for pts, rad in (([(.075, .17, -.06), (.12, .34, -.18), (.17, .47, -.38), (.16, .62, -.54)], (.064, .058, .038, .010)), ([(.15, .13, -.10), (.28, .24, -.22), (.38, .30, -.42), (.40, .43, -.60)], (.060, .054, .036, .010)), ([(.18, -.02, -.10), (.32, .02, -.20), (.41, .14, -.30)], (.048, .036, .010)), ([(.115, -.16, .05), (.185, -.23, .13), (.20, -.21, .25)], (.040, .032, .010))): hs.append(horn(m, pts, rad, GOLD))
    fl = np.full(n, 9.); ft = np.zeros(n)
    for o, a, L, w0 in ((0, .02, .44, .062), (0, -.13, .52, .068), (.07, -.05, .36, .050), (.075, -.18, .38, .050)): d, t = limb(m if o else q, [(o, .12, a), (o * 1.4, .12 + L * .5, a - .06), (o * 1.3, .12 + L * .8, a - .20), (o * 1.7, .12 + L, a - .24)], (w0, w0 * .95, w0 * .55, .008)); ft = np.where(d < fl, t, ft); fl = np.minimum(fl, d)
    nk, t = limb(p, [(0, .70, .24), (0, .90, .44), (0, 1.10, .48), (0, 1.30, .58)], (.285, .235, .190, .165)); lead = p[:, 2] - np.interp(t, [0, .33, .66, 1], [.24, .44, .48, .58]); g = (lead > .03) & (np.abs(x) < .140); b = np.abs(np.sin(np.pi * 9 * t)); nk = nk - .018 * step(0, .05, lead) * b**.6 * (np.abs(x) < .145); nc = scaly(p, RED); nc[g] = GOLD; nc[g & (b < .16)] = GOLD * .4
    rows = np.min([limb(np.c_[np.abs(p[:, 0]), p[:, 1:]], [(.07, yy, zz), (.09, yy + .11, zz - .15), (.10, yy + .23, zz - .20)], (.056, .038, .009))[0] for yy, zz in ((.90, .24), (1.06, .30), (1.22, .38))], 0)
    return [(top, hide), (jaw, hide * .9), (jw, OBS * 1.3), (mouth, np.array([255, 120, 30.]), .25), (teeth, BONE), (sock, BLK * .7), (eye, WHITE, .85), (cap, cc, cg), (brow, OBS * 1.4), (blade, GOLD), (cheek, cc, cg)] + hs + [(fl, flame(ft), .5), (nk, nc), (rows, OBS * 1.3)]

R1, R2 = np.array([.62, .72, -.42]), np.array([.72, .22, -.56])
def hide_(u, v, near, r, a, w):
    c = ramp(np.hypot(u, v) / 2.0, CRUST * 1.4, DARK * .9, DARK * 1.4, EMB * .8); c = c * (1 - .25 * np.clip(near / .2, 0, 1))[:, None]
    if PLAIN[0]: return c, np.zeros(len(u))
    d, _ = grain(.20, 14).at(np.c_[u, v, 0 * u]); k = 1 - step(.004, .013, d); k = k * step(.25, .6, np.hypot(u, v)); return c * (1 - k[:, None]) + HOT * k[:, None], k * .55
def wing(p):
    bone = lambda q, t: lava(q, OBS * 1.2, size=.20, w=.008); res = batwing(p, R1, (.72, .86), [(1.70, 1.26), (1.98, .58), (1.78, -.04), (1.30, -.40), (.76, -.42)], (.10, -.16), hide_, bone, knuckle=GOLD, bones=(.062, .046, .013), lean=.30); q = p - R1; f = np.c_[q[:, 0], q[:, 1], q[:, 2] + .30 * np.maximum(q[:, 0], 0)]
    for pts in ([(.70, .88, 0), (.64, 1.08, .03), (.50, 1.20, .05)], [(.74, .88, 0), (.84, 1.06, .04), (.86, 1.24, .08)]): res.append(horn(f, pts, (.060, .042, .012), GOLD, 6))
    return res + [(sphere(q, (0, 0, 0), .165), OBS * 1.4)]
def small(p):
    bone = lambda q, t: lava(q, OBS * 1.2, size=.20, w=.008); q = p - R2; return batwing(p, R2, (.56, .22), [(1.36, .22), (1.34, -.30), (.96, -.62), (.52, -.66)], (.06, -.26), hide_, bone, knuckle=GOLD, bones=(.052, .038, .011), lean=.42) + [(sphere(q, (0, 0, 0), .145), OBS * 1.4)]
SH = np.array([.80, .46, .34])
def arm(p):
    """A crater for a shoulder, a forearm of black rock and a great fist."""
    k = unit(np.array([.74, .66, .10])); e1 = unit(np.cross(k, [0, 0, 1.])); e2 = np.cross(k, e1); q = p - SH; w = q @ k; u, v = q @ e1, q @ e2; r = np.hypot(u, v); t = np.arctan2(v, u); n = len(p); seg = np.mod(t / (2 * np.pi) * 8, 1); res = []
    prof = np.interp(w, [-.10, .05, .20, .33], [.330, .345, .265, .185]); rock = np.maximum(np.maximum((r - prof - .020 * np.sin(np.floor(t / (2 * np.pi) * 8) * 2.4) + .030 * step(.10, 0, np.minimum(seg, 1 - seg))) * .85, -.08 - w), w - .30 - .030 * np.sin(np.floor(t / (2 * np.pi) * 8) * 3.7)); rock = np.maximum(rock, .135 + .15 * np.clip(.30 - w, -1, 0) - r + 9 * (w < .16)); c, g = lava(p, OBS * 1.2, size=.17, w=.011); rg = np.maximum(np.abs(np.hypot(r - .165, w - .30)) - .030, -9); res += [(rock, c, g), (rg, GOLD)]
    c, g = pool(p, .085, 22); res.append((np.maximum(r - .165, np.abs(w - .13) - .09), c, g)); fl = np.full(n, 9.); ft = np.zeros(n)
    for i, (a_, L) in enumerate(((.4, .22), (2.3, .28), (4.2, .24), (0, .36))): o = SH + k * .20 + (e1 * np.cos(a_) + e2 * np.sin(a_)) * (.085 if i < 3 else 0); d, s = limb(p, [o, o + k * L * .4 + [0, .06, 0], o + k * L * .6 + [0, L * .45, 0], o + k * L * .7 + [0, L * .85, -.04]], (.052, .050, .032, .007), 6); ft = np.where(d < fl, s, ft); fl = np.minimum(fl, d)
    res.append((fl, flame(ft), .5)); s, e, h = SH + [.02, -.12, .02], np.array([1.12, .02, .52]), np.array([.98, -.20, .98]); ax = unit(h - e); L = np.linalg.norm(h - e); t = (p - e) @ ax; r = np.linalg.norm(p - e - t[:, None] * ax, axis=1); sd = unit(np.cross([0, 1., 0], ax)); up = np.cross(ax, sd); h_ = p - h; q = np.c_[h_ @ sd, h_ @ up, h_ @ ax]
    res.append((limb(p, [s, (s + e) / 2 + [.05, .02, 0], e], (.150, .135, .125))[0], scaly(p, RED))); c, g = lava(p, OBS * 1.2, size=.17, w=.011); res.append((np.maximum(r - np.interp(t, [0, L * .6, L], [.165, .185, .140]), np.maximum(-.07 - t, t - L + .03)) * .95, c, g))
    for k_, rr in ((-.05, .186), (L - .05, .162)): res.append((np.maximum(r - rr, np.abs(t - k_) - .028) - .004, GOLD))
    for a_ in (.12, .30): res.append(horn(p, [e + ax * a_ + up * .12, e + ax * (a_ - .02) + up * .24 + [.05, 0, 0], e + ax * (a_ - .10) + up * .33 + [.08, 0, 0]], (.052, .036, .012), GOLD, 5))
    res.append((ellipsoid(q, (0, 0, .070), (.135, .118, .110)), scaly(p, RED)))
    for i in range(4): f = limb(q, [(-.102 + .068 * i, .060, .13), (-.104 + .069 * i, .045, .225), (-.098 + .066 * i, -.060, .245)], (.045, .045, .040)); res.append((f[0], np.where((f[1] > .72)[:, None], OBS * 1.4, RED * 1.02)))
    f = limb(q, [(-.110, -.03, .07), (-.150, -.07, .16), (-.072, -.098, .215)], (.048, .045, .037)); res.append((f[0], np.where((f[1] > .72)[:, None], OBS * 1.4, RED * 1.02))); return res
FOOT = np.array([.64, -1.26, .32])
def leg(p):
    q = p - FOOT; u, w = turn(q[:, 2], q[:, 0], .30); f = np.c_[w, q[:, 1], u]; hide = scaly(p, RED); th = ellipsoid(p, (.56, -.54, .16), (.300, .350, .34)); sh = limb(p, [(.60, -.74, .32), (.64, -.96, .22), FOOT + [0, .12, .0]], (.195, .165, .150))[0]; c, g = lava(p, OBS * 1.2, size=.17, w=.011)
    kn = np.maximum(ellipsoid(p, (.62, -.68, .42), (.225, .205, .150)), .32 - p[:, 2] + .3 * np.abs(p[:, 0] - .6)); y = q[:, 1]; r = np.hypot(q[:, 0], q[:, 2] + .02); shin = np.maximum(ellipsoid(p, (.64, -.96, .33), (.165, .185, .115)), .24 - p[:, 2]); gr = np.maximum(r - .185, np.abs(y - .205) - .045) - .006; h = horn(p, [(.62, -.60, .52), (.64, -.52, .66), (.65, -.40, .72)], (.070, .046, .012), GOLD, 5)
    return [(th, hide), (sh, hide), (kn, c, g), (shin, c, g), (gr, GOLD), h] + [(d * .9, c_) for d, c_ in toes(f, RED, OBS * 1.4, 3, .46, 1.38)]
TAIL = [(0, -.32, -.78), (0, -.64, -1.18), (-.10, -1.0, -1.46), (-.40, -1.08, -1.74), (-.80, -.90, -1.86), (-1.04, -.52, -1.80)]
def tail(p):
    c = curve(TAIL, 9); d, t = chain(p, c, thick(len(c), .255, .215, .175, .140, .110, .085)); hide = scaly(p, RED); hide = np.array(hide); hide[np.abs((t * 24) % 1 - .5) < .06] *= .55; T = np.gradient(c, axis=0); n = len(p); sp = np.full(n, 9.)
    for k in np.linspace(.08, .84, 9):
        j = int(k * (len(c) - 1)); f = unit(T[j]); s = unit(np.cross(f, [0, 1., 0])); o = unit(np.cross(s, f)); r0 = np.interp(k, [0, 1], [.24, .09])
        for g in (-1, 1): e = unit(o + g * .45 * s); sp = np.minimum(sp, limb(p, [c[j] + e * r0 * .6, c[j] + e * (r0 + .07) + f * .05, c[j] + e * (r0 + .14) + f * .13], (.062, .042, .010), 5)[0])
    e = c[-1] + [-.06, .16, .04]; l = p - e; r = np.linalg.norm(l, axis=1); gd, gi = grain(.17, 6).at(p); ball = r - .235 - .025 * step(0, .03, gd); cc, cg = lava(p, OBS * 1.2, size=.17, w=.016, seed=6, patch=-1.5); res = [(d, hide), (sp, OBS * 1.3), (ball * .8, cc, cg), (np.maximum(np.linalg.norm(p - c[-1] + [0, .02, 0], axis=1) - .125, -9), GOLD)]
    fl = np.full(n, 9.); ft = np.zeros(n); G = (np.arange(11) + .5) / 11; ph = np.arccos(1 - 2 * G); th = np.pi * (1 + 5**.5) * np.arange(11)
    for u in np.c_[np.cos(th) * np.sin(ph), np.cos(ph), np.sin(th) * np.sin(ph)]:
        if u @ unit(np.array([.06, -.16, -.04])) > .75: continue
        g, s = limb(p, [e + u * .20, e + u * .30, e + u * .42 + [0, .02, 0]], (.070, .048, .008), 5); ft = np.where(g < fl, s, ft); fl = np.minimum(fl, g)
    return res + [(fl, ramp(ft, OBS * 1.3, OBS * 1.3, EMB, HOT), .45 * step(.4, .8, ft))]

def closed_parts(faces=60000): return [body('body', lambda S, *n: plates(S, *n, False), R0, faces, node='all', col=CRUST, rim=GOLD)]
def open_parts(faces=40000):
    return [body('body', lambda S, *n: plates(S, *n, True), R0, faces, node='body', col=CRUST, rim=GOLD),
        P('head', head, (-.60, .38, -.34), (.60, 2.12, 1.20), .0105, 17000, 'head'),
        P('wing_l', wing, (.38, .10, -1.16), (2.72, 2.12, -.16), .012, 9500, 'wing_l'), P('wing_r', mirror(wing), (-2.72, .10, -1.16), (-.38, 2.12, -.16), .012, 9500, 'wing_r'),
        P('small_l', small, (.50, -.58, -1.30), (2.18, .56, -.34), .012, 6000, 'small_l'), P('small_r', mirror(small), (-2.18, -.58, -1.30), (-.50, .56, -.34), .012, 6000, 'small_r'),
        P('arm_l', arm, (.36, -.46, -.10), (1.52, 1.34, 1.34), .011, 10000, 'arm_l'), P('arm_r', mirror(arm), (-1.52, -.46, -.10), (-.36, 1.34, 1.34), .011, 10000, 'arm_r'),
        P('leg_l', leg, (.20, -1.29, -.24), (1.04, -.12, .98), .011, 6500, 'leg_l'), P('leg_r', mirror(leg), (-1.04, -1.29, -.24), (-.20, -.12, .98), .011, 6500, 'leg_r'),
        P('tail', tail, (-1.62, -1.34, -2.36), (.36, .22, -.46), .0125, 12000, 'tail')]
F = np.array([-1, 1, 1])
MOVES = dict(head=dict(at=HEAD, fold=HEAD - [0, .78, .52]), wing_l=dict(at=R1, fold=(.40, .42, -.30), turn=(1, 1.25)), wing_r=dict(at=R1 * F, fold=(-.40, .42, -.30), turn=(1, -1.25)), small_l=dict(at=R2, fold=(.42, .10, -.24), turn=(1, 1.15)), small_r=dict(at=R2 * F, fold=(-.42, .10, -.24), turn=(1, -1.15)),
    arm_l=dict(at=SH, fold=(.28, .16, .0)), arm_r=dict(at=SH * F, fold=(-.28, .16, .0)), leg_l=dict(at=(.56, -.54, .16), fold=(.28, -.06, .02)), leg_r=dict(at=(-.56, -.54, .16), fold=(-.28, -.06, .02)), tail=dict(at=(0, -.32, -.78), fold=(.20, .16, .62)))
LIFT = 1.26 - .944
if __name__ == '__main__': run(closed_parts, open_parts, MOVES, LIFT)
