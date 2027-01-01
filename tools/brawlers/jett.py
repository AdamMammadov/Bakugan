"""
Jett Marlow: Embral's brawler. Black hair that burns out into orange at the tips, amber eyes and a plaster on one cheek; a
white bomber jacket worn open, one sleeve pushed up, joggers, high trainers, a fingerless glove on the throwing hand.
"""
from person import *

S = .162; HC = np.array([0, 1.562, .012])        # the head: its measure and its middle
F, EYES, MOUTH = Head(wide=[(-.32, .628), (-.44, .572), (-.55, .492), (-.65, .392), (-.74, .292), (-.80, .212), (-.845, .130), (-.868, .066)]), Eyes(), Mouth()
def loc(p): return (p - HC) / S
def out(q): return HC + np.asarray(q, float) * S
SKIN, BLACK, OR = np.array([255, 194, 153.]), np.array([52, 46, 70.]), np.array([255, 112, 24.])
WHITE, CHAR, SLATE, GREY = np.array([246, 242, 238.]), np.array([56, 53, 72.]), np.array([78, 80, 108.]), np.array([186, 188, 202.])
def paint(n, *layers):
    """Colours laid over each other: the first everywhere, then (where, colour)."""
    c = np.tile(np.asarray(layers[0], float), (n, 1))
    for w, col in layers[1:]: w = np.asarray(w, float); c = c * (1 - w[:, None]) + np.asarray(col, float) * w[:, None]
    return c
def line(d, w=.0012): return 1 - step(w, w * 2.4, np.abs(d))

# ---- the head
def skin(q):
    x, y, z = q.T; m = np.abs(x); front = z > .2; c = paint(len(q), SKIN, (.42 * (1 - step(.45, 1.15, np.hypot((m - .415) / .150, (y + .405) / .070))) * front, (255, 150, 128)))
    u, v = x + .445, y + .430; u, v = u * np.cos(.42) + v * np.sin(.42), v * np.cos(.42) - u * np.sin(.42); pl = box2(u, v, .098, .034, .026); pad = np.abs(u) - .036                                   # the plaster
    c = lerp(c, (246, 234, 214), inside(pl, .004) * front); c = lerp(c, (214, 186, 158), inside(pl, .004) * front * np.maximum(line(pad, .004), ((np.hypot((u * 40) % 1 - .5, (v * 40) % 1 - .5) < .22) & (np.abs(u) > .046)) * .8)); c = lerp(c, (168, 110, 92), (1 - step(.004, .009, np.abs(pl))) * front * .9)
    wedge = poly(x, y - F.nose[0], [(.004, .075), (.040, -.030), (-.022, -.040), (.018, -.022)]); return lerp(c, (212, 120, 100), inside(wedge, .004) * front * .9)
LIGHT = unit(np.array([-.20, .86, .50]))
def cast(p, what, reach):
    """Where `what` (a distance) throws its shadow."""
    return 1 - step(.0, .0016, np.min([what(p + LIGHT * r) for r in reach], 0))
def head(p):
    q = loc(p); d = F.skin(q); ear = F.ears(q); neck = limb(p, [(0, 1.29, -.030), (0, 1.38, -.022), (0, 1.47, -.006)], (.060, .0485, .0490), 5)[0]
    def face(k): return np.c_[np.full(len(k), .35), 1 - cast(p[k], lambda z: HA.at(loc(z))[0] * S, np.linspace(.004, .056, 12)) * (q[k, 2] > .1)]
    def throat(k): return np.c_[np.full(len(k), .35), 1 - cast(p[k], lambda z: F.skin(loc(z)) * S + .003, np.linspace(.015, .085, 8))]
    return [Shape(d * S, lambda k: skin(q[k]), None, face), Shape(ear * S, lambda k: np.tile(SKIN, (len(k), 1)), None, lambda k: np.c_[np.full(len(k), .35), 1 - step(-.030, -.020, -np.abs(F.ears(q[k])) - .012)]), Shape(neck, lambda k: np.tile(SKIN, (len(k), 1)), None, throat)]
def even(p, n):
    """The face is lit as one smooth shape."""
    q = loc(p); e = unit(np.c_[q[:, 0] * .95, (q[:, 1] + .12) * .50, q[:, 2] + .15]); k = (step(.05, .35, q[:, 2]) * step(-.94, -.80, q[:, 1]))[:, None]; return unit(n * (1 - k) + e * k)
def face_ink(p):
    """The face's outline: at the nose only along its ridge, so it is one stroke and not a box; light under the lip."""
    q = loc(p); nose = np.exp(-(np.linalg.norm((q - [0, F.nose[0] + .13, F.nose[1] - .06]) * [1.6, .8, 1], axis=1) / .22)**6); lip = np.exp(-(np.linalg.norm(q - [0, -.64, .52], axis=1) / .22)**4); return 1 - nose - lip * .9
BROW = [(.082, .052), (.096, .112), (.300, .196), (.520, .176), (.310, .140)]
def brow(side):
    def shapes(p): q = loc(p); d = F.skin(q) * S; return [Shape(np.maximum.reduce([np.abs(d - .0026) - .0014, poly(q[:, 0] * side, q[:, 1], BROWS) * S, -q[:, 2] * S]), BLACK * .62)]
    return shapes
BROWS = curve([(*b, 0) for b in BROW + [BROW[0]]], 6)[:-1, :2]

# ---- the hair: thrown to one side as if by a gust, each lock drawn point by point. (bone, breadth, how orange its tip is, points)
def ring(az, *pts):
    """Points round the head: (how far out, how high)."""
    a = np.radians(az); return [(r * np.sin(a), y, r * np.cos(a) * 1.04 - .10) for r, y in pts]
