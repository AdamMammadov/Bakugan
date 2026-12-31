"""
Thalgrim's ball, the game's own design. Closed: the octopus wound up in its own arms, suckers and blue rings showing between
the coils, its face glaring out under the brim of the drowned helmet, the anchor's flukes hugged under its beard, the ship's
wheel lying over its back. Open: it stands up on six arms, helmet and all; one arm swings out the anchor, another the wheel.
What is the same on the monster (tools/monsters/thalgrim.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters'))
from creature import *
from creature import carry as moved
T = load(os.path.join(HERE, '..', 'monsters', 'thalgrim.py'), 'captain')
import beast

BRASS, CORAL, WET, MG, MB = T.BRASS, T.CORAL, T.WET, T.MG, T.MB
RIM = .978   # nothing on the closed ball stands higher

def carry(q, m, node, *a, **k): r = moved(q, m, None, *a, **k); r.node = node; return r
def piece(name, shapes, lo, hi, cell, faces, node, **k): q = forge(name, shapes, lo, hi, cell, faces, None, **k); q.node = node; return q
def other(q, node, name=None): r = mirrored(q, name or q.name + '_r', None); r.node = node; return r
def thin(P, n):
    k = n / sum(q.faces for q in P)
    for q in P: q.faces = int(q.faces * k)
    fitted(P); return P
def at(lon, lat, r=1.): return np.array([np.sin(lon) * np.cos(lat), np.sin(lat), np.cos(lon) * np.cos(lat)]) * r
def clip(f, r=RIM):
    def shapes(p):
        S = f(p); out = np.linalg.norm(p, axis=1) - r
        for s in S: s.d = np.maximum(s.d, out)
        return S
    return shapes
def lay(p, c, up, R):
    """The ball's skin about direction c laid flat: across, up, and how high over R."""
    r = np.linalg.norm(p, axis=1); n = p / np.maximum(r, 1e-6)[:, None]; c = unit(np.asarray(c, float)); u = np.asarray(up, float); u = unit(u - (u @ c) * c); a = np.arccos(np.clip(n @ c, -1, 1)); s = a / np.maximum(np.sin(a), .08); return np.stack([n @ np.cross(u, c) * s * R, n @ u * s * R, r - R], 1), a

# ---- the arms, wound round the ball: two rows of suckers along the lower edge of each
class Coil(T.Arm):
    def __init__(s, pts, rad, roll=.95, n=7):
        super().__init__(pts, rad, (0, -1., 0), n); N = unit(s.C); B = unit(np.cross(s.T, N)); B = B * np.where(B[:, 1:2] > 0, -1, 1); w = np.clip(np.linspace(0, 1, len(s.C)) * 0 + 1, 0, 1)[:, None]; D = -N * np.cos(roll) + B * np.sin(roll) * w; s.D = unit(D - (D * s.T).sum(1, keepdims=True) * s.T); s.S = np.cross(s.T, s.D)
o_ = lambda L, r: [at(a, b, k) for (a, b), k in zip(L, np.broadcast_to(r, len(L)))]
CA = Coil(o_([(2.95, -.02), (2.35, .04), (1.80, .02), (1.35, -.10), (1.03, -.30), (.88, -.52), (.98, -.66), (1.14, -.60), (1.15, -.47)], [.80, .812, .818, .835, .855, .880, .905, .925, .935]), (.150, .148, .142, .128, .104, .076, .050, .034, .018))
CB = Coil(o_([(2.95, -.36), (2.35, -.33), (1.85, -.36), (1.45, -.50), (1.25, -.76), (.95, -1.00), (.45, -1.12), (.0, -1.02)], [.80, .815, .820, .835, .845, .862, .885, .895]), (.150, .146, .136, .116, .094, .072, .048, .030))
CC = Coil(o_([(2.95, -.70), (2.45, -.68), (2.0, -.76), (1.75, -.98), (1.9, -1.24), (2.6, -1.22), (2.75, -1.02)], [.80, .815, .825, .840, .860, .885, .905]), (.140, .134, .118, .092, .066, .042, .022))
def coiled(a, seed, f=None, cl=RIM):
    L = a.cups(.03); g = np.random.default_rng(seed); rg = T.Rings(a.marks(g, .02, .85))
    def shapes(p): d, t, c = a.near(p); return [Shape(d, lambda k: T.skin(p[k], step(.10, .60, c[k]), rg), lambda k: T.pores(p[k]) * (1 - .8 * step(0, .5, c[k])), WET), T.cupped(p, L)]
    return clip(shapes, cl) if cl else shapes
