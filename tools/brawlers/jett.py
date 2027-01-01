"""
Jett Marlow: Embral's brawler. Black hair that burns out into orange at the tips, amber eyes and a plaster on one cheek; a
white bomber jacket worn open, one sleeve pushed up, joggers, high trainers, a fingerless glove on the throwing hand.
"""
from person import *
from cloth import sew
from functools import cache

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
def glow(q, c, r, k=2): return np.exp(-(((q - np.asarray(c, float)) / np.asarray(r, float))**2).sum(1)**(k / 2))
RED, DEEP = np.array([246, 128, 104.]), np.array([214, 132, 104.])
def flesh(n, p):
    """Skin is never one colour."""
    return np.tile(SKIN, (n, 1)) * (1 + .014 * speck(p, 30, 3) + .010 * speck(p, 90, 5))[:, None]
def skin(q):
    x, y, z = q.T; m = np.abs(x); f = fold(q); front = step(.05, .25, z); ny, nz = F.nose; c = flesh(len(q), q * S); t = lambda col, k: lerp(c, col, np.clip(k, 0, 1))
    # blood near the surface: cheeks, the tip of the nose, ears, chin; a little shade at the temples, beside the nose, under the cheek bones and the lip
    c = t(RED, .34 * glow(f, (.43, -.40, .46), (.17, .085, .3))); c = t(RED, .26 * glow(q, (0, ny + .01, nz), (.075, .055, .12))); c = t(RED, .14 * glow(q, (0, -.80, .5), (.16, .07, .3))); c = t(RED, .30 * step(.66, .74, m) * (np.abs(y + .18) < .26) * (z < .15)); c = t(DEEP, .30 * glow(f, (.60, .10, .30), (.16, .30, .30))); c = t(DEEP, .26 * glow(f, (.50, -.58, .32), (.16, .10, .3))); c = t(DEEP, .40 * glow(f, (.085, ny + .20, .62), (.030, .16, .1))); c = t(DEEP, .34 * glow(q, (0, -.685, .55), (.085, .022, .2)))
    c = t(DEEP * .92, .30 * glow(f, (.30, .035, .55), (.19, .045, .3)))   # the hollow over the eye
    # the nose: light down its ridge, its shaded side and underside, two nostrils
    c = t((255, 226, 200), .55 * glow(q, (-.012, ny + .17, nz - .03), (.022, .15, .1))); c = t((255, 236, 218), .80 * glow(q, (-.018, ny + .030, nz), (.022, .026, .06))); side = poly(x, y - ny, [(.016, .17), (.052, .045), (.070, -.022), (.022, -.030), (.020, .06)]); c = t((220, 128, 102), .62 * inside(side, .018) * front); under = poly(x, y - ny, [(-.055, -.030), (.055, -.030), (.030, -.060), (-.030, -.060)]); c = t((206, 112, 90), .60 * inside(under, .010) * front)
    c = t((136, 54, 48), .75 * np.maximum(glow(q, (.030, ny - .040, nz - .05), (.016, .0075, .08)), glow(q, (-.030, ny - .040, nz - .05), (.014, .0070, .08))))
    # lips: hardly more than a warmth, a light on the lower one
    c = t((226, 118, 102), .34 * glow(q, (0, -.612, .56), (.115, .030, .3), 3)); c = t((255, 214, 196), .42 * glow(q, (-.015, -.640, .56), (.050, .010, .3)))
    # a few freckles over the nose
    r = np.random.default_rng(11)
    for _ in range(26):
        a, b, w = r.normal(0, .20), ny + .115 + r.normal(0, .045) - .20 * 0, r.uniform(.0045, .0085)
        if .05 < abs(a) < .46: c = t((208, 124, 92), r.uniform(.30, .60) * (1 - step(w * .6, w * 1.3, np.hypot(x - a, y - b + .25 * abs(a)))) * front)
    u, v = x + .445, y + .430; u, v = u * np.cos(.42) + v * np.sin(.42), v * np.cos(.42) - u * np.sin(.42); pl = box2(u, v, .098, .034, .026); pad = np.abs(u) - .036                                   # the plaster
    c = t((206, 128, 104), .55 * (1 - step(.0, .022, pl)) * front); c = t(np.array([240, 214, 184.]) * (1 + .03 * speck(q, 90))[:, None], inside(pl, .003) * front); return t((206, 172, 140), inside(pl, .004) * front * np.maximum(line(pad, .0035), ((np.hypot((u * 40) % 1 - .5, (v * 40) % 1 - .5) < .22) & (np.abs(u) > .046)) * .8))
LIGHT = unit(np.array([-.20, .86, .50]))
def cast(p, what, reach):
    """Where `what` (a distance) throws its shadow."""
    return 1 - step(-.0008, .0034, np.min([what(p + LIGHT * r) for r in reach], 0))
def head(p):
    q = loc(p); d = F.skin(q); ear = F.ears(q); neck = limb(p, [(0, 1.29, -.030), (0, 1.38, -.022), (0, 1.47, -.006)], (.060, .0485, .0490), 5)[0]
    def face(k): return np.c_[np.full(len(k), .35), 1 - cast(p[k], lambda z: HA.at(loc(z))[0] * S + .0016, np.linspace(.006, .050, 12)) * (q[k, 2] > .1)]
    def throat(k): return np.c_[np.full(len(k), .35), 1 - cast(p[k], lambda z: F.skin(loc(z)) * S + .003, np.linspace(.015, .085, 8))]
    def bare(k):
        m = fold(p[k]); cord = limb(m, [(.058, 1.475, -.030), (.040, 1.405, .006), (.014, 1.345, .020)], (.004, .004, .003), 5)[0]; c = flesh(len(k), p[k]); c = lerp(c, DEEP, .55 * np.exp(-np.clip(cord, 0, 1) / .006) * (p[k, 2] > -.01)); return lerp(c, DEEP, .35 * np.exp(-(np.hypot(p[k, 0], (p[k, 1] - 1.372) * .8) / .016)**2))
    def ear_(k): e = F.ears(q[k]); u = fold(q[k]) - [.70, -.17, -.10]; c = flesh(len(k), p[k]); c = lerp(c, RED, .12); return lerp(c, (206, 120, 98), .5 * step(-.006, -.026, -np.abs(np.hypot(u[:, 1] / .135, (u[:, 2] + .02) / .070) - 1) * .07 + .012 - .03) * (np.abs(u[:, 1]) < .15))
    return [Shape(d * S, lambda k: skin(q[k]), None, face), Shape(ear * S, ear_, None, lambda k: np.c_[np.full(len(k), .35), 1 - .3 * step(-.030, -.020, -np.abs(F.ears(q[k])) - .012)]), Shape(neck, bare, None, throat)]
