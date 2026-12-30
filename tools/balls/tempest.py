"""
Tempest Aeryx's ball, the game's own design after the owner's own pictures. Closed: a storm drawn into a ball, feathers
whirling round an eye of light on each side, the masked head under its crest above a white breastplate. Open: it stands
high on long armoured legs like a heron, its neck in an S, its wings hung in an arch under silver blades, the plumes of
its tail thrown up and over behind it.
"""
from aeryx import *
from aeryx import BARS, birdwing, plume, plumes, quill, ruff, vane

ABYSS, TEAL, AQUA, CYAN, ICE = np.array([8, 40, 50.]), np.array([14, 88, 98.]), np.array([28, 144, 150.]), np.array([104, 222, 222.]), np.array([212, 248, 246.])
SILVER, WHITE, BOLT, SLATE = np.array([190, 204, 210.]), np.array([236, 242, 244.]), np.array([110, 244, 255.]), np.array([64, 74, 84.])
BARS[0] = .34
R0 = .90
def breastplate(S, W, V, front):
    """A white breastplate cut like a mask, teal inlays, a stone of light in the middle."""
    tone = S.tone; f = poly(W, V, [(0, .06), (.10, .14), (.34, .26), (.56, .24), (.58, .02), (.44, -.26), (.24, -.50), (.10, -.72), (0, -.80)]); S.put(f - .030, .146, SILVER * .8, bev=.03, low=.05, mask=front); S.put(f, .172, WHITE, bev=.045, low=.045, mask=front)
    for pts in ([(.15, .08), (.36, .19), (.50, .17), (.51, .06), (.30, .02)], [(.17, -.12), (.40, -.10), (.34, -.24), (.20, -.38), (.14, -.32)]): S.put(poly(W, V, pts), .186, TEAL * 1.15, bev=.02, low=.025, mask=front)
    S.vein(np.where(front & (f < -.02), np.abs(W - .055 - .10 * np.maximum(-.46 - V, 0)) + 9 * (V > -.42), 9), .010, BOLT); g = np.maximum(np.abs(W) * 1.25 + np.abs(V + .16) * .80 - .150, W - .098); S.put(g - .030, .206, SILVER, bev=.022, low=.03, mask=front); k = np.clip(-g / .10, 0, 1); c = np.clip(ramp(k, AQUA, BOLT, ICE), 0, 255) if tone else 0
    S.put(g, .200, c, bev=.006, low=.008, extra=.055 * np.clip(k * 1.6, 0, 1), glow=(c * .55)[(g <= 0) & front] if tone else None, mask=front)

