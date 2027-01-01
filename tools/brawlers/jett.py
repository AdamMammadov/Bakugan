"""
Jett Marlow: Embral's brawler. Black hair with orange underneath, amber eyes, a white bomber jacket with dark sleeves and
an orange lining, joggers and big trainers.
"""
from person import *

S = .166; HC = np.array([0, 1.570, .006])        # the head: its measure and its middle
F = Face(chin=-.88, jaw_y=-.38, chin_r=.072)
E = Eye(top=[(-.165, -.050), (-.120, .034), (-.020, .080), (.090, .082), (.170, .035)], low=[(-.165, -.050), (-.105, -.112), (.005, -.136), (.105, -.108), (.170, .035)], lash_w=(.014, .038, .052, .052, .032), wing=(.238, .098), iris=(.000, -.022, .094, .118))
def loc(p): return (p - HC) / S
SKIN, BLACK, OR = np.array([252, 205, 168.]), np.array([50, 45, 64.]), np.array([255, 116, 28.])

# ---- the head
def skin(q):
    m = fold(q); x, y, z = m.T; c = np.tile(SKIN, (len(q), 1)); front = z > .3
    c = lerp(c, (244, 160, 134), .32 * (1 - step(.55, 1.15, np.hypot((x - .40) / .13, (y + .43) / .055))) * front)                                   # a little warmth on the cheeks
    u = q[:, 0]; my = -.625 + .030 * (u / .15) + .035 * (u / .15)**2; w = .0135 * np.clip(1.15 - np.abs(u / .175)**3, 0, 1); c = lerp(c, (116, 48, 44), (1 - step(w, w + .006, np.abs(y - my))) * (np.abs(u) < .180) * front)   # half a smile
    c = lerp(c, (198, 122, 100), (1 - step(.85, 1.1, np.hypot((u - .006) / .036, (y - F.nose + .034 + .25 * (u - .006)) / .0105))) * front)
    return c
LIGHT = unit(np.array([-.28, .80, .62]))
def cast(p, what, reach=(.010, .018, .027, .038, .050)):
    """Where `what` (a distance) throws its shadow: 0 or 1 with a clean edge."""
    return 1 - step(.0, .0022, np.min([what(p + LIGHT * r) for r in reach], 0))
SHADE = np.array([226, 148, 128.])
def head(p):
    q = loc(p); d = F.skin(q); ear = F.ears(q); neck = limb(p, [(0, 1.30, -.025), (0, 1.40, -.014), (0, 1.47, -.004)], (.058, .050, .050), 5)[0]
    def face(k): c = skin(q[k]); return lerp(c, SHADE * (c / SKIN), cast(p[k], lambda z: np.minimum(HA.at(loc(z))[0], HB.at(loc(z))[0]) * S))
    def throat(k): return lerp(np.tile(SKIN, (len(k), 1)), SHADE, np.maximum(cast(p[k], lambda z: F.skin(loc(z)) * S + .004, (.02, .035, .05, .065, .08)), step(.0, .03, -p[k, 2] - .010)))
    return [Shape(d * S, face), Shape(ear * S, lambda k: lerp(np.tile(SKIN, (len(k), 1)), SHADE, step(-.030, -.020, -np.abs(F.ears(q[k])) - .012))), Shape(neck, throat)]
def even(p, n):
    """The face is lit as one smooth shape."""
    q = loc(p); e = unit(np.c_[q[:, 0] * .9, (q[:, 1] + .1) * .55, q[:, 2] + .25]); k = (step(.05, .35, q[:, 2]) * step(-.95, -.80, q[:, 1]))[:, None]; return unit(n * (1 - k) + e * k)
def plate(what, lift=.0016, th=.0012):
    """Something drawn on the face: a thin plate lying on it. what(u, v, side): (edge, paint)."""
    def at(side):
        def shapes(p):
            q = loc(p); o, paint = what(q[:, 0] * side, q[:, 1], side); d = F.skin(q) * S; return [Shape(np.maximum.reduce([np.abs(d - lift) - th, o * S, -q[:, 2] * S]), paint)]
        return shapes
    return at
def eyes(u, v, side): u, v = u - E.at[0], v - E.at[1]; return E.outline(u, v), lambda k: E.colour(u[k], v[k], side)
BROW = [(.100, .040), (.118, .096), (.330, .205), (.520, .200), (.330, .150)]
def brows(u, v, side): o = poly(u, v, curve(BROW + [BROW[0]], 6)[:-1]); return o, lambda k: BLACK * .7