def even(p, n):
    """The face is lit as one smooth shape."""
    q = loc(p); e = unit(np.c_[q[:, 0] * .95, (q[:, 1] + .12) * .62, q[:, 2] + .15]); own = np.maximum(glow(q, (0, F.nose[0] + .05, F.nose[1]), (.11, .16, .2)), .6 * glow(q, (0, -.62, .55), (.18, .10, .2))); k = (step(.05, .35, q[:, 2]) * step(-.94, -.80, q[:, 1]) * (1 - .55 * own))[:, None]; return unit(n * (1 - k) + e * k)
def face_ink(p):
    """The face's outline: at the nose only along its ridge, so it is one stroke and not a box; light under the lip."""
    q = loc(p); nose = np.exp(-(np.linalg.norm((q - [0, F.nose[0] + .13, F.nose[1] - .06]) * [1.6, .8, 1], axis=1) / .22)**6); lip = np.exp(-(np.linalg.norm(q - [0, -.64, .52], axis=1) / .22)**4); return 1 - nose - lip * .9
BROW = [(.082, .052), (.096, .112), (.300, .196), (.520, .176), (.310, .140)]
def brow(side):
    def shapes(p):
        q = loc(p); d = F.skin(q) * S; w = poly(q[:, 0] * side, q[:, 1], BROWS); hair_ = speck(np.c_[(q[:, 0] * side * .9 + q[:, 1] * 1.5) * 1., q[:, 0] * side * .1, 0 * d], 85)   # (its edge is made of hairs)
        return [Shape(np.maximum.reduce([np.abs(d - .0026) - .0014, (w + .0045 * hair_) * S, -q[:, 2] * S]), lambda k: BLACK * (.66 + .22 * hair_[k])[:, None])]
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
def strays(n=20, seed=4):
    """Single strands that have come loose: each runs with a lock for a while, then goes its own way."""
    r = np.random.default_rng(seed); o = []
    for i in r.permutation(len(LOCKS))[:n]:
        b, w, tip, pts = LOCKS[i]; c = curve(pts, 6); d = unit(c[-1] - c[-5]); s = unit(np.cross(d, c[-1] - [0, .05, -.12])); a = r.uniform(.35, .55); g = r.choice((-1, 1)); L = lambda t: np.array([np.interp(t, np.linspace(0, 1, len(c)), c[:, k]) for k in range(3)]); up = unit(L(.7) - [0, .05, -.12]); e = r.uniform(.05, .16)
        o.append((b, r.uniform(.026, .046), tip, [tuple(L(a) + up * .02 + s * g * w * .35), tuple(L((a + .9) / 2) + up * .05 + s * g * w * .75), tuple(L(.9) + up * .05 + s * g * (w * .8 + e * .4)), tuple(c[-1] + d * e * .6 + s * g * e + up * .04)]))
    return o
LOCKS += strays()
HA = Hair([l[3] for l in LOCKS], [l[1] for l in LOCKS], profs=[(.25, .8, 1., .85, .5, .05) if l[1] < .05 else (.10, .68, 1., .90, .55, .03) if l[0] == 'hairT' else (.55, .92, 1., .90, .62, .03) for l in LOCKS]); TIPS, WIDE = np.array([l[2] for l in LOCKS]), np.array([l[1] for l in LOCKS])
def locks(p):
    q = loc(p); d, t, a, i, h = HA.at(q)
    def grain(k, fine, k2=0): w = WIDE[i[k]] * S; return speck(np.c_[(a[k] + .10 * np.sin(t[k] * 5 + i[k])) * w * fine, t[k] * 1.5 + i[k] * 7.3, i[k] * 3.1], 1, k2)   # strands: thin across the lock, long along it
    def col(k):
        r = rnd(i[k], 1); T, tip = t[k], TIPS[i[k]]; g1, g2, g3 = grain(k, 190), grain(k, 480, 1), grain(k, 1150, 2); c = np.tile(BLACK * 1.06, (len(k), 1)); c = lerp(c, BLACK * 1.55 + [8, 6, 22], np.clip(.18 + .55 * g1 + .35 * g2, 0, 1) * .55)
        # each strand burns out at its own height: embers, orange, then gold
        u = T + .085 * g1 + .075 * g2 + .045 * g3; e = 1 - .50 * tip + .10 * r; on = tip > .05; c = lerp(c, (126, 26, 30), step(e - .07, e + .01, u) * on); c = lerp(c, (214, 62, 22), step(e - .005, e + .06, u) * on); c = lerp(c, OR * [1, 1.08, 1], step(e + .045, e + .15, u) * on); c = lerp(c, (255, 192, 84), step(e + .18, e + .40, u) * on * .9)
        return np.clip(c * (1 + .13 * g2 + .11 * g3)[:, None] * (.80 + .20 * step(.0, .35, T))[:, None], 0, 255)
    def strands_(k): w = .11 + .10 * t[k]; return np.maximum((1 - step(w * .4, w, np.abs(grain(k, 150, 4)))) * .55 * step(-.35, .25, grain(k, 60, 5)), (1 - step(.10, .30, np.abs(grain(k, 420, 6)))) * .26) * step(.97, .80, t[k]) * step(.02, .2, t[k])
    def surf(k): return np.c_[np.clip(.70 + .055 * grain(k, 300, 3) + .045 * grain(k, 800, 7), .56, .82), 1 - np.maximum(1 - step(-.70, -.20, h[k]), .8 * (1 - step(.0, .10, t[k])))]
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
@cache
def garment(name):
    """The clothes as they fall (tools/brawlers/cloth.py), each worked out once."""
    y_ = lambda p: p[:, 1]; bell = lambda v, m, w: np.exp(-((v - m) / w)**2)
    if name == 'tee': return sew(TEE, lambda p: TEE(p) + .011, (-.17, .88, -.12), (.17, 1.40, .12), long=lambda p: .025 + .10 * bell(y_(p), .975, .045), wide=.055, hold=lambda p: (y_(p) > 1.325) | (y_(p) < .925), stiff=.16, span=2.6, seed=2)
    if name == 'jacket':
        front = lambda p: (p[:, 2] > 0) * (1 - step(.075, .115, np.abs(p[:, 0])))
        return sew(COAT, lambda p: COAT(p) + .022, (-.22, .95, -.16), (.22, 1.42, .16), long=lambda p: (.042 + .150 * bell(y_(p), 1.085, .052) + .045 * bell(y_(p), 1.22, .05)) * (1 - .75 * front(p)), wide=lambda p: .055 * (1 - .8 * front(p)) * (1 - .9 * step(.120, .150, np.abs(p[:, 0])) * step(1.09, 1.13, y_(p))), hold=lambda p: (y_(p) > 1.322) | (y_(p) < 1.020), stiff=.20, span=2.6, seed=5)
    if name == 'pants':
        def legs(p, rad): return np.minimum(*[chain(p, LEG[s], thick(len(LEG[s]), *rad))[0] for s in (1, -1)])
        def straps(p): u = chain(p, LEG[1], thick(len(LEG[1]), .08, .08))[1]; return (p[:, 0] > .012) * np.maximum(bell(u, .27, .016), bell(u, .355, .016))
        return sew(lambda p: melt(legs(p, LEGR) + .0035 * straps(p), HIPS(p), .030), lambda p: np.minimum(legs(p, (.070, .066, .057, .049, .046, .045, .041, .035)), HIPS(p) + .010), (-.22, .10, -.14), (.22, 1.0, .14), long=lambda p: .016 + .075 * bell(y_(p), .245, .075) + .050 * bell(y_(p), .50, .060) + .022 * bell(y_(p), .80, .045), wide=.030,
            hold=lambda p: (y_(p) > .930) | (y_(p) < .172) | (straps(p) > .80), stiff=.30, seed=3)
    s = 1 if name == 'sleeveL' else -1; C, R, a, end = ARM[s]; g = unit(end - a); u = lambda p: (p - a) @ g / np.linalg.norm(end - a); el = .53 if s < 0 else .74
    return sew(lambda p: chain(p, C, thick(len(C), *R))[0], lambda p: chain(p, C, thick(len(C), .046, .044, .038, .036, .033, .029))[0], C.min(0) - .08, C.max(0) + .08, axis=g, long=(lambda p: .020 + .085 * bell(u(p), el, .09) + .100 * bell(u(p), .88, .08) + .03 * bell(u(p), .18, .08)) if s < 0 else (lambda p: .025 + .060 * bell(u(p), .50, .12) + .150 * bell(u(p), .86, .11)), wide=.045, hold=lambda p: (u(p) < .045) | (u(p) > .965), stiff=.20, span=2.6, seed=7 + s)
