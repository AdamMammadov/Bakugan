"""
Noxaris's ball, the game's own design after the owner's own pictures. Closed: a knight of the night rolled up in his cloak,
his round shield on one side, the moon blade of his staff in his fist on the other. Open: four horse's legs under a barded
body, one foreleg lifted; the knight rises out of it, his shield comes off the ball's side onto his arm, the cloak streams
behind him and a crescent moon stands at his back.
"""
from beast import *

STEEL, IRON, SILVER, VIOLET = np.array([58, 56, 70.]), np.array([34, 32, 42.]), np.array([186, 188, 202.]), np.array([88, 42, 122.])
DEEP, NIGHT, ROSE, HORNY = np.array([48, 24, 72.]), np.array([14, 12, 20.]), np.array([255, 70, 205.]), np.array([92, 80, 92.])
from kit import SCRATCH, STONE
STONE[0] = .34
SCRATCH[0] = .07; R0 = .90; GROUND = -1.50
def side(a, b, s=1): r = max(np.hypot(a, b), 1e-6); return (s * np.cos(r), b / r * np.sin(r), a / r * np.sin(r))
def at_(lon, lat): return (np.sin(lon) * np.cos(lat), np.sin(lat), np.cos(lon) * np.cos(lat))
def steel(p, col=STEEL):
    """Forged and used: hammer marks, a bluish bloom here and there."""
    if PLAIN[0]: return np.zeros((len(p), 3))
    g = bumps(p, 7)[:, None]; k = bumps(p, 19)[:, None]; return np.clip(np.asarray(col, float) * (1 + .09 * g + .05 * k) + np.array([-3, -1, 7.]) * k, 0, 255)
def cloth(p, u, v, fold, col=VIOLET):
    """Heavy wool: a weave, darker down in the folds, paler where it rubs."""
    if PLAIN[0]: return np.zeros((len(p), 3))
    w = np.sin(u * 210) * np.sin(v * 210); g = bumps(p, 5); return np.asarray(col, float) * (np.clip(.80 + .27 * fold, .48, 1.18) * (1 + .05 * w + .06 * g))[:, None]
def drape(f): return 1.7 * (1 - np.abs(np.sin(f)))**1.4 - .55   # (cloth hangs in sharp ridges with wide hollows between)
def moon(u, v, r=.36, o=.13, k=.86): return np.maximum(np.hypot(u, v) - r, r * k - np.hypot(u, v - o))

def shield(S, a, b, p, on):
    """The round shield: a silver rim with studs, worn enamel over steel, a black sun eaten by the moon."""
    h = np.where(on, np.hypot(a, b), 9); t = np.arctan2(b, a); dome = .055 * np.sqrt(np.clip(1 - (h / .60)**2, 0, 1)); dent = .010 * bumps(p, 6)
    S.put(h - .585, .128, steel(p, SILVER), bev=.05, low=.06, extra=dome * .6); S.put(h - .500, .150, steel(p, VIOLET * 1.05), bev=.02, low=.03, extra=dome + dent)
    if S.tone: k = (h < .49) & (bumps(p, 9) + .5 * bumps(p, 27) > .92); S.c[k] = steel(p, STEEL * 1.7)[k]
    S.line(np.where(h < .48, (np.abs(((t + 1.1 * h) * 8 / np.pi) % 1 - .5) - .5) * np.maximum(h, .05) * np.pi / 8, 9), w=.007, deep=.010, mask=h > .27)
    for i in range(12): u, v = turn(a, b, i * np.pi / 6 + .1); S.put(np.where(on, np.hypot(u - .542, v) - .021, 9), .190, IRON * 1.5, bev=.018, low=.012, extra=.012)
    S.put(h - .285, .168, steel(p, SILVER * .9), bev=.02, low=.03, extra=dome); S.put(h - .250, .170, steel(p, NIGHT * 1.8), bev=.02, low=.02, extra=dome + .02 * np.sqrt(np.clip(1 - (h / .25)**2, 0, 1))); S.put(np.where(on, moon(*turn(a, b, .5), .205, .085, .84), 9), .205, steel(p, SILVER * 1.1), bev=.02, low=.02, extra=.02); S.gem(np.where(on, a - .03, 9), b - .055, .046, .220, ROSE, rim=SILVER * .8, rimw=.012, power=.5)