# ---- the hair: each lock starts on the scalp, runs over it and lifts off at its tip
WHORL, PART = unit(np.array([.10, .80, -.42])), unit(np.array([.34, .93, .30]))
def dirv(lon, lat): lon, lat = np.radians(lon), np.radians(lat); return np.array([np.sin(lon) * np.cos(lat), np.sin(lat), np.cos(lon) * np.cos(lat)])
def scalp(u, out): return np.array([0, .22, -.10]) + u * np.array([F.wide, .76, .82]) * (1 + out)
def lock(a, b, tip, out=(.02, .10, .10), bend=(0, .03, .05)):
    """From direction a over the scalp to direction b, then on to the point `tip`."""
    a, b = unit(np.asarray(a, float)), unit(np.asarray(b, float)); m = unit(a + b); return [scalp(a, out[0]), scalp(m, out[1]), scalp(b, out[2]), (scalp(b, out[2]) + np.asarray(tip)) / 2 + np.array(bend), np.asarray(tip, float)]
def crown():
    L, U, W = [], [], []
    def add(a, b, tip, w, **k): l = lock(a, b, tip, **k); L.append(l); U.append([unit(l[0] - [0, .1, -.1]), unit(l[2] - [0, .1, -.1]), unit(l[2] - [0, .1, -.1])]); W.append(w)
    # the fringe: parted over the left eye and swept across to the right, one thin lock falling between the eyes
    for lon, lat, tip, w, e in ((2, 52, (-.24, .06, .92), .20, .17), (-22, 48, (-.60, -.06, .80), .27, .19), (-50, 38, (-.98, -.22, .46), .27, .23)): add(PART, dirv(lon, lat), tip, w, out=(.06, .22, e), bend=(.12, .10, .10))
    for lon, lat, tip, w, e in ((38, 50, (.56, .10, .88), .21, .18), (62, 36, (1.04, -.12, .52), .25, .22)): add(PART, dirv(lon, lat), tip, w, out=(.06, .20, e), bend=(-.08, .12, .10))
    add(PART, dirv(50, 46), (.84, -.04, .72), .22, out=(.05, .18, .17), bend=(-.06, .10, .08))
    add(PART, dirv(18, 52), (.05, -.22, .95), .10, out=(.07, .24, .19), bend=(.09, .07, .10))
    # the sides, over the ears and flicked back
    for s in (1, -1):
        for lon, lat, tip, w in ((84, 16, (1.10, -.50, .08), .25), (108, 10, (1.20, -.34, -.40), .25)): add(WHORL, dirv(s * lon, lat), np.array(tip) * [s, 1, 1], w, out=(.03, .19, .18), bend=(.08 * s, -.03, .04))
    # the back, in two rows
    for lon, lat, tip, w in ((138, 2, (.84, -.72, -.86), .27), (172, -4, (.12, -.84, -1.12), .28), (206, -2, (-.50, -.78, -1.06), .28), (234, 4, (-1.02, -.60, -.74), .25)): add(WHORL, dirv(lon, lat), tip, w, out=(.03, .15, .17), bend=(0, -.02, -.05))
    for lon, lat, tip, w in ((118, 36, (1.36, .22, -.66), .28), (152, 34, (.80, .04, -1.42), .29), (188, 34, (-.16, -.02, -1.56), .29), (226, 36, (-1.14, .14, -1.12), .29)): add(WHORL, dirv(lon, lat), tip, w, out=(.05, .24, .26), bend=(0, .05, -.06))
    for s in (1, -1): add((.12 * s, .85, .30), dirv(s * 74, 26), (s * .97, -.30, .42), .19, out=(.05, .15, .15), bend=(.05 * s, .0, .06))
    # what stands up on top, blown to one side: broad, each leaning on the next
    for a, b, tip, w in (((.55, .72, .42), dirv(62, 50), (1.34, .70, .34), .30), ((.24, .80, .55), dirv(34, 66), (1.02, 1.16, .52), .30), ((-.16, .82, .50), dirv(-36, 66), (-.42, 1.26, .78), .30), ((-.52, .76, .30), dirv(-74, 52), (-1.28, .82, .36), .29), ((-.14, .92, .10), dirv(80, 86), (.56, 1.52, .0), .34), ((.50, .76, -.30), dirv(114, 58), (1.28, 1.02, -.50), .30), ((-.46, .76, -.30), dirv(-118, 60), (-1.06, 1.16, -.46), .30), ((.10, .80, -.58), dirv(176, 64), (.12, 1.26, -1.20), .32), ((-.30, .88, .0), dirv(-60, 82), (-.40, 1.44, -.10), .30)): add(a, b, tip, w, out=(.02, .17, .24), bend=(0, .04, 0))
    return Hair(np.array(L), [np.array(u) for u in U], W, deep=.36, prof=(.50, .88, 1., .86, .52, .02))
