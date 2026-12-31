"""
Yelvorn's ball, the game's own design. Closed: the stag curled up asleep on the wind, its head laid along its own flank with
one eye open, the hair of its neck running round under it, four red-wound legs tucked in; the antlers lie back over the crown,
the cloak of leaves covers the rest, and the silk streamers are wound round everything. Open: it stands up on its thin legs,
the neck comes up, the antlers and the streamers fly out behind.
What is the same on the monster (tools/monsters/yelvorn.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters'))
from creature import *
from creature import carry as moved
Y = load(os.path.join(HERE, '..', 'monsters', 'yelvorn.py'), 'stag')
import beast
FD, FC, FT, SOOT, RED, BRONZE, MB, FUR = Y.FD, Y.FC, Y.FT, Y.SOOT, Y.RED, Y.BRONZE, Y.MB, Y.FUR
RIM = .978; BOX = ((-1.02, -1.02, -1.02), (1.02, 1.02, 1.02))
def carry(q, m, node, *a, **k):
    r = moved(q, m, None, *a, **k); r.node = node
    if isinstance(m, Wrap): r.lo, r.hi = BOX   # (bent round the ball its corners say nothing about where it ends)
    return r
def piece(name, shapes, lo, hi, cell, faces, node, **k): q = forge(name, shapes, lo, hi, cell, faces, None, **k); q.node = node; return q
def thin(P, n):
    k = n / sum(q.faces for q in P)
    for q in P: q.faces = int(q.faces * k)
    fitted(P); return P
def at(lon, lat, r=1.): return np.array([np.sin(lon) * np.cos(lat), np.sin(lat), np.cos(lon) * np.cos(lat)]) * r
def ab(a, b, r=1.):
    """The spot `a` to the right and `b` up from the middle of the front, both as angles along the ball."""
    a, b = np.asarray(a, float), np.asarray(b, float); w = np.hypot(a, b); k = np.sin(w) / np.maximum(w, 1e-6); return np.stack([a * k, b * k, np.cos(w)], -1) * np.asarray(r)[..., None]
def off(p): n = unit(p); w = np.arccos(np.clip(n[:, 2], -1, 1)); k = w / np.maximum(np.hypot(n[:, 0], n[:, 1]), 1e-6); return n[:, 0] * k, n[:, 1] * k
def clip(f, r=RIM):
    def shapes(p):
        S = f(p); out = np.linalg.norm(p, axis=1) - r
        for s in S: s.d = np.maximum(s.d, out)
        return S
    return shapes
class Wrap:
    """Lays a piece on the ball: its point `a` with axes A (across, up, out) comes to the skin about direction c; it bends with the ball."""
    def __init__(m, a, A, c, up, R, s, sh=1., rise=None): m.a, m.A, m.c, m.R, m.k, m.sh, m.rise = np.asarray(a, float), np.asarray(A, float), unit(np.asarray(c, float)), R, s, sh, rise; u = np.asarray(up, float); m.u = unit(u - (u @ m.c) * m.c); m.x = np.cross(m.u, m.c); m.s = np.array([s, s, sh])
    def back(m, p):
        r = np.linalg.norm(p, axis=1); n = p / np.maximum(r, 1e-6)[:, None]; w = np.arccos(np.clip(n @ m.c, -1, 1)); k = w / np.maximum(np.sin(w), .08) * m.R; q = np.stack([n @ m.x * k, n @ m.u * k, r - m.R], 1) / m.s
        if m.rise is not None: q[:, 2] -= m.rise(q)
        q[w > 1.9] = 50.; return m.a + q @ m.A.T
    def on(m, q):
        v = (np.asarray(q, float) - m.a) @ m.A
        if m.rise is not None: v = v + np.stack([0 * v[:, 0], 0 * v[:, 0], m.rise(v)], 1)
        v = v * m.s; w = np.hypot(v[:, 0], v[:, 1]) / m.R; k = np.sin(w) / np.maximum(w, 1e-6) / m.R; return ((m.x * v[:, :1] + m.u * v[:, 1:2]) * k[:, None] + m.c * np.cos(w)[:, None]) * (m.R + v[:, 2:])
A = {}
def mon(name):
    if not A: P = Y.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
def seeds(n, seed, jit=.02): i = np.arange(n) + .5; y = 1 - 2 * i / n; a = np.pi * (1 + 5**.5) * i; g = np.random.default_rng(seed); return unit(np.stack([np.sqrt(1 - y * y) * np.sin(a), y, np.sqrt(1 - y * y) * np.cos(a)], 1) + g.normal(0, jit, (n, 3))), g
def flat(f, n): return unit(f - (f * n).sum(1, keepdims=True) * n * .92)

# ---- legs: thin, dark below, wound with red cord, a bronze ring over the hoof
def leg(P, R, hs=1., side=(1., 0, 0), wind=(.42, .74), ring=.83, dark=.38, seed=1, n=8, rim=None, fur=(FD, FC, FT), shod=False):
    C = curve(P, n); rr = thick(len(C), *R); H = C[-1]; hz = unit(C[-1] - C[-3]); hin, HM = frame(H, -hz, side); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]; ln = L[-1]; T = unit(np.gradient(C, axis=0)); g = np.random.default_rng(seed); m = 30; a = g.uniform(0, 2 * np.pi, m); w = HM[:, 0] * np.cos(a)[:, None] + HM[:, 1] * np.sin(a)[:, None]; root = C[np.searchsorted(L, ln * (ring + .06))]; K = Locks(root + w * rr[-2] * .8, hz + w * .5, g.uniform(.10, .15, m) * hs, g.uniform(.015, .022, m) * hs, .3, w, seed)
    def shapes(p):
        d, t = chain(p, C, rr); i = np.clip(np.round(t * (len(C) - 1)).astype(int), 0, len(C) - 1); f = T[i]; u = np.interp(t * (len(C) - 1), np.arange(len(C)), L) / ln; q = hin(p) / hs; y = q[:, 2] + .07; fr = -q[:, 1]; k = np.hypot(q[:, 0], fr * .88); h = np.maximum(np.maximum(k - .116 + .26 * y, y - .155), -y) * .9; h = -melt(-h, np.maximum(np.abs(q[:, 0]) - .012, .015 - fr), .012) * hs; low = step(dark, dark + .14, u); X = unit(np.cross(f, [.3, .9, .2])); v = p - C[i]; an = np.arctan2((v * np.cross(f, X)).sum(1), (v * X).sum(1)); tw = np.cos(u * ln / .025 * 2 * np.pi + an); on = np.maximum(np.abs(d - .006) - .012, np.maximum(wind[0] - u, u - wind[1]) * ln) - .0045 * tw; br = np.minimum(np.maximum(np.abs(d - .012) - .016, np.abs(u - ring) * ln - .026), np.hypot(d - .026, np.abs(u - ring) * ln - .026) - .010)
        S = [Shape(d - .004 * strands(p, f, 16, 4, 6), lambda k: lerp(furry(p[k], f[k], *fur), furry(p[k], f[k], SOOT * .6, SOOT * 1.25, SOOT * 1.9), low[k]), lambda k: np.clip(.4 - .5 * hair(p[k], f[k]), 0, 1), FUR), Shape(h, lambda k: beaten(p[k], BRONZE, .030, .5, 1.2), lambda k: dents(p[k], .03) * .4, MB) if shod else Shape(h, lambda k: ramp(np.clip(.4 + .5 * bumps(p[k] * [1, 5, 1], 7) + 2.6 * y[k], 0, 1), (30, 34, 30), (58, 64, 54), (112, 114, 96)), lambda k: .5 * np.clip(np.sin(y[k] * 150 + 2 * bumps(p[k], 9)), 0, 1), (0, .36)), K.shape(p, SOOT, FC * .8, FT),
            Shape(on, lambda k: RED * (.84 + .2 * tw[k] + .08 * speck(p[k], 50))[:, None], lambda k: np.clip(-tw[k], 0, 1), (0, .68)), Shape(br, lambda k: beaten(p[k], BRONZE * 1.05, .024, .4, .9), lambda k: dents(p[k], .024) * .4, MB)]
        return S
    return clip(shapes, rim) if rim else shapes

# ---- closed: its head lies half on its side, the muzzle to the left and down, the brow and the nose turned out a little
_t = .40; LEAN = np.array([-np.sin(_t), np.cos(_t), 0]); _f = unit(np.array([0, -.33, .945])); _u = np.cross(_f, [1., 0, 0]); _q = .62; _o = np.array([1., 0, 0]) * np.cos(_q) + _f * np.sin(_q); HA = np.stack([np.cross(_u, _o), _u, _o], 1); HR = .800
FACE = Wrap((0, 2.115, 1.08), HA, (.10, .02, 1), LEAN, HR, 1.22, .98, lambda q: .42 * q[:, 0])
def spot(q, r=None): v = FACE.on(np.atleast_2d(q))[0]; return v if r is None else unit(v) * r
def noear(p): m = FACE.back(p); a, b = np.array([.165, 2.252, .784]), np.array([.40, 2.31, .66]); e = b - a; t = np.clip((m - a) @ e / (e @ e), 0, 1); return np.maximum(.080 - np.linalg.norm(m - a - t[:, None] * e, axis=1), -9)
def around(p):
    """How the hair lies on the front: from behind the cheek down and round under the chin."""
    a, b = off(p); x, y = a + .20, b + .22; n = unit(p); return flat(np.stack([y - .25 * x, -x - .25 * y, 0 * x], 1), n)
def pelt(R): 
    def shapes(p): f = around(p); return [Shape(np.linalg.norm(p, axis=1) - R - .010 * strands(p, f, 12, 4, 6), lambda k: furry(p[k], f[k], FD, FC, FT), lambda k: np.clip(.5 - .55 * hair(p[k], f[k]), 0, 1), FUR)]
    return shapes
def locks(name, P, way, R, L, rad, faces, node, seed, rim=None, cols=(FD, FC, FT), box=1.15): g = np.random.default_rng(seed); K = Locks(P * (R - .01), way + g.normal(0, .10, P.shape), L * g.uniform(.75, 1.25, len(P)), g.uniform(*rad, len(P)), .30, P, seed); f = lambda p: [K.shape(p, *cols)]; return piece(name, clip(f, rim) if rim else f, (-box,) * 3, (box,) * 3, .0095, faces, node, detail=.85, wear=(0, .06))
def earfoot(p):
    """Below zero under its ear."""
    o = spot((.17, 2.262, .775), .925); n = unit(o); a, b = off(o[None]); to = ab(a + .40, b + .30)[0]; e = frame(o, n, to - n * (to @ n))[0](p); w = .088 * np.sin(np.pi * np.clip(e[:, 0] / .31, .04, 1)**.8); return np.maximum(np.maximum(np.abs(e[:, 1]) - w, np.abs(e[:, 0] - .15) - .15), -e[:, 2] - .3)
def ear():
    o = spot((.17, 2.262, .775), .925); n = unit(o); a, b = off(o[None]); to = ab(a + .40, b + .30)[0]; into, M = frame(o, n, to - n * (to @ n))
    def shapes(p):
        r = np.linalg.norm(p, axis=1); e = into(p); L = .31; w = .088 * np.sin(np.pi * np.clip(e[:, 0] / L, .04, 1)**.8); out = np.hypot(np.maximum(np.abs(e[:, 1]) - w, 0), np.maximum(-e[:, 0], np.maximum(e[:, 0] - L * .94, 0))) + np.minimum(np.abs(e[:, 1]) - w, 0); h = r - .952 - .9 * e[:, 1]**2 / np.maximum(w, .02) * .9 + .10 * step(.05, -.02, e[:, 0]); d = np.maximum(np.maximum(out, np.abs(h) - .016), -e[:, 2] - .3) * .8; f = np.tile(M[:, 0], (len(p), 1)); inner = (h > .004) * step(0, .5, 1 - np.abs(e[:, 1]) / np.maximum(w, .01))
        return [Shape(d, lambda k: lerp(furry(p[k], f[k], FD, FC, FT), np.array([200, 152, 132.]), inner[k] * .85), lambda k: .4 * np.clip(-hair(p[k], f[k]), 0, 1), FUR)]
    return shapes
def window(p, w=1.):
    """Below zero on the front, where the head and the neck lie free of leaves."""
    a, b = off(p); x = np.where(a > 0, a / .94, a / 1.04); y = np.where(b > -.1, (b + .1) / .74, (b + .1) / 1.02); return (np.hypot(x, y) - w)
def cloth(P, way, R, seed, L=(.20, .30), W=(.044, .060), lift=.14, droop=.24): g = np.random.default_rng(seed); return leaves(P * R, way + g.normal(0, .15, P.shape), P, g.uniform(*L, len(P)), g.uniform(*W, len(P)), lift, droop, seed, .0065)
NAPE = ab(.90, -.10)   # the coat runs from here, round the ball, to the tail on the far side
LIGHT, DEEP = ((58, 88, 42), (112, 154, 64), (164, 192, 88), (216, 220, 130)), ((14, 42, 30), (34, 84, 50), (78, 130, 66), (158, 190, 104))
def cloak():
    P, g = seeds(3700, 12, .014); P = P[window(P) > 0]; away = P * (P @ NAPE)[:, None] - NAPE; a, b = off(P); rim_ = step(.30, .0, window(P)); inw = np.stack([-.5 * a, -.6 * np.ones(len(a)), .7 + 0 * a], 1); K = cloth(P, flat(unit(away) * (1 - rim_)[:, None] + inw * rim_[:, None], P), .900, 12); return clip(lambda p: [leafy(K, p, LIGHT, (222, 224, 160), Y.GILT, .14)], .962)
# the antlers, laid back over the crown: one to each side, green at their ends
R0 = tuple(off(spot((.10, 2.262, .87))[None])[i][0] for i in (0, 1)); g_ = lambda L, r: np.array([ab(a, b, k) for (a, b), k in zip(L, np.broadcast_to(r, len(L)))])
BOUGH = [(g_([R0, (.24, .52), (.06, .78), (-.22, .98), (-.55, 1.10), (-.90, 1.12)], (.870, .905, .912, .915, .918, .918)), (.066, .058, .050, .043, .033, .018)), (g_([(.17, .62), (-.06, .62), (-.26, .70), (-.40, .80)], (.905, .918, .922, .922)), (.040, .034, .026, .015)), (g_([(.02, .82), (.02, 1.10), (-.12, 1.38), (-.34, 1.58)], (.912, .918, .920, .920)), (.042, .036, .028, .016)),
         (g_([(R0[0] + .06, R0[1] + .02), (.55, .52), (.72, .76), (.78, 1.08), (.70, 1.42), (.48, 1.74), (.20, 1.95)], (.862, .905, .914, .918, .918, .918, .918)), (.064, .058, .052, .045, .037, .028, .017)), (g_([(.62, .60), (.86, .62), (1.06, .74), (1.20, .92)], (.910, .920, .922, .922)), (.040, .035, .027, .015)), (g_([(.77, 1.06), (1.02, 1.20), (1.20, 1.44), (1.24, 1.72)], (.916, .920, .922, .920)), (.040, .034, .026, .015))]
TUFTS = [(-.94, 1.12, .20), (-.62, 1.13, .15), (-.44, .84, .14), (-.36, 1.62, .18), (-.08, 1.32, .13), (.16, 2.02, .20), (.50, 1.72, .16), (1.24, .96, .16), (1.05, .72, .12), (1.26, 1.78, .19), (1.18, 1.42, .13)]
def green(T, seed=8):
    """Cushions of small dark leaves at these spots of the ball, this wide."""
    g = np.random.default_rng(seed); Q, W, N, L, H = [], [], [], [], []
    for a, b, r in T: o = ab(a, b); n = int(900 * r); x = unit(np.cross([.3, 1, .2], o)); y = np.cross(o, x); th = g.uniform(0, 2 * np.pi, n); k = np.sqrt(g.uniform(0, 1, n)); s = x * (np.cos(th) * k)[:, None] * r * 1.1 + y * (np.sin(th) * k)[:, None] * r * .85; v = unit(o + s); Q.append(v * (.972 - .034 * k**2 - g.uniform(0, .035, n))[:, None]); N.append(v); W.append(s / r + np.array([-.35, -.25, -.2]) + g.normal(0, .3, (n, 3))); L.append(g.uniform(.070, .115, n)); H.append(g.uniform(.017, .025, n))
    K = leaves(*map(np.concatenate, (Q, W, N, L, H)), .16, .24, 5, .0052, 6); return clip(lambda p: [leafy(K, p, DEEP, (190, 212, 140), Y.GILT, .04)], .992)
def hanging():
    A = []
    for a, b, l, k in ((-.30, .72, .10, 1.45), (-.78, 1.08, .13, 1.35), (1.04, .70, .11, 1.45), (1.33, 1.02, .12, 1.3), (-.30, 1.75, .14, 1.35), (1.30, 2.0, .13, 1.3)):
        o = ab(a, b, .925); n = unit(o); dn = unit(np.array([0, -1., 0]) - n * -n[1]); A.append((o, l * 1.0, k * .92, unit(dn - n * (l + .05) * .55)))
    return clip(Y.rung(A), .982)
AX = at(1.72, .10); _x = unit(np.cross(AX, [0, 1., 0])); _y = np.cross(_x, AX); _th = np.linspace(0, 2 * np.pi, 61); RP = (AX * np.cos(.94) + (_x * np.cos(_th)[:, None] + _y * np.sin(_th)[:, None]) * np.sin(.94)) * .930; RP[-1] = RP[0]
def rope(p): d, tw = Y.rope(p, RP, .046, 200); d = np.maximum(d, -earfoot(p) - .012); return [Shape(d, lambda k: RED * (.86 + .22 * np.clip(tw[k], -1, 1) + .08 * speck(p[k], 60))[:, None], lambda k: np.clip(-.9 * tw[k], 0, 1), (0, .66))]
def ringcut(m, top=.125, wide=.17):
    """Of the monster's cord keep the ring of jade and its tassels."""
    def cut(p): q = (m.back(p) - Y.RING) @ Y.RM; return np.maximum(np.maximum(q[:, 1] - top, np.abs(q[:, 0]) - wide), np.abs(q[:, 2] - .02) - .12) * m.s.min()
    return cut