def plates(S, x, y, z, opened, only=False):
    n = len(x); N = np.c_[x, y, z]; p = N * R0; ax = np.abs(x); M = np.c_[ax, y, z]; lon = np.arctan2(x, z); lat = np.arcsin(np.clip(y, -1, 1)); tone = S.tone; every = np.ones(n, bool); near = np.cos(lon) > 0; W = np.abs(lon) * np.cos(lat); bl = np.arctan2(x, -z)
    rho = np.arccos(np.clip(ax, -1, 1)); q = np.maximum(np.hypot(y, z), 1e-6); a, b = rho * z / q, rho * y / q; left, right = x > 0, x < 0
    if only: shield(S, a, b - .02, p, left); return
    # ring mail under everything
    u, v = np.where(z < 0, bl, lon) * np.cos(lat * .9), lat; r0 = np.floor(v / .034); d = np.hypot(((u / .042 + .5 * (r0 % 2)) % 1 - .5) * .042, (v / .034 - r0 - .5) * .034 * 1.15) - .0135; S.put(np.full(n, -1.), .052, steel(p, IRON * .9)); k = 1 - step(.002, .007, np.abs(d)); S.h = S.h + .010 * k
    if tone: S.c = S.c * (1 - k[:, None]) + steel(p, STEEL * 1.5) * k[:, None]
    # skirt of lames under the breast, a strip of the surcoat over it
    for i in range(5): c = -.40 - .155 * i; w = .66 - .045 * i; g = lat - c + .06 * (W / .45)**2; f = np.where(near | (lat < -1.1), np.maximum(np.abs(g) - .088, W - w), 9); S.put(f, .112 - .004 * i, steel(p, STEEL * 1.1), bev=.03, low=.035); S.put(np.maximum(f, g + .062), .124 - .004 * i, steel(p, SILVER * .85), bev=.015, low=.015); S.put(np.where(f < 0, np.hypot(W - w + .055, g - .025) - .017, 9), .130, SILVER * .8, bev=.012, low=.012)
    e = .5 + .5 * np.sin(lon * 26 + .8 * np.sin(lat * 5)); f = np.where(near, np.maximum(np.abs(lon) * np.cos(lat) - .135 - .02 * np.sin(lat * 9), np.maximum(-1.08 - lat + .04 * np.sin(lon * 30), lat + .20)), 9); S.put(f, .150, cloth(p, u, v, e * 2 - 1), bev=.02, low=.03, extra=.014 * e); S.line(np.where(f < 0, f + .026, 9), w=.008, deep=.004)
    if tone: S.dye(np.abs(f + .026) < .007, SILVER * .85)
    # breastplate: a keel down the middle, silver borders, the rose stone
    f = poly(W, lat, [(0, .22), (.20, .20), (.40, .10), (.50, -.08), (.42, -.27), (.22, -.38), (0, -.42)]); S.put(np.where(near, f - .024, 9), .134, steel(p, SILVER * .9), bev=.02, low=.05); S.put(np.where(near, f, 9), .150, steel(p, STEEL * 1.15), bev=.07, low=.05, extra=.05 * np.clip(1 - W / .3, 0, 1)); S.line(np.where(near & (f < -.05), np.minimum(np.abs(W - .16 - .5 * (lat + .1)**2), np.abs(f + .075)), 9), w=.007, deep=.012); S.gem(np.where(near, lon * np.cos(lat), 9), lat + .13, .072, .206, ROSE, rim=SILVER, rimw=.022, power=.55)
    if opened:
        # bardings over the horse's back, bosses on its flanks, the rings the pieces come out of
        cz, sx = np.arctan2(-z, y), np.arcsin(np.clip(ax, 0, 1)); al = np.abs(lon); e = np.clip(.8 * drape(al * 7.2 + .4 * np.sin(lat * 4)) + .3 * drape(al * 17 + np.sin(lat * 5)) * step(.2, -.3, lat), -.7, 1.3); hem = -.36 + .05 * np.sin(al * 14) + .025 * np.sin(al * 39 + 1) - .10 * np.cos(al * 3.2)
        f = np.maximum(np.maximum(.60 - al, al - 2.75), np.maximum(hem - lat, lat - 1.12)); S.put(f, .100, cloth(p, al, lat, e), bev=.03, low=.045, extra=.040 * step(.85, -.1, lat) * e)   # (his horse cloth, falling in folds over the flanks)
        if tone: g = lat - hem; S.dye((f < 0) & ((np.abs(g - .075) < .012) | (np.abs(g - .110) < .006) | (np.abs(al - .645) < .010)), SILVER * .8)
        d, t = rope(M, [at_(.42, .74), at_(.62, .42), at_(.52, .06), at_(.40, -.08)]); S.tube(np.where(near, d, 9), .040, .104, steel(p, np.array([70, 50, 44.])), high=.4); S.put(np.where(near, np.maximum(np.abs(d) - .062, np.abs(t - .52) - .05), 9), .146, steel(p, SILVER * .9), bev=.02, low=.03); S.put(np.where(near, np.maximum(np.abs(d) - .030, np.abs(t - .52) - .026), 9), .120, IRON, bev=.01, low=.01)
        for i in range(6, -1, -1): c = .32 + .29 * i; f = np.maximum(np.abs(cz - c + .10 * sx**2) - .185, sx - .92 + .05 * i); S.put(f, .112 + .005 * (6 - i), steel(p, STEEL * (1.05 + .08 * (i % 2))), bev=.03, low=.04); S.put(np.maximum(f, .135 - (cz - c + .10 * sx**2)), .124 + .005 * (6 - i), steel(p, SILVER * .85), bev=.015, low=.015); S.put(np.where(f < 0, np.hypot(cz - c + .06, sx - .80 + .05 * i) - .020, 9), .130 + .005 * (6 - i), SILVER * .8, bev=.012, low=.012, extra=.01)
        h = np.hypot(a, b - .04); S.put(h - .36, .122, steel(p, SILVER * .9), bev=.03, low=.05); S.put(h - .30, .108, steel(p, DEEP * 1.3), bev=.02, low=.02); S.put(moon(*turn(a, b - .04, .4), .22, .09, .84), .134, steel(p, SILVER), bev=.02, low=.02)
        for cx, cy in ((.52, -.56), (-.54, -.54)): h = np.hypot(a - cx, b - cy); S.put(h - .285, .118, steel(p, SILVER * .85), bev=.03, low=.05); S.put(h - .235, .050, NIGHT, bev=.02)
        h = np.where(y > 0, np.hypot(x / 1.12, z - .42), 9); S.put(h - .375, .130, steel(p, SILVER * .85), bev=.03, low=.05); S.put(h - .32, .052, NIGHT, bev=.02); h = np.where(z < 0, np.hypot(x, y - .14), 9); S.put(h - .20, .160, steel(p, SILVER * .85), bev=.03, low=.05); S.put(h - .155, .090, NIGHT, bev=.02); return
    # the cloak drawn round the back: folds running down from the clasp, a stitched moon, a frayed hem
    s = bl * np.cos(np.clip(lat, -1.2, 1.2) * .55); ph = bl * 5.2 + .40 * np.sin(lat * 2.6 + 1) + .55 * np.sin(bl * 2.3 + .6); e = np.clip(.80 * drape(ph) + .35 * drape(bl * 8.3 + .8 * np.sin(lat * 3.4)) * step(.5, -.4, lat), -.7, 1.4); amp = .088 * step(1.25, .0, lat); hem = -.80 + .05 * np.sin(s * 8.5) + .030 * np.sin(s * 31 + 1) + .015 * np.sin(s * 77)
    f = np.maximum(np.maximum(np.abs(bl) - 1.62 + .16 * np.sin(lat * 4.2) + .30 * step(.5, 1.1, lat), hem - lat), lat - 1.30 + .20 * np.cos(bl)); S.put(f, .118, cloth(p, s, lat, e), bev=.03, low=.05, extra=amp * e)
    if tone: g = lat - hem; S.dye((f < 0) & (np.abs(g - .085) < .013), SILVER * .8); S.dye((f < 0) & (np.abs(g - .125) < .006), SILVER * .7)
    f2 = np.where((z < .1) & (f < -.02), moon(bl * np.cos(lat), lat - .12, .40, .15, .84), 9); S.put(f2, .134, (steel(p, SILVER * .92) * (1 - .10 * np.clip(2 * np.sin((s * .7 + lat) * 170), -1, 1))[:, None]) if tone else 0, bev=.012, low=.006, extra=amp * e)
    # hind hooves under the hem, forelegs folded below the breast
    for (kx, ky, fx, fy) in ((-.10, -.80, -.50, -.92),):
        d, t = rope(M, [side(kx, ky), side(fx, fy)]); S.tube(d, .088 - .020 * t, .116, steel(p, STEEL * 1.1), high=.9); r = np.hypot((a - fx + .05) / 1.1, b - fy + .02); S.put(r - .115, .158, IRON * .9, bev=.06, low=.07)
    d, t = rope(M, [at_(.90, -.34), at_(.72, -.74), at_(.52, -1.02)]); S.tube(d, .100 - .030 * np.sin(t * 3.1), .134, steel(p, STEEL * 1.2), high=.9); S.put(np.hypot(*(lambda k: (k[0], k[1]))((W - .90 * np.cos(.34), (lat + .34) / 1.25))) - .120, .176, steel(p, SILVER * .95), bev=.06, low=.07, mask=near); r = np.where(near | (lat < -1), np.arccos(np.clip(M @ np.array(at_(.44, -1.08)), -1, 1)), 9); S.put(r - .150, .170, HORNY * .8, bev=.03, low=.05); S.put(r - .115, .186, IRON * .8, bev=.05, low=.05)
    # shoulder pieces: lapping lames
    for i in (3, 2, 1, 0): u, v = turn(W - .74, lat - .40, -.55); g = v + .15 * i; f = np.maximum(np.hypot(u / (.31 - .015 * i), np.maximum(g, 0) / (.20 if i == 0 else .12)) - 1, 0) * 0 + np.maximum(np.hypot(u / (.31 - .015 * i), g / .19) - 1, -.11 - g) * .19; S.put(np.where(near, f, 9), .172 - .012 * i, steel(p, (STEEL * 1.2, VIOLET, STEEL * 1.2, VIOLET)[i]), bev=.04, low=.04); S.put(np.where(near, np.maximum(f, g + .075), 9), .184 - .012 * i, steel(p, SILVER * .92), bev=.015, low=.015)
    # one side: the staff's moon blade in his fist; the other: the shield
    d, t = rope(N, [side(-.86, -.62, -1), side(-.44, -.34, -1), side(.02, .04, -1)]); S.tube(np.where(right, d, 9), .046, .168, IRON * 1.2, high=1.); S.put(np.where(right, np.maximum(d - .060, np.minimum(np.abs(t - .20), np.abs(t - .80)) - .035), 9), .206, SILVER * .85, bev=.015, low=.02)
    u, v = turn(a - .19, b - .20, -.66); f = np.where(right, moon(u, v, .47, .19, .84), 9); S.put(f, .176, steel(p, SILVER * 1.06), bev=.075, low=.06, extra=.03 * np.clip(-f / .08, 0, 1)); S.line(np.where(f < -.03, np.hypot(u, v) - .405, 9), w=.007, deep=.010); r = np.hypot(u, v + .40); S.put(np.where(right, r - .125, 9), .206, steel(p, VIOLET), bev=.05, low=.05); S.gem(np.where(right, u, 9), v + .40, .055, .232, ROSE, rim=SILVER, rimw=.016, power=.5)
    u, v = turn(a + .46, b + .36, .60); S.put(np.where(right, poly(u, v, [(-.15, -.24), (.13, -.25), (.16, -.08), (-.17, -.07)]), 9), .176, steel(p, STEEL * 1.2), bev=.05, low=.05); S.put(np.where(right, np.maximum(np.abs(u) - .175, np.abs(v + .235) - .030), 9), .198, steel(p, SILVER * .9), bev=.02, low=.02)
    for i in range(4): uu = u + .108 - .072 * i; S.put(np.where(right, np.maximum(np.abs(uu) - .033, np.abs(v) - .100), 9), .206, steel(p, STEEL * 1.5), bev=.030, low=.03, extra=.02); S.line(np.where(right & (np.abs(uu) < .033) & (np.abs(v) < .1), v + .02, 9), w=.007, deep=.014)
    shield(S, a, b - .02, p, left); helm(S, lon, lat, N, M, W, near, p)