def under():
    """The orange layer: shorter roots, longer tips, showing under the black."""
    L, U, W = [], [], []
    for lon, lat, tip, w in ((62, 8, (.70, -.52, .44), .11), (84, 4, (.80, -.66, .20), .13), (104, 0, (.84, -.74, -.10), .14), (126, -4, (.74, -.86, -.44), .15), (148, -6, (.46, -.98, -.72), .15), (170, -8, (.16, -1.08, -.84), .15), (192, -8, (-.20, -1.04, -.84), .15), (212, -6, (-.50, -.96, -.72), .15), (234, -4, (-.76, -.84, -.42), .15), (256, 0, (-.84, -.72, -.08), .14), (276, 4, (-.80, -.64, .22), .13), (298, 8, (-.70, -.50, .46), .11)):
        b = dirv(lon, lat); a = dirv(lon, lat + 30); l = lock(a, b, tip, out=(.0, .03, .05)); L.append(l); U.append([unit(l[0] - [0, .1, -.1]), unit(l[2] - [0, .1, -.1])]); W.append(w)
    return Hair(np.array(L), [np.array(u) for u in U], W)
HA, HB = crown(), under()
def locks(K, base, shade_, shine, tip=None):
    def shapes(p):
        q = loc(p); d, t, a, i, h = K.at(q)
        def paint(k):
            r = rnd(i[k], 1); c = np.tile(np.asarray(base, float), (len(k), 1)); c = lerp(c, shade_, step(.30, .36, a[k] + .12 * r) * .9); c = lerp(c, shade_, (1 - step(.0, .05, h[k] + .55)) * 1.)
            lat = np.degrees(np.arcsin(np.clip((unit(q[k] - [0, .22, -.10]))[:, 1], -1, 1))) + 5 * np.abs(((a[k] * 2.2 + r) % 1) - .5) * 2; band = (np.abs(lat - 40 - 7 * r) < (5.5 - 9 * np.abs(a[k] + .22)) * (rnd(i[k], 4) > .22)) & (h[k] > 0); c = lerp(c, shine, band * 1.)
            return lerp(c, tip, step(.80, .84, t[k] + .05 * np.abs(a[k]))) if tip is not None else c
        return [Shape(d * S, paint, lambda k: (1 - step(.035, .07, np.abs(a[k] - .36))) * step(.15, .4, t[k]) * .5)]
    return shapes

# ---- the body. Its right hand (towards -x) is the one that throws
WHITE, CHAR, SLATE, GREY = np.array([240, 236, 230.]), np.array([60, 57, 72.]), np.array([74, 80, 104.]), np.array([176, 178, 190.])
SH = {s: np.array([s * .146, 1.318, -.014]) for s in (1, -1)}; EL = {s: SH[s] + .240 * unit(np.array([s * .70, -.71, -.04])) for s in (1, -1)}; WR = {s: EL[s] + .215 * unit(np.array([s * .64, -.74, .20])) for s in (1, -1)}
HP = {s: np.array([s * .078, .865, .0]) for s in (1, -1)}; KN = {s: np.array([s * .102, .480, .014]) for s in (1, -1)}; AN = {s: np.array([s * .118, .110, -.012]) for s in (1, -1)}
B = dict(spine=(None, (0, .97, 0), None), chest=('spine', (0, 1.12, 0), None), neck=('chest', (0, 1.37, -.018), None), head=('neck', (0, 1.445, -.004), None), hair=('head', (0, 1.56, -.11), None))
for s, n in ((1, 'L'), (-1, 'R')): B |= {'arm' + n: ('chest', tuple(SH[s]), None), 'fore' + n: ('arm' + n, tuple(EL[s]), None), 'hand' + n: ('fore' + n, tuple(WR[s]), None), 'leg' + n: (None, tuple(HP[s]), None), 'shin' + n: ('leg' + n, tuple(KN[s]), None), 'foot' + n: ('shin' + n, tuple(AN[s]), None)}
B['strap'] = (None, (.085, .925, .085), None); BONES = Bones(B)
def trunk_w(p): y = p[:, 1]; c = step(1.03, 1.18, y); return dict(chest=c, spine=step(.90, 1.00, y) * (1 - c))
def arm_w(s):
    n = 'L' if s > 0 else 'R'; a, b = unit(EL[s] - SH[s]), unit(WR[s] - EL[s])
    def w(p): u = step(-.035, .070, (p - SH[s]) @ a); f = step(-.050, .050, (p - EL[s]) @ unit(a + b)); return {'chest': 1 - u, 'arm' + n: u * (1 - f), 'fore' + n: u * f}
    return w