def tee(p):
    g = garment('tee'); x, y, z = p.T; d = np.maximum(g(p), y - 1.372 + .50 * np.maximum(z, 0)); neck_ = np.hypot(np.hypot(x, (z + .020) * .95) - .0665, y - 1.356 + .34 * (z + .02)) - .0080
    if PLAIN[0]: return [Shape(d, BLACK), Shape(neck_, BLACK)]
    x, y, z = g.rest(p).T; a = np.arctan2(x, z); u = y - 1.150 - .52 * x; worn_ = .5 + .5 * speck(p, 260, 3)   # (the print has cracked a little in the wash)
    def col(k):
        X, U = x[k], u[k]; e = .0012 * np.sin(X * 90); c = paint(len(k), BLACK * .92, (1 - step(.0205, .0215, np.abs(U + e)), OR), (1 - step(.0040, .0050, np.abs(U - .0335 + e * .6)), WHITE), (1 - step(.0068, .0078, np.abs(U + .0365 + e * .8)), (206, 44, 30)))
        pr = (np.abs(U) < .045) * (worn_[k] < .10) * .55; return aged(lerp(c, BLACK, pr), p[k])
    return [Shape(d, col, None, lambda k: woven(JERSEY, 1 - .75 * (1 - g.open(p[k])), len(k))), Shape(neck_, lambda k: aged(np.tile(BLACK * 1.35, (len(k), 1)), p[k]), lambda k: (np.abs((a[k] * 17) % 1 - .5) < .14) * .45, woven(JERSEY))]