SKR = T.Rings([(at(a, b, .845), r) for a, b, r in ((1.5, .30, .09), (-1.5, .30, .09), (2.2, .36, .08), (-2.2, .36, .08), (.55, -1.2, .08), (-.5, -1.3, .07), (3.0, -1.1, .08), (1.0, .1, .07), (-1.0, .1, .07))])
def muzzle(p): return .012 * step(.20, .45, p[:, 2]) * step(.70, .52, np.abs(p[:, 0])) * step(-.005, -.09, p[:, 1])   # the lips, filled out behind the moustache
def hide_(p): deep = .15 * step(.20, .45, p[:, 2]) * step(.72, .58, np.abs(p[:, 0])) * step(-.05, .06, p[:, 1]) - muzzle(p); return [Shape(np.maximum(np.linalg.norm(p, axis=1) - .858 + deep, .68 - np.linalg.norm(p, axis=1)), lambda k: T.skin(p[k], np.zeros(len(np.atleast_1d(k))), SKR), lambda k: T.pores(p[k]), WET)]

# ---- the face under the brim, the moustache and the beard
FO = np.array([0, 1.42, .05]); FACE = Move(FO, np.eye(3), (0, .085, .365), np.eye(3), (1.72, 1.60, 1.14))
def low(lon, lat): return lat - (.66 - .58 * step(.30, 1.35, np.abs(lon)) + .16 * step(1.6, 3.0, np.abs(lon)))   # over the helmet's brim line
def polar(p): r = np.linalg.norm(p, axis=1); n = p / np.maximum(r, 1e-6)[:, None]; return r, np.arctan2(n[:, 0], n[:, 2]), np.arcsin(np.clip(n[:, 1], -1, 1)), n
def under(p): r, lon, lat, _ = polar(p); return np.maximum.reduce([low(lon, lat) * .9 - .03, -p[:, 2] - .05, -.24 - p[:, 1], np.where(p[:, 1] < .16, np.abs(p[:, 0]) - .60, -9)])   # the head is kept to the front, under the helmet
def beard(p0=None):
    g = np.random.default_rng(6); A = []
    for lon, L, e in ((-.58, .34, -.17), (-.41, .47, -.12), (-.245, .56, -.09), (-.08, .62, -.05), (.09, .60, .06), (.255, .53, .10), (.42, .44, .12), (.58, .36, .16)):
        w = g.uniform(-.03, .03); A.append(Coil(o_([(lon * .55, -.13), (lon * .85, -.13 - L * .30), (lon + w, -.13 - L * .62), (lon + w * .3 + e * .3, -.13 - L * .92), (lon + e * 1.1, -.13 - L * 1.02), (lon + e * 1.5, -.13 - L * .90)], [.815, .850, .880, .902, .916, .925]), (.066, .062, .054, .042, .030, .016), roll=0, n=5))
    for s in (1, -1): A.append(Coil(o_([(s * .05, -.035), (s * .24, -.05), (s * .46, -.15), (s * .60, -.34), (s * .66, -.54), (s * .78, -.63), (s * .87, -.55)], [.815, .842, .882, .910, .922, .930, .935]), (.056, .066, .058, .048, .036, .024, .013), roll=0, n=5))
    def shapes(p):
        d = np.full(len(p), 9.); u = np.zeros(len(p)); t = np.zeros(len(p))
        for a in A: e, ti, c = a.near(p); f = e < d; d = np.where(f, e, d); u = np.where(f, c, u); t = np.where(f, ti, t)
        band = np.abs(np.sin(t * 20)); return [Shape(d, lambda k: (lambda c, tip: (lerp(c, T.RING, tip), tip * .9))(lerp(T.skin(p[k], step(.2, .7, u[k]))[0], T.DEEP, .55 * step(.75, .95, band[k]) * step(.4, -.2, u[k])), step(.90, 1.0, t[k])), lambda k: np.maximum(T.pores(p[k]) * .5, step(.80, .97, band[k]) * .5), WET)]
    return clip(shapes)