def leg_w(p):
    y = p[:, 1]; u = step(.915, .765, y); k = step(.045, -.045, y - .480); r = step(-.035, .035, p[:, 0]); o = {}
    for n, z in (('L', r), ('R', 1 - r)): o['leg' + n] = u * z * (1 - k); o['shin' + n] = u * z * k
    return o
def bust(m, f=0.):
    """The chest and waist under the clothes, `f` fuller."""
    d = ellipsoid(m, (0, 1.215, -.010), (.132 + f, .175 + f, .086 + f)); d = melt(d, ellipsoid(m, (0, 1.01, -.002), (.104 + f, .17 + f, .076 + f)), .06); return melt(d, limb(m, [(0, 1.325, -.016), (.070, 1.328, -.016), (.122, 1.308, -.014)], (.052 + f * .8, .053 + f * .8, .044 + f * .6), 5)[0], .05)
def tee(p):
    m = fold(p); d = np.maximum(bust(m), p[:, 1] - 1.372 + .45 * np.maximum(p[:, 2], 0)); x, y, z = p.T; bar = np.abs(y - 1.175 - .42 * x); ring = np.hypot(np.hypot(x, z + .020) - .068, y - 1.358 + .30 * (z + .02)) - .0085
    return [Shape(d, lambda k: np.where((bar[k] < .020)[:, None], OR, np.where((np.abs(bar[k] - .031) < .0045)[:, None], WHITE, BLACK))), Shape(ring, lambda k: BLACK * 1.5)]
def open_(y): return .046 + .075 * np.clip((y - .98) / .34, 0, 1)
def wave(p, a=.004):
    """Cloth is never quite smooth."""
    x, y, z = p.T; return a * np.sin(y * 46 + 5 * np.sin(np.arctan2(x, z + .02) * 2 + y * 9))
def jacket(p):
    """A short jacket, worn open: white outside, orange inside, a dark ribbed hem."""
    m = fold(p); x, y, z = m.T; puff = .032 + .020 * step(1.20, 1.02, y) - .014 * step(1.03, .99, y); s = bust(m, .0) - puff - wave(p) * step(.99, 1.06, y); gape = np.where(z > -.02, open_(y) - x, -9.); q = np.maximum.reduce([.968 - y, gape, y - 1.362 + .30 * np.maximum(z, 0)]); d = np.maximum(np.abs(s) - .0075, q); out = s > .002
    seam = np.minimum(np.abs(gape + .017), np.abs(y - 1.222 - .03 * np.cos(x * 20)) + 9 * (x < .02)); pock = np.abs(box2((x - .100) + .35 * (y - 1.075), y - 1.075, .0045, .042, .002)) + 9 * (z < 0); hem = y < 1.012
    def paint(k):
        c = np.where((out[k] | (x[k] > .112))[:, None], WHITE, OR); c = np.where((hem[k] & out[k])[:, None], CHAR, c); c = np.where((out[k] & (np.abs(y[k] - .990) < .0065))[:, None], OR, c); c = np.where((out[k] & (gape[k] > -.0165) & ~hem[k])[:, None], CHAR, c); up = (out[k] | (x[k] > .112)) & ~hem[k] & (y[k] > 1.222 + .03 * np.cos(x[k] * 20)) & (gape[k] < -.018); return np.where(up[:, None], CHAR, c)
    return [Shape(d, paint, lambda k: np.where(out[k], np.maximum((1 - step(.0012, .0035, np.minimum(seam[k], pock[k] * 1. if True else 9))) * .9 * ~hem[k], hem[k] * .55 * (np.abs((np.arctan2(p[k, 0], p[k, 2]) * 26) % 1 - .5) < .16)), 0))]