_j = np.argmin(np.linalg.norm(RP - ab(.86, -.34, .930), axis=1)); JC = unit(unit(RP[_j]) + [0, -.115, .0]); JADE = Wrap(Y.RING, Y.RM, JC, (0, 1, 0), .938, 1.05, .9)
def ribbon(L, r=.966, w=(.030, .062, .072, .078), n=64):
    c = curve([at(a, b) for a, b in L], 12); u = np.linspace(0, 1, len(c)); t = np.linspace(0, 1, n); c = unit(np.stack([np.interp(t, u, c[:, k]) for k in range(3)], 1)); return c * (r - .012 * step(.06, 0, t))[:, None], np.cross(c, np.gradient(c, axis=0)), np.interp(t, [0, .08, .3, 1], w)
def silks(L, **k): return Y.silken(*map(np.array, zip(*[ribbon(q, **k) for q in L])))
WOUND = [[(.98, .30), (1.5, .52), (2.1, .34), (2.7, .56), (3.3, .42), (3.9, .60), (4.45, .42), (4.85, .50)], [(.92, -.02), (1.5, .06), (2.1, -.18), (2.7, .06), (3.3, -.20), (3.62, -.10)], [(1.08, -.55), (1.6, -.40), (2.2, -.66), (2.8, -.44), (3.4, -.70), (4.0, -.48), (4.5, -.62)]]
def tailed(): P, g = seeds(5000, 9); o = unit(-NAPE + [0, .16, 0]); w = np.arccos(np.clip(P @ o, -1, 1)); P = P[w < .20]; return P, flat((P - o) * 1.5 + [0, -.8, 0], P)
def closed_parts():
    n = 'all'; P, g = seeds(1500, 3); w = window(P); a, b = off(P); m = FACE.back(P * .9); on = np.maximum(Y.skull(fold(m)), 0); keep = (w < .16) & (on > .030 + .055 * step(1.25, 1.38, m[:, 2])) | (P[:, 1] < -.45); Q = P[keep]; W = around(Q); L = np.full(len(Q), .27)
    for f in (1., .8, .6, .4): e = np.maximum(Y.skull(fold(FACE.back(unit(Q + W * .27 * f) * .9))), 0) < .018; L = np.where(e, np.minimum(L, .27 * max(f - .22, 0)), L)   # (no hair over its eye)
    Q, W, L = Q[L > .08], W[L > .08], L[L > .08]
    k = dict(rim=RIM, dark=.10, ring=.80)
    return thin([piece('pelt', pelt(.846), *BOX, .012, 4000, n, detail=.5, wear=(0, 0)), locks('hair', Q, W, .858, L, (.026, .038), 24000, n, 3, .955), locks('tail', *tailed(), .945, .40, (.022, .034), 6000, n, 6, .985, (FD, FC * 1.06, FT)), carry(mon('head'), FACE, n, faces=15000, clip=.984, cut=noear, detail=1.3), carry(mon('diadem'), FACE, n, faces=4000, clip=.990, detail=1.3), piece('ear', ear(), *BOX, .0066, 2500, n, detail=1., wear=(0, .05)), piece('cloak', cloak(), *BOX, .0082, 30000, n, detail=1.05, wear=(0, .05)),
        piece('boughs', clip(Y.barked([(P_, R) for P_, R in BOUGH]), .985), *BOX, .0076, 9000, n, detail=1.05, wear=(0, .15)), piece('green', green(TUFTS), *BOX, .0076, 17000, n, detail=.85, wear=(0, .05)), piece('bells', hanging(), *BOX, .0066, 7500, n, detail=1.2, wear=(.3, .25)), piece('rope', rope, *BOX, .0072, 6000, n, detail=1.1, wear=(.05, .1)), carry(mon('cord'), JADE, n, faces=6000, clip=.996, cut=ringcut(JADE), detail=1.3), piece('silk', silks(WOUND), *BOX, .0070, 15000, n, detail=1.35, wear=(0, .05)),
        piece('leg_a', leg(g_([(.52, -.74), (.22, -.66), (-.10, -.655), (-.40, -.61), (-.53, -.585)], .892), (.095, .076, .060, .052, .058), .74, seed=1, **k), *BOX, .0070, 5000, n, detail=1.1, wear=(.1, .15)), piece('leg_b', leg(g_([(.50, -1.10), (.15, -1.00), (-.20, -.95), (-.52, -.86), (-.65, -.815)], .892), (.095, .076, .060, .052, .058), .74, seed=2, **k), *BOX, .0070, 5000, n, detail=1.1, wear=(.1, .15)),
        piece('leg_c', leg([at(a, b, .900) for a, b in ((-2.3, -.70), (-1.95, -.74), (-1.62, -.66), (-1.35, -.60), (-1.23, -.575))], (.105, .080, .062, .053, .058), .74, seed=3, **k), *BOX, .0070, 5000, n, detail=1.1, wear=(.1, .15)), piece('leg_d', leg([at(a, b, .900) for a, b in ((-2.6, -1.08), (-2.1, -1.10), (-1.65, -1.03), (-1.32, -.95), (-1.17, -.91))], (.105, .080, .062, .053, .058), .74, seed=4, **k), *BOX, .0070, 5000, n, detail=1.1, wear=(.1, .15))], 92000)