# ---- the helmet, closed over the crown
def helmet(p):
    r, lon, lat, n = polar(p); e = low(lon, lat); x, y, z = p.T; o = -e * .9; arc = np.arctan2(z, y)
    up = e * .9; flute = np.abs(np.cos(lon * 9)); high = step(.40, .44, up) * np.sqrt(np.clip(np.cos(lat), 0, 1)); swell = .022 * flute**.7 * high; hoop = np.maximum(np.abs(r - .930) - .020, np.abs(up - .385) - .024) - .002; tide = np.abs(up - .235 - .045 * np.sin(lon * 13) - .018 * np.sin(lon * 26 + 1)); tide = np.minimum(tide, np.abs(tide - .035))
    dome = np.maximum(np.abs(r - .905) - .028 - swell * (r > .9), o) * .9; br = np.maximum(np.abs(r - .925) - .030, np.abs(e * .9 - .010) - .055); lip = np.hypot(r - .948, e * .9 + .048) - .026 - .003 * np.sin(lon * 60); band = np.maximum(np.abs(r - .925) - .022, np.abs(e * .9 - .125) - .026)
    nn = 20; a = (lon / (2 * np.pi) * nn + .5) % 1 - .5; st = np.sqrt((a / nn * 2 * np.pi * .93 * np.cos(lat))**2 + (e * .9 - .125)**2 + (r - .948)**2) - .018
    wide = .030 + .030 * np.clip(y, 0, 1); comb = np.maximum.reduce([np.abs(x) - wide * .8 - .02 * np.clip((.985 - r) / .1, 0, 1), np.abs(r - .93) - .044, -(e * .9 - .02)]); cb = np.maximum(np.hypot(np.abs(x) - wide * .8 - .012, r - .950) - .016, -(e * .9 - .03))
    leaf = np.where(up < .35, tide, np.where(up > .42, .02 + 0 * up, 9)); leaf = np.where(up > .44, np.maximum(flute - .10, 0) * .14 * np.cos(lat) + .001, leaf); wave = np.abs(np.abs(x) - .012 - .012 * np.sin(arc * 16))
    return [Shape(dome, lambda i: T.bronze(p[i]), lambda i: np.maximum(dents(p[i], .055) * .35, 1 - step(.004, .013, leaf[i])), MB), Shape(br, lambda i: T.bronze(p[i]), lambda i: np.maximum(dents(p[i], .05) * .35, 1 - step(.003, .009, np.abs(e[i] * .9 - .035))), MB), Shape(comb, lambda i: T.bronze(p[i], .045), lambda i: np.maximum(dents(p[i], .045) * .25, (1 - step(.003, .009, wave[i])) * (r[i] > .955)), MB), Shape(np.minimum(lip, cb), lambda i: beaten(p[i], BRASS, .03, .5, .6), None, MG), Shape(np.minimum(np.minimum(band, hoop), st), lambda i: beaten(p[i], BRASS, .035, .5, .7), lambda i: dents(p[i], .035) * .3, MG)]
def coral():
    """The coral, lying close to the helmet's left side, barnacles about its foot."""
    g = np.random.default_rng(21); L = []; C0 = at(.80, .52); up = unit(np.array([.1, 1., -.3])); E = unit(up - (up @ C0) * C0); Q = np.cross(E, C0); f = lambda u, v, r=.945: unit(C0 + Q * u + E * v) * r
    def grow(u, v, a, l, r, n):
        b = (u + np.sin(a) * l, v + np.cos(a) * l); m = (u + np.sin(a) * l * .5 + g.normal(0, .008), v + np.cos(a) * l * .5); L.append(([f(u, v), f(*m), f(*b)], (r, r * .88, r * .80)))
        if n:
            for s in (1, -1): grow(*b, a + s * g.uniform(.35, .70), l * g.uniform(.66, .85), r * .78, n - 1)
    grow(0, .02, -.15, .16, .030, 3); grow(.05, .0, .85, .11, .026, 2)
    P = np.array([f(u, v, .925) for u, v in ((-.07, -.02), (-.13, .05), (.02, -.06), (.10, -.05), (-.05, .07), (.16, -.01), (-.18, -.03))]); ba = T.limpets(P, unit(P), np.array([.044, .034, .038, .030, .028, .036, .028]))
    def shapes(p):
        d = np.full(len(p), 9.); t = np.zeros(len(p))
        for c, r in L: e, k = limb(p, c, r, 4); d = melt(d, e, .010) if d.min() < 9 else e; t = np.where(e < d + .01, np.linalg.norm(p - L[0][0][0], axis=1), t)
        return [Shape(d, lambda k: lerp(CORAL * (.86 + .22 * bumps(p[k], 14))[:, None], (255, 196, 168), np.clip(T.pebbles(p[k], .018)[0] * 1.3 - .75, 0, 1) * .8 + .5 * step(.34, .46, t[k])), lambda k: 1 - T.pebbles(p[k], .018)[0], (0, .62)), ba(p)]
    return clip(shapes, .985)