def plates(S, x, y, z, opened):
    n = len(x); N = np.c_[x, y, z]; p = N * R0; ax = np.abs(x); M = np.c_[ax, y, z]; lon = np.arctan2(x, z); lat = np.arcsin(np.clip(y, -1, 1)); tone = S.tone; every = np.ones(n, bool)
    rho = np.arccos(np.clip(ax, -1, 1)); q = np.maximum(np.hypot(y, z), 1e-6); a, b = rho * z / q, rho * y / q; U, V = lon * np.cos(lat * .75), lat; W = np.abs(U); front = z > -.05; bl0 = np.arctan2(x, -z); bl = bl0 * np.cos(lat); v = np.arctan2(y, -z)
    S.scales(np.where(z < 0, bl0, lon) * np.cos(lat * .92), lat, .185, .135, .072, TEAL, every, bev=.024, tip=.034, alt=AQUA, point=.3)
    if not opened:
        # the storm on each side: three rings of feathers whirling round an eye of light
        cx, cy = -.10, .06; u0, w0 = a - cx, b - cy
        for r0, m, L, w, turn_, bend, top, cols, lift in ((.66, 15, 1.00, .135, 1.36, -.62, .104, (ABYSS, TEAL * .9, TEAL, AQUA), .034), (.40, 13, .74, .105, 1.42, -.85, .134, (ABYSS, TEAL * .9, AQUA, CYAN), .032), (.18, 9, .46, .072, 1.45, -1.35, .164, (ABYSS, TEAL, AQUA, CYAN), .026)):
            for i in range(m): g = 2 * np.pi * i / m + r0; o = np.array([np.cos(g), np.sin(g)]) * r0; u, v_ = turn(u0 - o[0], w0 - o[1], g + turn_); quill(S, u + .10, v_, L + .10, w, bend, top + .0015 * i, cols, lift=lift, low=.032)
        r = np.hypot(u0, w0); S.put(r - .205, .206, SILVER, bev=.035, low=.05); S.line(r - .165, w=.007, deep=.012); S.gem(u0, w0, .115, .214, BOLT, rim=SLATE, rimw=.022, power=.6)
        # three long plumes down the back, light along their quills
        for i in (1, -1, 0):
            u, w_ = turn(-(v - .70), bl - .10 * i, .20 * i); m = (z < .25) & (u > -.1); quill(S, u, w_, 1.98 - .22 * abs(i), .185, 0, .156 + .018 * (i == 0), (ABYSS, TEAL, AQUA, CYAN), mask=m, lift=.036); S.vein(np.where(m & (u > .1) & (u < 1.4), w_ + .016 * (np.abs(u * 7 % 2 - 1) - .5), 9), .010, BOLT, deep=.004)
            e = np.where(m, np.hypot((u - 1.62 + .20 * abs(i)) / 1.45, w_), 9); S.put(e - .088, .216, SILVER * .9, bev=.02, low=.025); S.put(e - .058, .222, BOLT * .9, bev=.02, low=.02, glow=BOLT * .35)
        d = np.where(z < .1, np.maximum(np.abs(bl) * 1.0 + np.abs(v - .66) * .8 - .24, np.abs(bl) - .19), 9); S.put(d, .206, SILVER, bev=.04, low=.05); S.gem(np.where(z < .1, bl, 9), v - .66, .070, .214, BOLT, rim=SLATE, rimw=.02, power=.5)
        breastplate(S, W, V + .16, front)
        for i, c in enumerate((.13, .29, .45)):
            f = np.where(front | (lat < -.9), np.hypot((W - c) / .078, (V + 1.10 - .06 * i) / .14) * .078 - .078, 9); S.put(f, .150, CREAM * (.80 + .05 * i), bev=.055, low=.06); S.put(np.where(front | (lat < -.9), np.hypot((W - c) / .054, (V + 1.21 - .06 * i) / .060) * .054 - .054, 9), .172, SLATE * .7, bev=.04, low=.04)
        face(S, x, y, z, N, M, lon, lat, p)
    else:
        breastplate(S, W, V + .02, front)
        c = np.hypot(x, z - .44); S.put(np.where(y > 0, c - .315, 9), .130, SILVER, bev=.03, low=.04); S.put(np.where(y > 0, c - .245, 9), .060, ABYSS, bev=.02)
        for cx, cy, r_ in ((-.46, .64, .19), (.06, -.66, .29)): h = np.hypot(a - cx, b - cy); S.put(h - r_ - .055, .128, SILVER, bev=.03, low=.04); S.put(h - r_, .066, ABYSS, bev=.015)
        h = np.hypot(x, y - .04); S.put(np.where(z < 0, h - .30, 9), .128, SILVER, bev=.03, low=.04); S.put(np.where(z < 0, h - .24, 9), .066, ABYSS, bev=.02); cx, cy = .02, -.02; u0, w0 = a - cx, b - cy
        for i in range(8): g = 2 * np.pi * i / 8; o = np.array([np.cos(g), np.sin(g)]) * .13; u, v_ = turn(u0 - o[0], w0 - o[1], g + 1.42); quill(S, u + .08, v_, .50, .075, -1.2, .108 + .0015 * i, (ABYSS, TEAL, AQUA, CYAN * .9))
        S.put(np.hypot(u0, w0) - .135, .136, SILVER, bev=.03, low=.04); S.gem(u0, w0, .080, .146, BOLT, rim=SLATE, rimw=.018, power=.5)