LOCKS = [
    # the fringe, parted over the left eye
    ('hairF', .165, .0, [(.16, .93, .20), (.10, .84, .60), (.00, .48, .835), (-.085, .03, .800)]),
    ('hairF', .190, .5, [(.10, .94, .16), (-.16, .86, .56), (-.31, .46, .790), (-.400, .02, .720)]),
    ('hairF', .215, .8, [(.04, .94, .10), (-.40, .84, .44), (-.63, .42, .600), (-.740, -.16, .520)]),
    ('hairF', .165, .3, [(.20, .93, .18), (.32, .86, .56), (.40, .52, .780), (.330, .15, .800)]),
    ('hairF', .205, .8, [(.22, .92, .12), (.50, .82, .44), (.68, .42, .580), (.735, -.10, .500)]),
    ('hairF', .070, .0, [(.18, .95, .26), (.24, .88, .66), (.235, .52, .880), (.150, .24, .900)]),
    # down the sides of the face
    ('hairR', .170, 1., [(-.10, .92, .05), (-.66, .66, .30), (-.835, .10, .270), (-.790, -.42, .310), (-.620, -.76, .420)]),
    ('hairL', .170, 1., [(.20, .92, .05), (.68, .66, .28), (.840, .10, .250), (.800, -.36, .290), (.665, -.68, .410)]),
    ('hairR', .215, .0, [(-.10, .92, -.02), (-.72, .62, .06), (-.920, .10, .020), (-.960, -.36, .000), (-1.10, -.66, .100)]),
    ('hairL', .215, .0, [(.20, .92, -.02), (.74, .62, .04), (.930, .12, .000), (.980, -.30, -.02), (1.16, -.54, .100)]),
    ('hairR', .200, .9, [(-.20, .90, -.10), (-.78, .66, -.10), (-1.01, .28, -.14), (-1.24, .02, -.08), (-1.44, -.10, .060)]),
    ('hairL', .200, .0, [(.30, .90, -.10), (.80, .68, -.10), (1.05, .34, -.14), (1.30, .14, -.08), (1.52, .10, .040)]),
    # the back: a low row that turns out at the collar, and a high one that stands off
    *[('hairB', .235, o, [(.05, .92, -.30), *ring(az, (.80, .62), (.97, .05), (.95, -.46), (r, y))]) for az, r, y, o in ((112, 1.18, -.78, .0), (140, 1.16, -.98, .9), (166, 1.05, -1.06, .0), (194, 1.12, -1.04, .9), (222, 1.18, -.96, .0), (250, 1.20, -.76, .9))],
    *[('hairB', .255, o, [(.05, .93, -.26), *ring(az, (.78, .78), (1.08, .34), (1.34, .10), (r, y))]) for az, r, y, o in ((104, 1.66, .18, .9), (130, 1.64, -.06, .0), (157, 1.66, -.14, .9), (184, 1.62, -.20, .0), (211, 1.64, -.10, .9), (237, 1.60, -.02, .0), (258, 1.56, .10, .0))],
    # the crown: tufts that part from the fringe each at its own height and lean with the gust, up and to the left
    ('hairT', .235, 1., [(.415, .56, .78), (.50, .84, .76), (.80, 1.10, .54), (1.30, 1.14, .220)]),
    ('hairT', .285, .9, [(.190, .70, .76), (.25, 1.00, .74), (.52, 1.30, .50), (1.04, 1.48, .120)]),
    ('hairT', .275, 1., [(-.060, .60, .84), (-.10, .98, .76), (-.02, 1.36, .50), (.36, 1.70, .060)]),
    ('hairT', .235, .8, [(-.290, .66, .72), (-.46, .96, .62), (-.62, 1.24, .38), (-.62, 1.52, .000)]),
    ('hairT', .235, .0, [(-.560, .50, .52), (-.80, .78, .38), (-1.08, .94, .14), (-1.40, .94, -.06)]),
    ('hairT', .245, .0, [(.620, .46, .46), (.84, .76, .34), (1.12, .94, .10), (1.50, .92, -.14)]),
    ('hairT', .290, .0, [(.38, .80, .30), (.62, 1.10, .14), (.94, 1.26, -.12), (1.40, 1.20, -.40)]),
    ('hairT', .295, .9, [(.02, .92, .30), (.04, 1.26, .18), (.28, 1.56, -.10), (.74, 1.76, -.46)]),
    ('hairT', .280, .0, [(-.36, .80, .20), (-.64, 1.08, .06), (-.90, 1.24, -.18), (-1.22, 1.30, -.46)]),
    ('hairT', .300, .0, [(.24, .84, -.30), (.46, 1.00, -.66), (.70, .88, -1.06), (1.00, .52, -1.38)]),
    ('hairT', .300, 1., [(-.10, .90, -.28), (-.12, 1.10, -.58), (-.12, 1.04, -1.04), (-.04, .70, -1.50)]),
    ('hairT', .270, .0, [(-.40, .76, -.30), (-.68, .92, -.58), (-.92, .80, -.90), (-1.20, .46, -1.16)]),
    ('hairT', .250, .9, [(.52, .72, -.22), (.84, .86, -.38), (1.10, .82, -.62), (1.44, .54, -.84)]),
]
HA = Hair([l[3] for l in LOCKS], [l[1] for l in LOCKS], profs=[(.10, .68, 1., .90, .55, .03) if l[0] == 'hairT' else (.55, .92, 1., .90, .62, .03) for l in LOCKS]); TIPS, WIDE = np.array([l[2] for l in LOCKS]), np.array([l[1] for l in LOCKS])
def locks(p):
    q = loc(p); d, t, a, i, h = HA.at(q)
    def col(k):
        r = rnd(i[k], 1); A, T, tip = a[k], t[k], TIPS[i[k]]; c = np.tile(BLACK, (len(k), 1)); c = lerp(c, BLACK * 1.45 + [6, 4, 16], step(.05, .09, A + .25 * (r - .5) + .10 * np.sin(T * 5)) * (A < .78) * step(.18, .30, T) * .55)
        saw = .055 * np.abs(((A * 2.6 * np.clip(WIDE[i[k]] / .17, .35, 1) + r * 3) % 1) - .5) * 4; edge = 1 - .46 * tip + .09 * r; c = lerp(c, (168, 34, 28), step(edge - .020, edge, T + saw) * (tip > .05)); c = lerp(c, OR, step(edge + .085, edge + .105, T + saw) * (tip > .05)); return lerp(c, (255, 186, 66), step(edge + .24, edge + .26, T + saw) * (tip > .05) * (A > -.1))
    def strands_(k): A = a[k] + .10 * np.sin(t[k] * 6 + i[k]); r = rnd(i[k], 2); w = np.maximum(.075 * (1 - t[k]) + .020, .0013 / (S * WIDE[i[k]] * np.interp(t[k], [0, .6, .8, 1], [1, 1, .6, .1]))); ln = lambda c: np.clip(1.2 - np.abs(A - c) / w, 0, 1); return np.maximum(ln(.42 + .2 * r) * step(.25 + .3 * r, .7, t[k]), ln(-.48 + .25 * r) * step(.12, .6, t[k])) * .6 * step(.92, .62, t[k])
    def surf(k): r = rnd(i[k], 3); return np.c_[.70 + .09 * np.sin(a[k] * 9 + r * 20) * np.cos(a[k] * 4 + r * 7), 1 - np.maximum(1 - step(-.62, -.40, h[k]), .8 * (1 - step(.0, .10, t[k])))]
    return [Shape(d * S, col, strands_, surf)]