# ---- the anchor under the beard, the wheel over the back
AK, AC = .88, at(0, -.86)
def anchor(p):
    q, a = lay(p, AC, (0, 0, 1.), .905); q = np.stack([q[:, 0] / AK, q[:, 2] / (AK * .72), T.AT - .13 + q[:, 1] / AK], 1); q = np.where((a > 2.3)[:, None], 5., q); d0, d = T.anchor_iron(q); st, _ = limb(q, [(-.27, 0, .20), (0, 0, .20), (.27, 0, .20)], (.028, .040, .028), 4); x, y, z = q.T; balls = np.linalg.norm(np.stack([np.abs(x) - .28, y, z - .20], 1), axis=1) - .048; band = np.min([np.maximum(box2(x, y, .062, .062, .016), np.abs(z - c) - .026) for c in (.20, .42, 1.02, T.AT - .10)], 0); rg = np.hypot(np.hypot(x, z + .075) - .085, y) - .022
    return [Shape(d * AK * .8, lambda k: T.rusty(p[k]), lambda k: dents(p[k], .06) * .35, T.MI), Shape(st * AK * .8, lambda k: T.rusty(p[k]) * 1.05, lambda k: dents(p[k], .05) * .3, T.MI), Shape(np.minimum(np.minimum(balls, band), rg) * AK * .8, lambda k: beaten(p[k], BRASS, .035, .5, .7), lambda k: dents(p[k], .035) * .3, MG)]
WK, WC = 1.16, at(np.pi, -.24)
def wheel(p):
    q, a = lay(p, WC, (0, 1., 0), .905); q = np.where((a > 1.4)[:, None], 5., q); S = T.wheel(T.HUB + (q * [1, 1, .95] / WK) @ T.WM.T)
    for s in S: s.d = s.d * WK * .9
    return S
A = {}
def mon(name):
    """A part of the monster by name (made once)."""
    if not A: P = T.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
BOX = ((-1.02, -1.02, -1.02), (1.02, 1.02, 1.02))
def closed_parts():
    n = 'all'; P = [piece('hide', hide_, *BOX, .012, 3000, n, detail=.35, wear=(0, 0)), carry(mon('head'), FACE, n, faces=13000, clip=.985, cut=lambda p: under(p), detail=1.3), piece('beard', beard(), *BOX, .0072, 9000, n, detail=1.15, wear=(0, .15)), piece('helmet', helmet, *BOX, .0072, 14000, n, soft=.012, detail=1.2, wear=(.35, .35)), piece('coral', coral(), *BOX, .0066, 5000, n, detail=1.2, wear=(0, .2)), piece('anchor', clip(anchor), *BOX, .0068, 8000, n, detail=1.2, wear=(.35, .35)), piece('wheel', clip(wheel), *BOX, .0068, 8000, n, detail=1.2, wear=(.25, .25))]
    for k, a, s, f in (('coil_a', CA, 3, 5000), ('coil_b', CB, 5, 5000), ('coil_c', CC, 7, 4000)): q = piece(k, coiled(a, s), (0 if k != 'coil_b' else -.1, -1.02, -1.02), (1.02, 1.02, 1.02), .0078, f, n, detail=1.05, wear=(0, .12)); P += [q, other(q, n)]
    return thin(P, 66000)