def collar(p):
    """A standing collar and the hood lying behind it."""
    x, y, z = p.T; ax = np.abs(x); v = y - 1.352 - .10 * np.maximum(-z, 0); r = np.hypot(x, (z + .022) * 1.05); R = .083 + .30 * v + .012 * np.maximum(z, 0); gape = np.where(z > 0, .040 + .55 * np.clip(v, 0, .1) - ax, -9.); d = np.maximum.reduce([np.abs(r - R) - .0065, np.abs(v - .030) - .040, gape]); inn = r < R - .002
    C = curve([(.118, 1.335, .052), (.136, 1.362, -.020), (.100, 1.372, -.085), (0, 1.362, -.118)], 9); h, t = chain(fold(p), C, thick(len(C), .020, .032, .042, .050)); flat = np.abs(y - 1.362) * .0; lip = np.hypot(r - .104 - .02 * (z < -.05), y - 1.392 + .08 * np.maximum(z, 0)) ; mouth = ellipsoid(p, (0, 1.420, -.055), (.100, .040, .060)); h = cut(h + flat, mouth, .012)
    return [Shape(d, lambda k: np.where(inn[k][:, None], OR, WHITE), lambda k: (np.abs(v[k] - .058) < .0016) * .8 * ~inn[k]), Shape(h, lambda k: np.where((mouth[k] < .010)[:, None], OR, WHITE), lambda k: (np.abs(x[k]) < .0014) * .8 * (z[k] < 0))]
def sleeve(s):
    a, b = SH[s], EL[s]; C = curve([a + [-s * .032, .006, 0], (a + b) / 2 + [s * .004, .004, -.004], b, (b + WR[s]) / 2, WR[s] - .030 * unit(WR[s] - b)], 9); sd = unit(np.array([s * .70, .70, .0])); u2 = unit(WR[s] - b)
    def shapes(p):
        d, t = chain(p, C, thick(len(C), .073, .070, .060, .055, .057, .045)); i = np.clip((t * (len(C) - 1)).astype(int), 0, len(C) - 2); w = p - C[i]; T = unit(C[i + 1] - C[i]); w = w - (w * T).sum(1, keepdims=True) * T; ang = np.arctan2((w * np.cross(T, sd)).sum(1), (w * sd).sum(1)); crease = np.exp(-((t - .50) / .10)**2) * np.maximum(np.sin(t * 92 + 1.6 * np.cos(ang)), 0) * (.5 - .5 * np.cos(ang + np.pi * .1)) + .6 * np.exp(-((t - .90) / .09)**2) * np.maximum(np.sin(t * 105 + 1.2 * np.sin(ang * 2)), 0)
        d = np.maximum(d - .0045 * crease + .002, -(p - a) @ unit(b - a) - .030); q = (p - WR[s]) @ u2; r = np.linalg.norm(p - WR[s] - q[:, None] * u2, axis=1); cuff = np.maximum(np.abs(r - .030) - .0075, np.abs(q + .012) - .020) - .002; st = np.abs(ang) * .060
        return [Shape(d, lambda k: np.where(((st[k] < .0125) & (t[k] > .08))[:, None], OR, np.where(((np.abs(st[k] - .0195) < .0035) & (t[k] > .08))[:, None], WHITE, CHAR)), lambda k: np.clip(crease[k] - .72, 0, 1) * 1.2), Shape(cuff, lambda k: WHITE, lambda k: (np.abs((np.arctan2((p[k] - WR[s]) @ np.cross(u2, [0, 0, 1.]), (p[k] - WR[s])[:, 2]) * 2.4) % 1 - .5) < .14) * .6)]
    return shapes
def fingers(q, curl=.35):
    """A relaxed hand in its own space: y along the fingers, x towards the thumb, z out of its back. Palm, fingers, and how far along the fingers."""
    palm = box(q, (0, .040, 0), (.0325, .042, .0125), .012); palm = melt(palm, ellipsoid(q, (.018, .030, -.006), (.020, .030, .013)), .010); d = np.full(len(q), 9.); t = np.zeros(len(q))
    for i, (x, l) in enumerate(((.0245, .060), (.0085, .068), (-.0080, .063), (-.0235, .050))):
        a = np.array([x, .076, 0]); pts = [a]; an = curl * (.35 + .12 * i)
        for f in (.42, .32, .26): pts.append(pts[-1] + l * f * np.array([x * .9, np.cos(an), -np.sin(an)])); an += curl * 1.15
        e, u = limb(q, pts, (.0095, .0088, .0080, .0070), 4); t = np.where(e < d, u, t); d = np.minimum(d, e)
    th, u = limb(q, [(.022, .014, -.002), (.040, .036, -.010), (.047, .058, -.018), (.046, .076, -.026)], (.0125, .0105, .0095, .0078), 4); return palm, d, t, th, u