def helm(S, lon, lat, N, M, W, near, p):
    """The bowed helm: a smooth skull with a keel, one long slit with light behind it, a bevor with breaths, horns laid back."""
    tone = S.tone; H = lat - .46; put = lambda d, *a, **k: S.put(np.where(near, d, 9), *a, **k); keel = np.clip(1 - W / .26, 0, 1)
    d, t = rope(M, [at_(.26, .74), at_(.62, .86), at_(1.15, .92), at_(1.75, .70), at_(2.05, .36)]); w = .084 * (1 - .90 * t**1.15); g = (np.clip(HORNY * (1.25 - .7 * t)[:, None], 0, 255) * np.where((np.abs((t * 16) % 1 - .5) < .12) & (t < .8), .60, 1)[:, None]) if tone else 0; S.tube(np.where(t < .998, d, 9), w, .176, g, high=1.35)
    f = poly(W, H, [(0, .50), (.16, .46), (.28, .33), (.335, .12), (.325, -.03), (.20, -.06), (0, -.10)]); put(f - .020, .176, steel(p, SILVER * .9), bev=.02, low=.06); put(f, .194, steel(p, STEEL * 1.25), bev=.09, low=.06, extra=.045 * keel)
    put(np.maximum(np.abs(W) - .026, np.abs(H - .24) - .24), .250, steel(p, SILVER * .95), bev=.02, low=.025, extra=.01)
    b = poly(W, H, [(0, -.12), (.19, -.085), (.305, -.06), (.29, -.20), (.19, -.36), (.08, -.44), (0, -.46)]); put(b - .016, .176, steel(p, SILVER * .85), bev=.02, low=.05); put(b, .196, steel(p, STEEL * 1.1), bev=.06, low=.05, extra=.055 * keel)
    s = poly(W, H, [(0, .020), (.12, .036), (.265, .075), (.285, .035), (.20, -.025), (.06, -.055), (0, -.070)]); put(s - .020, .236, steel(p, SILVER), bev=.02, low=.03, extra=.03 * keel); put(s, .150, NIGHT * .6, bev=.012, low=.015); e = poly(W, H, [(.045, -.012), (.13, .012), (.235, .040), (.20, .005), (.10, -.024)]); put(e, .172, ROSE, bev=.012, low=.01, glow=ROSE * .62)
    for i in range(4): u, v = turn(W - .075 - .045 * i, H + .235 - .018 * i, .22); put(np.maximum(np.abs(u) - .010, np.abs(v) - .062 + .006 * i), .150, NIGHT * .7, bev=.008, low=.004)

