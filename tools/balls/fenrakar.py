"""
Fenrakar's ball, the game's own design. Closed: the wolf as they left it: rolled up asleep with its brush drawn round to its nose, the
whole night in its coat for a globe of the sky, three chains round it and one lock holding all three under its chin. Open: the
chains have given; it stands in its collar with the lock still on it and the broken ends hanging from its feet.
What is the same on the monster (tools/monsters/fenrakar.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
B = load(os.path.join(HERE, 'yelvorn.py'), 'wrapkit')
C = load(os.path.join(HERE, '..', 'monsters', 'fenrakar.py'), 'starwolf')
import beast
from scipy.spatial import cKDTree
carry, piece, thin, at, ab, off, clip, Wrap, seeds, BOX = (getattr(B, k) for k in ('carry', 'piece', 'thin', 'at', 'ab', 'off', 'clip', 'Wrap', 'seeds', 'BOX'))
NIGHT, DUSK, MIST, SILV, STAR, AURA, IRON, RUST, INK, GOLDY, FUR, METAL, HO = (getattr(C, k) for k in ('NIGHT', 'DUSK', 'MIST', 'SILV', 'STAR', 'AURA', 'IRON', 'RUST', 'INK', 'GOLDY', 'FUR', 'METAL', 'HO'))
A = {}
def mon(name):
    if not A: P = C.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
def heavens(seed, R=.868):
    """The sky for a ball: great stars and small, and lines from one great star to the next."""
    g = np.random.default_rng(seed); q = unit(g.normal(size=(5000, 3))) * R; q = q[spaced(q, .075)]; r = np.where(np.arange(len(q)) < 40, g.uniform(.034, .054, len(q)), g.uniform(.008, .017, len(q))); big = q[:40]; L = []
    for i in range(40):
        d = np.linalg.norm(big - big[i], axis=1); d[i] = 9
        for j in np.argsort(d)[:2]:
            if d[j] < .52 and (j, i) not in L: L.append((i, j))
    return q, r, [(big[i], big[j]) for i, j in L], cKDTree(q)
SKY = heavens(6); MW = unit(np.array([.45, .75, .30]))
def flow(p): n = unit(p); f = np.stack([n[:, 0] * .5, -.55 * np.ones(len(p)), -.85 * np.ones(len(p))], 1); return unit(f - (f * n).sum(1, keepdims=True) * n)
def night(R):
    def shapes(p):
        f = flow(p); r = np.linalg.norm(p, axis=1); n = p / np.maximum(r, 1e-6)[:, None]
        def paint(k):
            h = hair(p[k], f[k]); c = furry(p[k], f[k], NIGHT, DUSK, MIST, h); low = step(-.62, -.92, n[k, 1]); c = lerp(c, furry(p[k], f[k], MIST * .7, SILV * .85, SILV, h), .7 * low); mk = np.clip(np.exp(-((n[k] @ MW - .10 * bumps(p[k], 2.5)) / .15)**2) * (.55 + .45 * bumps(p[k], 5)), 0, 1); c = lerp(c, AURA * (.55 + .35 * h)[:, None], .72 * mk); s = C.stars(n[k] * .868, SKY); return lerp(c, STAR, s), np.clip(1.1 * s + .24 * mk, 0, 1.1)
        return [Shape(r - R - .0065 * strands(p, f, 13, 4, 6), paint, lambda k: np.clip(.42 - .5 * hair(p[k], f[k]), 0, 1), FUR)]
    return shapes
def locks(name, skin, keep, way, L, rads, gap, seed, faces, node, cols, lim=None, curl=.20):
    q, w, g = scatter(skin, (-1.1,) * 3, (1.1,) * 3, 9000, seed); ok = keep(q); q, w = q[ok], w[ok]; ok = spaced(q, gap); q, w = q[ok], w[ok]; f = way(q, w) + g.normal(0, .10, q.shape); K = Locks(q - w * .012, f, L * g.uniform(.75, 1.2, len(q)), g.uniform(*rads, len(q)), curl, w, seed); fn = lambda p: [K.shape(p, *cols)]
    return piece(name, clip(fn, lim) if lim else fn, (-1.3,) * 3, (1.3,) * 3, .0092, faces, node, detail=.85, wear=(0, .06))
DARK_ = (NIGHT * 1.8, DUSK * 1.5, MIST * 1.5, STAR); PALE = (MIST * .8, SILV * .85, SILV)

# ---- closed
FC = unit(at(0, .10)); SN = unit(np.array([0, .62, .78])); FACE = Wrap(HO + [0, .07, .20], np.stack([(1., 0, 0), unit(np.array([0, SN[2], -SN[1]])), SN], 1), FC, (0, 1, 0), .890, 1.30, .52, lambda q: .035 + .55 * np.maximum(q[:, 1] - .12, 0) * step(.03, .10, np.abs(q[:, 0])) + .05 * step(.05, .10, np.abs(q[:, 0])) * step(.20, .05, np.abs(q[:, 1])))
def facecut(p): q = FACE.back(p); u = (q - HO - [0, .07, .20]) @ SN; return np.maximum(-.175 - u, np.abs(q[:, 0]) - .40)
TL = [ab(2.55, -.50, .80), ab(1.95, -.62, .845), ab(1.30, -.76, .855), ab(.66, -.86, .858), ab(.05, -.86, .860), ab(-.44, -.72, .868)]; TT = Tube(TL, (.12, .185, .200, .190, .150, .070), [unit(q) for q in TL], 12)
def ball(p): return np.linalg.norm(p, axis=1) - .866
LO = unit(ab(0, -.44)); LS = unit(np.cross([0, 1., 0], LO)); LU = np.cross(LO, LS); LOOPS = []
for w in (.10, .74, -.74):
    d = LS * np.cos(w) + LU * np.sin(w); a = np.linspace(.14, 2 * np.pi - .14, 90); LOOPS.append((LO * np.cos(a)[:, None] + d * np.sin(a)[:, None]) * .925)
def chains(p):
    d = np.full(len(p), 9.); near = np.abs(np.linalg.norm(p, axis=1) - .925) < .09
    if near.any():
        q = p[near]; e = np.full(len(q), 9.)
        for c in LOOPS: e = np.minimum(e, links(q, c, .112, .036, .036, .0165))
        d[near] = e
    d = np.where(near, d, np.maximum(np.abs(np.linalg.norm(p, axis=1) - .925) - .05, .03)); return [Shape(d, lambda k: lerp(beaten(p[k], IRON * 1.1, .02, .4), RUST, .55 * step(.05, .6, bumps(p[k], 5))), None, METAL)]
LK = C.CMx @ np.array([0, -.455, -.01]) + C.CO; lin, LM = frame(LK, unit(np.array([0, .05, 1.])), (1, 0, 0)); LOCK = Wrap(LK + LM @ np.array([0, -.06, 0]), LM, LO, (0, 1, 0), .925, 1.25, .62)
def lockcut(p): q = lin(LOCK.back(p)); return np.maximum(np.maximum(np.abs(q[:, 0]) - .135, np.abs(q[:, 1] + .07) - .180), -.036 - q[:, 2])
def closed_parts():
    n = 'all'; f = lambda q: np.arccos(np.clip(unit(q) @ FC, -1, 1)); ruff = lambda q: (f(q) > .46) & (f(q) < .84) & (unit(q)[:, 1] < .30)
    def out(q, w): e = q - (q @ FC)[:, None] * FC; return unit(unit(e) + .16 * w)
    def along(q, w): t = TT.at(q)[1]; T = np.stack([np.interp(t, TT.u, TT.T[:, k]) for k in range(3)], 1); return unit(T + .22 * w)
    return thin([piece('coat', clip(night(.872), .975), *BOX, .0092, 26000, n, detail=1.25, wear=(0, .05)), carry(mon('head'), FACE, n, faces=17000, clip=.990, cut=facecut, detail=1.4), locks('ruff', ball, ruff, out, .21, (.026, .042), .062, 5, 13000, n, DARK_, .960), locks('brush', lambda p: TT.at(p)[0], lambda q: np.linalg.norm(q, axis=1) > .86, along, .30, (.036, .054), .066, 9, 15000, n, DARK_, .975), piece('chains', clip(chains, .985), *BOX, .0068, 22000, n, detail=.95, wear=(.2, .25)), carry(mon('irons'), LOCK, n, 'lock', faces=5000, clip=.990, cut=lockcut, detail=1.3)], 98000)

# ---- open
SC = .82; UP = 1.42 * SC + .04; NECK = Move((0, 1.70, .66), np.eye(3), (0, .46, .44), rot((1, 0, 0), .04), 1.0); TLM = Move(C.TAIL[0], np.eye(3), (0, .26, -.74), rot((1, 0, 0), -.10), .95)
def neckcut(p): q = NECK.back(p); return np.maximum(1.50 - q[:, 1] + .3 * (q[:, 2] - .6), .34 - q[:, 2])
def tailcut(p): q = TLM.back(p); return np.maximum(q[:, 2] + .92, .95 - q[:, 1])
LG = {n: Move(L[0], np.eye(3), (.38 * np.sign(L[0][0]), L[0][1] * SC - UP, .44 if n[0] == 'f' else -.44), np.eye(3), SC) for n, L in C.LEGS.items()}
def legcut(i, n):
    def cut(p): q = LG[n].back(p); d, cl, W = C.legs(q); return np.maximum(np.where(W == i, np.minimum(d, cl) - .010, .1), .012 - q[:, 0] * np.sign(C.LEGS[n][0][0]))
    return cut
def cuffcut(i, n):
    def cut(p): q = LG[n].back(p); W = np.argmin([np.linalg.norm(q - (np.array(L[2]) + np.array(L[3])) / 2, axis=1) for L in C.LEGS.values()], 0); return np.maximum(np.where(W == i, -.1, .1), q[:, 1] - .95)
    return cut
def open_parts():
    crest = lambda q: (np.abs(q[:, 0]) < .20) & (q[:, 1] > .1) & (q[:, 2] < .35); belly = lambda q: (q[:, 1] < -.66)
    S = [piece('coat', night(.866), (-1.,) * 3, (1.,) * 3, .0098, 21000, 'body', detail=1.2, wear=(0, .05)), locks('crest', ball, crest, lambda q, w: unit(flow(q) + .35 * w), .26, (.030, .046), .060, 6, 10000, 'body', DARK_), locks('belly', ball, belly, lambda q, w: unit(flow(q) + .20 * w), .18, (.028, .042), .066, 8, 6000, 'body', PALE), carry(mon('hide'), NECK, 'head', faces=7000, cut=neckcut, detail=1.), carry(mon('head'), NECK, 'head', faces=18000, detail=1.4), carry(mon('mane'), NECK, 'head', faces=17000, detail=.9), carry(mon('irons'), NECK, 'head', 'collar', faces=9000, cut=lambda p: 1.20 - NECK.back(p)[:, 1], detail=1.1), carry(mon('chain_neck'), NECK, 'head', faces=5000, detail=.9), carry(mon('hide'), TLM, 'tail', 'dock', faces=3000, cut=tailcut, detail=.8), carry(mon('brush'), TLM, 'tail', faces=15000, detail=.9)]
    for i, n in enumerate(C.LEGS): S += [carry(mon('hide'), LG[n], 'leg_' + n, 'leg_' + n, faces=7000, cut=legcut(i, n), detail=1.), carry(mon('irons'), LG[n], 'leg_' + n, 'cuff_' + n, faces=2200, cut=cuffcut(i, n), detail=1.), carry(mon('chain_leg_' + n), LG[n], 'leg_' + n, faces=1500, detail=.9)]
    return thin(S, 150000)
MOVES = dict(head=dict(at=(0, .44, .40), fold=(0, -.05, .10)), tail=dict(at=(0, .26, -.78), fold=(0, .05, -.12)))
for n, m in LG.items(): MOVES['leg_' + n] = dict(at=m.b, fold=m.b * [.4, 1, .4])
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.0, rough=.7)