def hand(s):
    f = unit(WR[s] - EL[s]); into, M = frame(WR[s], np.array([s * .62, .62, .0]), f)   # z out of the back of the hand, x along the fingers
    sg = 1. if (M[:, 1] @ np.array([0, 0, 1.])) > 0 else -1.
    def shapes(p):
        u = into(p) / 1.14; q = np.c_[u[:, 1] * sg, u[:, 0], u[:, 2]]; palm, d, t, th, tt = fingers(q); wrist = limb(q, [(0, -.040, 0), (0, .012, 0)], (.0235, .0225), 3)[0]; bare = melt(melt(palm, d, .006), melt(th, wrist, .010), .008)
        if s > 0: return [Shape(bare, lambda k: SKIN)]
        glove = np.maximum(bare - .0035, np.maximum(np.where(d < np.minimum(palm, th) + .004, t - .34, -1) * .06, np.where(th < np.minimum(palm, d) + .004, tt - .52, -1) * .06)); pl = np.maximum(box(q, (.0, .052, .0175), (.0245, .020, .0048), .004), -9); band = np.maximum(np.abs(np.hypot(q[:, 0], q[:, 2] * 1.1) - .0285) - .005, np.abs(q[:, 1] - .004) - .010)
        return [Shape(bare, lambda k: SKIN), Shape(glove, lambda k: BLACK), Shape(pl, lambda k: OR, lambda k: (np.abs(q[k, 0]) < .0015) * .8), Shape(band, lambda k: OR)]
    return shapes
def pants(p):
    m = fold(p); x, y, z = p.T; hips = melt(ellipsoid(m, (0, .905, -.002), (.118, .085, .088)), ellipsoid(m, (.052, .865, -.030), (.066, .070, .070)), .03); d = np.full(len(p), 9.); t = np.zeros(len(p)); ang = np.zeros(len(p))
    for s in (1, -1):
        C = curve([HP[s] + [0, .02, 0], (HP[s] + KN[s]) / 2 + [s * .006, 0, .010], KN[s], (KN[s] + AN[s]) / 2 + [0, 0, -.006], AN[s] + [0, .060, 0]], 9); e, u = chain(p, C, thick(len(C), .083, .080, .068, .066, .062, .046)); i = np.clip((u * (len(C) - 1)).astype(int), 0, len(C) - 2); w = p - C[i]; an = np.arctan2(w[:, 2], w[:, 0] * s); f = e < d; d = np.where(f, e, d); t = np.where(f, u, t); ang = np.where(f, an, ang)
    crease = np.exp(-((t - .50) / .09)**2) * np.maximum(np.sin(t * 84 + 1.5 * np.sin(ang)), 0) * (.5 - .5 * np.sin(ang)) + .8 * np.exp(-((t - .90) / .09)**2) * np.maximum(np.sin(t * 96 + 1.3 * np.cos(ang * 2)), 0) + .5 * np.exp(-((t - .08) / .08)**2) * np.maximum(np.sin(t * 70 + 2. * ang), 0); d = melt(d, hips, .035) - .0045 * crease
    side = np.abs(ang) * .066; stripe = (side < .010) & (t > .03); knee = np.abs(box2(ang - np.pi / 2, (t - .50) * 6, .95, .48, .12)); cuff = np.full(len(p), 9.)
    for s in (1, -1): r = np.hypot(x - AN[s][0], z - AN[s][2]); cuff = np.minimum(cuff, np.maximum(np.abs(r - .049) - .007, np.abs(y - .163) - .020) - .002)
    return [Shape(d, lambda k: np.where(stripe[k][:, None], WHITE, SLATE), lambda k: np.maximum(np.clip(crease[k] - .72, 0, 1) * 1.2, (1 - step(.010, .030, knee[k])) * .7 * (y[k] < .8))), Shape(cuff, lambda k: CHAR, lambda k: (np.abs((np.arctan2(m[k, 0] - AN[1][0], m[k, 2] - AN[1][2]) * 3.6) % 1 - .5) < .15) * .6)]