# ---- the pieces of the open form
YAW = .98; HUB, ON_ARM = np.array([.98, .02, 0]), np.array([.86, .92, 1.06])
def place(p): q = p - ON_ARM; u, v = turn(q[:, 2], q[:, 0], -YAW); return np.c_[v, q[:, 1], u] + HUB
def cut(q): r = np.maximum(np.linalg.norm(q, axis=1), 1e-6); n = q / r[:, None]; rho = np.arccos(np.clip(n[:, 0], -1, 1)); s = np.maximum(np.hypot(n[:, 1], n[:, 2]), 1e-6); return (np.hypot(rho * n[:, 2] / s, rho * n[:, 1] / s - .02) - .590) * np.minimum(r, 1.1)
def lames(p, pts, rad, k, col=STEEL, up=.030, edge=SILVER):
    """A limb in lapping plates, each with a bright lip."""
    d, t = limb(p, pts, rad); s = (t * k) % 1; d = d - .010 - up * s * (t < .999); c = steel(p, col)
    if not PLAIN[0]: c = np.where((s > .80)[:, None], steel(p, np.asarray(edge) * .92), c * (.72 + .28 * step(.0, .16, s))[:, None])
    return d * .85, c
def ribbon(y, z, pts):
    """How far along a line in the y-z plane a point lies, and how far off it to which side."""
    c = curve([(0, *q) for q in pts], 8)[:, 1:]; A, B = c[:-1], c[1:]; e = B - A; l = np.linalg.norm(e, axis=1); L = np.r_[0, np.cumsum(l)[:-1]]; best, at, off = np.full(len(y), 9.), np.zeros(len(y)), np.zeros(len(y)); q = np.c_[y, z]
    for i in range(len(A)):
        w = q - A[i]; t = np.clip(w @ e[i] / l[i]**2, 0, 1); r = w - t[:, None] * e[i]; d = np.hypot(*r.T); m = d < best; best[m] = d[m]; at[m] = (L[i] + t * l[i])[m]; off[m] = (d * np.sign(w[:, 0] * e[i][1] - w[:, 1] * e[i][0]))[m]
    return at, off, L[-1] + l[-1]