def face(S, x, y, z, N, M, lon, lat, p):
    """The masked head: a silver helm split by a teal ridge, narrow bright eyes, a slate beak, plumes thrown back over it."""
    tone = S.tone; W = np.abs(lon) * np.cos(lat); H = lat - .44; near = z > .02; cz = np.arctan2(-z, y); ax = np.abs(x)
    for i, (o, L, w, y0) in enumerate(((.52, .70, .085, -.34), (.36, .92, .095, -.46), (.18, 1.14, .105, -.58), (0, 1.34, .115, -.68))): quill(S, np.where(y > .1, cz - y0, -9), (ax - o) if o else x, L, w, .34 if o else 0., .134 + .012 * i, (AQUA, CYAN, ICE, ICE), low=.035, lift=.034, glow=.12)
    for i, (pts, col) in enumerate((([(.26, .10), (.52, .16), (.74, .30), (.56, .06), (.30, -.04)], SILVER * .82), ([(.24, -.02), (.46, -.04), (.70, .06), (.50, -.16), (.24, -.13)], TEAL), ([(.17, -.12), (.34, -.20), (.56, -.18), (.34, -.32), (.14, -.24)], SILVER * .82))): S.put(poly(W, H, pts), .182 + .006 * i, col, bev=.03, low=.05, mask=near)
    f = poly(W, H, [(0, -.12), (.10, -.12), (.20, -.10), (.30, -.02), (.36, .12), (.33, .26), (.18, .34), (0, .36)]); S.put(f, .205, SILVER, bev=.06, low=.06, mask=near); S.line(np.where(near & (f < -.02), W - .13 - .25 * np.maximum(H - .1, 0), 9), w=.008, deep=.016); S.vein(np.where(near & (f < -.03) & (H > .13), W - .235 - .2 * (H - .2), 9), .010, BOLT)
    S.put(poly(W, H, [(.070, -.050), (.12, .030), (.31, .085), (.315, .020), (.20, -.050)]), .204, ABYSS * .7, bev=.012, low=.02, mask=near); S.put(poly(W, H, [(.100, -.038), (.14, .014), (.290, .060), (.292, .024), (.195, -.034)]), .212, BOLT, bev=.014, low=.012, glow=BOLT * .55, mask=near)
    S.put(poly(W, H, [(.045, .022), (.12, .044), (.34, .108), (.385, .190), (.22, .160), (.09, .110), (.040, .080)]), .242, SILVER * 1.12, bev=.03, low=.04, mask=near)
    k = np.clip(1 - (W / .115)**2, 0, 1) * step(.16, -.10, H); S.put(poly(W, H, [(0, .13), (.050, .10), (.100, .0), (.108, -.10), (.078, -.25), (.036, -.38), (0, -.44)]), .208, ramp(step(.0, -.40, H), SLATE * 1.5, SLATE, SLATE * .55) if tone else 0, bev=.045, low=.05, extra=.085 * k, mask=near)
    S.line(np.where(near & (W > .03) & (H < -.05), W - .088 - .06 * (H + .1), 9), w=.009, deep=.022); S.put(poly(W, H, [(0, .37), (.060, .26), (.046, .06), (0, -.02)]), .266, TEAL * 1.1, bev=.025, low=.03, mask=near); S.vein(np.where(near & (H > .04) & (H < .30), W, 9), .012, BOLT)