def gap_(y): return .060 + .030 * step(1.22, 1.0, y) + .010 * step(1.28, 1.36, y)
COAT = Turned([(.975, .134), (1.010, .140), (1.030, .162), (1.07, .172), (1.14, .163), (1.22, .157), (1.275, .156), (1.320, .150), (1.35, .118), (1.392, .070)], [(.975, .094), (1.010, .099), (1.030, .118), (1.07, .127), (1.14, .120), (1.22, .112), (1.28, .097), (1.33, .074), (1.392, .046)], [(.975, -.092), (1.010, -.098), (1.030, -.122), (1.07, -.131), (1.14, -.121), (1.22, -.117), (1.28, -.112), (1.33, -.098), (1.392, -.074)], 2.25)
def slash(x, y, c, h, w, lean=.42): return np.maximum(np.abs(y - c) - h, np.abs(x - lean * (y - c)) - w * (1 - .55 * (y - c) / h))
COATF = [(.105, 82, .185, 34, .0120), (.140, 88, .245, 50, .0100), (.172, 92, .290, 66, .0080), (.300, 22, .262, 40, .0075), (.305, 52, .258, 62, .0085), (.302, 84, .250, 80, .0075), (.100, 104, .150, 160, .0115), (.140, 100, .215, 148, .0100), (.180, 98, .275, 128, .0080), (.303, 118, .255, 124, .0085), (.303, 150, .262, 144, .0080)]
def jacket(p):
    """A short jacket, worn open: white outside, orange inside, dark over the shoulders, a dark ribbed hem."""
    G = garment('jacket'); x, y, z = p.T; a = np.arctan2(x, z); hem = y < 1.014; rib = .5 + .5 * np.cos(a * 64); s = G(p) - .0018 * rib * hem; gape = np.where(z > -.02, gap_(y) - np.abs(x), -9.); d = np.maximum(np.abs(s) - .0050, np.maximum(gape, y - 1.368 + .30 * np.maximum(z, 0)))
    if PLAIN[0]: return [Shape(d, WHITE)]
    outer = s > .001; flat = G.rest(p); fx, fy, fz = flat.T; m = np.abs(fx); fa = np.arctan2(fx, fz); yk = fy - 1.232 - .050 * step(.16, .05, m) * (fz > 0) + .055 * step(.13, .0, m) * (fz < 0); side = np.abs(np.abs(fa) - 1.62) * .165
    mf = (np.abs(fa) - .96) * .150; pu, pv = mf * .94 + (fy - 1.085) * .34, (fy - 1.085) * .94 - mf * .34; pock = box2(pu, pv, .0060, .038, .003) + 9 * (fz < .0); logo = np.minimum.reduce([slash(fx + .046, fy, 1.095, .030, .013), slash(fx, fy, 1.110, .045, .015), slash(fx - .048, fy, 1.125, .060, .017)]) + 9 * (fz > -.02); teeth = (gape > -.0060) & (y > 1.01)
    grime = .5 * step(1.075, 1.016, fy) * (.6 + .4 * speck(p, 26, 6)) + .35 * (1 - step(.004, .022, np.abs(pock))) * (.5 + .5 * speck(p, 40, 8))
    def col(k):
        o = outer[k] | (gape[k] > -.006); w = lerp(np.tile(WHITE, (len(k), 1)), (206, 198, 196), np.clip(grime[k], 0, 1) * .5); c = paint(len(k), OR, (o, w), (o * step(-.0006, .0006, yk[k]), CHAR), (o * (1 - step(.0036, .0046, np.abs(yk[k]))), OR), (o * inside(logo[k], .0006), OR), (o * inside(pock[k], .0005), CHAR), (o & (gape[k] > -.0165), CHAR), (o & hem[k], CHAR), (o & (np.abs(y[k] - .993) < .0065), OR), (o & teeth[k], GREY)); return aged(c, p[k], .8)
    def ln(k):
        o = outer[k] | (gape[k] > -.006); cut_ = ~hem[k]; return np.where(o, np.maximum.reduce([line(yk[k] - .0058, .0007) * cut_ * .8, stitches(m[k] + 9 * (np.abs(fz[k]) < .05), yk[k] - .0095) * cut_ * .55, stitches(m[k], yk[k] + .0080) * cut_ * .40, line(pock[k], .0010), stitches(pv[k], np.abs(pu[k]) - .0105) * (np.abs(pv[k]) < .042) * (fz[k] > 0) * .45, hem[k] * (rib[k] < .25) * .55, line(y[k] - 1.014, .0016), line(side[k], .0007) * cut_ * (yk[k] < 0) * .55, stitches(fy[k], side[k] - .0040) * cut_ * (yk[k] < 0) * .40, line(gape[k] + .0168, .0010) * cut_, stitches(fy[k], gape[k] + .0205) * cut_ * .40, teeth[k] * (np.abs((y[k] * 210) % 1 - .5) < .22) * .9, stitches(fy[k], logo[k] + .0022) * .45]), line(side[k], .0010) * .4)
    def surf(k): o = outer[k] | (gape[k] > -.01); return np.c_[np.where(teeth[k], 1., 0.), np.where(o, 1 - .80 * (1 - G.open(p[k])) * ~hem[k], .12), np.where(teeth[k], 1., np.where(hem[k], JERSEY, NYLON))]
    return [Shape(d, col, ln, surf)]
def hood(p):
    """The hood lying on the shoulders, open upwards, its edge running down to the zip; two cords."""
    m = fold(p); x, y, z = m.T; bag = ellipsoid(p, (0, 1.372, -.108), (.118, .058, .074)); C = curve([(.0, 1.392, -.130), (.066, 1.398, -.100), (.104, 1.388, -.030), (.096, 1.366, .034), (.064, 1.322, .084), (.058, 1.285, .104)], 9); h, t = chain(m, C, thick(len(C), .034, .034, .030, .026, .020, .0125)); h = melt(h, bag, .030); a = np.arctan2(p[:, 0], p[:, 2] + .03); h = h - .0045 * pleats(t, a, .42, .24, 4.5, .9, None, seed=1.2)
    mouth = melt(ellipsoid(p, (0, 1.428, -.070), (.088, .050, .066)), limb(m, [(.060, 1.420, -.040), (.066, 1.400, .024), (.040, 1.350, .066)], (.036, .030, .020), 5)[0], .03); hole = cut(h, mouth, .010); seam = np.minimum(np.abs(x), 9); inn = mouth < .005
    K = curve([(.066, 1.330, .102), (.070, 1.290, .121), (.068, 1.250, .131), (.071, 1.205, .137)], 7); cord, ct = chain(m, K, thick(len(K), .0034, .0034)); tip = limb(m, [(.071, 1.207, .137), (.0725, 1.180, .138)], (.0048, .0044), 3)[0]
    return [Shape(hole, lambda k: aged(paint(len(k), WHITE, (np.maximum(1 - step(.0040, .0056, mouth[k]), (z[k] > -.03) * (1 - step(.0, .004, x[k] - np.interp(y[k], [1.28, 1.32, 1.36, 1.40], [.040, .050, .062, .070])))), OR)), p[k], .9), lambda k: np.maximum(line(seam[k], .0009) * ~inn[k] * (z[k] < -.02), 0 * t[k]), lambda k: np.c_[np.zeros(len(k)), np.where(inn[k], .25, 1.), np.full(len(k), FLEECE)]), Shape(cord, lambda k: OR * (.86 + .14 * np.sin(ct[k] * 260))[:, None], None, woven(JERSEY)), Shape(tip, GREY, None, GLOSS)]
def round_(p, C, t, side):
    """The angle round a limb, 0 towards `side`, and how far out."""
    i = np.clip((t * (len(C) - 1)).astype(int), 0, len(C) - 2); T = unit(C[i + 1] - C[i]); w = p - C[i]; w = w - (w * T).sum(1, keepdims=True) * T; u = unit(side - (T @ side)[:, None] * T); return np.arctan2((w * np.cross(T, u)).sum(1), (w * u).sum(1)), np.linalg.norm(w, axis=1)
def arm_line(s):
    a, b = SH[s], EL[s]; g = unit(WR[s] - b); end = WR[s] - .030 * g if s < 0 else b + .085 * g; return curve([a + [-s * .016, -.010, 0], (a + b) / 2 + [s * .004, .004, -.004], b, (b + end) / 2, end], 9), ((.0610, .0625, .0585, .0570, .0555, .0410) if s < 0 else (.0610, .0625, .0600, .0600, .0560, .0460)), a, end
