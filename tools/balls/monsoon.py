"""
Monsoon Yelvorn's ball, the game's own design. Closed: the serpent wound up in its own coils like a spring, the white mane
standing between them; its long face rests on top, looking out from under the flowering trees laid back over the crown, the
feelers spread to both sides, and under its chin the great bell is held between two bronze-shod hooves; the leaves of the
tail come up round one side. Open: two coils stay down for a nest, the neck rises out of them, the trees and the streamers
stand up in the wind and the hooves paw the air.
What is the same on the monster (tools/monsters/monsoon.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
B = load(os.path.join(HERE, 'yelvorn.py'), 'stag_ball')
M = load(os.path.join(HERE, '..', 'monsters', 'monsoon.py'), 'serpent'); Y = M.Y
import beast
carry, piece, thin, at, ab, off, clip, Wrap, seeds, flat, leg, silks = (getattr(B, k) for k in ('carry', 'piece', 'thin', 'at', 'ab', 'off', 'clip', 'Wrap', 'seeds', 'flat', 'leg', 'silks'))
FD, FC, FT, RED, BRONZE, MB, BOX, FUR = M.FD, M.FC, M.FT, M.RED, M.BRONZE, M.MB, B.BOX, M.FUR; RIM = .980
A = {}
def mon(name):
    if not A: P = M.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]

# ---- closed: the face looks out in front, its long muzzle pressed flat
_q = 1.36; _x, _y, _z = M.HM.T; _o = _y * np.cos(_q) + _z * np.sin(_q); _v = np.cross(_o, _x); FA = np.stack([_x, _v, _o], 1); FO = M.hout((0, -.02, .20))
FACE = Wrap(FO, FA, at(0, .30), (0, 1, 0), .795, 1.16, .26, lambda q: .34 * step(.05, .17, q[:, 1]) + .22 * step(.09, .20, np.abs(q[:, 0])))
def spot(q, r): v = FACE.on(np.atleast_2d(M.hout(q)))[0]; return unit(v) * r
def mask(p):
    """How far to the side of the face a point lies, however deep."""
    q = (FACE.back(unit(p) * .88) - FO) @ FA; x, y = np.abs(q[:, 0]), q[:, 1]; return np.minimum((np.hypot(x / .255, (y - .11) / .20) - 1) * .22, (np.hypot(x / .165, (y + .12) / .27) - 1) * .19)
# the coils: from the tail, up the left side, round and round to the nape
def spiral(n=4.35, lo=-1.18, hi=1.12, r=.718, m=60):
    t = np.linspace(0, 1, m); lat = lo + (hi - lo) * t; lon = np.pi + 2 * np.pi * n * (t - 1) + .2; ax = unit(np.array([.20, 1., .16])); x = unit(np.cross(ax, [0, 0, 1.])); z = np.cross(x, ax); return ((x * np.sin(lon)[:, None] + z * np.cos(lon)[:, None]) * np.cos(lat)[:, None] + ax * np.sin(lat)[:, None]) * r
_S = spiral(); CP = np.vstack([[at(-1.75, .02, .905), at(-1.72, -.34, .885), at(-1.5, -.72, .84)], _S[4:]])
def coiled(C, R, tilt=.55):
    n = unit(C); T = unit(np.gradient(C, axis=0)); s = np.cross(T, n); s = s * np.where(s[:, 1:2] < 0, -1, 1); return Tube(C, R, n + s * tilt, 5)
WIND = coiled(CP, (.045, .070, .105, .140, .165, .180, .190, .195, .200, .205, .210, .210, .210, .210, .205, .205, .200, .195, .185, .175))
def body(p): S = M.coat(WIND, 13, .20)(p); S[0].d = np.maximum(np.maximum(S[0].d, .045 - mask(p)), np.linalg.norm(p, axis=1) - RIM); return S
def core(p):
    """What shows between the coils: more of the same coat, in the shade."""
    r = np.linalg.norm(p, axis=1); u = np.arctan2(p[:, 0], p[:, 2]) * 30 / (2 * np.pi); who, y, x, e = scales(u, 9 + np.arcsin(np.clip(p[:, 1] / np.maximum(r, 1e-6), -1, 1)) * 6.5); return [Shape(r - .775 - .062 * step(.03, .10, mask(p)) - .012 * y * np.clip(e * 5, 0, 1), lambda k: lerp(M.BACK * .8, M.SIDE * .8, np.clip(.15 + .5 * y[k] + .3 * (rnd(who[k]) - .5), 0, 1)), lambda k: 1 - step(0, .10, e[k]), (0, .55))]
def mane(T, n, t, a, L, rad, seed, way=.62, keep=None):
    g = np.random.default_rng(seed); t = g.uniform(*t, n); a = g.normal(a[0], a[1], n); q, w, D = T.on(t, a, -.012); f = -D + w * way * .5 + g.normal(0, .14, q.shape); L = L * g.uniform(.7, 1.25, n)
    if keep is not None: k = keep(q); q, w, f, L = q[k], w[k], f[k], L[k]
    return Locks(q, f, L, g.uniform(*rad, len(q)), .30, w, seed)
def clear(q): n = unit(q); return (n @ at(0, -.66) < np.cos(.44)) & (np.min([np.arccos(np.clip(n @ ab(s * a, b), -1, 1)) for s in (1, -1) for a, b in ((.40, -.80), (.58, -.93), (.78, -.90), (1.0, -.62))], 0) > .15)   # the bell and the hooves lie free
def crest():
    K = mane(WIND, 1250, (.10, .985), (.62, .22), .27, (.020, .031), 6, .22, keep=lambda q: (mask(q) > .15) & clear(q)); return clip(lambda p: [K.shape(p, FD, FC, FT)], .985)
def cheeks():
    """The hair round the face, lying outwards from it over the coils."""
    P, g = seeds(4600, 5, .014); m = mask(P * .9); P = P[(m > -.004) & (m < .17) & clear(P)]; o = at(0, .34); w = flat(unit(P - o * (P @ o)[:, None]) * [1.3, .9, 1] + [0, -.55, 0], P); K = Locks(P * np.interp(mask(P * .9), [0, .1], [.850, .885])[:, None], w + g.normal(0, .15, P.shape), .30 * g.uniform(.7, 1.25, len(P)), g.uniform(.024, .036, len(P)), .32, P, 5); return clip(lambda p: [K.shape(p, FD, FC, FT)], .966)
def plume():
    g = np.random.default_rng(3); n = 34; t = g.uniform(0, .05, n); a = g.uniform(-1.5, 1.5, n); q, w, T = WIND.on(t, a, -.01); K = leaves(q, -T + flat(g.normal(0, .42, q.shape), unit(q)), unit(q), g.uniform(.30, .56, n), g.uniform(.050, .078, n), .10, .20, 3, .0070, 10); return clip(lambda p: [leafy(K, p, ((20, 74, 54), (70, 142, 90), (140, 188, 110), (214, 224, 150)), (230, 238, 190), M.BLOOM * .92, .16)], .988)
def feelers(p):
    d = np.full(len(p), 9.); t = np.zeros(len(p))
    for s, L in ((1, ((.13, .27), (.30, .13), (.52, .16), (.74, .34), (.98, .38), (1.24, .24), (1.48, .28))), (-1, ((-.13, .27), (-.28, .10), (-.50, .10), (-.70, .30), (-.94, .40), (-1.18, .30), (-1.40, .38)))): c = curve([ab(a, b, k) for (a, b), k in zip(L, (.935, .965, .970, .970, .970, .970, .965))], 8); e, u = chain(p, c, thick(len(c), .026, .021, .0175, .0150, .0130, .0115, .0100)); f = e < d; d = np.where(f, e, d); t = np.where(f, u, t)
    return [Shape(d, lambda k: ramp(t[k], M.SIDE * .7, M.SIDE, M.PALE, FT, FT), lambda k: .5 * (1 - step(.05, .25, np.abs(((t[k] * 60) % 1) - .5))) * step(.5, .2, t[k]), (0, .42))]
# the trees, laid back, in flower
def bough(s, seed):
    g = np.random.default_rng(seed); a, b = (float(v[0]) for v in off(spot((s * .075, .20, -.03), 1.)[None])); j = lambda L, r: np.array([ab(s * (x + (0 if i == 0 else g.normal(0, .025))), y + (0 if i == 0 else g.normal(0, .025)), k) for i, ((x, y), k) in enumerate(zip(L, np.broadcast_to(r, len(L))))]); a *= s
    return [(j([(a, b), (.20, .90), (.44, 1.12), (.80, 1.24), (1.10, 1.10), (1.34, .86)], (.860, .915, .926, .928, .928, .926)), (.064, .056, .050, .042, .032, .018)), (j([(.32, 1.02), (.50, .92), (.68, .88), (.86, .90)], (.920, .930, .932, .930)), (.040, .034, .026, .015)), (j([(.60, 1.18), (.66, 1.50), (.62, 1.80), (.46, 2.05)], (.924, .930, .930, .928)), (.044, .037, .028, .016)), (j([(1.00, 1.15), (1.18, 1.32), (1.30, 1.56), (1.34, 1.80)], (.926, .930, .930, .928)), (.036, .031, .024, .015))]
TREE = {1: bough(1, 4), -1: bough(-1, 9)}
PADS = [(s * x, y, r) for s in (1, -1) for x, y, r in ((1.36, .84, .17), (1.12, 1.08, .13), (.88, .92, .13), (.80, 1.26, .12), (.44, 2.08, .19), (.64, 1.74, .14), (1.34, 1.84, .19), (1.28, 1.50, .13))]
def bloom():
    g = np.random.default_rng(17); O, N = [], []
    for a, b, r in PADS: n = int(70 * r) + 1; o = ab(a, b); q = unit(o + flat(g.normal(0, 1, (n, 3)), np.tile(o, (n, 1))) * r * g.uniform(.2, 1.05, (n, 1))); O.append(q * .966); N.append(q + g.normal(0, .16, q.shape))
    O, N = np.concatenate(O), unit(np.concatenate(N)); k = Y.spaced(O, .080); O, N = O[k], N[k]; F = np.array([frame(o, n, unit(g.normal(0, 1, 3)))[1] for o, n in zip(O, N)]); return M.blossom(O, F, g.uniform(.044, .060, len(O)))
def bells():
    A = []
    for a, b, l, k in ((.86, .92, .10, 1.35), (-.88, .92, .12, 1.4), (1.42, .84, .13, 1.3), (-1.40, .82, .11, 1.3)): o = ab(a, b, .925); n = unit(o); dn = unit(np.array([0, -1., 0]) - n * -n[1]); A.append((o, l, k * .92, unit(dn - n * (l + .05) * .55)))
    return clip(Y.rung(A), .982)
BELL = Wrap(M.BC + M.BM[:, 2] * -.20, np.stack([M.BM[:, 0], M.BM[:, 2], -M.BM[:, 1]], 1), at(0, -.66), (0, 1, 0), .805, .90, .92)
def bellcut(p): q = (BELL.back(p) - M.BC) @ M.BM; return np.maximum(-.47 - q[:, 2], np.hypot(q[:, 0], 0) - .26) * .9
NL = curve([ab(a, b, .945) for a, b in ((0, -.37), (.32, -.33), (.66, -.19), (.98, .05))] + [at(1.45, .36, .945), at(2.3, .58, .945), at(3.14, .62, .945), at(-2.3, .58, .945), at(-1.45, .36, .945)] + [ab(a, b, .945) for a, b in ((-.98, .05), (-.66, -.19), (-.32, -.33), (0, -.37))], 7)
def red(d, tw, p): return Shape(d, lambda k: RED * (.86 + .22 * np.clip(tw[k], -1, 1) + .08 * speck(p[k], 60))[:, None], lambda k: np.clip(-.9 * tw[k], 0, 1), (0, .66))
def cord(p):
    d, tw = Y.rope(p, NL, .042, 230); o = ab(0, -.37, .950); kn = np.linalg.norm((p - o) * [.75, 1.1, 1.], axis=1) - .050 + .005 * np.sin(p[:, 0] * 90 + p[:, 1] * 60); f = kn < d; return [red(np.minimum(d, kn), np.where(f, .2, tw), p)]
WOUND = [[(1.75, .20), (2.2, .02), (2.7, .20), (3.2, .0), (3.7, .18), (4.1, .04)], [(1.70, -.30), (2.2, -.46), (2.7, -.28), (3.2, -.50), (3.7, -.32), (4.1, -.44)]]
def closed_parts():
    n = 'all'; k = dict(rim=RIM, dark=.24, ring=.82, wind=(.44, .74), fur=(FD, FC, FT), shod=True); L = ((1.22, -.16), (1.04, -.58), (.76, -.90), (.52, -.92), (.40, -.80), (.33, -.70)); R = (.110, .094, .074, .062, .056, .062); fore = lambda s: leg(np.array([ab(s * (a + .02 * (s < 0)), b - .03 * (s < 0), .895 if i else .80) for i, (a, b) in enumerate(L)]), R, .82, side=(0, 1., 0), seed=3 + s, **k)
    return thin([piece('core', core, *BOX, .012, 2500, n, detail=.4, wear=(0, 0)), piece('coils', body, *BOX, .0092, 26000, n, detail=1.0, wear=(0, .08)), piece('crest', crest(), *BOX, .0092, 15000, n, detail=.8, wear=(0, .05)), carry(mon('head'), FACE, n, faces=16000, clip=.986, detail=1.35), carry(mon('jaw'), FACE, n, faces=5000, clip=.986, detail=1.2), piece('cheeks', cheeks(), *BOX, .0088, 9000, n, detail=.85, wear=(0, .05)), piece('plume', plume(), *BOX, .0078, 6000, n, detail=1., wear=(0, .05)), piece('feelers', clip(feelers), *BOX, .0064, 3000, n, detail=1., wear=(0, .1)),
        piece('boughs', clip(Y.barked(TREE[1] + TREE[-1]), .985), *BOX, .0076, 9000, n, detail=1., wear=(0, .15)), piece('green', B.green(PADS, 4), *BOX, .0076, 15000, n, detail=.8, wear=(0, .05)), piece('bloom', clip(bloom(), .996), *BOX, .0068, 8000, n, detail=.95, wear=(0, 0)), piece('bells', bells(), *BOX, .0066, 5000, n, detail=1.2, wear=(.3, .25)), piece('cord', clip(cord, .990), *BOX, .0070, 6000, n, detail=1.1, wear=(.05, .1)), carry(mon('gong'), BELL, n, faces=8000, clip=.998, cut=bellcut, detail=1.4), piece('silk', silks(WOUND, r=.945), *BOX, .0070, 8000, n, detail=1.3, wear=(0, .05)),
        piece('leg_l', fore(1), *BOX, .0070, 6000, n, detail=1.1, wear=(.1, .15)), piece('leg_r', fore(-1), *BOX, .0070, 6000, n, detail=1.1, wear=(.1, .15))], 98000)

# ---- open: two coils for a nest, the neck rising out of them
UP = .944
OP = [(-.86, -.10, -.74), (-.98, -.42, -.50), (-.92, -.68, -.06), (-.52, -.70, .52), (.18, -.70, .72), (.72, -.69, .34), (.74, -.68, -.36), (.18, -.62, -.72), (-.42, -.46, -.56), (-.58, -.34, .0), (-.26, -.28, .46), (.34, -.24, .40), (.48, -.14, -.12), (.10, .08, -.42), (-.10, .38, -.24), (-.02, .66, .08), (0, .86, .30), (0, .94, .46)]
OR = (.045, .080, .130, .185, .215, .230, .235, .235, .235, .235, .235, .235, .230, .225, .210, .190, .175, .165)
OU = [(-.4, .4, -1), (-1, .3, -.2), (-1, .8, 0), (-.5, 1, .5), (.2, 1, .6), (.6, 1, .3), (.6, 1, -.3), (.2, 1, -.6), (-.4, 1, -.4), (-.6, 1, .0), (-.3, 1, .4), (.3, 1, .4), (.5, 1, -.1), (.2, .6, -1), (-.2, .4, -1), (0, .5, -1), (0, .8, -.7), (0, 1, -.4)]
RISE = Tube(OP, OR, OU); TN = .70
def part(lo, hi):
    f = M.coat(RISE, 15, .08)
    def shapes(p): S = f(p); t = RISE.at(p)[1]; S[0].d = np.maximum(S[0].d, np.maximum(lo - t, t - hi) * 5.); return S
    return shapes
HEAD = Move(M.hout((0, -.02, -.12)), M.HM, (0, .96, .50), M.HM, 1.0); TOP = Move(M.hout((0, .205, -.02)), np.eye(3), HEAD.on(M.hout((0, .205, -.02))[None])[0], np.eye(3), (.92, .74, .78)); _n = RISE.on(np.array([.915]), np.array([np.pi]), .03)[0][0]; GONG = Move(M.BC, np.eye(3), _n + [0, -.19, .10], np.eye(3), .92)
ra = np.linspace(0, 2 * np.pi, 41); RN = RISE.on(np.full(41, .905) - .012 * np.cos(ra), ra, .045)[0]; RN[-1] = RN[0]
def neckcord(p):
    d, tw = Y.rope(p, RN, .046, 130); o = RN[20]; kn = np.linalg.norm((p - o - [0, -.01, .03]) * [.75, 1.1, 1.], axis=1) - .055 + .005 * np.sin(p[:, 0] * 90 + p[:, 1] * 60); top = GONG.on((M.BC + M.BM @ [0, 0, .06])[None])[0]; l, _ = limb(p, [o + [0, 0, .03], (o + top) / 2 + [0, 0, .02], top], (.022, .020, .020), 4); f = np.minimum(kn, l) < d; return [red(np.minimum(np.minimum(d, kn), l), np.where(f, .2, tw), p)]
def paw(s): b = RISE.on(np.array([.845]), np.array([0.]), 0)[0][0]; o = [(s * .10, .40, -.02), (s * .34, .26, .16), (s * .46, .12, .44), (s * .44, .30, .74), (s * .42, .02, .90), (s * .42, -.06, .95)] if s > 0 else [(s * .10, .40, -.02), (s * .34, .20, .12), (s * .48, -.06, .32), (s * .48, .0, .68), (s * .46, -.30, .78), (s * .46, -.38, .82)]; return np.array(o)
def fly(s):
    g = np.random.default_rng(5 if s > 0 else 9); C, S, H = [], [], []
    for n, P in enumerate([[(.12, .74, -.02), (.40, .92, -.28), (.46, .84, -.62), (.60, 1.04, -.98), (.56, 1.02, -1.34), (.70, 1.20, -1.68)], [(.14, .62, -.02), (.48, .56, -.24), (.58, .40, -.60), (.76, .46, -.96), (.78, .28, -1.30), (.94, .34, -1.60)]]):
        P = np.array(P) * [s, 1, 1]; P[1:] += g.normal(0, .025, P[1:].shape); c = curve(P, 12); u = np.linspace(0, 1, len(c)); t = np.linspace(0, 1, 60); c = np.stack([np.interp(t, u, c[:, k]) for k in range(3)], 1); tw = .55 * np.sin(t * 9 + g.uniform(0, 6)) * t; C.append(c); S.append(np.stack([s * np.sin(tw) * .9 + .12 * s, np.cos(tw), .25 * np.sin(tw * 1.3)], 1)); H.append(np.interp(t, [0, .06, .2, 1.], [.030, .050, .080, .098 - .01 * n]))
    n = 'silk_l' if s > 0 else 'silk_r'; lo, hi = ((.0, .0, -2.), (1.2, 1.5, .4)); return piece(n, Y.silken(np.array(C), np.array(S), np.array(H)), (lo[0] if s > 0 else -hi[0], *lo[1:]), (hi[0] if s > 0 else -lo[0], *hi[1:]), .0074, 7500, n, detail=1.3, wear=(0, .05))
def tailend():
    g = np.random.default_rng(3); n = 40; t = g.uniform(0, .10, n)**1.1; a = g.uniform(-np.pi, np.pi, n); q, w, T = RISE.on(t, a, -.012); K = leaves(q, -T + w * .42 + np.array([0, .16, -.20]), w, g.uniform(.30, .56, n), g.uniform(.050, .078, n), .24, .26, 3, .0070, 10); return lambda p: [leafy(K, p, ((20, 74, 54), (70, 142, 90), (140, 188, 110), (214, 224, 150)), (230, 238, 190), M.BLOOM * .92, .16)]
def open_parts():
    big = ((-1.5, -1., -1.6), (1.5, 1.6, 1.4)); K1 = mane(RISE, 330, (.10, .74), (0, .30), .24, (.024, .036), 6); K2 = mane(RISE, 260, (.72, 1.), (0, .62), .34, (.024, .038), 8, 1.); k = dict(dark=.24, ring=.82, wind=(.44, .74), fur=(FD, FC, FT), shod=True)
    S = [piece('nest', part(-1, TN + .02), *big, .0100, 23000, 'body', detail=.95, wear=(0, .08)), piece('mane', lambda p: [K1.shape(p, FD, FC, FT)], *big, .0098, 10000, 'body', detail=.75, wear=(0, .05)), piece('plume', tailend(), *big, .0084, 7000, 'body', detail=1., wear=(0, .05)), piece('neck', part(TN - .02, 2), *big, .0092, 10000, 'head', detail=1., wear=(0, .08)), piece('crest', lambda p: [K2.shape(p, FD, FC, FT)], *big, .0096, 12000, 'head', detail=.75, wear=(0, .05)), piece('cord', neckcord, *big, .0076, 5000, 'head', detail=1., wear=(.05, .1)), carry(mon('gong'), GONG, 'head', faces=7000, detail=1.3)]
    S += [carry(mon(k_), m, 'head', faces=f, detail=d) for k_, m, f, d in (('head', HEAD, 13000, 1.25), ('jaw', HEAD, 5000, 1.1), ('cheeks', HEAD, 7000, .8), ('beard', HEAD, 2800, .85), ('whiskers', HEAD, 3200, 1.), ('antler_l', TOP, 6000, 1.), ('antler_r', TOP, 6000, 1.), ('green_l', TOP, 8500, .75), ('green_r', TOP, 8500, .75), ('bells', TOP, 6500, 1.1), ('bloom_l', TOP, 5000, .8), ('bloom_r', TOP, 5000, .8))]
    for s, nm in ((1, 'leg_l'), (-1, 'leg_r')): q = paw(s); S.append(piece(nm, leg(q, (.150, .125, .100, .076, .066, .072), .95, seed=5 + s, **k), tuple(q.min(0) - .3), tuple(q.max(0) + .3), .0084, 7000, nm, detail=1., wear=(.1, .15)))
    return thin(S + [fly(1), fly(-1)], 146000)
MOVES = dict(head=dict(at=(0, .10, -.30), fold=(0, -.10, .10), turn=(0, .9)), leg_l=dict(at=np.array([.10, .40, -.02]), fold=np.array([.0, -.30, .05]), turn=(0, .7)), leg_r=dict(at=np.array([-.10, .40, -.02]), fold=np.array([.0, -.30, .05]), turn=(0, .7)), silk_l=dict(at=np.array([.12, .68, -.02]), fold=np.array([.0, -.55, .0])), silk_r=dict(at=np.array([-.12, .68, -.02]), fold=np.array([.0, -.55, .0])))
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.1, rough=.55)