# ---- open
UP = 1.26; HEAD = Move((0, 2.10, .86), np.eye(3), (0, .96, .90), np.eye(3), (1.22, 1.22, 1.16)); _b = HEAD.on(np.array([[0, 2.27, .86]]))[0]; ANT = Move((0, 2.27, .86), np.eye(3), _b, np.eye(3), (1.10, .88, .92))
NECK = [(0, .10, .40), (0, .50, .74), (0, .86, .88), (0, 1.00, .90)]
def neck(p): return limb(p, NECK, (.40, .27, .195, .16), 6)[0]
def onball(p): return melt(np.linalg.norm(p, axis=1) - .86, neck(p), .12)
def down(p): n = unit(p); return flat(np.stack([.30 * p[:, 0], -np.ones(len(p)), -.45 * np.ones(len(p))], 1), n)
def hidden(p): f = down(p); return [Shape(onball(p) - .010 * strands(p, f, 12, 4, 6), lambda k: furry(p[k], f[k], FD, FC, FT), lambda k: np.clip(.5 - .55 * hair(p[k], f[k]), 0, 1), FUR)]
def cover(P): return (P[:, 1] > -.22 + .30 * np.clip(P[:, 2] + .1, 0, 1)) & ((P[:, 2] < .42) | (P[:, 1] > .90))
STEP = {1: ((.40, 0, .40), (.40, 0, -.52)), -1: ((-.40, 0, .46), (-.40, 0, -.44))}
def standing(s, k):
    J = (Y.FL, Y.HL)[k][s]; z0 = STEP[s][k][2]; return [np.array([s * (.40 if i else .34), y - UP + (0 if i else -.10), z0 + (z - J[1][2]) * .8]) for i, (_, y, z) in enumerate(J)]