ARM = {s: arm_line(s) for s in (1, -1)}
def sleeve(s):
    C, R, a0, end = ARM[s]; g = unit(WR[s] - EL[s]); w, ce = (.0315, -.006) if s < 0 else (.0425, .004); ax = np.cross(g, [0, 0, 1.]); ax = unit(ax); ay = np.cross(ax, g)
    def shapes(p):
        G = garment('sleeveL' if s > 0 else 'sleeveR'); d = G(p); q = (p - end) @ g; v = p - end - q[:, None] * g; rr = np.linalg.norm(v, axis=1); ca = np.arctan2(v @ ax, v @ ay); rib = .5 + .5 * np.cos(ca * 26); cuff = np.maximum(np.abs(rr - w) - .0070 - .0014 * rib, np.abs(q - ce) - .019) - .002
        if PLAIN[0]: return [Shape(d, CHAR), Shape(cuff, CHAR)]
        flat = G.rest(p); _, t = chain(flat, C, thick(len(C), *R)); an, _ = round_(flat, C, t, np.array([0, 0, 1.])); L = np.linalg.norm(end - a0) * t; off = np.angle(np.exp(1j * (an + s * 1.35))) * .060; ost = np.abs(off); under = np.abs(np.angle(np.exp(1j * (an - s * 1.75)))) * .058
        def col(k): return aged(paint(len(k), CHAR, ((1 - step(.0100, .0110, ost[k])) * (t[k] > .05), OR), ((1 - step(.0026, .0034, np.abs(ost[k] - .0170))) * (t[k] > .05), WHITE)), p[k])
        def ln(k): return np.maximum.reduce([line(ost[k] - .0108, .0006) * .55, stitches(L[k], ost[k] - .0225) * .5, line(under[k], .0007) * .6, stitches(L[k], under[k] - .0042) * .4]) * (t[k] > .05)
        return [Shape(d, col, ln, lambda k: woven(NYLON, 1 - .80 * (1 - G.open(p[k])), len(k))), Shape(cuff, lambda k: aged(paint(len(k), CHAR * .86, (np.abs(q[k] - ce) < .0055, OR)), p[k]), lambda k: (rib[k] < .25) * .55, woven(JERSEY))]
    return shapes
def forearm(p):
    """The bare left forearm, with a brawler's band on it."""
    s = 1; a, b = EL[s], WR[s]; g = unit(b - a); d, t = limb(p, [a + .066 * g, (a + b) / 2, b + .012 * g], (.0310, .0340, .0250), 7); q = (p - b) @ g; back = HM[s][:, 2]; th = HM[s][:, 0]; w = p - b - q[:, None] * g; X, Z = w @ th, w @ back; r = np.hypot(X, Z * 1.06); band = np.maximum(np.abs(r - .0305) - .0040, np.abs(q + .032) - .0150) - .0015
    face_ = np.maximum(box2(X, q + .032, .0200, .0215, .006), np.abs(Z - .0335) - .0055) - .001; scr = np.maximum(box2(X, q + .032, .0145, .0155, .004), np.abs(Z - .0395) - .0022); mark = np.minimum.reduce([slash(X + .006, q + .032, 0, .005, .0020), slash(X, q + .032, 0, .008, .0024), slash(X - .007, q + .032, 0, .011, .0026)])
    return [Shape(d, lambda k: lerp(flesh(len(k), p[k]), RED, .16 * (1 - step(.0, .02, np.abs(q[k] + .032) - .018))), None, SKIN_), Shape(band, CHAR * .9, lambda k: line(np.abs(q[k] + .032) - .0105, .0010) * .7, woven(LEATHER, kind=1.)), Shape(face_, GREY, None, GLOSS), Shape(scr, lambda k: (paint(len(k), (40, 26, 34), (mark[k] < 0, (255, 150, 40))), (mark[k] < 0)[:, None] * np.array([210, 110, 20.])), None, GLOSS)]