def hair_w(p):
    _, t, _, i, _ = HA.at(loc(p)); k = .85 * step(.30, 1.05, t); names = np.array([l[0] for l in LOCKS])[i]; return {'head': 1 - k, **{n: k * (names == n) for n in ('hairT', 'hairF', 'hairL', 'hairR', 'hairB')}}
def scalp(p):
    q = loc(p); cap = Turned.__call__(F, q * [.965, .97, .955] + [0, -.005, -.012]); cap = np.maximum(cap, np.maximum(-(q[:, 1] - .50 + 1.15 * np.clip(-q[:, 2] + .42, 0, 1.0)), -.72 - q[:, 1])); return [Shape(cap * S, BLACK * .62, None, (.7, .0))]

# ---- the skeleton. The right hand (towards -x) is the one that throws
SH = {s: np.array([s * .140, 1.318, -.016]) for s in (1, -1)}; EL = {s: SH[s] + .245 * unit(np.array([s * .70, -.71, -.04])) for s in (1, -1)}; WR = {s: EL[s] + .222 * unit(np.array([s * .64, -.74, .20])) for s in (1, -1)}
HP = {s: np.array([s * .074, .880, .0]) for s in (1, -1)}; KN = {s: np.array([s * .092, .485, .012]) for s in (1, -1)}; AN = {s: np.array([s * .104, .105, -.014]) for s in (1, -1)}
HAND = 1.06; HM = {}
for s in (1, -1): f = unit(WR[s] - EL[s]); z = np.array([s * .7, .7, .0]); z = unit(z - (z @ f) * f); x = np.cross(f, z); HM[s] = np.stack([x * np.sign(x[2]), f, z], 1)
def at_hand(s, q): return WR[s] + HAND * (np.asarray(q, float) @ HM[s].T)
B = dict(spine=(None, (0, .97, 0), None), chest=('spine', (0, 1.12, 0), None), neck=('chest', (0, 1.365, -.024), None), head=('neck', (0, 1.440, -.008), None), hairT=('head', tuple(out((0, .86, -.05))), None), hairF=('head', tuple(out((.08, .84, .42))), None), hairB=('head', tuple(out((0, .50, -.80))), None), strap=(None, (.066, .945, .088), None))
for s, n in ((1, 'L'), (-1, 'R')):
    B |= {'hair' + n: ('head', tuple(out((s * .74, .50, .05))), None), 'brow' + n: ('head', tuple(out((s * .29, .12, .64))), None), 'flap' + n: ('chest', (s * .120, 1.150, .080), None), 'arm' + n: ('chest', tuple(SH[s]), None), 'fore' + n: ('arm' + n, tuple(EL[s]), None), 'hand' + n: ('fore' + n, tuple(WR[s]), None), 'leg' + n: (None, tuple(HP[s]), None), 'shin' + n: ('leg' + n, tuple(KN[s]), None), 'foot' + n: ('shin' + n, tuple(AN[s]), None)}
    for f in ('thumb', 'index', 'middle', 'ring', 'little'): L = LINES[f]; B |= {f + '1' + n: ('hand' + n, tuple(at_hand(s, L[0])), None), f + '2' + n: (f + '1' + n, tuple(at_hand(s, L[1])), None)}
BONES = Bones(B)
def trunk_w(p): y = p[:, 1]; c = step(1.03, 1.18, y); return dict(chest=c, spine=step(.90, 1.00, y) * (1 - c))
def jacket_w(p):
    o = trunk_w(p); x, y, z = p.T; k = step(.105, .175, np.abs(x)) * step(1.17, 1.27, y) * .62; r = x > 0; f = step(1.20, 1.02, y) * step(.02, .08, z) * step(.17, .10, np.abs(x)) * .8 * (1 - k); return {'chest': o['chest'] * (1 - k - f), 'spine': o['spine'] * (1 - f), 'armL': k * r, 'armR': k * ~r, 'flapL': f * r, 'flapR': f * ~r}
def arm_w(s):
    n = 'L' if s > 0 else 'R'; a, b = unit(EL[s] - SH[s]), unit(WR[s] - EL[s])
    def w(p): u = step(-.035, .070, (p - SH[s]) @ a); f = step(-.050, .050, (p - EL[s]) @ unit(a + b)); return {'chest': 1 - u, 'arm' + n: u * (1 - f), 'fore' + n: u * f}
    return w
def hand_w(s):
    n = 'L' if s > 0 else 'R'; names = ('thumb', 'index', 'middle', 'ring', 'little')
    def w(p):
        q = (p - WR[s]) @ HM[s] / HAND; pal, d, who, t = fingers(q); wr = step(-.024, .010, q[:, 1]); o = {'hand' + n: wr, 'fore' + n: 1 - wr}
        for i, f in enumerate(names):
            m = (who == i) * (1 - step(-.002, .010, d)); L = LINES[f]; a = unit(L[1] - L[0]); u = (q - L[0]) @ a; k1 = step(-.007, .007, u) * m; j = (q - L[1]) @ unit(unit(L[1] - L[0]) + unit(L[2] - L[1])); k2 = step(-.006, .006, j) * k1; o[f + '1' + n] = k1 - k2; o[f + '2' + n] = k2; o['hand' + n] = o['hand' + n] - k1
        return o
    return w
def leg_w(p):
    y = p[:, 1]; u = step(.925, .775, y); k = step(.050, -.050, y - .485); r = step(-.030, .030, p[:, 0]); o = {}
    for n, z in (('L', r), ('R', 1 - r)): o['leg' + n] = u * z * (1 - k); o['shin' + n] = u * z * k
    return o