def fly(s):
    g = np.random.default_rng(5 if s > 0 else 9); C, S, H = [], [], []
    for n, P in enumerate([[(.62, .56, .22), (.90, .74, -.10), (.98, .66, -.50), (1.08, .86, -.88), (1.02, .84, -1.26), (1.14, 1.02, -1.62)], [(.80, .26, .30), (1.04, .22, -.06), (1.02, .06, -.46), (1.16, .10, -.84), (1.08, -.06, -1.20), (1.18, .0, -1.52)], [(.80, -.08, .40), (.98, -.26, .10), (1.00, -.42, -.24), (1.12, -.44, -.56), (1.06, -.62, -.88), (1.14, -.62, -1.12)]]):
        P = np.array(P) * [s, 1, 1]; P[1:] += g.normal(0, .025, P[1:].shape); c = curve(P, 12); u = np.linspace(0, 1, len(c)); t = np.linspace(0, 1, 60); c = np.stack([np.interp(t, u, c[:, k]) for k in range(3)], 1); tw = .55 * np.sin(t * 9 + g.uniform(0, 6)) * t; C.append(c); S.append(np.stack([s * np.sin(tw) * .9 + .12 * s, np.cos(tw), .25 * np.sin(tw * 1.3)], 1)); H.append(np.interp(t, [0, .06, .2, 1.], [.034, .056, .086, .102 - .01 * n]))
    n = 'silk_l' if s > 0 else 'silk_r'; lo, hi = ((.4, -.9, -2.), (1.4, 1.3, .6)); return piece(n, Y.silken(np.array(C), np.array(S), np.array(H)), (lo[0] if s > 0 else -hi[0], *lo[1:]), (hi[0] if s > 0 else -lo[0], *hi[1:]), .0074, 9000, n, detail=1.3, wear=(0, .05))