NAILS = []
for n_, b_ in (('thumb', (.75, .0, .66)), ('index', (0, 0, 1.)), ('middle', (0, 0, 1.)), ('ring', (0, 0, 1.)), ('little', (0, 0, 1.))): L_ = LINES[n_]; a_ = unit(L_[3] - L_[2]); z_ = np.array(b_); z_ = unit(z_ - (z_ @ a_) * a_); NAILS.append((L_[2], np.linalg.norm(L_[3] - L_[2]), a_, np.cross(a_, z_), z_, dict(thumb=.0105, index=.0078, middle=.0081, ring=.0077, little=.0068)[n_]))
def hand(s):
    def shapes(p):
        q = (p - WR[s]) @ HM[s] / HAND; pal, d, who, t = fingers(q); wrist = limb(q, [(0, -.045, -.002), (0, .010, -.002)], (.0240, .0235), 3)[0]; bare = melt(melt(pal, d, .0055), wrist, .010); x, y, z = q.T; near = d < pal + .004; over = np.maximum(bare - .0036, np.where(near, np.where(who == 0, t - .50, t - .33), -1) * .07) if s < 0 else None; k_ = np.full(len(q), 9.)
        if s < 0:
            for i, (n, fx, fy, l, r) in enumerate(FINGERS): k_ = np.minimum(k_, np.maximum(ellipsoid(q, (fx, fy - .004, .0120), (.0075, .0095, .0060)), -9.))
            strap_ = np.maximum(np.abs(np.hypot(x * .92, z * 1.10 + .002) - .0275) - .0052, np.abs(y + .004) - .0125) - .001; tab = np.maximum(box2(x + .006, y + .004, .012, .009, .003), np.abs(z - .0300) - .0030)
        if PLAIN[0]: return [Shape(e * HAND, SKIN) for e in ((bare,) if s > 0 else (bare, over, k_, strap_, tab))]
        D = np.stack([limb(q, LINES[n], (r * 1.06, r * .98, r * .96, r * .74), 5)[0] for n, r in (('thumb', .0125),) + tuple((f[0], f[4]) for f in FINGERS)], 1); D = np.sort(D, 1); seam = near * (1 - step(.0006, .0030, D[:, 1] - D[:, 0])) * (t > .06); nail = np.full(len(q), 9.); lunula = np.zeros(len(q))
        for o, l, a, w, b, r in NAILS: v = q - o; u = v @ a; c = v @ w; h = v @ b; e = np.where(h > r * .20, np.hypot(np.maximum(np.abs(c) - r * .18, 0), np.maximum(np.abs(u - l * .72) - l * .22, 0)) - r * .50, 9.); nail = np.minimum(nail, e)
        joint = near * np.maximum(line(t - .46, .010), line(t - .76, .009)); palmside = z < -.002
        def col(k):
            c = flesh(len(k), p[k]); red = near[k] * (.34 * np.exp(-((t[k] - .46) / .06)**2) + .26 * np.exp(-((t[k] - .76) / .05)**2) + .40 * step(.84, 1., t[k])) + .30 * np.exp(-((y[k] - .088) / .010)**2) * (z[k] > 0) + .20 * palmside[k]; c = lerp(c, RED, np.clip(red, 0, .5)); c = lerp(c, DEEP, .5 * seam[k])
            return lerp(lerp(c, (196, 108, 88), (1 - step(.0, .0014, nail[k])) * .7), (255, 220, 204), inside(nail[k], .0003))
        skin_ = Shape(bare * HAND, col, lambda k: np.maximum(joint[k] * np.where(palmside[k], .50, .20), seam[k] * .45), lambda k: np.c_[np.where(nail[k] < 0, 1., .35), 1 - .6 * seam[k]])
        if s > 0: return [skin_]
        edge = np.where(who == 0, t - .50, t - .33); rim = near * (1 - step(.050, .060, np.abs(edge))); hole = np.hypot(x, (y - .050) * .8) - .0125
        return [skin_, Shape(over * HAND, lambda k: aged(paint(len(k), CHAR * .80, (rim[k], OR)), p[k], 1.6), lambda k: np.maximum.reduce([line(np.abs(x[k]) - .0215 - .1 * (y[k] - .05), .0007) * (z[k] > .004) * ~near[k], stitches(y[k], np.abs(x[k]) - .0238 - .1 * (y[k] - .05), .0036, .0006) * (z[k] > .004) * ~near[k] * .6, line(hole[k], .0010) * (z[k] > 0), seam[k] * .7]) * .9, woven(LEATHER, kind=1.)), Shape(k_ * HAND, OR, None, woven(LEATHER, kind=1.)), Shape(strap_ * HAND, CHAR * 1.15, lambda k: stitches(x[k], np.abs(y[k] + .004) - .0095, .0036, .0006) * .7, woven(CANVAS)), Shape(tab * HAND, OR, None, woven(CANVAS))]
    return shapes
HIPS = Turned([(.79, .06), (.82, .118), (.86, .134), (.90, .131), (.95, .120), (.985, .117)], [(.79, .03), (.82, .076), (.86, .088), (.90, .088), (.95, .082), (.985, .080)], [(.79, -.03), (.82, -.088), (.86, -.106), (.90, -.104), (.95, -.088), (.985, -.083)], 2.2)
LEG = {s: curve([HP[s] + [0, .01, -.004], (HP[s] + KN[s]) / 2 + [s * .010, 0, .010], KN[s] + [0, 0, .002], (KN[s] + AN[s]) / 2 + [s * .003, 0, -.010], AN[s] + [0, .062, 0]], 9) for s in (1, -1)}
LEGR = (.0845, .0820, .0755, .0655, .0625, .0605, .0575, .0440)
def pants(p):
    G = garment('pants'); x, y, z = p.T; d = np.maximum(G(p), y - .966); who = np.ones(len(p)); pocket = np.full(len(p), 9.); flap = pocket.copy(); band = pocket.copy(); best = pocket.copy(); ang, t = np.zeros((2, len(p))); fr = np.pi / 2
    def along(q, s): e, u = chain(q, LEG[s], thick(len(LEG[s]), *LEGR)); an, r = round_(q, LEG[s], u, np.array([s * 1., 0, 0])); return e, u, an * s, r   # the angle: 0 outwards, +90 forwards
    for s in (1, -1):
        e, u, an, r = along(p, s); f = e < best; best = np.where(f, e, best); t = np.where(f, u, t); ang = np.where(f, an, ang); who = np.where(f, s, who)
        if s < 0: pocket = np.maximum(box2(an * .068, (u - .40) * .72, .046, .055, .006), np.abs(d - .002) - .0075) - .002; flap = np.maximum(box2(an * .068, (u - .345) * .72, .050, .018, .004), np.abs(d - .0080) - .0055) - .0015
        else:
            for c in (.27, .355): band = np.minimum(band, np.maximum(np.abs(r - np.interp(u, np.linspace(0, 1, 8), LEGR) + .0010) - .0046, np.abs((u - c) * .72) - .0085) - .001)
    cuff = np.full(len(p), 9.); ca = np.zeros(len(p))
    for s in (1, -1): a2 = np.arctan2(x - AN[s][0], z - AN[s][2]); rib = .5 + .5 * np.cos(a2 * 30); r = np.hypot(x - AN[s][0], z - AN[s][2]); e = np.maximum(np.abs(r - .0440) - .0068 - .0014 * rib, np.abs(y - .156) - .018) - .002; ca = np.where(e < cuff, rib, ca); cuff = np.minimum(cuff, e)
    knee = lambda an, u: box2((an - fr) * .062, (u - .505) * .72, .046, .066, .014); d = d - .0016 * step(.0008, -.0008, knee(ang, t))   # (a patch sewn on)
    if PLAIN[0]: return [Shape(a, SLATE) for a in (d, pocket, flap, band, cuff)]
    flat = G.rest(p); best = np.full(len(p), 9.); fa, ft = np.zeros((2, len(p)))
    for s in (1, -1): e, u, an, _ = along(flat, s); f = e < best; best = np.where(f, e, best); ft = np.where(f, u, ft); fa = np.where(f, an, fa)
    X, Y, Z = flat.T; side = np.abs(fa) * .066; inner = np.abs(np.abs(fa) - np.pi) * .066; fly = X - .006; slit = np.abs(X) - .070 - .55 * (.945 - Y); on = (Z > .02) & (Y > .872) & (Y < .945); patch = knee(ang, t); L = ft * .78; yoke = Y - .872 - .10 * np.abs(X); back = Z < -.02
    faded = .15 * np.exp(-((ft - .50) / .07)**2) * np.clip(np.sin(fa), 0, 1) + .08 * np.exp(-((ft - .20) / .10)**2) * np.clip(np.sin(fa), 0, 1); dust = step(.80, .97, ft) * (.55 + .45 * speck(p, 30, 7)) * .30
    def col(k):
        c = paint(len(k), SLATE, ((1 - step(.0040, .0050, side[k])) * (ft[k] > .03), OR), (inside(patch[k], .0006), SLATE * .84)); c = lerp(c, c * .6 + np.array([150, 150, 170.]) * .4, np.clip(faded[k] * (1 + .5 * speck(p[k], 60, 9)), 0, 1)); return aged(lerp(c, (150, 138, 132), np.clip(dust[k], 0, 1)), p[k], 1.2)
    def ln(k):
        up = (Y[k] > .845) & (Z[k] > 0); return np.maximum.reduce([line(side[k] - .0055, .0007) * .7, stitches(L[k], side[k] - .0100) * .5, line(inner[k], .0007) * .6 * (ft[k] > .12), line(fly[k], .0008) * up * .8, stitches(Y[k], fly[k] + .0200) * up * .55, line(slit[k], .0012) * on[k] * .95, stitches(Y[k], slit[k] + .0050) * on[k] * .6, line(yoke[k], .0008) * back[k] * .6, stitches(X[k], yoke[k] + .0045) * back[k] * .5, line(X[k], .0008) * back[k] * (Y[k] > .80) * .6, line(patch[k], .0009) * .8, stitches((ang[k] - fr) * .062 + L[k], patch[k] + .0048) * .65])
    return [Shape(d, col, ln, lambda k: woven(CANVAS, 1 - .80 * (1 - G.open(p[k])), len(k))), Shape(pocket, lambda k: aged(np.tile(SLATE * 1.04, (len(k), 1)), p[k]), lambda k: np.maximum(line(np.abs(ang[k] * .068), .0008) * .5, stitches(t[k] * .72, np.abs(ang[k] * .068) - .0420) * .5), woven(CANVAS)), Shape(flap, lambda k: aged(np.tile(SLATE * .82, (len(k), 1)), p[k]), lambda k: np.maximum((np.hypot(ang[k] * .068, (t[k] - .352) * .72) < .0042) * .8, stitches(ang[k] * .068, np.abs((t[k] - .345) * .72) - .0140) * .5), woven(CANVAS)), Shape(band, lambda k: paint(len(k), CHAR, (np.abs(ang[k] - .9) < .16, OR)), None, woven(LEATHER, kind=1.)), Shape(cuff, lambda k: aged(np.tile(CHAR, (len(k), 1)), p[k]), lambda k: (ca[k] < .25) * .55, woven(JERSEY))]
