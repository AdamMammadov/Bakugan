"""
Warlord Gurzhan's ball, the game's own design. Closed: the chieftain down behind its shield, the enamelled star in front, the
ivory tusk and the golden one laid round it, the trunk hooked over its rim; above it the eyes under the fluted helmet with the
horsehair fallen back, plates of copper round the sides and the indigo carpet over the back. Open: it gets up on its two legs,
the head comes up, one arm swings the shield out and the other the gurz, the carpet hangs down for a cloak.
What is the same on the monster (tools/monsters/warlord.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
B = load(os.path.join(HERE, 'gurzhan.py'), 'mammoth_ball')
W = load(os.path.join(HERE, '..', 'monsters', 'warlord.py'), 'chief'); G = W.G
import beast
carry, piece, other, thin, at, polar, lay, clip, pelt, locks = (getattr(B, k) for k in ('carry', 'piece', 'other', 'thin', 'at', 'polar', 'lay', 'clip', 'pelt', 'locks'))
MG, MC, FUR, SKIN, IVORY = W.MG, W.MC, W.FUR, W.SKIN, W.IVORY; BOX = B.BOX; RIM = .980
A = {}
def mon(name):
    if not A: P = W.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
def ring_(C, w, phi, r):
    """A point round the axis C, w away from it, phi from the top."""
    C = unit(np.asarray(C, float)); u = unit(np.array([0, 1., 0]) - C[1] * C); v = np.cross(u, C); return (np.cos(w) * C + np.sin(w) * (np.cos(phi) * u + np.sin(phi) * v)) * r

# ---- closed: the plates, the shield and the tusks round it
def plates(R, lo=-1.25, hi=.80, bare=None):
    def shapes(p): r, lon, lat, n = polar(p); d, L = W.leaves(p, (r - R) * 1.0, lat * R, lon, 52, .104); d = np.maximum(np.maximum(d, R - .030 - r), np.maximum(lo - lat, lat - hi) * .9); d = d if bare is None else np.maximum(d, bare(p, lon, lat)); return [Shape(d * .92, W.plated(p, L), W.lined(L), MC)]
    return shapes
SC = at(0, -.30); SK = .99
def shield(p): q, a = lay(p, SC, (0, 1, 0), .926); x, y, h = (q / SK).T; S = W.targe(p, x, y, h, h, False, .42); [setattr(s, 'd', np.maximum(s.d * SK, a - 1.0)) for s in S]; return S
def bare(p, lon, lat): return np.maximum(.60 - np.arccos(np.clip(p @ SC / np.maximum(np.linalg.norm(p, axis=1), 1e-6), -1, 1)), -np.maximum(np.maximum(np.abs(lon) - .66 - .25 * (lat - .4), .12 - lat), lat - .70)) * .9   # none behind the shield, none over the face
def tusks(s, gold):
    P = [ring_(SC, w, s * t, r) for w, t, r in ((.62, .50, .74), (.69, .80, .870), (.71, 1.25, .905), (.71, 1.8, .918), (.71, 2.3, .925), (.71, 2.72, .925))]; Rr = (.094, .094, .090, .080, .066, .054)
    if not gold: return clip(G.tusk(P, Rr, ((.24, .022), (.60, .013), (.64, .006)), .93), .990)
    c = curve(np.array(P), 9); Q = [c[int(b * (len(c) - 1))] for b in (.52, .72)]; Q = [q + unit(q) * w for q, w in zip(Q, (.070, .056))]
    def shapes(p):
        d, t = chain(p, c, thick(len(c), *Rr)); g = np.sin(t * 90 + 2 * bumps(p, 5)); new = np.maximum(d - .008, .40 + .010 * np.sin(p[:, 0] * 60) - t); col = np.min([np.maximum(d - .019, np.abs(t - b) - w) for b, w in ((.24, .022), (.42, .012), (.60, .009), (.64, .005), (.80, .008), (.965, .05))], 0); gm = np.min([np.linalg.norm(p - q, axis=1) - .030 for q in Q], 0)
        return [Shape(d, lambda k: ramp(np.clip(.30 + .5 * t[k] + .045 * g[k] + .2 * bumps(p[k], 9), 0, 1), IVORY * [.66, .54, .42], IVORY * .92, IVORY), lambda k: np.clip(.10 - .16 * g[k], 0, .3), (0, .34)), Shape(np.minimum(new, col), lambda k: W.gold(p[k], .028), lambda k: dents(p[k], .028) * .35, MG), Shape(gm, lambda k: W.stone(p[k], .5), None, (0, .16))]
    return clip(shapes, .995)
def nose(p):
    c = curve([at(0, .60, .80), at(0, .42, .865), at(0, .26, .925), at(.02, .10, .935), at(.12, -.02, .940), at(.27, .01, .945), at(.28, .12, .95)], 8); R = thick(len(c), .165, .150, .112, .090, .072, .060, .052); d, t = chain(p, c, R); ring = np.sin(t * 100 + 1.4 * bumps(p, 6)); d = np.maximum(d + .0055 * ring, np.linalg.norm(p, axis=1) - 1.000); b = np.maximum(d - .012, np.abs(t - .60) - .020); return [Shape(d, lambda k: hide(p[k], SKIN * 1.02, .05) * (1 + .13 * ring[k])[:, None], lambda k: np.maximum(np.clip(-.9 * ring[k] - .1, 0, 1), creases(p[k], .05) * .5), (0, .74)), Shape(b, lambda k: W.gold(p[k]), None, MG)]

# ---- the eyes and the helmet over them
FO = np.array([0, 1.80, .98]); FACE = Move(FO, np.eye(3), (0, .455, .515), frame((0, 0, 0), (0, .16, 1))[1], (1.62, 1.30, 1.20))
def brim(lon): return .66 - .22 * step(.55, 1.3, np.abs(lon)) + .04 * step(1.8, 2.8, np.abs(lon))
def helmet(p):
    r, lon, lat, n = polar(p); e = lat - brim(lon); cl = np.sqrt(np.clip(np.cos(lat), 0, 1)); m = 10; f = np.abs(((lon / (2 * np.pi) * m + .5) % 1) - .5) * 2; rho = np.cos(lat) * r; d = np.maximum(np.abs(r - .905) - .030 - .026 * np.sqrt(np.clip(1 - (1 - f)**2, 0, 1)) * np.clip(cl * 1.3, 0, 1) * (r > .9), -e) * .9; band = np.maximum(np.abs(r - .925) - .030, np.abs(e - .070) - .058); lip = np.minimum(np.hypot(r - .948, e) - .024, np.hypot(r - .946, e - .135) - .018); rib = np.maximum(np.maximum(np.abs(((lon / (2 * np.pi) * m) % 1) - .5) * 2 * np.pi / m * rho - .017, np.abs(r - .925) - .040), .13 - e); top = np.minimum(np.maximum(rho - .105 - .010 * np.cos(lon * 10), np.abs(r - .945) - .030), ellipsoid(p, (0, .955, 0), (.055, .036, .055))); n12 = 14; t = ((lon / (2 * np.pi) * n12) % 1 - .5) / n12 * 2 * np.pi * rho; gm = np.sqrt(t**2 + (e - .070)**2 + (r - .950)**2) - .030; gt = np.linalg.norm((p - [0, .975, 0]) * [1, 1.6, 1], axis=1) - .034; b = np.abs(G.buta(((lon / (2 * np.pi) * m + .5) % 1 - .5) / m * 2 * np.pi * rho + .015, e - .21, .13)) + 9 * (e < .15)
    return [Shape(d, lambda k: W.copper(p[k], .036), lambda k: np.maximum(dents(p[k], .036) * .35, 1 - step(.003, .009, b[k])), MC), Shape(np.minimum(np.minimum(band, lip), np.minimum(rib, top)), lambda k: W.gold(p[k]), lambda k: dents(p[k], .03) * .3, MG), Shape(np.minimum(gm, gt), lambda k: W.stone(p[k], .4), None, (0, .16))]
def mane():
    """The horsehair, lying back over the helmet from its point."""
    from scipy.spatial import cKDTree
    g = np.random.default_rng(9); n = 170; a = g.uniform(-1.9, 1.9, n) + np.pi; L = g.uniform(.62, 1.02, n) * (1 - .25 * np.abs(a - np.pi) / 1.9); K = Locks(np.zeros((n, 3)) + [0, .9, 0], np.stack([np.sin(a), 0 * a, np.cos(a)], 1), L, g.uniform(.020, .030, n), 0, None, 9); t = K.T[None, :]; aa = a[:, None] + g.normal(0, .10, (n, 1)) * t; la = 1.44 - t * L[:, None]; r = .940 + .030 * np.sin(np.pi * np.clip(t * 1.1, 0, 1)) + g.uniform(-.006, .006, (n, 1)); K.C = np.stack([np.sin(aa) * np.cos(la), np.sin(la), np.cos(aa) * np.cos(la)], 2) * r[..., None]; K.tree = cKDTree(K.C.reshape(-1, 3)); K.way = unit(K.C[:, 6] - K.C[:, 2]); M_ = W.MADDER; return piece('mane', clip(lambda p: [K.shape(p, M_ * .40, M_ * 1.05, M_ * 1.6)], .988), *BOX, .0085, 9000, 'all', detail=.9)

# ---- the carpet over the back
def back(p):
    r, lon, lat, n = polar(p); a = np.arctan2(p[:, 0], -p[:, 2]); u, v = a / 1.12, (lat + 1.02) / 1.50; wave = .008 * np.sin(a * 11) * step(-.3, -.9, lat); s = r - .948 - wave; o = np.maximum((np.abs(u) - 1) * 1.05 * np.clip(np.cos(lat), .2, 1), np.maximum(-v, v - 1) * 1.42); o = np.where(p[:, 2] > .3, .5, o); d = np.maximum(np.abs(s) - .018, o); roll = np.hypot(s, o + .010) - .023; tw = np.sin((u * 1.1 + v * 1.4) * 95)
    return [Shape(d, lambda k: W.weave(u[k], v[k], 1.02, 1.42, ((0, .71),), ((.42, .36), (.42, 1.06), (.62, .71), (.80, .40), (.80, 1.02))) * (.86 + .16 * bumps(p[k], 5) + .10 * speck(p[k], 70))[:, None], lambda k: np.clip(.25 + .3 * np.sin(v[k] * 900) * .5 + .3 * np.sin(u[k] * 640) * .5, 0, .6), (0, .92)), Shape(roll, lambda k: np.where((tw[k] > 0)[:, None], W.GOLD * .85, W.INDIGO), lambda k: 1 - step(0, .5, np.abs(tw[k])), (0, .85))]
def feet(p):
    r = np.linalg.norm(p, axis=1); m = fold(p); c = np.array([.30, -.83, .12]); u = unit(c); q = frame(c, u, (0, 0, 1))[0](m); a = np.hypot(q[:, 0], q[:, 1]); d = np.maximum(np.maximum(a - .205, q[:, 2] - .095), -.2 - q[:, 2]); g = np.minimum(np.maximum(np.abs(a - .216) - .022, np.abs(q[:, 2]) - .040), np.hypot(a - .234, np.abs(q[:, 2]) - .036) - .013); n = np.min([ellipsoid(m - (frame(c, u, (0, 0, 1))[1] @ np.array([np.cos(t) * .180, np.sin(t) * .180, .060]) + c), (0, 0, 0), (.060, .050, .060)) for t in (-.75, 0, .75)], 0); c_ = lambda x: np.maximum(x, r - .975)
    return [Shape(c_(d), lambda k: hide(p[k], SKIN * .72, .05), lambda k: creases(p[k], .05), FUR), Shape(c_(n), lambda k: np.array([84, 72, 61.]) * (1.1 + .3 * bumps(p[k], 14))[:, None], None, (0, .62)), Shape(c_(g), lambda k: W.gold(p[k]), lambda k: dents(p[k], .034) * .3, MG)]
PC = at(1.36, .10); PAD = Move(W.SH + [.10, .10, 0], W.PM, PC * .80, frame((0, 0, 0), PC, (0, 0, 1))[1], (.98, .98, 1.05))
def closed_parts():
    n = 'all'; front = lambda p: np.maximum.reduce([-p[:, 2] + .15, p[:, 1] - .74, .10 - p[:, 1], np.linalg.norm(p, axis=1) - .940]); G_ = G.parts(); fitted(G_); g = {q.name: q for q in G_}
    P = [piece('pelt', pelt(.850), *BOX, .012, 3000, n, detail=.35, wear=(0, 0)), piece('plates', plates(.918, bare=bare), *BOX, .0080, 13000, n, detail=1.3, wear=(.2, .3)), piece('shield', shield, *BOX, .0072, 12000, n, detail=1.5, wear=(.25, .35)), piece('tusk_l', tusks(1, False), *BOX, .0076, 4000, n, wear=(0, .15)), piece('tusk_r', tusks(-1, True), *BOX, .0072, 5500, n, detail=1.1, wear=(.2, .2)), carry(g['head'], FACE, n, faces=6000, cut=front, detail=1.2), piece('nose', nose, *BOX, .0076, 4500, n, detail=1.1, wear=(0, .1)), piece('helmet', helmet, *BOX, .0076, 11000, n, detail=1.2, wear=(.3, .3)), mane(), piece('back', back, *BOX, .0078, 12000, n, detail=1.5, wear=(0, .1)), piece('feet', feet, *BOX, .0082, 5000, n, detail=1., wear=(.2, .25)),
        locks('cheeks', lambda lon, lat, p: (np.abs(lon) > .66 - .25 * (lat < .22)) & (np.abs(lon) < .98) & (lat > .06) & (lat < .56), n, 5500, .925, L=.19, n=3000, seed=7, rim=.975, rad=(.022, .034))]
    q = carry(mon('pauldron_l'), PAD, n, faces=6000, clip=.99, detail=1.2); return thin(P + [q, other(q, n)], 82000)

# ---- open
UP = 1.36; Y0 = -UP
HEAD = Move((0, 2.22, .10), np.eye(3), (0, .72, .16), np.eye(3), .94)
def arm_(s): return Move(W.SH * [s, 1, 1], np.eye(3), (s * .80, .40, .08), np.eye(3), .92)
LEGS = Move((0, 0, 0), np.eye(3), (0, Y0, 0), np.eye(3), (.92, .84, .92))
def belt(p):
    r, lon, lat, n = polar(p); w = .012 * np.sin(lon * 5 + 1) + .008 * np.sin(lon * 9); yy = lat * .9 + .34 - w * .5; f = np.sin((yy + w) * 105); d = np.maximum(np.abs(r - .915 - .005 * f) - .030, np.abs(yy) - .095); c = at(0, -.36); q = frame(c * .955, c)[0](p); bk, ring, gem, bt = W.buckle(q); return [Shape(d, lambda k: np.where((np.abs(yy[k]) > .072)[:, None], W.OCHRE, W.MADDER * 1.05) * (.80 + .16 * f[k] + .10 * speck(p[k], 60))[:, None], lambda k: np.clip(-.7 * f[k], 0, .8), (0, .85)), Shape(np.minimum(bk, ring), lambda k: W.gold(p[k]), lambda k: np.maximum(dents(p[k], .03) * .3, 1 - step(.002, .006, bt[k])), MG), Shape(gem, lambda k: W.stone(p[k]), None, (0, .16))]
HEM = -.98; TOP = .74
def hang(p):
    x, y, z = p.T; a = np.arctan2(x, -z); up = np.sqrt(np.clip(.955**2 - np.clip(y, 0, .9)**2, .05, 1)); R = np.where(y > 0, up, .955 + .10 * np.clip(-y, 0, 1.2)); s = (np.hypot(x, z) - R - .038 * np.sin(a * 7 + .6) * step(.10, -.6, y) * step(1.15, .85, np.abs(a))) * np.where(y > 0, np.clip(up / .955, .55, 1), .95); lat = np.arcsin(np.clip(y / .955, -1, 1)); t = np.where(y > 0, lat * .955, y); T = np.arcsin(TOP) * .955; return s, a / 1.0, (t - HEM) / (T - HEM)
def cloak(p):
    s, u, v = hang(p); o = np.maximum((np.abs(u) - 1) * .85, np.maximum(-v, v - 1) * 1.7); o = np.where(p[:, 2] > .3, .5, o); d = np.maximum(np.abs(s) - .015, o); roll = np.hypot(s, o + .010) - .021; tw = np.sin((u + v * 2) * 120); return [Shape(d, lambda k: W.weave(u[k], v[k]) * (.86 + .16 * bumps(p[k], 5) + .10 * speck(p[k], 70))[:, None], lambda k: np.clip(.25 + .3 * np.sin(v[k] * 1230) * .5 + .3 * np.sin(u[k] * 460) * .5, 0, .6), (0, .92)), Shape(roll, lambda k: np.where((tw[k] > 0)[:, None], W.GOLD * .85, W.INDIGO), lambda k: 1 - step(0, .5, np.abs(tw[k])), (0, .85))]
def open_parts():
    P = [piece('pelt', pelt(.850), (-.95, -.95, -.95), (.95, .95, .95), .012, 4500, 'body', detail=.4, wear=(0, 0)), piece('plates', plates(.872, -1.02, 1.0), *BOX, .0080, 17000, 'body', detail=1.4, wear=(.2, .3)), piece('belt', belt, (-1.05, -.7, -1.05), (1.05, .05, 1.12), .0078, 8000, 'body', detail=1.1, wear=(.1, .2)), piece('cloak', cloak, (-1.15, -1.03, -1.15), (1.15, .82, .1), .0100, 13000, 'cloak', detail=1.5, wear=(0, .1)),
        locks('mantle', lambda lon, lat, p: (lat > .62) & (p[:, 2] < .70), 'body', 13000, .880, L=.34, n=900, seed=5, rad=(.032, .046))]
    P += [carry(mon(k), HEAD, 'head', faces=f, detail=d) for k, f, d in (('head', 9000, 1.1), ('nose', 6500, 1.), ('tusk_l', 5000, 1.), ('tusk_r', 6000, 1.1), ('plate', 4500, 1.2), ('tuft', 7000, .8), ('helmet', 9000, 1.2), ('crest', 7000, .8))]
    P.append(piece('neck', pelt(0, lambda p: limb(p, [(0, .35, .02), (0, .74, .20), (0, .96, .40)], (.46, .36, .28))[0]), (-.6, -.2, -.6), (.6, 1.3, .9), .012, 2500, 'head', detail=.5, wear=(0, 0)))
    for s, side, L in ((-1, 'r', W.AR), (1, 'l', W.AL)):
        m = arm_(s); node = 'arm_' + side; q = m.on(np.array([L[0] - [s * .25, .12, 0], *L])); P.append(piece(node, pelt(0, lambda p, q=q: limb(p, q, (.215, .215, .172, .138), 5)[0]), tuple(q.min(0) - .3), tuple(q.max(0) + .3), .0110, 3500, node, detail=.6, wear=(0, 0))); P += [carry(mon(k), m, node, faces=f, detail=d) for k, f, d in (('pauldron_' + side, 6000, 1.1), ('fist_' + side, 7000, 1.), *((('mace', 9000, 1.1), ('knot', 2000, .8)) if side == 'r' else (('shield', 10000, 1.3),)))]
        cut = lambda p, s=s: np.maximum(p[:, 1] + .52, .01 - p[:, 0] * s); leg = 'leg_' + side; P += [carry(mon(k), LEGS, leg, k + '_' + side, faces=f, detail=d, cut=cut) for k, f, d in (('hide', 3500, .8), ('shanks', 3000, .8), ('greaves', 4500, 1.))]
    return thin(P, 158000)
def S_(v, s): return np.asarray(v, float) * [s, 1, 1]
MOVES = dict(head=dict(at=(0, .60, .10), fold=(0, -.34, -.06), turn=(0, .25)), arm_r=dict(at=(-.80, .40, .08), fold=(.20, -.10, -.30), turn=(1, -.6)), arm_l=dict(at=(.80, .40, .08), fold=(-.20, -.10, -.30), turn=(1, .6)), cloak=dict(at=(0, .60, -.60), fold=(0, .30, .10)), leg_r=dict(at=(-.32, -.55, .0), fold=(.05, .42, 0)), leg_l=dict(at=(.32, -.55, .0), fold=(-.05, .42, 0)))
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.2, rough=.55)