# ---- the clothes
TEE = Turned([(.90, .116), (1.0, .110), (1.08, .116), (1.18, .134), (1.26, .142), (1.31, .128), (1.345, .088), (1.385, .056)], [(.90, .076), (1.0, .072), (1.10, .082), (1.20, .092), (1.28, .080), (1.33, .060), (1.385, .034)], [(.90, -.080), (1.0, -.070), (1.1, -.082), (1.2, -.096), (1.28, -.096), (1.33, -.084), (1.385, -.066)], 2.2)
def tee(p):
    x, y, z = p.T; a = np.arctan2(x, z); f = pleats(y, a, 1.02, .07, 3.2, 1.4, None, seed=.6) + .7 * pleats(y + .30 * np.abs(x), a, 1.235, .05, 2., .3, 0., seed=2.1); d = np.maximum(TEE(p) - .0045 * f, y - 1.372 + .50 * np.maximum(z, 0)); u = y - 1.150 - .52 * x; neck_ = np.hypot(np.hypot(x, (z + .020) * .95) - .0665, y - 1.356 + .34 * (z + .02)) - .0080
    def col(k): X, U = x[k], u[k]; e = .012 * np.abs(((X * 22) % 1) - .5); return paint(len(k), BLACK * .92, (np.abs(U) < .021 + e, OR), (np.abs(U - .0335) < .0045 + e * .3, WHITE), (np.abs(U + .0365) < .0075 + e * .4, (206, 44, 30)))
    return [Shape(d, col), Shape(neck_, BLACK * 1.5, lambda k: (np.abs((a[k] * 14) % 1 - .5) < .14) * .5)]
def gap_(y): return .060 + .030 * step(1.22, 1.0, y) + .010 * step(1.28, 1.36, y)
COAT = Turned([(.975, .134), (1.010, .140), (1.030, .168), (1.07, .183), (1.14, .178), (1.22, .170), (1.275, .163), (1.320, .150), (1.35, .118), (1.392, .070)], [(.975, .094), (1.010, .099), (1.030, .118), (1.07, .127), (1.14, .120), (1.22, .112), (1.28, .097), (1.33, .074), (1.392, .046)], [(.975, -.092), (1.010, -.098), (1.030, -.122), (1.07, -.131), (1.14, -.121), (1.22, -.117), (1.28, -.112), (1.33, -.098), (1.392, -.074)], 2.25)
def slash(x, y, c, h, w, lean=.42): return np.maximum(np.abs(y - c) - h, np.abs(x - lean * (y - c)) - w * (1 - .55 * (y - c) / h))
COATF = [(.105, 82, .185, 34, .0120), (.140, 88, .245, 50, .0100), (.172, 92, .290, 66, .0080), (.300, 22, .262, 40, .0075), (.305, 52, .258, 62, .0085), (.302, 84, .250, 80, .0075), (.100, 104, .150, 160, .0115), (.140, 100, .215, 148, .0100), (.180, 98, .275, 128, .0080), (.303, 118, .255, 124, .0085), (.303, 150, .262, 144, .0080)]
def jacket(p):
    """A short jacket, worn open: white outside, orange inside, dark over the shoulders, a dark ribbed hem."""
    x, y, z = p.T; m = np.abs(x); a = np.arctan2(x, z); sd = np.sign(x); f = pleats(y, a, 1.060, .050, 3.4, .8, None, seed=.4) + .95 * pleats(y - .55 * (m - .11), a, 1.205, .075, 3., .5, sd * 1.25, seed=1.3) + .5 * pleats(y, a, 1.15, .09, 3.2, 1.6, np.pi, seed=3.); hem = y < 1.014; rib = .5 + .5 * np.cos(a * 64)
    f = f * step(.0, .05, np.where(z > -.02, m - gap_(y), 1.)); s = COAT(p) - .0065 * f * ~hem - .0018 * rib * hem; cr, cw = creases(1.34 - y, a * np.where(x > 0, 1, -1), .145, COATF); s = s - .0062 * cr * ~hem; gape = np.where(z > -.02, gap_(y) - m, -9.); d = np.maximum(np.abs(s) - .0055, np.maximum(gape, y - 1.368 + .30 * np.maximum(z, 0))); outer = s > .001; yk = y - 1.232 - .050 * step(.16, .05, m) * (z > 0) + .055 * step(.13, .0, m) * (z < 0); zip_ = gape + .0045
    mf = (np.abs(a) - .96) * .150; pu, pv = mf * .94 + (y - 1.085) * .34, (y - 1.085) * .94 - mf * .34; pock = box2(pu, pv, .0062, .038, .003) + 9 * (z < .0); logo = np.minimum.reduce([slash(x + .046, y, 1.095, .030, .013), slash(x, y, 1.110, .045, .015), slash(x - .048, y, 1.125, .060, .017)]) + 9 * (z > -.02)
    teeth = (gape > -.0060) & (y > 1.01)
    def col(k): o = outer[k] | (gape[k] > -.006); return paint(len(k), OR, (o, WHITE), (o & (yk[k] > 0), CHAR), (o & (np.abs(yk[k]) < .0042), OR), (o & (logo[k] < 0), OR), (o & (pock[k] < .0), CHAR), (o & (gape[k] > -.0165), CHAR), (o & hem[k], CHAR), (o & (np.abs(y[k] - .993) < .0065), OR), (o & teeth[k], GREY * np.ones(3)))
    def ln(k): return np.where(outer[k] | (gape[k] > -.006), np.maximum.reduce([line(yk[k] - .0058, .0009) * ~hem[k] * .9, line(pock[k], .0011), hem[k] * (rib[k] < .25) * .55, line(y[k] - 1.014, .0016), line(gape[k] + .0168, .0010) * ~hem[k], teeth[k] * (np.abs((y[k] * 210) % 1 - .5) < .22) * .9, line(logo[k], .0008) * .7]), (np.abs((y[k] * 24) % 1 - .5) < .05) * .5)
    return [Shape(d, col, ln, lambda k: np.c_[np.where(teeth[k], 1., 0.), np.where(outer[k] | (gape[k] > -.01), 1 - cw[k] * ~hem[k], .12)])]
def hood(p):
    """The hood lying on the shoulders, open upwards, its edge running down to the zip; two cords."""
    m = fold(p); x, y, z = m.T; bag = ellipsoid(p, (0, 1.372, -.108), (.118, .058, .074)); C = curve([(.0, 1.392, -.130), (.066, 1.398, -.100), (.104, 1.388, -.030), (.096, 1.366, .034), (.064, 1.322, .084), (.058, 1.285, .104)], 9); h, t = chain(m, C, thick(len(C), .034, .034, .030, .026, .020, .0125)); h = melt(h, bag, .030); a = np.arctan2(p[:, 0], p[:, 2] + .03); h = h - .0045 * pleats(t, a, .42, .24, 4.5, .9, None, seed=1.2)
    mouth = melt(ellipsoid(p, (0, 1.428, -.070), (.088, .050, .066)), limb(m, [(.060, 1.420, -.040), (.066, 1.400, .024), (.040, 1.350, .066)], (.036, .030, .020), 5)[0], .03); hole = cut(h, mouth, .010); seam = np.minimum(np.abs(x), 9); inn = mouth < .005
    K = curve([(.066, 1.330, .102), (.070, 1.290, .121), (.068, 1.250, .131), (.071, 1.205, .137)], 7); cord, ct = chain(m, K, thick(len(K), .0034, .0034)); tip = limb(m, [(.071, 1.207, .137), (.0725, 1.180, .138)], (.0048, .0044), 3)[0]
    return [Shape(hole, lambda k: paint(len(k), WHITE, (inn[k], OR)), lambda k: line(seam[k], .0010) * ~inn[k] * (z[k] < -.02), lambda k: np.c_[np.zeros(len(k)), np.where(inn[k], .1, 1.)]), Shape(cord, OR), Shape(tip, GREY, None, GLOSS)]