def belt(p):
    """Orange webbing with a dark buckle, and a round case for a ball on the hip."""
    x, y, z = p.T; a = np.arctan2(x, z); s = HIPS(p); d = np.maximum(np.abs(s - .0075) - .0045, np.abs(y - .950 - .02 * z) - .0135) - .0012; b = np.maximum(box2(x - .018, y - .952, .024, .019, .005), np.abs(z - .0935) - .0075); hole = box2(x - .018, y - .952, .0135, .0095, .003); loops = np.full(len(p), 9.)
    for c in (-.95, .95, 2.4, -2.4): loops = np.minimum(loops, np.maximum(np.maximum(np.abs(np.angle(np.exp(1j * (a - c)))) * .10 - .0065, np.abs(s - .0115) - .0042), np.abs(y - .950) - .0215) - .001)
    c = np.array([.118, .902, -.092]); n = unit(np.array([.72, .05, -.70])); q = p - c; h = q @ n; r = np.linalg.norm(q - h[:, None] * n, axis=1); cup = np.maximum(np.hypot(r, np.minimum(h - .004, 0) * 1.3) - .045, h - .004); ring_ = np.hypot(r - .0445, h - .004) - .0062; ball = sphere(p, c + n * .006, .0390); sd = q @ unit(np.cross([0, 1., 0], n)); tab = np.maximum(box2(sd, y - .944, .013, .030, .004), np.abs(h + .012) - .0100); grv = np.minimum(np.abs(q[:, 1]), np.abs(r - .0235) + 9 * (h < .0))
    return [Shape(d, lambda k: aged(np.tile(OR, (len(k), 1)), p[k], 1.4), lambda k: stitches(a[k] * .12, np.abs(y[k] - .950 - .02 * z[k]) - .0098) * .6, woven(CANVAS)), Shape(loops, SLATE * .86, None, woven(CANVAS)), Shape(b, CHAR, lambda k: line(hole[k], .0012), GLOSS), Shape(cup, CHAR, None, GLOSS), Shape(ring_, GREY, None, GLOSS), Shape(ball, lambda k: (paint(len(k), (206, 40, 32), (r[k] < .0115, (255, 196, 74))), (r[k] < .0115)[:, None] * np.array([150, 80, 10.])), lambda k: (1 - step(.0012, .003, grv[k])) * .9, GLOSS), Shape(tab, OR)]