HEAD = np.array([0, 1.60, .50])
def rider(p):
    """The knight: mail and breastplate, lapped shoulders, his helm with its one slit, the shield arm bent, the staff arm out."""
    x, y, z = p.T; m = np.c_[np.abs(x), y, z]; n = len(p); ax = m[:, 0]; res = []; mail = steel(p, IRON * 1.3)
    if not PLAIN[0]: g, _ = grain(.030, 91).at(p); mail = mail * (.55 + .75 * step(.002, .010, g))[:, None]
    w, t = limb(p, [(0, .52, .36), (0, .78, .40), (0, 1.0, .42)], (.30, .20, .24)); res.append((w, mail))
    chest = melt(ellipsoid(p, (0, 1.06, .42), (.315, .275, .225)), ellipsoid(p, (0, 1.12, .52), (.235, .19, .170)), .08) - .018 * np.clip(1 - ax / .12, 0, 1); bc = steel(p, STEEL * 1.25); bc = np.where((np.abs(ax - .13 - .6 * (y - 1.02)**2) < .006)[:, None], bc * .45, bc); res.append((np.maximum(chest, .86 - y - .25 * ax), bc)); res.append((np.maximum(np.abs(chest) - .016, np.abs(y - .885 + .25 * ax) - .022), steel(p, SILVER * .95)))
    res.append((np.maximum(np.linalg.norm((p - [0, 1.10, .700]) * [1, 1, 1.6], axis=1) - .088, -9), steel(p, SILVER))); res.append((sphere(p, (0, 1.10, .722), .060), ROSE, .5))
    for i in range(4): yy = .80 - .085 * i; r = np.hypot(x / 1.12, z - .39 + .02 * i); res.append((np.maximum(np.abs(r - .225 - .032 * i - .30 * (yy + .03 - y)) - .013, np.abs(y - yy) - .058), steel(p, (STEEL * 1.2, VIOLET)[i % 2]))); res.append((np.maximum(np.abs(r - .252 - .032 * i) - .018, np.abs(y - yy + .052) - .012), SILVER * .85))
    e = np.sin(x * 34 + 1.2 * np.sin(y * 5)); f = np.maximum(np.abs(x) - .115 - .04 * (1 - y), np.maximum(y - .92, .44 + .03 * np.sin(x * 40) - y)); zz = np.interp(y, [.4, .60, .75, .92], [.815, .735, .665, .640]); cc = cloth(p, x, y, e); cc = np.where((np.abs(f + .022) < .006)[:, None], SILVER * .85, cc) if not PLAIN[0] else cc; res.append((slab(f, z - zz - .008 * e, .013, .005) * .8, cc))
    res.append((np.maximum(np.abs(np.hypot(x / 1.1, z - .44) - .150 - .30 * np.maximum(1.30 - y, 0)) - .018, np.abs(y - 1.315) - .075), steel(p, SILVER * .9))); res.append((limb(p, [(0, 1.20, .42), (0, 1.48, .48)], (.13, .115))[0], mail))
    # shoulders: four lames each, the top one with a silver edge standing up against a blow to the neck
    for i in (3, 2, 1, 0):
        o = np.array([.40 + .050 * i, 1.235 - .085 * i, .41]); q = (m - o) @ np.array([[.86, .50, 0], [-.50, .86, 0], [0, 0, 1.]]).T; s = ellipsoid(q, (0, 0, 0), (.215 - .008 * i, .150, .215 - .010 * i)); cap = np.maximum(np.abs(s) - .016, -.030 - q[:, 1] - .05 * i); res.append((cap, steel(p, (STEEL * 1.3, VIOLET * 1.05)[i % 2]))); res.append((np.maximum(np.abs(s) - .025, np.abs(q[:, 1] + .030 + .05 * i) - .015), steel(p, SILVER * .95)))
    res.append((limb(m, [(.235, 1.300, .30), (.275, 1.430, .36), (.265, 1.435, .50), (.225, 1.310, .60)], (.020, .026, .026, .020))[0], steel(p, SILVER * .95)))
    # arms
    for s, pts in ((1, [(.46, 1.14, .42), (.76, .90, .52), (.70, .90, .92)]), (-1, [(-.46, 1.14, .42), (-.84, .94, .44), GRIP + [.03, -.01, -.06]])):
        a_, b_, c_ = (np.array(v, float) for v in pts); res += [lames(p, [a_, (a_ + b_) / 2 + [.03 * s, 0, 0], b_], (.115, .108, .090), 3), lames(p, [b_, (b_ + c_) / 2 + [.02 * s, -.02, 0], c_], (.098, .100, .076), 2, VIOLET)]; res.append((np.linalg.norm(p - b_, axis=1) - .112, steel(p, SILVER * .9))); v = unit(np.array([s * 1., -.1, -.35])); res.append((np.maximum(ellipsoid(p, b_ + v * .06, (.075, .135, .135)), -9), steel(p, STEEL * 1.4)))
    # the fist round the staff, the hand behind the shield
    k = unit(TOP - FOOT_); d1 = unit(np.cross(k, [1., 0, 0])); d2 = np.cross(k, d1); q = p - GRIP; u, r1, r2 = q @ k, q @ d1, q @ d2; ring = np.hypot(r1, r2)
    for i in range(4): res.append((np.hypot(np.abs(ring - .066), np.maximum(np.abs(u + .075 - .050 * i) - .006, 0)) - .026, steel(p, STEEL * 1.6)))
    res.append((sphere(p, GRIP + [.035, -.01, -.075], .078), steel(p, STEEL * 1.4))); res.append((sphere(p, (.73, .90, .95), .088), steel(p, STEEL * 1.4)))
    # the helm
    q = p - HEAD; X, Y, Z = q.T; Q = np.c_[np.abs(X), Y, Z]; A = Q[:, 0]; kl = .022 * np.clip(1 - A / .10, 0, 1)
    skull = melt(ellipsoid(q, (0, .045, -.02), (.172, .200, .215)), ellipsoid(q, (0, -.045, -.185), (.130, .055, .135)), .07) - kl * step(-.2, .1, Z); beak = ellipsoid(q, (0, .0, .055), (.170, .165, .185)) - kl; slit = np.abs(Y - .010 - .16 * A) - .021 - .012 * step(.02, .12, A); front = np.maximum(beak, -np.maximum(slit, .02 - Z)); up = np.maximum(np.minimum(np.maximum(skull, -np.maximum(slit, .02 - Z)), np.maximum(front, -.012 - Y)), -.075 - Y + .4 * np.maximum(-Z, 0) * 0); res.append((up, steel(p, STEEL * 1.45))); res.append((ellipsoid(q, (0, .01, .03), (.150, .145, .170)), np.where((A < .125)[:, None] & (A > .022)[:, None], ROSE, NIGHT) if not PLAIN[0] else 0, .6 * ((A < .125) & (A > .022) & (np.abs(Y - .012 - .16 * A) < .04) & (Z > .05))))
    lip = np.maximum(np.minimum(np.abs(beak), np.abs(skull) + 9 * (Z < .02)) - .013, np.abs(np.abs(Y - .010 - .16 * A) - .040 - .010 * step(.02, .12, A)) - .010); res.append((np.maximum(lip, -.0 - Z), steel(p, SILVER)))
    bev = np.maximum(ellipsoid(q, (0, -.105, .045), (.148, .125, .175)) - kl, Y + .018 - .16 * A); bc = steel(p, STEEL * 1.25); br = (np.abs((A * 30) % 1 - .5) < .20) & (A > .02) & (A < .12) & (np.abs(Y + .115) < .045) & (Z > .05); bc = np.where(br[:, None], NIGHT, bc) if not PLAIN[0] else bc; res.append((bev + .012 * br, bc)); res.append((np.maximum(np.abs(skull - .004) - .012, np.maximum(A - .020, .06 - Y)), steel(p, SILVER * .95)))
    d, t = limb(Q, [(.115, .155, .0), (.215, .275, -.02), (.285, .455, -.10), (.245, .640, -.20)], (.062, .052, .036, .014), 8); hc = HORNY * (1.25 - .7 * t)[:, None] * np.where((np.abs((t * 13) % 1 - .5) < .12) & (t < .8), .60, 1)[:, None]; res.append((d, hc)); res.append((np.maximum(np.abs(np.linalg.norm(Q - np.array([.125, .165, .0]), axis=1) - .070) - .016, -9), SILVER * .9)); return res