SEAM = {s: np.cross(unit(EL[s] - SH[s]), [0, 0, 1.]) * s for s in (1, -1)}
def round_(p, C, t, side):
    """The angle round a limb, 0 towards `side`, and how far out."""
    i = np.clip((t * (len(C) - 1)).astype(int), 0, len(C) - 2); T = unit(C[i + 1] - C[i]); w = p - C[i]; w = w - (w * T).sum(1, keepdims=True) * T; u = unit(side - (T @ side)[:, None] * T); return np.arctan2((w * np.cross(T, u)).sum(1), (w * u).sum(1)), np.linalg.norm(w, axis=1)
ARMF = [(.10, 60, .24, -40, .0095, .16), (.16, 75, .34, 0, .0085, .16), (.07, 120, .17, 190, .0085, .16), (.24, 96, .38, 50, .0065, .14)]
CUFFR = [(.53, 20, .44, -62, .0100, -.12), (.50, 30, .40, 96, .0085, .12), (.565, 16, .60, -70, .0085, .12), (.57, 24, .655, 92, .0075, -.10), (.86, -60, .80, 30, .0080, .10), (.92, 40, .86, 130, .0075, .1), (.90, -120, .84, -40, .0070, .1), (.93, 170, .87, 250, .0075, .1), (.74, 70, .80, 0, .0060, .1)]
CUFFL = [(.74, 20, .62, -62, .0100, -.12), (.70, 30, .56, 96, .0090, .12), (.79, 10, .80, -80, .0090, .12), (.80, 30, .86, 110, .0085, -.10), (.92, -50, .86, 40, .0080, .10), (.94, 60, .88, 150, .0080, .1), (.91, -140, .85, -60, .0075, .1)]
def sleeve(s):
    a, b = SH[s], EL[s]; g = unit(WR[s] - b); end = WR[s] - .030 * g if s < 0 else b + .085 * g; C = curve([a + [-s * .016, -.010, 0], (a + b) / 2 + [s * .004, .004, -.004], b, (b + end) / 2, end], 9); R = (.0610, .0625, .0585, .0570, .0560, .0420) if s < 0 else (.0610, .0625, .0600, .0600, .0560, .0470); el = .53 if s < 0 else .74; L = np.linalg.norm(end - a)
    def shapes(p):
        d, t = chain(p, C, thick(len(C), *R)); an, r = round_(p, C, t, np.array([0, 0, 1.])); up = -s * 1.0
        f = 1.0 * pleats(t, an, el, .085 if s < 0 else .10, 3.6, 1.1, 0., 1.0, seed=.5) + .7 * pleats(t, an, .17, .10, 2.6, 1.5, None, seed=2.) + (.95 * pleats(t, an, .88, .080, 3.4, .7, None, seed=1.) if s < 0 else 1.15 * pleats(t, an, .93, .075, 3.2, .8, None, seed=1.)) + .35 * pleats(t, an, .34, .12, 2.4, 2., np.pi, seed=4.)
        w_ = an * s; cr, cw = creases(t * L, w_, .058, [(a0 * L, a1, a2 * L, a3, w, b) for a0, a1, a2, a3, w, b in (ARMF + (CUFFR if s < 0 else CUFFL))]); d = d - .0060 * f * step(.10, .24, t) - .0050 * cr * step(.04, .10, t) + .003; q = (p - end) @ g; rr = np.linalg.norm(p - end - q[:, None] * g, axis=1); w, ce = (.0315, -.006) if s < 0 else (.0425, .004); rib = .5 + .5 * np.cos(an * 26); cuff = np.maximum(np.abs(rr - w) - .0070 - .0014 * rib, np.abs(q - ce) - .019) - .002
        st = np.angle(np.exp(1j * (an + s * 1.35))) * .060; ost = np.abs(st)
        return [Shape(d, lambda k: paint(len(k), CHAR, ((ost[k] < .0105) & (t[k] > .05), OR), ((np.abs(ost[k] - .0170) < .0030) & (t[k] > .05), WHITE)), None, lambda k: np.c_[np.zeros(len(k)), 1 - cw[k]]), Shape(cuff, lambda k: paint(len(k), CHAR * .86, (np.abs(q[k] - ce) < .0055, OR)), lambda k: (rib[k] < .25) * .55)]
    return shapes
def forearm(p):
    """The bare left forearm, with a brawler's band on it."""
    s = 1; a, b = EL[s], WR[s]; g = unit(b - a); d, t = limb(p, [a + .04 * g, (a + b) / 2, b + .012 * g], (.0375, .0345, .0250), 7); q = (p - b) @ g; back = HM[s][:, 2]; th = HM[s][:, 0]; w = p - b - q[:, None] * g; X, Z = w @ th, w @ back; r = np.hypot(X, Z * 1.06); band = np.maximum(np.abs(r - .0305) - .0040, np.abs(q + .032) - .0150) - .0015
    face_ = np.maximum(box2(X, q + .032, .0200, .0215, .006), np.abs(Z - .0335) - .0055) - .001; scr = np.maximum(box2(X, q + .032, .0145, .0155, .004), np.abs(Z - .0395) - .0022); mark = np.minimum.reduce([slash(X + .006, q + .032, 0, .005, .0020), slash(X, q + .032, 0, .008, .0024), slash(X - .007, q + .032, 0, .011, .0026)])
    return [Shape(d, SKIN, None, SKIN_), Shape(band, CHAR * .9, lambda k: line(np.abs(q[k] + .032) - .0105, .0010) * .7, GLOSS), Shape(face_, GREY, None, GLOSS), Shape(scr, lambda k: (paint(len(k), (40, 26, 34), (mark[k] < 0, (255, 150, 40))), (mark[k] < 0)[:, None] * np.array([210, 110, 20.])), None, GLOSS)]