AO = unit(np.array([0, .42, 1.])); _ox = np.array([1., 0, 0]); _oy = np.cross(AO, _ox); RO = (AO * np.cos(.86) + (_ox * np.cos(_th)[:, None] + _oy * np.sin(_th)[:, None]) * np.sin(.86)) * .900; RO[-1] = RO[0]
def collar(p): d, tw = Y.rope(p, RO, .044, 210); return [Shape(d, lambda k: RED * (.86 + .22 * np.clip(tw[k], -1, 1) + .08 * speck(p[k], 60))[:, None], lambda k: np.clip(-.9 * tw[k], 0, 1), (0, .66))]
_l = RO[np.argmin(RO[:, 1])]; HUNG = Wrap(Y.RING, Y.RM, unit(unit(_l) + [0, -.14, 0]), (0, 1, 0), .955, 1.25, 1.1)
def open_parts():
    P, g = seeds(3000, 12, .016); L = P[cover(P)]; K = cloth(L, np.stack([.7 * L[:, 0], -.35 - .5 * np.abs(L[:, 0]), -.9 + 0 * L[:, 0]], 1), .872, 12, (.22, .33), (.048, .066), .20, .26); Q, _ = seeds(1300, 4); Q = Q[~cover(Q * [1, 1, 1] + [0, -.10, .04]) & (neck(Q * .86) > -.02)]; a = np.arange(26); T = [(0, .16, -.80), (0, .26, -1.00), (0, .14, -1.20)]
    ruff = lambda q: (q[:, 1] > .30) & (q[:, 1] < 1.02) & (neck(q) < .03); back = lambda q, w: np.stack([.5 * np.sign(q[:, 0]) * (np.abs(q[:, 0]) > .05), -.95 + 0 * q[:, 0], -.45 + .45 * (q[:, 2] > .8)], 1) + w * .25; rf = Y.tufts('ruff', onball, ruff, back, lambda q: .26 + .10 * (q[:, 2] > .8) * (q[:, 1] < .75), (.030, .044), 9000, 14, ((-.5, .2, .2), (.5, 1.1, 1.2)), .054, ((-.9, -.4, -.1), (.9, 1.3, 1.5)), 17000, None); rf.node = 'head'
    tl = np.random.default_rng(5); m = 80; t = tl.uniform(0, 1, m); c = curve(T, 8); i = (t * (len(c) - 1)).astype(int); u = unit(tl.normal(0, 1, (m, 3)) + [0, .25, -.3]); TK = Locks(c[i] + u * .02, np.array([0, -.25, -1.]) + u * .55 + np.c_[0 * t, .5 - t, 0 * t], tl.uniform(.24, .42, m), tl.uniform(.026, .038, m), .3, u, 5)
    S = [piece('body', hidden, (-.95, -.95, -.95), (.95, 1.15, 1.2), .012, 7000, 'body', detail=.6, wear=(0, 0)), locks('hair', Q, down(Q), .87, .30, (.030, .044), 17000, 'body', 4), piece('cloak', lambda p: [leafy(K, p, Y.LEAF, (206, 214, 150), Y.GILT, .10)], (-1.15, -.8, -1.3), (1.15, 1.15, .9), .0084, 26000, 'body', detail=1., wear=(0, .05)), rf, piece('collar', collar, *BOX, .0076, 6500, 'body', detail=1.1, wear=(.05, .1)), carry(mon('cord'), HUNG, 'body', faces=6500, cut=ringcut(HUNG), detail=1.25)]
    S += [carry(mon(k), m, 'head', faces=f, detail=d) for k, m, f, d in (('head', HEAD, 12000, 1.25), ('diadem', HEAD, 3500, 1.2), ('antler_l', ANT, 7500, 1.), ('antler_r', ANT, 7500, 1.), ('green_l', ANT, 10500, .75), ('green_r', ANT, 10500, .75), ('bells', ANT, 8000, 1.15))]
    for s in (1, -1):
        for k, nm in ((0, 'leg_f'), (1, 'leg_b')): J = standing(s, k); nm += 'l' if s > 0 else 'r'; q = np.array(J); S.append(piece(nm, leg(J, ((.24, .165, .098, .074, .082), (.26, .175, .094, .074, .082))[k], 1.08, seed=s + 2 * k + 5, wind=(.50, .74), ring=.84, dark=.30), tuple(q.min(0) - [.3, .12, .3]), tuple(q.max(0) + [.3, .26, .3]), .0084, 6000, nm, detail=1., wear=(.1, .15)))
    return thin(S + [fly(1), fly(-1), piece('tail', lambda p: [Shape(limb(p, T, (.09, .07, .05))[0], FC * .8, None, FUR), TK.shape(p, FD, FC * 1.08, FT)], (-.6, -.7, -1.9), (.6, .8, -.7), .0098, 5000, 'tail', detail=.8)], 138000)
F = np.array([-1, 1, 1.]); MOVES = dict(head=dict(at=(0, .55, .70), fold=(0, .40, .50), turn=(0, .18)), tail=dict(at=np.array([0, .16, -.80]), fold=(0, .0, -.40)), silk_l=dict(at=np.array([.76, .24, .30]), fold=np.array([.50, .15, .10])), silk_r=dict(at=np.array([-.76, .24, .30]), fold=np.array([-.50, .15, .10])))
for s, e in ((1, 'l'), (-1, 'r')):
    for k, nm in ((0, 'leg_f'), (1, 'leg_b')): c = standing(s, k)[0]; MOVES[nm + e] = dict(at=c, fold=c * [.55, 1, .55] + [0, .42, 0])
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.1, rough=.6)