def strap(p):
    x, y, z = p.T; d = np.maximum(box2(x - .060 + .10 * (y - .945), y - .893, .0105, .050, .003), np.abs(z - .0975 - .04 * (.945 - y)) - .0030) - .0008; return [Shape(d, lambda k: aged(np.tile(OR, (len(k), 1)), p[k], 1.4), lambda k: np.maximum(line(y[k] - .855, .0014), stitches(y[k], np.abs(x[k] - .060 + .10 * (y[k] - .945)) - .0078) * .6), woven(CANVAS))]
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
        front_ = lambda yy: np.interp(yy, [.06, .075, .10, .125, .16], [.083, .0735, .0585, .0520, .0475])   # how far forward the throat is
        for i in range(4):
            for g in (1, -1): a0, a1 = np.array([-.0235 * g, .070 + .0160 * i]), np.array([.0235 * g, .070 + .0160 * (i + 1)]); K = np.array([[x_, y__, front_(y__) + .0030 + .0016 * g * (1 - abs(x_) / .0235) - 11 * x_ * x_] for x_, y__ in (a0 * (1 - f) + a1 * f for f in np.linspace(0, 1, 7))]); lace = np.minimum(lace, chain(q, K, thick(7, .0026, .0026))[0])
        sy = y - .1330 - .22 * (z - .03); belt_ = np.maximum(np.maximum(np.abs(u - .0052) - .0030, np.abs(sy) - .0125), -(z + .030)) - .0008; tip_ = (x > .006) & (x < .030)
        fl = np.minimum(slash(z - .012, y, .078, .034, .0085, .55), slash(z + .016, y, .078, .030, .0055, .55)); cap = z > .100 - .9 * np.abs(x - mid)**2 / .045; heel = z < -.036 + .10 * (y - .06); eyes_ = np.minimum(np.abs(np.abs(x) - .0285), 9)
        def col(k): return paint(len(k), WHITE, (heel[k], CHAR), (fl[k] < 0, OR), (cap[k], CHAR), ((z[k] > .030) & (z[k] < .098) & (y[k] > .066) & (np.abs(x[k]) < .0275), CHAR * 1.2))
        def ln(k): return np.maximum.reduce([line(z[k] - .100 + .9 * np.abs(x[k] - mid[k])**2 / .045, .0011) * (y[k] < .084), line(z[k] + .036 - .10 * (y[k] - .06), .0011), line(fl[k], .0009) * .8, line(y[k] - .058, .0009) * (np.abs(z[k]) < .03) * .0])
        scuff = (step(.25, .75, speck(p, 55, 12) * .6 + .5 * speck(p, 150, 13)) * .45 + .15) * step(.050, .012, y)
        return [Shape(u * z0, lambda k: aged(lerp(col(k), (150, 134, 126), scuff[k] * .55 * (z[k] > .07)), p[k]), ln, woven(LEATHER, kind=0.)), Shape(sole * z0, lambda k: lerp(paint(len(k), WHITE * [.97, .96, .93], (np.abs(y[k] - .0225) < .0042, OR), (y[k] < .0095, CHAR)), (142, 128, 120), scuff[k] * .8), lambda k: np.maximum(line(y[k] - top_[k] + .0055, .0008) * .7, (np.abs((z[k] * 46) % 1 - .5) < .10) * ((y[k] > .010) & (y[k] < .017)) * .6)), Shape(tong * z0, CHAR * 1.25, None, woven(JERSEY)), Shape(pad * z0, CHAR, None, woven(JERSEY)), Shape(lace * z0, WHITE, None, woven(JERSEY)), Shape(belt_ * z0, lambda k: aged(paint(len(k), OR, (tip_[k], CHAR)), p[k]), lambda k: np.maximum(stitches(z[k] + x[k], np.abs(sy[k]) - .0095, .0042, .0006) * .6, line(np.abs(x[k] - .018) - .012, .0007) * .7), woven(CANVAS))]
    return shapes

def parts():
    b = lambda *a: tuple(out(a)); P = []; side = ((1, 'L'), (-1, 'R')); N = {1: 'L', -1: 'R'}
    def nape(p): k = step(1.35, 1.44, p[:, 1]); return dict(head=k, neck=(1 - k) * step(1.26, 1.34, p[:, 1]), chest=1 - step(1.26, 1.34, p[:, 1]))
    P.append(cel('head', head, b(-.95, -1.7, -1.), b(.95, 1.05, 1.), .0048, 8000, nape, even=even, ink=face_ink, clear=True, detail=1.8))
    for s, n in side: x = sorted((s * .05, s * .55)); P.append(cel('brow' + n, brow(s), b(x[0], .0, .35), b(x[1], .24, .85), .0017, 700, 'brow' + n, even=even, ink=0, clear=True))
    q = cel('hair', locks, b(-1.6, -1.3, -1.8), b(1.7, 1.8, 1.15), .01, 99999, hair_w, clear=True, detail=1.3); q.mesh = lambda: HA.mesh(out); q.whole = True; q.raised = True; q.ink = lambda p: np.where(WIDE[HA.at(loc(p))[3]] < .05, .40, .85); P.append(q)
    P.append(cel('scalp', scalp, b(-.9, -.9, -1.), b(.9, 1.1, .9), .0060, 1800, 'head', ink=0, clear=True, detail=.5))
    P.append(cel('tee', tee, (-.2, .90, -.14), (.2, 1.40, .14), .0055, 3500, trunk_w)); P.append(cel('jacket', jacket, (-.24, .94, -.18), (.24, 1.40, .18), .0042, 13000, jacket_w, detail=1.15)); P.append(cel('hood', hood, (-.20, 1.15, -.20), (.20, 1.47, .15), .0032, 9500, lambda p: (lambda f: dict(chest=1 - f, flapL=f * (p[:, 0] > 0), flapR=f * (p[:, 0] <= 0)))(.5 * step(1.30, 1.18, p[:, 1]))))
    P.append(cel('pendant', pendant, (-.08, 1.20, -.02), (.08, 1.39, .13), .0024, 1200, 'chest', ink=.6, detail=1.2))
    for s, n in side:
        q = [SH[s], EL[s], WR[s]]; lo, hi = np.min(q, 0) - .09, np.max(q, 0) + .09; P.append(cel('sleeve' + n, sleeve(s), tuple(lo), tuple(hi), .0048, 7000, arm_w(s))); P.append(cel('hand' + n, hand(s), tuple(WR[s] - .20), tuple(WR[s] + .20), .0030, 6500, hand_w(s), ink=.8, detail=1.1))
        P.append(cel('shoe' + n, shoe(s), (AN[s][0] - .09, -.01, -.10), (AN[s][0] + .09, .20, .19), .0032, 8500, 'foot' + n, detail=1.4))
    P.append(cel('forearm', forearm, tuple(np.minimum(EL[1], WR[1]) - .06), tuple(np.maximum(EL[1], WR[1]) + .06), .0034, 2600, arm_w(1)))
    P.append(cel('pants', pants, (-.22, .11, -.13), (.22, 1.0, .13), .0052, 15000, leg_w)); P.append(cel('belt', belt, (-.16, .84, -.12), (.22, .98, .12), .0034, 5500, 'body')); P.append(cel('strap', strap, (.02, .82, .08), (.10, .96, .12), .0024, 500, 'strap'))
    for q in P:
        if q.name in ('tee', 'jacket', 'pants', 'sleeveL', 'sleeveR'): q.prepare = lambda run, n=q.name: garment(n)
    return P
def drawn(): return drawn_face(F, EYES, MOUTH, out, (), even)
if __name__ == '__main__': bake(parts, BONES, 1.75, 62000, drawn)