HEAD = np.array([0, 1.86, .72])
NECK = [(0, .62, .22), (0, .98, .58), (0, 1.34, .52), (0, 1.62, .42), (0, 1.84, .60)]
def head(p):
    """A long head in a silver helm on an S of a neck: a straight beak hooked at its end, thin plumes streaming back."""
    q = p - HEAD; x, y, z = q.T; m = np.c_[np.abs(x), y, z]; n = len(p); skull = melt(ellipsoid(q, (0, .0, -.04), (.150, .145, .22)), ellipsoid(q, (0, -.01, .14), (.105, .100, .15)), .06)
    u, _ = limb(q * [1.2, 1, 1], [(0, .015, .14), (0, .025, .36), (0, .010, .54), (0, -.075, .595)], (.092, .070, .046, .010)); up = np.maximum(u * .85, -.030 - y - 1.6 * np.maximum(z - .50, 0)); low, _ = limb(q * [1.2, 1, 1], [(0, -.050, .10), (0, -.066, .32), (0, -.060, .50)], (.064, .044, .014)); bc = ramp(step(.14, .60, z), SLATE * 1.5, SLATE, SLATE * .5); bc[np.hypot((m[:, 0] - .050) * 1.5, (y - .045) * 1.8) + .5 * np.abs(z - .27) < .030] *= .25
    eu, ev = turn(z - .100, y - .030, -.30); ey = ellipsoid(np.c_[m[:, 0], ev, eu], (.118, 0, 0), (.030, .026, .050)); sock = ellipsoid(np.c_[m[:, 0], ev, eu], (.106, 0, 0), (.034, .040, .074))
    shell = np.abs(melt(ellipsoid(q, (0, .0, -.04), (.170, .165, .242)), ellipsoid(q, (0, .0, .13), (.122, .112, .15)), .06)) - .016; helm = np.maximum(shell, .055 - y - .22 * np.maximum(-z, 0) + .10 * step(.05, .15, z)); hc = np.tile(SILVER, (n, 1)); hc[np.abs(m[:, 0] - .055 - .12 * np.maximum(-z, 0)) < .006] *= .35
    br, _ = limb(m, [(.040, .085, .25), (.110, .080, .15), (.158, .110, .0), (.190, .165, -.20), (.195, .215, -.36)], (.020, .030, .034, .024, .008)); keel, _ = limb(q, [(0, .080, .24), (0, .160, .08), (0, .205, -.12), (0, .235, -.34)], (.018, .032, .034, .008)); res = [(skull, scaly(p, TEAL, .045)), (up, bc), (np.maximum(low, y + .036), SLATE * .9), (sock, ABYSS * .5), (ey, np.array([255, 196, 70.]), .4), (helm, hc), (br, SILVER * 1.08), (keel, TEAL * 1.1)]
    rows = [((.055 * s, .06 - .03 * i, -.18), (.16 * s * (i + .3), .34 - .20 * i, -1), (0, 1, .3), .98 - .16 * i, .036, dict(curl=.20 - .06 * i, th=.012)) for i in range(4) for s in (1, -1)]; res.append(plumes(q, rows, ABYSS, TEAL, AQUA, ICE))
    nk = curve(NECK, 9); d, t = chain(p, nk, thick(len(nk), .270, .185, .135, .115, .125)); res.append((d, scaly(p, TEAL * .9, .05))); T = np.gradient(nk, axis=0)
    # hackles down the neck, silver plates up its front
    rows = []
    for i, k in enumerate(np.linspace(.10, .92, 11)):
        j = int(k * (len(nk) - 1)); f = unit(T[j]); r = np.interp(k, [0, .25, .5, .75, 1], [.270, .185, .135, .115, .125]); b = unit(np.cross([1., 0, 0], f))
        for a in np.linspace(-2.0, 2.0, 6) + .2 * (i % 2): o = -b * np.cos(a) + np.array([np.sin(a), 0, 0]); rows.append((nk[j] + o * r * .82, -f + o * .34, o, .17 + .55 * r, .034 + .10 * r, dict(th=.012, curl=-.3)))
    res.append(plumes(p, rows, ABYSS, TEAL, AQUA))
    for k in np.linspace(.06, .94, 10): j = int(k * (len(nk) - 1)); f = unit(T[j]); r = np.interp(k, [0, .25, .5, .75, 1], [.270, .185, .135, .115, .125]); b = unit(np.cross([1., 0, 0], f)); w = p - nk[j]; h = w @ f; rr = np.linalg.norm(w - h[:, None] * f, axis=1); res.append((np.maximum(np.maximum(np.abs(rr - r - .016 - .12 * h) - .014, np.abs(h) - .070), r * .62 - w @ b) * .85, SILVER * (.86 + .1 * (int(k * 20) % 2))))
    return res