def hand(s):
    def shapes(p):
        q = (p - WR[s]) @ HM[s] / HAND; pal, d, who, t = fingers(q); wrist = limb(q, [(0, -.045, -.002), (0, .010, -.002)], (.0240, .0235), 3)[0]; bare = melt(melt(pal, d, .0065), wrist, .010); x, y, z = q.T; near = d < pal + .004
        nail = np.maximum(np.hypot((t - .93) / .075, 0) - 1, 0) * .01; crease = near * np.maximum(line(t - .46, .012), line(t - .76, .010)) * (z < -.0) * .5; skin_ = Shape(bare * HAND, SKIN, lambda k: crease[k], SKIN_)
        if s > 0: return [skin_]
        over = np.maximum(bare - .0036, np.where(near, np.where(who == 0, t - .50, t - .33), -1) * .07); k_ = np.full(len(q), 9.)
        for i, (n, fx, fy, l, r) in enumerate(FINGERS): k_ = np.minimum(k_, ellipsoid(q, (fx, fy - .004, .0120), (.0080, .0100, .0065)))
        rim = near & (np.abs(np.where(who == 0, t - .50, t - .33)) < .055); hole = np.hypot(x, (y - .050) * .8) - .0125; strap_ = np.maximum(np.abs(np.hypot(x * .92, z * 1.10 + .002) - .0275) - .0052, np.abs(y + .004) - .0125) - .001; tab = np.maximum(box2(x + .006, y + .004, .012, .009, .003), np.abs(z - .0300) - .0030)
        return [skin_, Shape(over * HAND, lambda k: paint(len(k), CHAR * .80, (rim[k], OR)), lambda k: np.maximum(line(np.abs(x[k]) - .0215 - .1 * (y[k] - .05), .0008) * (z[k] > .004) * ~near[k], line(hole[k], .0011) * (z[k] > 0)) * .9, GLOSS), Shape(k_ * HAND, OR, None, GLOSS), Shape(strap_ * HAND, CHAR * 1.15, lambda k: line(np.abs(y[k] + .004) - .0095, .0008) * .7, GLOSS), Shape(tab * HAND, OR, None, GLOSS)]
    return shapes
HIPS = Turned([(.79, .06), (.82, .118), (.86, .134), (.90, .131), (.95, .120), (.985, .117)], [(.79, .03), (.82, .076), (.86, .088), (.90, .088), (.95, .082), (.985, .080)], [(.79, -.03), (.82, -.088), (.86, -.106), (.90, -.104), (.95, -.088), (.985, -.083)], 2.2)
LEG = {s: curve([HP[s] + [0, .01, -.004], (HP[s] + KN[s]) / 2 + [s * .010, 0, .010], KN[s] + [0, 0, .002], (KN[s] + AN[s]) / 2 + [s * .003, 0, -.010], AN[s] + [0, .062, 0]], 9) for s in (1, -1)}
LEGF = [(.045, 172, .135, 78, .0135, .16), (.085, 178, .235, 92, .0110, .14), (.135, 182, .330, 112, .0085, .12), (.030, 150, .035, 70, .0085, -.10), (.49, 196, .435, 108, .0100, -.12), (.525, 200, .535, 112, .0110, .10), (.560, 198, .635, 108, .0095, .12), (.500, -40, .450, 42, .0080, -.10), (.545, -44, .590, 30, .0080, .12), (.50, 216, .485, 312, .0110, .12), (.545, 222, .570, 306, .0095, -.10),
  (.755, 168, .805, 74, .0085, .12), (.815, 20, .865, 118, .0100, .14), (.875, 176, .835, 84, .0090, -.12), (.895, -20, .935, 86, .0095, .12), (.955, 184, .910, 96, .0085, -.10), (.845, 322, .880, 226, .0095, .12), (.925, 212, .900, 308, .0090, .12), (.780, 214, .830, 290, .0080, .12), (.055, 210, .140, 280, .0110, .14), (.110, 205, .240, 262, .0090, .12)]
def pants(p):
    x, y, z = p.T; d = np.full(len(p), 9.); t = np.zeros(len(p)); ang = np.zeros(len(p)); who = np.ones(len(p)); pocket = np.full(len(p), 9.); flap = pocket.copy(); band = pocket.copy()
    for s in (1, -1):
        C = LEG[s]; e, u = chain(p, C, thick(len(C), .086, .0835, .0760, .0655, .0625, .0600, .0565, .0440)); an, r = round_(p, C, u, np.array([s * 1., 0, 0])); an = an * s; f = e < d; d = np.where(f, e, d); t = np.where(f, u, t); ang = np.where(f, an, ang); who = np.where(f, s, who)   # an: 0 outwards, +90 forwards
        b2 = box2(an * .068, (u - .40) * .72, .046, .055, .006); rr = r - np.interp(u, np.linspace(0, 1, 8), (.086, .0835, .0760, .0655, .0625, .0600, .0565, .0440))
        if s < 0: pocket = np.maximum(b2, np.abs(rr - .003) - .0080) - .002; flap = np.maximum(box2(an * .068, (u - .345) * .72, .050, .018, .004), np.abs(rr - .0090) - .0060) - .0015
        else:
            for c in (.27, .355): band = np.minimum(band, np.maximum(np.abs(rr + .0005) - .0050, np.abs((u - c) * .72) - .0085) - .001)
    fr = np.pi / 2; f = .8 * pleats(t, ang, .53, .070, 3.4, .9, -fr, 1.0, seed=.3) + 1.3 * pleats(t, ang, .90, .095, 4.4, .8, None, seed=.9)
    cr, cw = creases(t * .72, ang, .070, [(a0 * .72, a1, a2 * .72, a3, w, b) for a0, a1, a2, a3, w, b in LEGF]); d = melt(d - .0075 * f - .0058 * cr + .004, HIPS(p), .030); cuff = np.full(len(p), 9.); ca = np.zeros(len(p))
    for s in (1, -1): a2 = np.arctan2(x - AN[s][0], z - AN[s][2]); rib = .5 + .5 * np.cos(a2 * 30); r = np.hypot(x - AN[s][0], z - AN[s][2]); e = np.maximum(np.abs(r - .0440) - .0068 - .0014 * rib, np.abs(y - .156) - .018) - .002; ca = np.where(e < cuff, rib, ca); cuff = np.minimum(cuff, e)
    side = np.abs(ang) * .066; fly = (np.abs(x - .006) < .0011) & (z > 0) & (y > .84); slit = line(np.abs(x) - .070 - .55 * (.945 - y), .0012) * (z > .02) * (y > .875) * (y < .945); patch = box2((ang - fr) * .062, (t - .505) * .72, .046, .066, .014)
    return [Shape(d, lambda k: paint(len(k), SLATE, ((side[k] < .0045) & (t[k] > .03), OR), (patch[k] < 0, SLATE * .86)), lambda k: np.maximum.reduce([line(side[k] - .0058, .0009) * .8, fly[k] * .8, slit[k] * .9, line(patch[k], .0012) * .9]), lambda k: np.c_[np.zeros(len(k)), 1 - cw[k] * (y[k] < .925)]), Shape(pocket, SLATE * 1.06, lambda k: line(np.abs(ang[k] * .068), .0010) * .6), Shape(flap, SLATE * .80, lambda k: (np.hypot(ang[k] * .068, (t[k] - .355) * .72) < .0042) * .8), Shape(band, lambda k: paint(len(k), CHAR, (np.abs(ang[k] - .9) < .16, OR)), None, GLOSS), Shape(cuff, CHAR, lambda k: (ca[k] < .25) * .55)]