GRIP, FOOT_, TOP = np.array([-1.04, 1.00, .84]), np.array([-1.00, -.20, .74]), np.array([-1.075, 1.62, .895])
def staff(p):
    """Black wood shod with silver, the moon on top of it with its points up."""
    d, t = limb(p, [FOOT_, (FOOT_ + TOP) / 2, TOP], (.034, .038, .036)); L = np.linalg.norm(TOP - FOOT_); s = t * L; c = np.clip(IRON * (1.2 + .25 * np.sin(s * 40 + 6 * bumps(p, 11)))[:, None], 0, 255) if not PLAIN[0] else np.zeros((len(p), 3)); k = unit(TOP - FOOT_); f = unit(np.array([.55, 0, 1.]) - (np.array([.55, 0, 1.]) @ k) * k); n = np.cross(k, f); q = p - TOP; u, v, h = q @ k, q @ f, q @ n; res = [(d, c)]
    for a, r in ((.03, .055), (.30, .046), (.86, .046), (1.52, .046), (1.76, .056)): w = p - FOOT_; b = w @ k; e = np.linalg.norm(w - b[:, None] * k, axis=1); res.append((np.maximum(e - r, np.abs(b - a) - .030) - .006, steel(p, SILVER * .9)))
    m = moon(v, u - .29, .30, .115, .84); d = slab(m, h, .008 + .030 * np.clip(-m / .05, 0, 1), .004) * .7; c = steel(p, SILVER * 1.05); c = np.where((np.abs(np.hypot(v, u - .29) - .265) < .006)[:, None], c * .5, c); res.append((d, c)); res.append((ellipsoid(np.c_[v, u, h], (0, .035, 0), (.085, .075, .070)), steel(p, VIOLET * 1.1))); res.append((np.linalg.norm(np.c_[v, u - .035, np.abs(h) - .055], axis=1) - .038, ROSE, .5))
    for s_ in (1, -1): res.append((limb(np.c_[v, u, h], [(.04 * s_, -.02, 0), (.13 * s_, -.06, 0), (.19 * s_, .02, 0)], (.030, .026, .016))[0], steel(p, VIOLET * 1.1)))
    return res