R1 = np.array([.58, .56, -.40]); ARM = [(0, 0, 0), (.42, .46, 0), (.98, .66, 0), (1.42, .46, 0)]
PRIM = [(1., -44, .86, .104), (.98, -56, 1.04, .108), (.93, -64, 1.20, .112), (.86, -70, 1.28, .112), (.78, -75, 1.26, .112), (.70, -79, 1.16, .110)]; SEC = [(.61, -82, 1.04, .110), (.52, -85, .92, .110), (.43, -88, .82, .108), (.34, -92, .74, .104), (.25, -97, .64, .098)]
def wing(p):
    lean = .30; res = birdwing(p, R1, ARM, PRIM, SEC, (ABYSS, TEAL, AQUA, CYAN * .92, ICE * .9), lean=lean, armour=SILVER, gem=BOLT); q = p - R1; f = np.c_[q[:, 0], q[:, 1], q[:, 2] + lean * np.maximum(q[:, 0], 0)]
    # the silver blade along the front edge, in plates, hooked down at its end
    pts = [(.02, .10, 0), (.40, .55, 0), (.96, .78, 0), (1.46, .62, 0), (1.74, .24, 0), (1.76, -.04, 0)]; d, t = limb(f * [1, 1, .75], pts, (.070, .098, .100, .088, .060, .012)); s = np.abs((t * 7) % 1 - .5); d = d + .010 * (1 - step(.02, .07, s)); c = np.tile(SILVER, (len(p), 1)); c[s < .035] *= .35; e, _ = limb(f, pts, (0,) * 6); g = (np.abs(np.abs(f[:, 2]) - e * .98) < .006) & (t < .9) & (s > .10); c[g] = BOLT; return res + [(d, c, .5 * g)]
HIP, KNEE, HOCK, FOOT = np.array([.52, -.50, .03]), np.array([.60, -.94, .33]), np.array([.62, -1.30, -.12]), np.array([.64, -1.84, .12])
def leg(p):
    """A wader's leg: a feathered thigh, the hock bent back, a long shin in silver, slender toes with blunt ends."""
    th, t = limb(p, [HIP, (HIP + KNEE) / 2, KNEE], (.320, .235, .125)); res = [(th, scaly(p, TEAL * .9, .055))]; ax = unit(KNEE - HIP); b1 = unit(np.cross(ax, [1., 0, 0])); b2 = np.cross(ax, b1); q = p - HIP; f = np.c_[q @ b1, -(q @ ax), q @ b2]
    for i, (h, r0, r1, L, n) in enumerate(((-.06, .300, .325, .24, 15), (-.19, .235, .275, .23, 13), (-.32, .170, .215, .21, 11))): res.append(ruff(f, h, r0, r1, L, n, (ABYSS, TEAL, AQUA), phase=.5 * (i % 2)))
    skin = CREAM * [.80, .76, .70]; c = scaly(p, skin, .045); sh, _ = limb(p, [KNEE, (KNEE + HOCK) / 2 + [0, .02, 0], HOCK], (.098, .078, .076)); tr, ts = limb(p, [HOCK, (HOCK + FOOT) / 2 + [0, 0, -.02], FOOT + [0, .07, 0]], (.076, .060, .074)); c2 = np.array(c); c2[np.abs((ts * 12) % 1 - .5) < .09] *= .6; res += [(sh, c), (tr, c2)]
    gv = np.maximum(limb(p, [KNEE + [0, .02, .05], (KNEE + HOCK) / 2 + [0, .02, .055], HOCK + [0, .04, .05]], (.100, .092, .070))[0], -(p - (KNEE + HOCK) / 2) @ np.array([0, .55, .83]) - .01); g2 = np.maximum(limb(p, [HOCK + [0, -.08, .035], FOOT + [0, .20, .045]], (.082, .076))[0], (HOCK[2] - .0) * 0 - (p[:, 2] - np.interp(-p[:, 1], [1.3, 1.84], [-.12, .12])) + .02); res += [(gv, SILVER), (g2, SILVER * .94), (sphere(p, KNEE, .118), SILVER * .8), horn(p, [HOCK + [0, .0, -.03], HOCK + [0, .10, -.16], HOCK + [0, .24, -.24]], (.056, .042, .012), SILVER, 0), (ellipsoid(p, KNEE + [0, .0, .098], (.042, .058, .030)), BOLT, .4)]
    y = p[:, 1] - FOOT[1]
    for a, L in ((0, .40), (.62, .34), (-.62, .34), (np.pi, .24)): o = np.array([np.sin(a), 0, np.cos(a)]); d, t = limb(p, [FOOT + [0, .085, 0], FOOT + o * L * .45 + [0, .105, 0], FOOT + o * L + [0, .050, 0]], (.066, .056, .050)); tc = np.array(c); tc[np.abs((t * 6) % 1 - .5) < .10] *= .6; tc[t > .84] = SLATE * .7; res.append((np.maximum(d, -y), tc))
    return res