def belt(p):
    """Orange webbing with a dark buckle, and a round case for a ball on the hip."""
    x, y, z = p.T; a = np.arctan2(x, z); s = HIPS(p); d = np.maximum(np.abs(s - .0075) - .0045, np.abs(y - .950 - .02 * z) - .0135) - .0012; b = np.maximum(box2(x - .018, y - .952, .024, .019, .005), np.abs(z - .0935) - .0075); hole = box2(x - .018, y - .952, .0135, .0095, .003); loops = np.full(len(p), 9.)
    for c in (-.95, .95, 2.4, -2.4): loops = np.minimum(loops, np.maximum(np.maximum(np.abs(np.angle(np.exp(1j * (a - c)))) * .10 - .0065, np.abs(s - .0115) - .0042), np.abs(y - .950) - .0215) - .001)
    c = np.array([.118, .902, -.092]); n = unit(np.array([.72, .05, -.70])); q = p - c; h = q @ n; r = np.linalg.norm(q - h[:, None] * n, axis=1); cup = np.maximum(np.hypot(r, np.minimum(h - .004, 0) * 1.3) - .045, h - .004); ring_ = np.hypot(r - .0445, h - .004) - .0062; ball = sphere(p, c + n * .006, .0390); sd = q @ unit(np.cross([0, 1., 0], n)); tab = np.maximum(box2(sd, y - .944, .013, .030, .004), np.abs(h + .012) - .0100); grv = np.minimum(np.abs(q[:, 1]), np.abs(r - .0235) + 9 * (h < .0))
    return [Shape(d, OR, lambda k: line(np.abs(y[k] - .950 - .02 * z[k]) - .0092, .0008) * .6), Shape(loops, SLATE * .86), Shape(b, CHAR, lambda k: line(hole[k], .0012), GLOSS), Shape(cup, CHAR, None, GLOSS), Shape(ring_, GREY, None, GLOSS), Shape(ball, lambda k: (paint(len(k), (206, 40, 32), (r[k] < .0115, (255, 196, 74))), (r[k] < .0115)[:, None] * np.array([150, 80, 10.])), lambda k: (1 - step(.0012, .003, grv[k])) * .9, GLOSS), Shape(tab, OR)]
def strap(p):
    x, y, z = p.T; d = np.maximum(box2(x - .060 + .10 * (y - .945), y - .893, .0105, .050, .003), np.abs(z - .0975 - .04 * (.945 - y)) - .0030) - .0008; return [Shape(d, OR, lambda k: np.maximum(line(y[k] - .855, .0014), line(np.abs(x[k] - .060) - .0072, .0008) * .6))]
def pendant(p):
    """A splinter of ember glass on a cord."""
    m = fold(p); K = curve([(.056, 1.372, -.010), (.050, 1.345, .046), (.026, 1.296, .080), (.0, 1.262, .0935)], 8); cord, _ = chain(m, K, thick(len(K), .0019, .0019)); q = p - np.array([0, 1.240, .0985]); w = np.interp(q[:, 1], [-.026, -.004, .016, .020], [.0005, .0105, .0060, .003]); gem = np.maximum((np.abs(q[:, 0]) + 1.35 * np.abs(q[:, 2]) - w) * .6, np.abs(q[:, 1]) - .026); cap = np.maximum(np.hypot(q[:, 0], q[:, 2]) - .0062, np.abs(q[:, 1] - .0165) - .0045)
    return [Shape(cord, CHAR * .8), Shape(gem, lambda k: (paint(len(k), (255, 120, 30), (q[k, 0] > 0, (255, 176, 70))), np.tile(np.array([150, 54, 8.]), (len(k), 1))), None, GLOSS), Shape(cap, GREY, None, GLOSS)]