# ---- open
UP = 1.26
def stand(pts, rad): return T.Arm([(x, y - UP, z) for x, y, z in pts], rad)
L1 = stand([(.26, .84, .42), (.44, .56, .74), (.52, .17, .98), (.70, .105, 1.20), (.94, .085, 1.22), (1.07, .13, 1.08), (1.03, .23, .97), (.94, .26, 1.0)], (.215, .195, .150, .118, .088, .060, .038, .018))
L2 = stand([(.52, .84, -.02), (.90, .60, .04), (1.13, .18, .10), (1.36, .105, .10), (1.60, .08, -.02), (1.72, .13, -.20), (1.64, .25, -.30), (1.53, .28, -.24)], (.215, .195, .150, .118, .088, .060, .038, .018))
L3 = stand([(.34, .84, -.40), (.58, .60, -.74), (.70, .18, -.98), (.84, .105, -1.20), (.78, .08, -1.44), (.58, .12, -1.54), (.42, .22, -1.46), (.45, .28, -1.34)], (.215, .195, .150, .118, .088, .060, .038, .018))
def sac(p): return melt(ellipsoid(p, (0, 0, -.04), (.80, .74, .78)), ellipsoid(p, (0, .55, -.02), (.50, .30, .48)), .14)
ORG = T.Rings([(onto(sac, [at(a, b, .8)])[0][0], r) for a, b, r in ((.42, -.18, .085), (-.35, -.28, .075), (.0, .02, .06), (1.05, -.05, .08), (-1.05, .0, .09), (1.6, -.22, .08), (-1.7, -.2, .075), (2.2, .10, .09), (-2.25, .06, .085), (2.75, -.25, .08), (-2.8, -.2, .09), (3.14, .15, .08), (.75, .25, .06), (-.72, .22, .07), (.15, -.55, .07), (2.5, .4, .06), (-2.6, .42, .07))])
def sack(p): return [Shape(sac(p), lambda k: T.skin(p[k], np.zeros(len(np.atleast_1d(k))), ORG), lambda k: T.pores(p[k]), WET)]
def ruff(p):
    """The bronze collar the head comes out of, bolted, its lower edge scalloped like a shell."""
    x, y, z = p.T; s = sac(p); az = np.arctan2(x, z); lo = .36 - .035 * np.abs(np.cos(az * 6)); hi = .70; d = np.maximum(np.maximum(np.abs(s - .040) - .024, lo - y), y - hi); rol = np.hypot(np.hypot(x, z + .02) - .485, y - hi) - .040; ed = np.maximum(np.abs(s - .048) - .032, np.abs(y - lo) - .020); n = 12; a = (az / (2 * np.pi) * n + .5) % 1 - .5; bolt = np.sqrt((a / n * 2 * np.pi * .60)**2 + (y - .53)**2 + (s - .066)**2) - .030; c = onto(lambda q: sac(q) - .05, [[0, .28, .8]])[0][0]; q = frame(c, unit(c * [1, .6, 1]))[0](p); r = np.hypot(q[:, 0], q[:, 1]); disc = np.maximum(r - .135, np.abs(q[:, 2]) - .026); rm = np.hypot(r - .135, q[:, 2] - .008) - .023; b = np.arctan2(q[:, 0], q[:, 1]); k = np.abs(((b / (2 * np.pi) * 8 + .5) % 1) - .5) * 2; L = np.where(np.round(b / (2 * np.pi) * 8) % 2 == 0, .113, .075); st = np.maximum(r - L * (1 - .80 * np.sqrt(np.clip(k, 0, 1))), np.abs(q[:, 2] - .028) - .016) * .7
    return [Shape(d, lambda i: T.bronze(p[i]), lambda i: np.maximum(dents(p[i], .055) * .4, 1 - step(.003, .010, np.abs(y[i] - lo[i] - .060))), MB), Shape(np.minimum(rol, ed), lambda i: beaten(p[i], BRASS, .04, .5, .7), lambda i: dents(p[i], .04) * .3, MG), Shape(bolt, lambda i: beaten(p[i], BRASS, .03, .5, .5), None, MG), Shape(disc, lambda i: T.bronze(p[i], .03) * .7, None, MB), Shape(np.minimum(rm, st), lambda i: beaten(p[i], BRASS * 1.08, .025, .4, .2), None, MG)]