def belt(p):
    """Orange webbing with a dark buckle, and a round case for a ball on the hip."""
    m = fold(p); x, y, z = p.T; s = ellipsoid(m, (0, .905, -.002), (.118, .30, .088)); d = np.maximum(np.abs(s - .0075) - .0055, np.abs(y - .948 - .02 * z) - .0135); b = np.maximum(box2(x - .020, y - .949, .022, .018, .004), np.abs(z - .096) - .008); c = np.array([.152, .900, .030]); n = unit(np.array([1., 0, .28])); q = p - c; h = q @ n; r = np.linalg.norm(q - h[:, None] * n, axis=1)
    cup = np.maximum(np.hypot(r, np.minimum(h - .004, 0) * 1.3) - .047, h - .004); ring = np.hypot(r - .0465, h - .004) - .0065; ball = sphere(p, c + n * .006, .0405); tab = np.maximum(box2(q[:, 2] - .28 * 0, y - .942, .014, .030, .004), np.abs(x - .126) - .007); e1 = np.abs(r - .0) ; grv = np.minimum(np.abs(q[:, 1]), np.abs(r - .024) + 9 * (h < .0))
    return [Shape(d, lambda k: OR), Shape(b, lambda k: CHAR, lambda k: (np.abs(box2(x[k] - .020, y[k] - .949, .012, .008, .002)) < .0016) * .9), Shape(cup, lambda k: CHAR), Shape(ring, lambda k: GREY), Shape(ball, lambda k: np.where((r[k] < .012)[:, None], np.array([255, 196, 74.]), np.array([200, 40, 34.])), lambda k: (1 - step(.0012, .003, grv[k])) * .9), Shape(tab, lambda k: OR)]
def strap(p):
    d = box(p, (.046, .890, .098), (.0115, .052, .0035), .003); return [Shape(d, lambda k: OR, lambda k: (np.abs(p[k, 1] - .850) < .0025) * .8)]
def shoe(s):
    yaw = .20 * s; ca, sa = np.cos(yaw), np.sin(yaw); o = np.array([AN[s][0], 0, AN[s][2]])
    def shapes(p):
        w = p - o; x, y, z = w[:, 0] * ca - w[:, 2] * sa, w[:, 1], w[:, 0] * sa + w[:, 2] * ca; x = x * s; c = np.clip((z + .055) / .215, 0, 1); wide = np.interp(c, [0, .3, .68, .9, 1], [.040, .040, .051, .046, .034]); mid = np.interp(c, [0, .5, 1], [0, .002, -.006]); foot = np.hypot(np.maximum(np.maximum(-.022 - z, z - .122), 0), np.maximum(np.abs(x - mid) - wide + .034, 0)) - .034
        sole = np.maximum(foot - .0065, np.maximum(-y, y - .036 - .010 * step(.10, .17, z) - .006 * step(-.01, -.06, z))); up = ellipsoid(np.c_[x - mid, y, z], (0, .034, .098), (.049, .047, .062)); q = np.c_[x, y, z]; body = limb(q, [(0, .058, -.016), (0, .060, .030), (0, .045, .090)], (.046, .046, .040), 5)[0]; leg = np.maximum(limb(q, [(0, .060, -.010), (0, .165, .000)], (.046, .049), 4)[0], y - .158 - .25 * np.maximum(-z, 0) * 0); u = np.maximum(melt(melt(up, body, .03), leg, .03), .022 - y)
        tong = np.maximum(box(np.c_[x, (y - .128) * .95 - (z - .040) * .30, (z - .044) * .95 + (y - .128) * .30], (0, 0, 0), (.022, .046, .0055), .005), .02 - y); top = np.hypot(np.hypot(x, z + .004) - .0465, y - .155) - .0085; cap = z > .098 - .25 * np.abs(x) * 0; lace = np.full(len(p), 9.)
        for i in range(4): ly = .083 + .018 * i; lz = np.interp(ly, [.07, .10, .14], [.078, .060, .050]); lace = np.minimum(lace, box(np.c_[x, y - ly - .10 * x, z - lz], (0, 0, 0), (.026, .0035, .010), .003))
        side = np.abs(box2(z - .020 - .55 * (y - .07), y - .078, .016, .040, .003)); flash = (np.abs(z - .010 - .55 * (y - .07)) < .013) & (y > .038) & (y < .120)
        def col(k): c = np.tile(WHITE, (len(k), 1)); c = np.where((z[k] < -.030)[:, None], CHAR, c); c = np.where(flash[k][:, None], OR, c); return np.where((cap[k] & (y[k] < .075))[:, None], CHAR, c)
        return [Shape(u, col, lambda k: np.maximum((1 - step(.001, .003, np.abs(z[k] - .098))) * .8 * (y[k] < .08), (1 - step(.001, .003, np.abs(z[k] + .030))) * .8)), Shape(sole, lambda k: np.where((np.abs(y[k] - .012) < .0045)[:, None], OR, WHITE), lambda k: (np.abs(y[k] - .0345) < .0012) * .6), Shape(tong, lambda k: OR), Shape(top, lambda k: CHAR), Shape(lace, lambda k: BLACK)]
    return shapes