def shoe(s):
    yaw = .16 * s; ca, sa = np.cos(yaw), np.sin(yaw); o = np.array([AN[s][0], 0, AN[s][2]]); z0 = .93
    def shapes(p):
        w = (p - o) / z0; x, y, z = w[:, 0] * ca - w[:, 2] * sa, w[:, 1], w[:, 0] * sa + w[:, 2] * ca; x = x * s; c = np.clip((z + .060) / .225, 0, 1); q = np.c_[x, y, z]
        wide = np.interp(c, [0, .12, .35, .68, .88, 1], [.030, .038, .037, .0475, .0435, .026]); mid = np.interp(c, [0, .5, 1], [0, .003, -.007]); foot = np.hypot(np.maximum(np.maximum(-.030 - z, z - .132), 0), np.maximum(np.abs(x - mid) - wide + .030, 0)) - .030
        top_ = .034 + .012 * step(.10, .165, z) + .010 * step(-.01, -.065, z); wavy = .0022 * np.sin(z * 150) * (y < .014); sole = np.maximum(foot - .0075 - wavy, np.maximum(-y, y - top_)) - .0015
        toe = ellipsoid(np.c_[x - mid, y, z], (0, .036, .104), (.0450, .0430, .0560)); body = limb(q, [(0, .060, -.022), (0, .064, .028), (0, .046, .092)], (.0430, .0420, .0370), 5)[0]; leg = np.maximum(limb(q, [(0, .062, -.014), (0, .168, -.004)], (.0430, .0455), 4)[0], y - .152 - .22 * np.maximum(-z - .0, 0)); u = np.maximum(melt(melt(toe, body, .028), leg, .030), .022 - y)
        ty, tz = y - .134, z - .042; tong = np.maximum(box(np.c_[x, ty * .95 - tz * .30, tz * .95 + ty * .30], (0, 0, 0), (.0215, .046, .0055), .005), .02 - y); pad = np.hypot(np.hypot(x, z + .006) - .0425, y - .150 - .20 * np.maximum(-z, 0)) - .0090; lace = np.full(len(p), 9.)
        for i in range(5): ly = .079 + .0155 * i; lz = np.interp(ly, [.07, .10, .15], [.076, .0575, .047]); tw = .16 * (1 if i % 2 else -1); lace = np.minimum(lace, box(np.c_[x, y - ly - tw * x, z - lz + .9 * x * x / .04], (0, 0, 0), (.0250, .0032, .0085), .003))
        knot = np.minimum(limb(np.c_[np.abs(x), y, z], [(.002, .149, .060), (.016, .160, .066), (.022, .147, .064), (.004, .147, .062)], (.0040, .0042), 5)[0], limb(np.c_[np.abs(x), y, z], [(.002, .147, .062), (.012, .132, .073), (.016, .116, .076)], (.0034, .0032), 4)[0])
        fl = np.minimum(slash(z - .012, y, .078, .034, .0085, .55), slash(z + .016, y, .078, .030, .0055, .55)); cap = z > .100 - .9 * np.abs(x - mid)**2 / .045; heel = z < -.036 + .10 * (y - .06); eyes_ = np.minimum(np.abs(np.abs(x) - .0285), 9)
        def col(k): return paint(len(k), WHITE, (heel[k], CHAR), (fl[k] < 0, OR), (cap[k] & (y[k] < .082), CHAR), ((z[k] > .030) & (z[k] < .098) & (y[k] > .066) & (np.abs(x[k]) < .0275), CHAR * 1.2))
        def ln(k): return np.maximum.reduce([line(z[k] - .100 + .9 * np.abs(x[k] - mid[k])**2 / .045, .0011) * (y[k] < .084), line(z[k] + .036 - .10 * (y[k] - .06), .0011), line(fl[k], .0009) * .8, line(y[k] - .058, .0009) * (np.abs(z[k]) < .03) * .0])
        return [Shape(u * z0, col, ln), Shape(sole * z0, lambda k: paint(len(k), WHITE, (np.abs(y[k] - .0225) < .0042, OR), (y[k] < .0095, CHAR)), lambda k: np.maximum(line(y[k] - top_[k] + .0055, .0008) * .7, (np.abs((z[k] * 46) % 1 - .5) < .10) * ((y[k] > .010) & (y[k] < .017)) * .6)), Shape(tong * z0, OR), Shape(pad * z0, CHAR), Shape(lace * z0, WHITE), Shape(knot * z0, WHITE)]
    return shapes

def parts():
    b = lambda *a: tuple(out(a)); P = []; side = ((1, 'L'), (-1, 'R')); N = {1: 'L', -1: 'R'}
    def nape(p): k = step(1.35, 1.44, p[:, 1]); return dict(head=k, neck=(1 - k) * step(1.26, 1.34, p[:, 1]), chest=1 - step(1.26, 1.34, p[:, 1]))
    P.append(cel('head', head, b(-.95, -1.7, -1.), b(.95, 1.05, 1.), .0048, 8000, nape, even=even, ink=face_ink, clear=True, detail=1.8))
    for s, n in side: x = sorted((s * .05, s * .55)); P.append(cel('brow' + n, brow(s), b(x[0], .0, .35), b(x[1], .24, .85), .0017, 700, 'brow' + n, even=even, ink=0, clear=True))
    q = cel('hair', locks, b(-1.6, -1.3, -1.8), b(1.7, 1.8, 1.15), .01, 99999, hair_w, clear=True, detail=1.3); q.mesh = lambda: HA.mesh(out); q.whole = True; P.append(q)
    P.append(cel('scalp', scalp, b(-.9, -.9, -1.), b(.9, 1.1, .9), .0060, 1800, 'head', ink=0, clear=True, detail=.5))
    P.append(cel('tee', tee, (-.2, .90, -.14), (.2, 1.40, .14), .0055, 3500, trunk_w)); P.append(cel('jacket', jacket, (-.24, .94, -.18), (.24, 1.40, .18), .0042, 13000, jacket_w, detail=1.15)); P.append(cel('hood', hood, (-.20, 1.15, -.20), (.20, 1.47, .15), .0032, 9500, lambda p: (lambda f: dict(chest=1 - f, flapL=f * (p[:, 0] > 0), flapR=f * (p[:, 0] <= 0)))(.5 * step(1.30, 1.18, p[:, 1]))))
    P.append(cel('pendant', pendant, (-.08, 1.20, -.02), (.08, 1.39, .13), .0024, 1200, 'chest', ink=.6, detail=1.2))
    for s, n in side:
        q = [SH[s], EL[s], WR[s]]; lo, hi = np.min(q, 0) - .09, np.max(q, 0) + .09; P.append(cel('sleeve' + n, sleeve(s), tuple(lo), tuple(hi), .0048, 7000, arm_w(s))); P.append(cel('hand' + n, hand(s), tuple(WR[s] - .20), tuple(WR[s] + .20), .0030, 6500, hand_w(s), ink=.8, detail=1.1))
        P.append(cel('shoe' + n, shoe(s), (AN[s][0] - .09, -.01, -.10), (AN[s][0] + .09, .20, .19), .0032, 8500, 'foot' + n, detail=1.4))
    P.append(cel('forearm', forearm, tuple(np.minimum(EL[1], WR[1]) - .06), tuple(np.maximum(EL[1], WR[1]) + .06), .0034, 2600, arm_w(1)))
    P.append(cel('pants', pants, (-.22, .11, -.13), (.22, 1.0, .13), .0052, 15000, leg_w)); P.append(cel('belt', belt, (-.16, .84, -.12), (.22, .98, .12), .0034, 5500, 'body')); P.append(cel('strap', strap, (.02, .82, .08), (.10, .96, .12), .0024, 500, 'strap'))
    return P
def drawn(): return drawn_face(F, EYES, MOUTH, out, (), even)
if __name__ == '__main__': bake(parts, BONES, 1.75, 62000, drawn)