RT = np.array([0, .02, -.78])
def tail(p):
    """Lyre plumes: up, over and out to each side, an eye of light near each end."""
    res = []
    for s, L, sp, up_, bow, w in ((0, 1.86, 0, 1.9, -.36, .15), (1, 1.78, .52, 1.6, -.36, .14), (-1, 1.78, -.52, 1.6, -.36, .14), (1, 1.42, 1.0, 1.05, -.34, .115), (-1, 1.42, -1.0, 1.05, -.34, .115)):
        k = unit(np.array([sp, up_, -1.])); n = np.array([0, .6, 1.]); n = unit(n - (n @ k) * k); d, t, a = plume(p, RT, k, n, L, w, curl=bow, bend=.10 * s, th=.014); c = vane(t, a, ABYSS, TEAL, AQUA, CYAN * .95); bx = np.cross(n, k); q = p - RT; u, v, h = q @ k, q @ bx, q @ n; e = np.hypot((u - .82 * L) / 1.5, v - .10 * s * (.82 * L)**2); m = d < .02; g = np.zeros(len(p))
        if not PLAIN[0]: c = np.array(c); c[m & (e < .088)] = SILVER; c[m & (e < .066)] = ABYSS; r = m & (e < .044); c[r] = BOLT; g[r] = .5
        res.append((d, c, g))
    st, t = limb(p, [(0, .02, -.58), RT + [0, .05, -.08], RT + [0, .20, -.20]], (.265, .235, .080)); cuff = [(RT + [.17 * np.cos(a), .02 + .17 * np.sin(a), -.03], (.62 * np.cos(a), .62 * np.sin(a) + .30, -1), (np.cos(a), np.sin(a), .5), .44, .074, dict(curl=-.2, cup=.3)) for a in np.linspace(0, 2 * np.pi, 15)[:-1]]; rows = cuff + [(RT + [.03 * i, .02, -.02], (.26 * i, .85 - .1 * abs(i), -1), (0, 1, 1), .72 - .05 * abs(i), .10, dict(curl=-.25, cup=.3 * g)) for g in (1, -1) for i in (3, -3, 2, -2, 1, -1, 0)]; return res + [(st, scaly(p, TEAL * .9, .055)), plumes(p, rows, ABYSS, TEAL, AQUA)]

def closed_parts(faces=60000): return [body('body', lambda S, *n: plates(S, *n, False), R0, faces, node='all', col=ABYSS, rim=SILVER)]
def open_parts(faces=38000):
    return [body('body', lambda S, *n: plates(S, *n, True), R0, faces, node='body', col=ABYSS, rim=SILVER), P('head', head, (-.62, .30, -.62), (.62, 2.50, 1.42), .010, 18000, 'head'),
        P('wing_l', wing, (.36, -.90, -1.30), (2.62, 1.56, -.12), .0125, 16000, 'wing_l'), P('wing_r', mirror(wing), (-2.62, -.90, -1.30), (-.36, 1.56, -.12), .0125, 16000, 'wing_r'),
        P('leg_l', leg, (.10, -1.88, -.48), (1.10, -.08, .62), .010, 9000, 'leg_l'), P('leg_r', mirror(leg), (-1.10, -1.88, -.48), (-.10, -.08, .62), .010, 9000, 'leg_r'), P('tail', tail, (-.84, -.34, -2.76), (.84, 1.30, -.28), .0125, 11000, 'tail')]
F = np.array([-1, 1, 1])
MOVES = dict(head=dict(at=(0, .62, .22), fold=(0, -.80, -.33)), wing_l=dict(at=R1, fold=(.36, .34, -.28), turn=(1, 1.25)), wing_r=dict(at=R1 * F, fold=(-.36, .34, -.28), turn=(1, -1.25)), leg_l=dict(at=HIP, fold=(.16, .64, -.06)), leg_r=dict(at=HIP * F, fold=(-.16, .64, -.06)), tail=dict(at=RT, fold=(0, .60, -.10), turn=(0, -2.36)))
LIFT = 1.84 - .944
if __name__ == '__main__': run(closed_parts, open_parts, MOVES, LIFT, metal=.12, rough=.45)