MOON = np.array([0, 1.58, .16])
def halo(p):
    """The crescent at his back, points up, a line of light set in it."""
    q = p - MOON; x, y, z = q.T; m = moon(x, y, .50, .17, .84); d = slab(m, z, .016 + .022 * np.clip(-m / .06, 0, 1), .005) * .75; k = np.abs(m + .5 * (np.clip(.50 - .84 * .5 + .17, 0, 1) * 0) - m) * 0; r = np.hypot(x, y); mid = np.abs(r - .5 * (.50 + np.minimum(.50, r + (.42 - np.hypot(x, y - .17))))); c = steel(p, IRON * 1.5); c = np.where((m > -.020)[:, None], steel(p, SILVER), c); g = (np.abs(m + .055) < .008) & (y < .10); c = np.where(g[:, None], ROSE, c); res = [(d, c, .55 * g)]
    for i, a in enumerate(np.radians([-178, -152, -122, -90, -58, -28, -2])): o = np.array([np.cos(a), np.sin(a), 0]); res.append((limb(q, [o * .47, o * .55, o * (.62 + .03 * (i % 2))], (.040, .032, .020))[0], steel(p, VIOLET * 1.1)))
    res.append((limb(p, [(0, 1.18, .30), (0, 1.14, .16), MOON + [0, -.44, 0]], (.050, .044, .050))[0], steel(p, STEEL * 1.2))); return res
def cape(p):
    """The cloak: off his shoulders, over the horse's back and away behind, frayed at its end."""
    x, y, z = p.T; a, h, L = ribbon(y + .42 * x**2 * step(.35, 1.3, -z + .3), z, [(1.33, .20), (1.30, .06), (1.17, -.26), (1.06, -.70), (.86, -1.14), (.52, -1.56), (.44, -1.74)]); t = a / L; w = np.interp(t, [0, .12, .4, .75, 1], [.25, .33, .50, .70, .78]); s = x / w; e = np.clip(.80 * drape(s * 3.3 + .5 * np.sin(t * 4 + 1) + .4) + .35 * drape(s * 7.6 + .9 * np.sin(t * 5)) * step(.3, .9, t), -.7, 1.4); h = h - .085 * step(0, .65, t) * e - .05 * step(.4, 1, t) * np.sin(t * 9)
    hem = L * (.955 - .035 * np.sin(s * 8 + 1) - .020 * np.sin(s * 27) - .012 * np.sin(s * 63)); f = np.maximum(np.abs(x) - w, a - hem); c = cloth(p, x, a, e * np.where(h > 0, 1, -1), VIOLET); g = hem - a
    if not PLAIN[0]:
        c = np.where((h < 0)[:, None], c * .62, c); k = (np.abs(g - .085) < .013) | (np.abs(g - .125) < .006) | (np.abs(np.abs(x) - w + .045) < .008); c[k] = SILVER * .82; mo = moon(x, .62 * L - a, .30, .11, .84); st = (mo < 0) & (h > 0); c[st] = SILVER * (.95 - .09 * np.clip(2 * np.sin((x + a) * 170), -1, 1))[st, None]
    res = [(np.maximum(slab(f, h, .016, .006) * .55, -9), c)]; r = limb(p, [(-.27, 1.31, .30), (-.20, 1.36, .20), (0, 1.375, .165), (.20, 1.36, .20), (.27, 1.31, .30)], (.030, .040, .046, .040, .030)); res.append((r[0], steel(p, SILVER * .9))); return res
def tail(p):
    """A horse's tail: many locks, each its own wave."""
    res = []; r = np.random.default_rng(12)
    for i in range(13):
        a = i * 2.4; s = np.sqrt(i / 13); x0, y0 = .085 * s * np.cos(a), .085 * s * np.sin(a); e = np.array([.30 * s * np.cos(a) + r.uniform(-.04, .04), -.88 + .24 * r.random() + .1 * np.sin(a) * s, -1.42 - .10 * np.sin(a) * s]); b = np.array([x0, .13 + y0, -.80]); d, t = limb(p, [b, b + [x0 * 1.2, .10, -.26], (b + e) / 2 + [x0 * 1.5 + .05 * np.sin(i), .10, -.24], e + [.05 * np.cos(i * 1.7), .22, -.02], e], (.052, .060, .062, .046, .010), 6); res.append((d, np.clip((DEEP if i % 3 else VIOLET * .9) * (.75 + .4 * r.random()) * (1 - .25 * t)[:, None], 0, 255)))
    d, t = limb(p, [(0, .13, -.66), (0, .18, -.98)], (.135, .110)); res.append((d, steel(p, SILVER * .85))); return res