_z = np.linspace(0, 2 * np.pi, 61)[:-1]; ROPES = []
for y0, dy, r in ((-.02, .05, .050), (-.12, -.03, .045)): h = y0 + dy * np.cos(_z - .6); ROPES.append((np.array([onto(lambda q: sac(q) - r * .35, [[np.sin(a) * .9, b, np.cos(a) * .9]])[0][0] for a, b in zip(_z, h)]), r))
FL = []
for a, r in ((.52, .125), (-.66, .110), (1.72, .115), (-1.9, .125), (2.75, .110)): b = onto(sac, [[np.sin(a) * .9, -.08, np.cos(a) * .9]])[0][0]; o = np.array([np.sin(a), 0, np.cos(a)]); FL.append((b + o * (r + .055) + [0, -.19, 0], r, b + o * .06 + [0, .02, 0]))
def belt(p):
    (d1, w1), (d2, w2) = (T.twist(p, C, r) for C, r in ROPES); d = np.minimum(d1, d2); w = np.where(d1 < d2, w1, w2); gl = np.full(len(p), 9.); net = np.full(len(p), 9.); hang = np.full(len(p), 9.)
    for c, r, b in FL: v = p - c; l = np.linalg.norm(v, axis=1); gl = np.minimum(gl, l - r); n = v / np.maximum(l, 1e-6)[:, None]; th = np.arccos(np.clip(n[:, 1], -1, 1)); a = np.arctan2(n[:, 0], n[:, 2]); g = np.minimum(np.abs(np.sin(3 * a + th * 2.6)), np.abs(np.sin(3 * a - th * 2.6))) / 3 * np.maximum(np.sin(th), .12) * r; net = np.minimum(net, np.hypot(g, l - r - .004) - .0115); hang = np.minimum(hang, limb(p, [c + [0, r * .92, 0], (c + [0, r, 0] + b) / 2 + [0, .03, 0], b], (.024, .018, .022), 4)[0])
    return [Shape(d, lambda k: T.ROPE * (.80 + .26 * w[k] + .14 * speck(p[k], 60))[:, None], lambda k: 1 - step(0, .55, w[k]), (0, .85)), Shape(gl, lambda k: (np.array([44, 168, 150.]) * (.8 + .3 * bumps(p[k], 9))[:, None], .42 + .18 * bumps(p[k], 9)), None, (0, .08)), Shape(np.minimum(net, hang), lambda k: T.ROPE * (.72 + .2 * speck(p[k], 70))[:, None], lambda k: np.clip(speck(p[k], 90), 0, 1) * .6, (0, .85))]
HEAD = Move((0, 1.20, 0), np.eye(3), (0, .70, .06), np.eye(3), 1.20); SR, SL = np.array([-.52, .30, .06]), np.array([.52, .30, .06]); ARMR, ARML = Move((-.24, 1.0, .02), np.eye(3), SR, np.eye(3), 1.04), Move((.24, 1.0, .02), np.eye(3), SL, np.eye(3), 1.06)
def open_parts():
    P = [piece('sack', sack, (-.9, -.9, -.9), (.9, 1., .9), .012, 7000, 'body', detail=.8, wear=(0, .10)), piece('ruff', ruff, (-.9, .1, -.9), (.9, .9, .95), .0078, 8000, 'body', soft=.012, detail=1.1, wear=(.35, .35)), piece('belt', belt, (-1.2, -.6, -1.2), (1.2, .3, 1.2), .0085, 10000, 'body', detail=1., wear=(0, .3))]
    P += [carry(mon(k), HEAD, 'head', faces=f, detail=d) for k, f, d in (('head', 13000, 1.25), ('beard', 10000, 1.1), ('helmet', 11000, 1.2), ('coral', 5000, 1.1))]
    P += [carry(mon(k), m, n, faces=f, detail=d) for k, m, n, f, d in (('arm_r', ARMR, 'arm_r', 9000, .95), ('anchor', ARMR, 'arm_r', 8500, 1.), ('arm_l', ARML, 'arm_l', 8000, .95), ('wheel', ARML, 'arm_l', 8000, 1.1))]
    for k, a, s, f in (('leg_a', L1, 3, 6000), ('leg_b', L2, 5, 6000), ('leg_c', L3, 7, 6000)): q = piece(k, coiled(a, s, cl=None), (.0, -1.3, -1.8), (2., .2, 1.6), .0088, f, k + 'l', detail=.9, wear=(0, .12)); P += [q, other(q, k + 'r')]
    return thin(P, 118000)
F = np.array([-1, 1, 1.]); MOVES = dict(head=dict(at=(0, .70, .06), fold=(0, -.30, .0)), arm_r=dict(at=SR, fold=(-.05, -.05, -.10), turn=(1, -.9)), arm_l=dict(at=SL, fold=(.05, -.05, -.10), turn=(1, .9)))
for k, c, f in (('leg_a', (.26, -.42, .42), (.05, .10, .0)), ('leg_b', (.52, -.42, -.02), (.0, .10, .0)), ('leg_c', (.34, -.42, -.40), (.05, .10, .10))): MOVES[k + 'l'] = dict(at=np.array(c), fold=np.array(f)); MOVES[k + 'r'] = dict(at=np.array(c) * F, fold=np.array(f) * F)
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.1, rough=.5)
