"""
Kilnar's ball, the game's own design. Closed: the ape curled round his own furnace, his face laid down over the barred fire
door, both iron fists set knuckle to knuckle under it, copper shoulder caps at the sides, the mouths of his two flues in the
iron plate on his back. Open: he comes up on his gauntlets, head out, flues standing, his apron let down.
What is the same on the monster (tools/monsters/kilnar.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters'))
from creature import *
from creature import carry as moved
K = load(os.path.join(HERE, '..', 'monsters', 'kilnar.py'), 'ape')
import beast

FUR, FURD, FURT, ASH, ASHD, ASHT, COPPER, BRASS, IRON, LEATHER, HOT, SUN, MC, MI, ML = (getattr(K, k) for k in 'FUR FURD FURT ASH ASHD ASHT COPPER BRASS IRON LEATHER HOT SUN MC MI ML'.split())
RIM = .975   # nothing on the closed ball stands higher

def carry(q, m, node, *a, **k): r = moved(q, m, None, *a, **k); r.node = node; return r
def piece(name, shapes, lo, hi, cell, faces, node, **k): q = forge(name, shapes, lo, hi, cell, faces, None, **k); q.node = node; return q
def other(q, node, name=None): r = mirrored(q, name or q.name + '_r', None); r.node = node; return r
def thin(P, n):
    k = n / sum(q.faces for q in P)
    for q in P: q.faces = int(q.faces * k)
    fitted(P); return P
def polar(p): r = np.linalg.norm(p, axis=1); n = p / np.maximum(r, 1e-6)[:, None]; return r, np.abs(np.arctan2(n[:, 0], n[:, 2])), np.arcsin(np.clip(n[:, 1], -1, 1)), n
def at(lon, lat, r=1.): return np.array([np.sin(lon) * np.cos(lat), np.sin(lat), np.cos(lon) * np.cos(lat)]) * r

# ---- hair over the ball
DOOR, DK = -.155, 1.17   # the fire door: how low, how big against the monster's
din, DM = frame(at(0, DOOR, .888), at(0, DOOR))
def bore(p): q = din(p); return np.maximum(np.hypot(q[:, 0], q[:, 1]) - .166 * DK, -q[:, 2] - .16)
def lie(p): x, y, z = p.T; n = unit(p); f = np.stack([.35 * np.sign(x) * (1 - np.abs(y)), -np.ones(len(p)), -.25 - .5 * np.maximum(y, 0)], 1); return unit(f - (f * n).sum(1, keepdims=True) * n * .9)
def ashy(p): x, y, z = p.T; e = np.abs(x) / .74 + np.maximum(y - .10, 0) * 1.1 + .22 * speck(p, 7) + .10 * strands(p, (0, -1., 0), 22, 5); return (1 - step(.70, 1.05, e)) * step(-.10, -.34, z)
def pelt(p):
    f = lie(p); d = np.linalg.norm(p, axis=1) - .848 - .013 * strands(p, f, 11, 4, 6); d = np.maximum(d, -bore(p))
    def paint(k): q = p[k]; h = hair(q, f[k]); a = ashy(q)[:, None]; return furry(q, f[k], FURD, FUR, FURT, h) * (1 - a) + furry(q, f[k], ASHD, ASH, ASHT, h) * a
    return [Shape(d, paint, lambda k: np.clip(.5 - .55 * hair(p[k], f[k]), 0, 1), (0, .86))]
def tufts(name, keep, node, faces, L=.23, n=1150, seed=4, cols=None):
    """Locks all over the ball where keep(lon, lat, point) says so."""
    i = np.arange(n) + .5; y = 1 - 2 * i / n; a = np.pi * (1 + 5**.5) * i; P = np.stack([np.sqrt(1 - y * y) * np.sin(a), y, np.sqrt(1 - y * y) * np.cos(a)], 1); r, lon, lat, _ = polar(P); P = P[keep(lon, lat, P)]; g = np.random.default_rng(seed); m = len(P); P = unit(P + g.normal(0, .018, P.shape))
    ash = ashy(P * .86) > .5; out = []
    for w, c in ((~ash, (FURD, FUR, FURT)), (ash, (ASHD, ASH, ASHT))):
        if w.sum() < 3: continue
        q = P[w]; t = Locks(q * .845, lie(q * .86) + g.normal(0, .10, q.shape), L * g.uniform(.75, 1.25, len(q)) * np.interp(q[:, 1], [-1, -.75], [.6, 1]), g.uniform(.026, .038, len(q)), .30, q, seed); out.append((t, c))
    return piece(name, lambda p: [t.shape(p, *c) for t, c in out], (-1, -1, -1), (1, 1, 1), .0095, faces, node, detail=.85)

# ---- the furnace: breastplate, door, back plate
CHEST = [(-.4, .30), (0, .30), (.20, .33), (.40, .30), (.60, .17), (.70, -.02), (.68, -.24), (.54, -.42), (.30, -.545), (0, -.585), (-.4, -.585)]
SPOTS = [(.40, .235), (.58, .10), (.625, -.08), (.56, -.27), (.42, -.41), (.24, -.495)]
def shell(p, o, r, top, col, sf, seam, hammer, patina=.0): d = np.maximum(np.abs(r - top) - .026, o); return [Shape(d, lambda k: beaten(p[k], col, hammer, .38, patina), lambda k: np.maximum(dents(p[k], hammer) * .40, 1 - step(.004, .013, seam[k])), sf)]
def border(o, r, top, w=.018): return np.maximum(np.abs(r - top - .006) - .031, np.abs(o + w) - w) - .002
def rivets(p, pts, r, size=.018, sgn=1): m = np.c_[np.abs(p[:, 0]), p[:, 1:]]; return np.min([np.linalg.norm(m - at(a, b, r) * [1, 1, sgn], axis=1) for a, b in pts], 0) - size
def breast(p):
    r, lon, lat, n = polar(p); u = lon * np.cos(lat * .8); o = np.where(lon < 1.5, poly(u, lat, CHEST), 9.) * .88; q = din(p) / DK; w = np.hypot(q[:, 0], q[:, 1]); hole = np.where(p[:, 2] > 0, .150 - w, -9) * DK; o = np.maximum(o, hole)
    seam = np.minimum(np.abs(u - .45 - .16 * lat), np.abs(o + .058)); seam = np.where(w < .28, 9, seam); S = shell(p, o, r, .905, COPPER, MC, seam, .066, .55); out = np.where(lon < 1.5, poly(u, lat, CHEST), 9.) * .88
    D = K.breast(K.FC + q @ K.FM.T)[3:]
    for s in D: s.d = np.where(p[:, 2] > 0, s.d * DK, 9.)
    return S + [Shape(border(out, r, .905), lambda k: beaten(p[k], BRASS, .04, .3), lambda k: dents(p[k], .04) * .3, MC), Shape(np.where(p[:, 2] > 0, rivets(p, SPOTS, .934), 9.), lambda k: beaten(p[k], BRASS * .9, .03), None, MC)] + D
PLATE = [(-.4, .84), (0, .84), (.30, .82), (.56, .62), (.66, .30), (.60, -.04), (.36, -.24), (0, -.30), (-.4, -.30)]
NAILS = [(.075, .72), (.075, .26), (.075, .12), (.075, -.18), (.50, .50), (.555, .28), (.52, .06), (.32, -.13), (.32, .26), (.32, .12)]
def boiler(p):
    r, lon, lat, n = polar(p * [1, 1, -1]); u = lon * np.cos(lat * .8); o = np.where(lon < 1.5, poly(u, lat, PLATE), 9.) * .88; seam = np.minimum(np.abs(u), np.abs(lat - .19)); belt = np.maximum(np.maximum(np.abs(r - .880) - .017, np.abs(lat + .33 - .10 * np.cos(lon)) - .058), np.minimum(1.30 - lon, 0) * 0 + np.abs(lon - 1.45) - .95); e = np.abs(lat + .33 - .10 * np.cos(lon))
    strap = np.maximum(np.maximum(np.abs(r - .909) - .014, u - .045), o)
    return shell(p, o, r, .878, IRON, MI, seam, .062) + [Shape(border(o, r, .878), lambda k: beaten(p[k], COPPER, .04, .4, .5), lambda k: dents(p[k], .04) * .3, MC), Shape(strap, lambda k: beaten(p[k], COPPER, .04, .4, .5), lambda k: dents(p[k], .04) * .3, MC), Shape(np.where(p[:, 2] < 0, rivets(p, NAILS, .911, .0165, -1), 9.), lambda k: beaten(p[k], BRASS * .9, .03), None, MC),
        Shape(belt, lambda k: LEATHER * (.86 + .20 * bumps(p[k], 12) + .14 * speck(p[k], 46))[:, None], lambda k: np.maximum((1 - step(.002, .006, np.abs(e[k] - .046))) * .8, creases(p[k], .024) * .35), ML)]
PIPES = curve([at(np.pi - .235, a, k) for a, k in ((-.24, .82), (-.12, .880), (.12, .888), (.36, .888), (.60, .888), (.80, .900))], 7)
def pipes(p):
    """The two flues folded down over the back plate, one beside the other, their hot mouths up behind the head."""
    m = np.c_[np.abs(p[:, 0]), p[:, 1:]]; d, t = chain(m, PIPES, thick(len(PIPES), .098, .096, .090, .086)); T = unit(PIPES[-1] - PIPES[-2]); e = (m - PIPES[-1]) @ T; ax = np.linalg.norm(m - PIPES[-1] - e[:, None] * T, axis=1); wall = np.maximum(np.maximum(d, e), -np.maximum(ax - .062, -e - .13)); lip = np.hypot(ax - .080, e + .010) - .0225
    rings = np.min([np.maximum(d - .014, np.abs(t - c) - w) for c, w in ((.20, .024), (.45, .020), (.70, .020), (.90, .016))], 0)
    def sooty(k): a = np.clip((t[k] - .55) / .45, 0, 1); c = lerp(beaten(p[k], IRON, .045, .4), (26, 22, 24), a * .7); g = np.clip(-e[k] / .10, 0, 1) * (ax[k] < .068) * (e[k] > -.16) * (d[k] < .02); return lerp(c, HOT, g * .95), g * .95
    return [Shape(wall, sooty, lambda k: dents(p[k], .045) * .35, MI), Shape(lip, lambda k: lerp(beaten(p[k], IRON, .03, .3), (170, 50, 18), np.full(len(np.atleast_1d(k)), .4)), None, MI), Shape(rings, lambda k: beaten(p[k], COPPER, .035, .45, .5), lambda k: dents(p[k], .035) * .3, MC)]

# ---- closed
FL = .56; FF, FU = at(0, FL), np.array([0, np.cos(FL), -np.sin(FL)])
FACE = Move(K.HC, K.HM, FF * .650, np.stack([[1., 0, 0], FU, FF], 1), np.array([1.92, 1.80, 1.24]) / K.HS)
def lay(o, z, x): return frame(o, z, x)[1]
FN_ = np.array([0, -.665, .747]); FN_ = FN_ / np.linalg.norm(FN_); FS = .90   # the fists: which way their backs look, how big
S_, E_, W_ = K.ARM[1]; GR = np.array([W_[0] - .01, 0, W_[2] + .07])
FIST = Move(GR, np.stack([[1., 0, 0], [0, 0, 1.], [0, -1., 0]], 1), FN_ * .790 + [.004, 0, 0], np.stack([np.cross(FN_, [-1., 0, 0]), FN_, [-1., 0, 0]], 1), FS)
WR = FIST.on(W_); EL = np.array([.745, -.300, .13]); SLEEVE = Move(E_, lay(E_, W_ - E_, (1, 0, 0)), EL, lay(EL, WR - EL, unit(EL + WR) + [.0, .0, -.25]), np.array([.86, .86, np.linalg.norm(WR - EL) / np.linalg.norm(W_ - E_)]))
CA = unit(np.array([.955, .27, -.10])); CAP = Move(K.S0, lay(K.S0, K.POLE, (0, 0, 1)), CA * .155, lay(CA, CA, (0, 0, 1)), 1.93)
A = {}
def mon(name):
    """A part of the monster by name (made once)."""
    if not A: A.update({q.name: q for q in K.parts()})
    return A[name]
def off(a, b): return np.arccos(np.clip(unit(a) @ unit(np.asarray(b, float)), -1, 1))
def bare(lon, lat, P):
    """Where hair shows on the closed ball."""
    u = lon * np.cos(lat * .8); b = polar(P * [1, 1, -1])[1] * np.cos(lat * .8); front = (P[:, 2] > 0) & (poly(u, lat, CHEST) < -.05); back = (P[:, 2] < 0) & (poly(b, lat, PLATE) < -.03); return ~front & ~back & (off(np.abs(P * [1, 0, 0]) + P * [0, 1, 1], CA) > .66) & (off(P, FF) > .34) & (lat > -1.30)
def closed_parts():
    n = 'all'; P = [piece('pelt', lambda p: [Shape(np.maximum(s.d, .80 - np.linalg.norm(p, axis=1)), s.col, s.ln, s.surf) for s in pelt(p)], (-.95, -.95, -.95), (.95, .95, .95), .012, 5000, n, detail=.35, wear=(0, 0)), piece('breast', breast, (-.8, -.85, -.05), (.8, .5, 1.02), .0068, 13000, n, soft=.012, detail=1.25, wear=(.35, .30)), piece('boiler', boiler, (-.96, -.6, -1.0), (.96, .8, .6), .0072, 7000, n, soft=.012, wear=(.35, .35)), piece('pipes', pipes, (-.45, -.35, -1.05), (.45, .85, -.4), .0068, 6000, n, wear=(.3, .3)), tufts('tufts', bare, n, 12000)]
    for k, f, d in (('head', 9000, 1.5), ('jaw', 4500, 1.4), ('helm', 4500, 1.3)): P.append(carry(mon(k), FACE, n, faces=f, clip=1.03, detail=d))
    for k, m, f in (('pauldron_l', CAP, 6000), ('gauntlet_l', SLEEVE, 5000), ('fist_l', FIST, 6000)): q = carry(mon(k), m, n, faces=f, clip=RIM); P += [q, other(q, n)]
    return thin(P, 60000)

# ---- open
UP = 1.24
def grow(k, z=0., x=0.): return Move((0, 0, 0), np.eye(3), (x, -UP, z), np.eye(3), k)
LIMB, PIPE = grow(1.12, .06), grow(1.20, .0); HO = np.array([0, .60, .60]); HEAD = Move(K.HC, K.HM, HO, frame(HO, (0, -.14, 1))[1], 1.46)
NK = [(0, .40, .10), (0, .56, .32), HO + [0, .02, -.06]]   # the line of the neck
def nape(p):
    d = limb(p, NK, (.42, .36, .30))[0]; f = unit(np.stack([.5 * np.sign(p[:, 0]), -.5 * np.ones(len(p)), -.9 * np.ones(len(p))], 1)); return [Shape(d - .012 * strands(p, f, 11, 4, 6), lambda k: furry(p[k], f[k], FURD, FUR, FURT), lambda k: np.clip(.5 - .55 * hair(p[k], f[k]), 0, 1), (0, .86))]
def mane():
    pts = []; ways = []; own = []; c = curve(NK, 6); g = np.random.default_rng(6)
    for i, t in enumerate((.12, .30, .48, .66, .84)):
        o = c[int(t * (len(c) - 1))]; r = np.interp(t, [0, .5, 1], [.42, .36, .30])
        for a in np.arange(34) * 2 * np.pi / 34 + i * .09:
            if np.cos(a) < -.55: continue
            d = np.array([np.sin(a), np.cos(a) * .86, -np.cos(a) * .5]); pts.append(o + d * (r - .015)); own.append(d); ways.append(d * .30 + [np.sin(a) * .3, -.25, -1.0])
    n = len(pts); t = Locks(np.array(pts), np.array(ways), .30 * g.uniform(.7, 1.3, n), g.uniform(.026, .038, n), .28, np.array(own), 6); return piece('mane', lambda p: [t.shape(p, FURD, FUR, FURT, HOT)], (-.8, -.1, -.4), (.8, 1.2, .8), .0095, 9000, 'head', detail=.85)
def fleshy(f):
    def shapes(p):
        q = LIMB.back(p); d = f(q) * 1.12; w = np.tile(unit(np.array([.25, -1., .05])), (len(p), 1)); return [Shape(d - .008 * strands(p, w[0], 13, 4, 6), lambda k: furry(p[k], w[k], FURD, FUR, FURT), lambda k: np.clip(.5 - .55 * hair(p[k], w[k]), 0, 1), (0, .86))]
    return shapes
BELT = Move((0, .80, K.BZ), np.eye(3), (0, -.585, .70), frame((0, 0, 0), (0, -.10, 1))[1], 1.26)
def apron(p):
    S = K.girdle(BELT.back(p))[1:]
    for s in S: s.d = s.d * 1.26
    return S
def ajar(lon, lat, P):
    u = lon * np.cos(lat * .8); b = polar(P * [1, 1, -1])[1] * np.cos(lat * .8); return ~((P[:, 2] > 0) & (poly(u, lat, CHEST) < -.05)) & ~((P[:, 2] < 0) & (poly(b, lat, PLATE) < -.07)) & (off(P, (0, .5, .5)) > .5)
def open_parts():
    P = [piece('pelt', pelt, (-.95, -.95, -.95), (.95, .95, .95), .012, 6000, 'body', detail=.45, wear=(0, 0)), piece('breast', breast, (-.8, -.85, -.05), (.8, .5, 1.02), .0068, 13000, 'body', soft=.012, detail=1.25, wear=(.35, .30)), piece('boiler', boiler, (-.96, -.6, -1.0), (.96, .8, .6), .0072, 7000, 'body', soft=.012, wear=(.35, .35)), tufts('tufts', ajar, 'body', 13000)]
    P += [carry(mon(k), HEAD, 'head', faces=f, detail=d) for k, f, d in (('head', 10000, 1.5), ('jaw', 5000, 1.4), ('helm', 4500, 1.3), ('ruff', 6500, .9))] + [piece('nape', nape, (-.5, -.1, -.4), (.5, 1.1, .7), .012, 1800, 'head', wear=(0, 0)), mane(), piece('apron', apron, (-.5, -1.25, .5), (.5, -.4, 1.1), .0085, 5000, 'apron', wear=(.1, .25))]
    top = lambda s: (lambda p: np.where((p - LIMB.on(E_)) @ unit(W_ - E_) > .02, 9., K.armflesh(p, 1)))
    arm = piece('arm', fleshy(lambda q: np.maximum(K.armflesh(q, 1), (q - E_) @ unit(W_ - E_) - .10)), (.4, -.4, -.4), (1.5, .8, .5), .012, 1800, 'arm_l', wear=(0, 0)); leg = piece('leg', fleshy(lambda q: np.maximum(K.legflesh(q), .04 - q[:, 0])), (.0, -1.2, -.9), (.95, .05, .4), .012, 2500, 'leg_l', wear=(0, 0))
    L = [arm, leg] + [carry(mon(k), LIMB, n, faces=f, cut=c) for k, n, f, c in (('armhair1', 'arm_l', 4000, None), ('pauldron_l', 'arm_l', 6000, None), ('gauntlet_l', 'arm_l', 6000, None), ('fist_l', 'arm_l', 6500, None), ('foot_l', 'leg_l', 4000, None), ('greave_l', 'leg_l', 3000, None), ('leghair', 'leg_l', 5000, lambda p: .03 - p[:, 0]))] + [carry(mon('flue_l'), PIPE, 'flue_l', faces=3500)]
    P += L + [other(q, q.node[:-1] + 'r') for q in L]; return thin(P, 100000)
F = np.array([-1, 1, 1.]); SH = LIMB.on(K.S0); HI = np.array([.40, -.45, -.22]); FB = PIPE.on(K.FLUE[0]); FD = unit(PIPE.on(K.FLUE[2]) - FB)
MOVES = dict(head=dict(at=HO, fold=HO - [0, .24, .42]), apron=dict(at=(0, -.585, .70), fold=(0, -.22, .42)), arm_l=dict(at=SH, fold=SH * [.45, .4, 1], turn=(2, -.62)), arm_r=dict(at=SH * F, fold=SH * F * [.45, .4, 1], turn=(2, .62)), flue_l=dict(at=FB, fold=FB - FD * .62), flue_r=dict(at=FB * F, fold=(FB - FD * .62) * F), leg_l=dict(at=HI, fold=(.18, -.02, -.10)), leg_r=dict(at=HI * F, fold=(-.18, -.02, -.10)))
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.1, rough=.6)