LEG = {'fl': ([(.47, -.40, .44), (.60, -.86, .64), (.62, -1.24, .60), (.63, -1.42, .68)], 1), 'fr': ([(.47, -.40, .44), (.58, -.56, .98), (.60, -.96, .96), (.60, -1.10, .84)], -1), 'bl': ([(.47, -.40, -.46), (.62, -.74, -.42), (.60, -1.02, -.84), (.62, -1.30, -.76), (.63, -1.42, -.66)], 1), 'br': ([(.47, -.40, -.46), (.62, -.74, -.34), (.60, -1.02, -.70), (.62, -1.30, -.60), (.63, -1.42, -.50)], -1)}
def leg(key):
    """A horse's leg in armour: a lapped thigh, a round knee piece, bare cannon bone, long hair over a broad hoof."""
    J, s_ = LEG[key]; J = [np.array(v, float) for v in J]; root, knee, fet, hoof = J[0], J[-3] if len(J) == 4 else J[1], J[-2], J[-1]
    def f(p):
        hide = steel(p, IRON * 1.1); res = [(ellipsoid(p, root + [.02, .02, 0], (.225, .235, .225)), steel(p, STEEL * 1.1)), lames(p, [root, (root + J[1]) / 2 + [.02, 0, .03 * np.sign(root[2])], J[1]], (.205, .175, .100), 4, VIOLET * .95, .034)]
        for a, b, r0, r1 in [(J[i], J[i + 1], (.112, .088)[i - 1] if len(J) == 5 else .096, .082) for i in range(1, len(J) - 2)]: res.append((limb(p, [a, (a + b) / 2, b], (r0, (r0 + r1) / 2 - .010, r1))[0], hide))
        for i in range(1, len(J) - 2):
            fw = np.array([0, 0, 1.]); fw = -fw if i == 2 else fw; res.append((np.linalg.norm(p - J[i], axis=1) - .116, steel(p, STEEL * 1.3))); e = ellipsoid(p, J[i] + fw * .056, (.116, .150, .102)); res.append((e, steel(p, SILVER * .95))); res.append((np.maximum(np.abs(e) - .012, np.abs(p[:, 1] - J[i][1]) - .014), IRON * 1.2))
        a, b = J[-3], fet; g = np.maximum(limb(p, [a + (b - a) * .28, a + (b - a) * .82], (.110, .104))[0], -(p - (a + b) / 2)[:, 2] + .5 * (a - b)[2] / (a - b)[1] * (p - (a + b) / 2)[:, 1] * 2 + .01); res.append((g, steel(p, STEEL * 1.5))); res.append((limb(p, [fet, hoof], (.092, .100))[0], hide))
        k = unit(hoof - fet) if key == 'fr' else np.array([0, -1., .0]); o = hoof + (k * .13 if key == 'fr' else np.array([0, GROUND - hoof[1], .02])); w = p - o; u = -(w @ k); r = np.linalg.norm(w + u[:, None] * k, axis=1); hc = np.clip(HORNY * (.62 + .10 * np.sin(u * 130))[:, None], 0, 255); res.append((np.maximum(r - .162 + .26 * u, np.abs(u - .100) - .094) - .008, hc)); res.append((np.maximum(np.abs(r - .168) - .012, np.abs(u - .016) - .014), SILVER * .8))
        c0 = o - k * .215
        for i in range(11): a = i * 2 * np.pi / 11 + .2; e1 = unit(np.cross(k, [1., 0, .1])); e2 = np.cross(k, e1); v = e1 * np.cos(a) + e2 * np.sin(a); L = .115 + .045 * np.sin(i * 2.7); res.append((limb(p, [c0 - k * .055 + v * .060, c0 + v * .115 + k * L * .35, c0 + v * (.150 + .015 * np.sin(i)) + k * L], (.036, .034, .010), 4)[0], (DEEP * .45 + IRON * .75) * (1.0 + .45 * (i % 3) / 2)))
        return [(np.maximum(s[0], GROUND - p[:, 1]),) + tuple(s[1:]) for s in res]
    return f, root, J, s_

def ball(faces, node, only=False): return body('body', lambda S, *n: plates(S, *n, False, only), R0, faces, node=node, col=NIGHT, rim=SILVER)
def closed_parts(faces=64000): return [ball(faces, 'all')]
def open_parts(faces=36000):
    out = [body('body', lambda S, *n: plates(S, *n, True), R0, faces, node='body', col=NIGHT, rim=SILVER), peel('shield', ball(9, '', True), cut, place, (.16, .18, .44), (1.52, 1.66, 1.62), 7000, 'shield', IRON * 1.6),
        P('rider', rider, (-1.28, .16, -.08), (1.10, 2.36, 1.16), .0105, 26000, 'rider'), P('staff', staff, (-1.50, -.28, .48), (-.62, 2.28, 1.34), .0105, 5000, 'staff'), P('halo', halo, (-.72, .88, .02), (.72, 2.16, .44), .0105, 5000, 'halo'), P('cape', cape, (-.92, .06, -1.92), (.92, 1.52, .42), .0125, 9000, 'cape'), P('tail', tail, (-.52, -.98, -1.74), (.52, .42, -.46), .0115, 7000, 'tail')]
    for key in LEG:
        f, root, J, s = leg(key); lo, hi = np.min(J, 0) - [.30, 0, .30], np.max(J, 0) + [.26, .28, .30]; lo[1] = GROUND - .03 if key != 'fr' else -1.36; out.append(P('leg_' + key, f if s > 0 else mirror(f), lo if s > 0 else (-hi[0], lo[1], lo[2]), hi if s > 0 else (-lo[0], hi[1], hi[2]), .0115, 6000, 'leg_' + key))
    return out
MOVES = dict(shield=dict(at=ON_ARM, fold=HUB, turn=(1, YAW)), rider=dict(at=(0, .60, .40), fold=(0, -.62, .02)), staff=dict(at=GRIP, fold=(-.12, .06, .10), turn=(2, 1.25)), halo=dict(at=MOON, fold=(0, .10, -.10)), cape=dict(at=(0, 1.30, .10), fold=(0, .62, -.02), turn=(0, -1.15)), tail=dict(at=(0, .13, -.80), fold=(0, .16, -.10), turn=(0, -.3)),
    **{'leg_' + k: dict(at=np.array(J[0]) * [s, 1, 1], fold=np.array(J[0]) * [s * .45, -.6, .40], turn=(0, .5 if k[0] == 'f' else -.5)) for k, (J, s) in LEG.items()})
LIFT = -GROUND - .944
if __name__ == '__main__': run(closed_parts, open_parts, MOVES, LIFT, metal=.26, rough=.46)
