"""
Gurzhan's ball, the game's own design. Closed: the mammoth rolled up in its own carpet, the gold plate and the eyes in front,
the trunk let down between the tusks, which lie round the sides; a war drum on each flank, its long hair and four gold-ringed
feet drawn in below. Open: it stands up on them, the head swings out, the drums rise to its shoulders.
What is the same on the monster (tools/monsters/gurzhan.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters'))
from creature import *
from creature import carry as moved
G = load(os.path.join(HERE, '..', 'monsters', 'gurzhan.py'), 'mammoth')
import beast
FD, FC, FT, GOLD, MG, FUR = G.FD, G.FC, G.FT, G.GOLD, G.MG, G.FUR
RIM = .978; BOX = ((-1.02, -1.02, -1.02), (1.02, 1.02, 1.02))
def carry(q, m, node, *a, **k): r = moved(q, m, None, *a, **k); r.node = node; return r
def piece(name, shapes, lo, hi, cell, faces, node, **k): q = forge(name, shapes, lo, hi, cell, faces, None, **k); q.node = node; return q
def other(q, node, name=None): r = mirrored(q, name or q.name + '_r', None); r.node = node; return r
def thin(P, n):
    k = n / sum(q.faces for q in P)
    for q in P: q.faces = int(q.faces * k)
    fitted(P); return P
def at(lon, lat, r=1.): return np.array([np.sin(lon) * np.cos(lat), np.sin(lat), np.cos(lon) * np.cos(lat)]) * r
def polar(p): r = np.linalg.norm(p, axis=1); n = p / np.maximum(r, 1e-6)[:, None]; return r, np.arctan2(n[:, 0], n[:, 2]), np.arcsin(np.clip(n[:, 1], -1, 1)), n
def lay(p, c, up, R):
    r = np.linalg.norm(p, axis=1); n = p / np.maximum(r, 1e-6)[:, None]; c = unit(np.asarray(c, float)); u = np.asarray(up, float); u = unit(u - (u @ c) * c); a = np.arccos(np.clip(n @ c, -1, 1)); s = a / np.maximum(np.sin(a), .08); return np.stack([n @ np.cross(u, c) * s * R, n @ u * s * R, r - R], 1), a
def clip(f, r=RIM):
    def shapes(p):
        S = f(p); out = np.linalg.norm(p, axis=1) - r
        for s in S: s.d = np.maximum(s.d, out)
        return S
    return shapes
A = {}
def mon(name):
    if not A: P = G.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]

# ---- hair
def lie(p): x, y, z = p.T; n = unit(p); f = np.stack([.30 * np.sign(x) * (1 - np.abs(y)), -np.ones(len(p)), -.30 * np.ones(len(p))], 1); return unit(f - (f * n).sum(1, keepdims=True) * n * .92)
def pelt(R, shape=None):
    def shapes(p): f = lie(p); d = (np.linalg.norm(p, axis=1) - R if shape is None else shape(p)) - .012 * strands(p, f, 11, 4, 6); return [Shape(d, lambda k: furry(p[k], f[k], FD, FC, FT), lambda k: np.clip(.5 - .55 * hair(p[k], f[k]), 0, 1), FUR)]
    return shapes
def locks(name, keep, node, faces, R, L=.26, n=1200, seed=4, rim=None, rad=(.028, .042)):
    i = np.arange(n) + .5; y = 1 - 2 * i / n; a = np.pi * (1 + 5**.5) * i; P = np.stack([np.sqrt(1 - y * y) * np.sin(a), y, np.sqrt(1 - y * y) * np.cos(a)], 1); g = np.random.default_rng(seed); _, lon, lat, _ = polar(P); P = P[keep(lon, lat, P)]; P = unit(P + g.normal(0, .018, P.shape)); K = Locks(P * (R - .01), lie(P) + g.normal(0, .10, P.shape), L * g.uniform(.75, 1.25, len(P)) * np.interp(P[:, 1], [-1, -.7], [.5, 1]), g.uniform(*rad, len(P)), .28, P, seed); f = lambda p: [K.shape(p, FD, FC, FT)]; return piece(name, clip(f, rim) if rim else f, (-1.1, -1.1, -1.1), (1.1, 1.1, 1.1), .0095, faces, node, detail=.85)

# ---- the carpet, thrown over the ball: u across from the crown, v from the front to the back
def spread(p): r, lon, lat, n = polar(p); u = np.arctan2(n[:, 0], np.hypot(n[:, 1], n[:, 2]) * np.where(n[:, 1] > -.2, 1, 1)); v = np.arctan2(n[:, 2], n[:, 1]); return r, u, v, n   # v: 0 at the crown, positive to the front
VF, VB, UW = .60, -1.98, .84   # how far it comes down the front and the back, and to the sides
def rug(R, vf=VF, vb=VB, uw=UW):
    def shapes(p):
        r, u, v, n = spread(p); o = np.maximum(np.maximum(np.abs(u) - uw, v - vf), vb - v) * .9; wave = .008 * np.sin(v * 17) * step(.5, .8, np.abs(u)); d = np.maximum(np.abs(r - R - wave) - .020, o); roll = np.hypot(r - R - wave, o + .012) - .026; roll = np.where(n[:, 1] < -.9, 9., roll); k_ = (G.RV[1] - G.RV[0]) / (vf - vb); uu, vv = u * G.RU / uw, G.RV[0] + (v - vb) * k_; tw = np.sin((u + v) * 118); wv = lambda k: np.sin(u[k] * 520) * .5 + np.sin(v[k] * 520) * .5
        return [Shape(d, lambda k: G.knots(uu[k], vv[k]) * (.88 + .16 * bumps(p[k], 5) + .08 * speck(p[k], 60) + .05 * wv(k))[:, None], lambda k: np.clip(.25 + .3 * wv(k), 0, .6), (0, .92)), Shape(roll, lambda k: np.where((tw[k] > 0)[:, None], G.MADDER * .75, G.CREAM * .82), lambda k: 1 - step(0, .5, np.abs(tw[k])), (0, .9))]
    return shapes
def fringe(R, vf=VF, vb=VB, uw=UW):
    """Tassels along both sides and the front and back edges."""
    pt = lambda u, v, r: np.array([np.sin(u), np.cos(u) * np.cos(v), np.cos(u) * np.sin(v)]) * r; Q = [(pt(s * uw, v, R), pt(s * (uw + .125), v, R)) for s in (1, -1) for v in np.arange(vb + .05, vf, .094)] + [(pt(u, vb, R), pt(u * 1.02, vb - .125, R)) for u in np.arange(-uw + .06, uw, .088)]; Q, E = (np.array([q[i] for q in Q]) for i in (0, 1))
    from scipy.spatial import cKDTree
    T = cKDTree((Q + E) / 2)
    def shapes(p):
        _, j = T.query(p, k=3); d = np.full(len(p), 9.); tt = np.zeros(len(p)); w = np.zeros(len(p), int)
        for n in range(3): i = j[:, n]; e = E[i] - Q[i]; t = np.clip(((p - Q[i]) * e).sum(1) / (e * e).sum(1), 0, 1); r = np.interp(t, [0, .16, .26, .34, .7, 1], [.012, .027, .015, .024, .031, .027]); k = (np.linalg.norm(p - Q[i] - t[:, None] * e, axis=1) - r) * .9; f = k < d; d = np.where(f, k, d); tt = np.where(f, t, tt); w = np.where(f, i, w)
        a = np.sin(((p - Q[w]) @ np.array([31., 47., 39.])) * 4); return [Shape(d, lambda k: np.where((tt[k] < .30)[:, None], GOLD * .85, np.where((w[k] % 2 == 0)[:, None], G.MADDER, G.INDIGO * 1.2)) * (.9 + .22 * a[k] * (tt[k] > .3))[:, None], lambda k: np.clip(.4 - .5 * a[k], 0, 1) * (tt[k] > .32), (0, .85))]
    return shapes

# ---- closed
FO = np.array([0, 1.80, .98]); FF = at(0, .16); FACE = Move(FO, np.eye(3), (0, .20, .60), frame((0, 0, 0), (0, -.10, 1))[1], (1.62, 1.42, 1.10))
def tusk(s, lon, cap):
    """A tusk laid round the ball."""
    P = [at(s * a, b, r) for a, b, r in lon]; return clip(G.tusk(P, (.094, .092, .086, .076, .064, .054, .046), ((.12, .022), (.44, .012), (.48, .006)) if s > 0 else ((.20, .028),), cap))
LT = [(.36, -.20, .84), (.52, -.44, .875), (.80, -.60, .895), (1.15, -.58, .905), (1.45, -.40, .912), (1.62, -.14, .920), (1.52, .02, .925)]; RT = [(.36, -.20, .84), (.52, -.44, .875), (.80, -.60, .895), (1.12, -.62, .900)]
def nose(p):
    c = curve([at(0, .16, .80), at(0, -.12, .875), at(0, -.42, .885), at(.02, -.74, .885), at(.10, -1.02, .885), at(.34, -1.18, .885), at(.75, -1.16, .885)], 8); R = thick(len(c), .185, .170, .145, .120, .100, .084, .070); d, t = chain(p, c, R); ring = np.sin(t * 118 + 1.4 * bumps(p, 6)); d = np.maximum(d + .0055 * ring, np.linalg.norm(p, axis=1) - RIM); return [Shape(d, lambda k: hide(p[k], G.SKIN * 1.02, .05) * (1 + .13 * ring[k])[:, None], lambda k: np.maximum(np.clip(-.9 * ring[k] - .1, 0, 1), creases(p[k], .05) * .5), (0, .74))]
CD = at(1.42, .27); DRUM = Move(G.DC, G.DM, CD * .905, frame((0, 0, 0), CD, (0, 0, 1))[1], (1.30, 1.30, .8))
FOOT = [at(s * .62, -.98 if f else -1.02, .80) * [1, 1, 1 if f else -1] for s in (1, -1) for f in (1, 0)]
def feet(p):
    """Four feet tucked in below, gold rings round them."""
    d = np.full(len(p), 9.); g = np.full(len(p), 9.); n = np.full(len(p), 9.); r = np.linalg.norm(p, axis=1)
    for c in FOOT:
        u = unit(c); q = frame(c, u, (0, 0, 1))[0](p); a = np.hypot(q[:, 0], q[:, 1]); d = np.minimum(d, np.maximum(np.maximum(a - .185 + .02 * np.clip(q[:, 2] / .1, -1, 1), q[:, 2] - .145), -.2 - q[:, 2])); g = np.minimum(g, np.maximum(np.abs(a - .196) - .020, np.abs(q[:, 2] - .035) - .036)); g = np.minimum(g, np.hypot(a - .212, np.abs(q[:, 2] - .035) - .032) - .012)
        z = np.sign(c[2]); 
        for t in (-.7, 0, .7): o = frame(c + u * .145, u, (0, 0, 1))[1] @ np.array([z * np.cos(t) * .165, np.sin(t) * .165, -.03]) + c + u * .145; n = np.minimum(n, ellipsoid(p - o, (0, 0, 0), (.052, .052, .052)))
    c_ = lambda x: np.maximum(x, r - RIM); return [Shape(c_(d), lambda k: hide(p[k], G.SKIN * .72, .05), lambda k: creases(p[k], .05), FUR), Shape(c_(n), lambda k: np.array([84, 72, 61.]) * (1.1 + .3 * bumps(p[k], 14))[:, None], None, (0, .62)), Shape(c_(g), lambda k: beaten(p[k], GOLD, .034, .4), lambda k: dents(p[k], .034) * .3, MG)]
PB = [(-.4, .285), (.10, .262), (.215, .165), (.205, .02), (.135, -.10), (.105, -.20), (0, -.285), (-.4, -.285)]; BC = at(0, .47)
def brow(p):
    """The gold plate, bent over the brow."""
    q, _ = lay(p, BC, (0, 1, 0), .95); m = np.c_[np.abs(q[:, 0]), q[:, 1:]]; x, y, h = m.T; o = np.maximum(poly(x, y, PB), -p[:, 2]); s = np.abs(h + .010) - .026; d = np.maximum(s, o) * .95; edge = np.maximum(np.hypot(o + .012, h - .014) - .018, -9); r = np.hypot(q[:, 0], y - .06); g = ellipsoid(np.c_[q[:, 0], y - .06, h - .014], (0, 0, 0), (.066, .080, .030)); st = np.hypot((np.hypot(q[:, 0] / .066, (y - .06) / .080) - 1.08) * .07, h - .012) - .015; ln = np.minimum(np.abs(G.buta(x - .115, y - .02, .130)), np.abs(G.buta(x - .030, y + .215, .085))); peb = np.min([np.sqrt((x - a)**2 + (y - b)**2 + (h - .014)**2) for a, b in ((.115, .205), (.165, .10), (.150, -.02), (0, .215), (0, -.10), (0, -.215))], 0) - .017
    return [Shape(d, lambda k: beaten(p[k], GOLD, .036, .3), lambda k: np.maximum(dents(p[k], .036) * .3, 1 - step(.003, .008, ln[k])), MG), Shape(np.minimum(edge, st), lambda k: beaten(p[k], GOLD * 1.08, .024, .3), None, MG), Shape(np.minimum(g, peb), lambda k: (G.TURQ * (.85 + .3 * bumps(p[k], 16) - .25 * (np.abs(bumps(p[k], 24)) < .05))[:, None], np.full(len(np.atleast_1d(k)), .18)), None, (0, .16))]
def closed_parts():
    n = 'all'; front = lambda p: np.maximum.reduce([-p[:, 2] + .15, np.abs(p[:, 0]) - .70 - .3 * np.maximum(0, -p[:, 1]), p[:, 1] - .80 * np.ones(len(p)), -.36 - p[:, 1], np.linalg.norm(p, axis=1) - .955]); P = [piece('pelt', pelt(.848), *BOX, .012, 4000, n, detail=.4, wear=(0, 0)), locks('locks', lambda lon, lat, p: (spread(p)[1].__abs__() > UW - .10) & (lat > -1.25) & (np.abs(lon) > .55) & ((np.arccos(np.clip(np.c_[np.abs(p[:, 0]), p[:, 1:]] @ CD, -1, 1)) > .40) & (np.arccos(np.clip(np.c_[np.abs(p[:, 0]), p[:, 1:]] @ unit(CD + [0, .32, 0]), -1, 1)) > .46) & (np.arccos(np.clip(np.c_[np.abs(p[:, 0]), p[:, 1:]] @ at(1.42, .52), -1, 1)) > .34)) | (lat < -.25) & (np.abs(lon) > .40), n, 14000, .845, rim=.958), locks('forelock', lambda lon, lat, p: (np.abs(lon) < 1.0) & (lat > .46) & (lat < .92) & (np.hypot(lon * np.cos(lat), (lat - .47) * .8) > .19), n, 8000, .930, L=.20, n=3200, seed=7, rim=.984, rad=(.022, .034)), piece('rug', rug(.922), *BOX, .0078, 15000, n, detail=1.5, wear=(0, .1)), piece('fringe', clip(fringe(.925)), *BOX, .0078, 7000, n, detail=.9)]
    P += [carry(mon('head'), FACE, n, faces=10000, cut=front, detail=1.3), piece('plate', clip(brow, .985), *BOX, .0064, 7000, n, detail=1.4, wear=(.35, .35)), piece('nose', nose, *BOX, .0078, 6000, n, detail=1.1, wear=(0, .1)), piece('tusk_l', tusk(1, LT, .92), *BOX, .0076, 5000, n, wear=(0, .15)), piece('tusk_r', tusk(-1, RT, .88), *BOX, .0076, 3500, n, wear=(0, .15)), piece('feet', feet, *BOX, .0082, 7000, n, detail=1., wear=(.2, .25))]
    q = carry(mon('drum_l'), DRUM, n, faces=6500, clip=1.0, detail=1.3); return thin(P + [q, other(q, n)], 78000)

# ---- open
UP = 1.26; K = 1.16; Y0 = -UP
BODY = Move((0, 0, 0), np.eye(3), (0, Y0, .0), np.eye(3), K)
HEAD = Move((0, 1.62, .62), np.eye(3), (0, .46, .62), np.eye(3), 1.12)
def on(q): return BODY.on(np.asarray(q, float))
def open_parts():
    P = [piece('pelt', pelt(.86), (-.95, -.95, -.95), (.95, .95, .95), .012, 6000, 'body', detail=.5, wear=(0, 0)), locks('locks', lambda lon, lat, p: (np.abs(spread(p)[1]) > UW - .10) & (lat > -.95) | (lat < .10) & (lat > -.95) | (spread(p)[2] > VF - .02) & (lat > -.9), 'body', 26000, .86, L=.36, n=1100), piece('rug', rug(.905, VF - .10, -1.72), *BOX, .0082, 15000, 'body', detail=1.4, wear=(0, .1)), piece('fringe', fringe(.905, VF - .10, -1.72), (-1.1, -1.1, -1.1), (1.1, 1.1, 1.1), .0082, 7000, 'body', detail=.9)]
    P += [carry(mon(k), HEAD, 'head', faces=f, detail=d) for k, f, d in (('head', 10000, 1.2), ('nose', 6500, 1.), ('tusk_l', 5000, 1.), ('tusk_r', 3500, 1.), ('plate', 6000, 1.3), ('tuft', 9000, .8))]
    neck = piece('neck', pelt(0, lambda p: limb(p, [(0, .10, .30), (0, .42, .62), (0, .70, .86)], (.52, .42, .30))[0]), (-.6, -.5, -.3), (.6, 1.1, 1.2), .012, 2500, 'head', detail=.5, wear=(0, 0)); P.append(neck)
    for name, J, s in (('leg_fl', G.FL, 1), ('leg_fr', G.FL, -1), ('leg_bl', G.HL, 1), ('leg_br', G.HL, -1)):
        j = [on(np.array(q) * [s, 1, 1]) for q in J[s]]; j = [q * ([1.12, 1, .92] if 'f' in name else [1.12, 1, .66]) for q in j]; r0 = .30 if 'f' in name else .225
        def shapes(p, j=j, r0=r0):
            d = limb(p, j, (r0, .235, .205, .215))[0]; d = np.maximum(d, Y0 - p[:, 1]); f = np.tile([0, -1., 0], (len(p), 1)); low = step(-.86, -1.0, p[:, 1]); E = np.array([j[3][0], Y0, j[3][2]]); n = np.min([ellipsoid(frame(E + [np.sin(t) * .20, .07, np.cos(t) * .20], (np.sin(t), 0, np.cos(t)))[0](p), (0, 0, 0), (.068, .072, .036)) for t in (-.62, 0, .62)], 0); n = np.maximum(n, Y0 - p[:, 1]); a = np.maximum(np.abs(d - .014) - .024, np.abs(p[:, 1] + .90) - .046); a = np.minimum(a, np.maximum(np.hypot(np.abs(d - .036), np.abs(p[:, 1] + .90) - .042) - .015, -9))
            return [Shape(d - .008 * strands(p, f, 12, 4, 6) * (1 - low), lambda k: lerp(furry(p[k], f[k], FD, FC, FT), hide(p[k], G.SKIN * .72, .05), low[k]), lambda k: np.clip(.45 - .5 * hair(p[k], f[k]), 0, 1) * (1 - low[k]) + creases(p[k], .05) * low[k], FUR), Shape(n, lambda k: np.array([84, 72, 61.]) * (1.1 + .3 * bumps(p[k], 14))[:, None], None, (0, .62)), Shape(a, lambda k: beaten(p[k], GOLD, .034, .4), lambda k: dents(p[k], .034) * .3, MG)]
        P.append(piece(name, shapes, (min(j[3][0], j[0][0]) - .45, Y0 - .02, j[3][2] - .5), (max(j[3][0], j[0][0]) + .45, .3, j[3][2] + .5), .0098, 4200, name, detail=.9, wear=(.1, .15)))
    c = at(1.02, .62, .93); q = carry(mon('drum_l'), Move(G.DC, G.DM, c + unit(c) * .10, frame((0, 0, 0), unit(c * [1, .9, 1]), (0, 0, 1))[1], 1.22), 'drum_l', faces=7000, detail=1.2); P += [q, other(q, 'drum_r', 'drum_r')]
    P.append(carry(mon('tail'), Move(G.TAIL[0], np.eye(3), (0, .16, -.86), np.eye(3), 1.05), 'tail', faces=3500)); return thin(P, 126000)
F = np.array([-1, 1, 1.]); J = lambda s, L, z: on(np.array(L[s][0]) * [s, 1, 1]) * [1.12, 1, z]
MOVES = dict(head=dict(at=(0, .46, .62), fold=(0, .02, .05), turn=(0, .5)), tail=dict(at=(0, .16, -.86), fold=(0, .02, -.45)), drum_l=dict(at=at(1.02, .62, 1.03), fold=at(1.25, .3, .55)), drum_r=dict(at=at(1.02, .62, 1.03) * F, fold=at(1.25, .3, .55) * F))
for n, s, L, z in (('leg_fl', 1, G.FL, .92), ('leg_fr', -1, G.FL, .92), ('leg_bl', 1, G.HL, .66), ('leg_br', -1, G.HL, .66)): c = J(s, L, z); MOVES[n] = dict(at=c, fold=c * [.55, 1, .55] + [0, .42, 0])
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.1, rough=.6)