def scalp_(p):
    q = loc(p); cap = ellipsoid(q, (0, .26, -.10), (F.wide + .035, .85, .86)); cap = np.maximum(cap, np.maximum(-(q[:, 1] - .56 + .95 * np.clip(-q[:, 2] + .45, 0, .9)), -.9 - q[:, 1])); return [Shape(cap * S, lambda k: BLACK * .60)]
def face_ink(p):
    """The face's outline: at the nose only along its ridge, so it is one stroke and not a box; light under the lip."""
    q = loc(p); nose = np.exp(-(np.linalg.norm(q - [0, F.nose + .03, F.nose_out - .03], axis=1) / .15)**4); lip = np.exp(-(np.linalg.norm(q - [0, -.66, .46], axis=1) / .24)**4); return 1 - nose * step(.008, .028, np.abs(q[:, 0])) * .97 - lip * .8
def parts():
    b = lambda *a: tuple(HC + np.array(a) * S); P = []; side = ((1, 'L'), (-1, 'R'))
    def nape(p): k = step(1.34, 1.44, p[:, 1]); return dict(head=k, neck=(1 - k) * step(1.26, 1.34, p[:, 1]), chest=1 - step(1.26, 1.34, p[:, 1]))
    P.append(cel('head', head, b(-.95, -1.9, -1.), b(.95, 1.05, 1.), .0056, 7000, nape, even=even, ink=face_ink, clear=True, detail=1.8))
    for s, n in side:
        x = sorted((s * .08, s * .60)); P.append(cel('eye' + n, plate(eyes)(s), b(x[0], -.36, .35), b(x[1], .06, .85), .0016, 1500, 'head', even=even, ink=0, detail=5)); P.append(cel('brow' + n, plate(brows, .0022)(s), b(x[0], -.16, .35), b(x[1], .10, .85), .0018, 500, 'head', even=even, ink=0))
    sway = lambda p: (lambda k: dict(head=1 - k, hair=k))(.8 * step(-.35, -1.25, loc(p)[:, 2]))
    for n, K, args, w in (('hair', HA, (BLACK, BLACK * .60, (126, 118, 164)), sway), ('under', HB, (OR, (206, 62, 24), (255, 190, 96)), 'head')):
        q = cel(n, locks(K, *args), b(-1.5, -1.3, -1.7), b(1.5, 1.7, 1.15), .01, 99999, w); q.mesh = lambda K=K: K.mesh(lambda z: HC + z * S); q.whole = True; P.append(q)
    P.append(cel('scalp', scalp_, b(-.9, -.9, -1.), b(.9, 1.2, .9), .007, 1500, 'head', ink=0))
    def yoke(p):
        o = trunk_w(p); k = step(.105, .185, np.abs(p[:, 0])) * step(1.17, 1.27, p[:, 1]) * .62; r = p[:, 0] > 0; return {'chest': o['chest'] * (1 - k), 'spine': o['spine'], 'armL': k * r, 'armR': k * ~r}
    P.append(cel('tee', tee, (-.2, .90, -.14), (.2, 1.40, .14), .0065, 3000, trunk_w)); P.append(cel('jacket', jacket, (-.24, .94, -.18), (.24, 1.40, .18), .0050, 9000, yoke, detail=1.2)); P.append(cel('collar', collar, (-.20, 1.28, -.20), (.20, 1.47, .12), .0050, 4500, lambda p: dict(chest=np.ones(len(p)))))
    for s, n in side:
        q = [SH[s], EL[s], WR[s]]; lo, hi = np.min(q, 0) - .09, np.max(q, 0) + .09; P.append(cel('sleeve' + n, sleeve(s), tuple(lo), tuple(hi), .0060, 4500, arm_w(s))); P.append(cel('hand' + n, hand(s), tuple(WR[s] - .20), tuple(WR[s] + .20), .0042, 4000, 'hand' + n, detail=1.2))
        P.append(cel('shoe' + n, shoe(s), (AN[s][0] - .09, -.01, -.10), (AN[s][0] + .09, .20, .19), .0050, 5000, 'foot' + n, detail=1.1))
    P.append(cel('pants', pants, (-.22, .11, -.13), (.22, 1.0, .13), .0070, 8000, leg_w)); P.append(cel('belt', belt, (-.16, .84, -.12), (.22, .98, .12), .0042, 4500, 'body')); P.append(cel('strap', strap, (.02, .82, .08), (.07, .96, .12), .003, 400, 'strap'))
    return P
if __name__ == '__main__': bake(parts, BONES, 1.75, 42000)
