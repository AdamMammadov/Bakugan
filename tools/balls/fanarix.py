"""
Fanarix's ball, the game's own design. Closed: a round paper lantern on bamboo ribs, black lacquer at its top and foot, a light
burning in it; the fox lies round it, its painted face at the front between its paws, its five tails drawn over the paper.
Open: the lantern stands up on four black legs, the head comes up out of its cream ruff and the tails go up behind like a
fan, a small lantern hanging from each.
What is the same on the monster (tools/monsters/fanarix.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
B = load(os.path.join(HERE, 'yelvorn.py'), 'wrapkit')
F = load(os.path.join(HERE, '..', 'monsters', 'fanarix.py'), 'fox')
import beast
carry, piece, thin, at, ab, clip, Wrap, seeds, BOX = (getattr(B, k) for k in ('carry', 'piece', 'thin', 'at', 'ab', 'clip', 'Wrap', 'seeds', 'BOX'))
A = {}
def mon(name):
    if not A: P = F.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
FD, FC, FT, CREAM, CD, INK, RED, BRASS, FUR, MB, HO = (getattr(F, k) for k in ('FD', 'FC', 'FT', 'CREAM', 'CD', 'INK', 'RED', 'BRASS', 'FUR', 'MB', 'HO'))

# ---- the lantern: ribs of bamboo under oiled paper, black lacquer and a brass ring at each end
def lantern(R, flames, n=17):
    def shapes(p):
        r = np.linalg.norm(p, axis=1); u = unit(p); la = np.arcsin(np.clip(u[:, 1], -1, 1)); lo = np.arctan2(u[:, 0], u[:, 2]); q = np.abs(((la / np.pi * 2 * n) + .5) % 1 - .5) * 2; rib = 1 - q; paper = r - R - .014 * (rib**2) + .010 * q
        cap = np.maximum(np.abs(r - R - .022) - .030, np.sin(1.16) - np.abs(u[:, 1])) ; ring = np.hypot(r - R - .030, (np.abs(la) - 1.13) * R) - .022; knob = np.maximum(np.hypot(p[:, 0], p[:, 2]) - .10, np.abs(np.abs(p[:, 1]) - R - .060) - .024)
        g1, g2 = np.full(len(p), 9.), np.full(len(p), 9.)
        for (a, b), s in flames:
            x = ((lo - a + np.pi) % (2 * np.pi) - np.pi) * np.cos(b) / s; v = (la - b) / s + .5; w = lambda k, e: np.abs(x - .06 * np.sin(v * 5)) - k * np.clip(np.sin(np.pi * np.clip(v * e, 0, 1)**.62), 0, 1); on = (v > 0) & (v < 1); g1 = np.where(on, np.minimum(g1, w(.27, 1) * s), g1); g2 = np.where(on & (v < .62), np.minimum(g2, w(.12, 1.6) * s), g2)
        fire = step(.006, -.006, g1) * step(-.006, .006, g2)
        def paint(k):
            c = lerp(F.PAPER * (.98 + .05 * speck(p[k], 40) + .05 * bumps(p[k], 4))[:, None], (255, 234, 176), .75 * step(.75, .0, np.abs(la[k]))); c = lerp(c, np.array([206, 128, 52.]), .55 * step(.72, .98, rib[k])); c = lerp(c, RED * .95, fire[k]); return c, (.62 + .26 * step(.8, .0, np.abs(la[k]))) * (1 - .45 * step(.72, .98, rib[k])) * (1 - .55 * fire[k])
        return [Shape(paper, paint, lambda k: .55 * step(.82, 1., q[k]), (0, .55)), Shape(cap, lambda k: np.array([112, 16, 20.]) * (1 + .1 * bumps(p[k], 9))[:, None], None, (0, .14)), Shape(np.minimum(ring, knob), lambda k: beaten(p[k], BRASS, .03, .3), lambda k: dents(p[k], .03) * .3, MB)]
    return shapes

# ---- closed
FACE = Wrap(HO + [0, -.02, -.10], np.eye(3), at(0, .02), (0, 1, 0), .845, 1.36, .30, lambda q: np.maximum(.20 * step(.10, .30, np.abs(q[:, 0])), .20 * step(.08, .20, q[:, 1]) * step(.02, .08, np.abs(q[:, 0]))) - .8 * np.maximum(q[:, 2] - .30, 0))
def wound(L, R, seed, n=360, hang=.0):
    """A tail lying along the ball through these places: its tube, and the long hair on it."""
    C = np.array([at(a, b, .905 - .30 * r) for (a, b), r in zip(L, R)]); T = Tube(C, R, unit(C), 10); g = np.random.default_rng(seed); t = g.uniform(.04, .97, n); a = g.uniform(-1.75, 1.75, n); q, u, w = T.on(t, a, -.012); K = Locks(q, w + u * .10, np.interp(t, [0, .3, .7, 1], [.15, .22, .24, .17]) * g.uniform(.75, 1.2, n), np.interp(t, [0, .3, .7, 1], [.018, .027, .028, .018]), .26, u, seed); return T, K, t
WOUND = [([(np.pi, -.50), (np.pi, .10), (np.pi, .70), (np.pi, 1.25), (0, 1.32), (0, .98), (.10, .80)], 3), ([(2.75, -.42), (2.40, .12), (1.95, .46), (1.45, .52), (1.05, .36), (.78, .16)], 4), ([(-2.75, -.42), (-2.40, .12), (-1.95, .46), (-1.45, .52), (-1.05, .36), (-.78, .16)], 5), ([(2.65, -.88), (2.05, -.56), (1.50, -.42), (1.02, -.50), (.60, -.66), (.24, -.80)], 6), ([(-2.65, -.88), (-2.05, -.56), (-1.50, -.42), (-1.02, -.50), (-.60, -.66), (-.24, -.80)], 7)]
def tailed():
    W = [wound(L, (.075, .115, .150, .160, .135, .100, .050) if len(L) == 7 else (.075, .125, .155, .150, .110, .050), s) for L, s in WOUND]
    def shapes(p):
        S = []
        for T, K, a in W:
            d, t, *_ = T.at(p); f = T.T[T.tree.query(p)[1]]; e, u, i = K.at(p); fl = K.way[i]; tt = np.clip(a[i] + .10 * u, 0, 1); S.append((d, t, f, e, tt, fl, u, i))
        d, e = np.stack([s[0] for s in S]), np.stack([s[3] for s in S]); w, x, r = d.argmin(0), e.argmin(0), np.arange(len(p)); pick = lambda k, j: np.stack([s[k] for s in S])[j, r]; t, f, tt, fl, u, i = pick(1, w), pick(2, w), pick(4, x), pick(5, x), pick(6, x), pick(7, x)
        return [Shape(d[w, r], lambda k: F.shade(t[k], f[k], p[k]) * .8, lambda k: np.clip(.5 - .5 * hair(p[k], f[k]), 0, 1), FUR), Shape(e[x, r], lambda k: F.shade(tt[k] + .02 * (rnd(i[k]) - .5), fl[k], p[k]) * (.76 + .30 * u[k] + .16 * (rnd(i[k], 2) - .5))[:, None], lambda k: np.clip(.5 - .5 * hair(p[k], fl[k]), 0, 1), FUR)]
    return clip(shapes, .985)
def paw(J, R, to, k=1.):
    """A black-stockinged leg along these points, the paw at its end turned `to`."""
    J = np.asarray(J, float); n = unit(J[-1]); z = unit(np.asarray(to, float) - (np.asarray(to, float) @ n) * n); M = np.stack([np.cross(n, z), n, z], 1)
    def shapes(p):
        d, t = limb(p, J, R, 7); T = unit(J[-1] - J[0]); f = np.tile(T, (len(p), 1)); q = (p - J[-1]) @ M / k; a, c = paws(q, (0, -.03, 0), .080, .060, .115, 4, .3, .016); d = melt(d, a * k, .03); bl = step(.15, .40, t)
        return [Shape(d - .004 * strands(p, f, 16, 4, 6), lambda i: lerp(furry(p[i], f[i], FD, FC, FT), furry(p[i], f[i], INK * .5, INK, INK * 2.1), bl[i]), lambda i: np.clip(.4 - .5 * hair(p[i], f[i]), 0, 1), FUR), Shape(c * k, INK * .6, None, (0, .3))]
    return shapes
BELL = at(0, -.70, .90)
def bellcut(m):
    """Of the collar only the bell."""
    return lambda p: (np.linalg.norm(m.back(p) - F.BE - [0, .015, 0], axis=1) - .112) * m.s.min()
def closed_parts():
    n = 'all'; bl = Move(F.BE, np.eye(3), BELL, frame((0, 0, 0), at(0, -.45), (1., 0, 0))[1], 1.30)
    P = [piece('lantern', lantern(.868, [((1.45, .02), .52), ((-1.45, .02), .52), ((2.62, .30), .40), ((-2.62, .30), .40)]), *BOX, .0092, 17000, n, detail=1.25, wear=(0, .05)), piece('tails', tailed(), *BOX, .0090, 40000, n, detail=.95, wear=(0, .05)), carry(mon('collar'), bl, n, faces=4500, clip=.990, cut=bellcut(bl), detail=1.2)]
    P += [carry(mon(k), FACE, n, faces=f, clip=.988, detail=d) for k, f, d in (('head', 15000, 1.35), ('cheeks', 6000, 1.))]
    return thin(P + [piece(f'paw_{e}', clip(paw([ab(s * .92, -.36, .86), ab(s * .66, -.50, .885), ab(s * .40, -.55, .895)], (.085, .072, .060), [-s * .8, -.35, .4]), .986), *BOX, .0078, 4500, n, detail=1.1, wear=(0, .1)) for s, e in ((1, 'l'), (-1, 'r'))], 98000)

# ---- open
UP = 1.26; HEAD = Move(HO, np.eye(3), (0, .92, .84), np.eye(3), 1.36); NECK = [(0, .20, .50), (0, .56, .72), (0, .84, .80)]
def neck(p): return limb(p, NECK, (.36, .25, .19), 6)[0]
def chest(p): return melt(np.linalg.norm(p, axis=1) - .820, neck(p), .06)
def nape(p):
    f = unit(np.stack([.4 * p[:, 0], -np.ones(len(p)), -.3 * np.ones(len(p))], 1)); return [Shape(np.maximum(neck(p), .78 - np.linalg.norm(p, axis=1)), lambda k: furry(p[k], f[k], FD, FC, FT), lambda k: np.clip(.5 - .5 * hair(p[k], f[k]), 0, 1), FUR)]
def ruff():
    keep = lambda q: (neck(q) < .03) & (q[:, 1] > .24) & (q[:, 1] < 1.0) & (np.linalg.norm(q, axis=1) > .80); way = lambda q, w: np.stack([.45 * np.sign(q[:, 0]) * (np.abs(q[:, 0]) > .05), -.95 + 0 * q[:, 0], -.15 + 0 * q[:, 0]], 1) + w * .22
    def cols(K, p): return None
    def mix_(nm, front, cols, seed):
        q = tufts(nm, chest, lambda q: keep(q) & ((q[:, 2] + .55 * (q[:, 1] - .5) > .70) == front), way, lambda q: .24 + 0 * q[:, 0], (.030, .042), 9000, seed, ((-.5, .2, .2), (.5, 1.05, 1.1)), .050, ((-.9, -.3, -.1), (.9, 1.2, 1.4)), 12000, None, cols); q.node = 'head'; return q
    return [mix_('ruff', True, (CD, CREAM, np.array([255, 252, 240.])), 14), mix_('scruff', False, (FD, FC, FT), 15)]
TA = np.array([0, .30, -.74]); TAIL = Move((0, 1.16, -.66), np.eye(3), TA, np.eye(3), .90)
CO = Move(F.CP[:-1].mean(0), np.eye(3), (0, .44, .66), frame((0, 0, 0), (0, .06, 1.), (1., 0, 0))[1], (1.72, 1.50, 1.42))
def standing(x, y0, z0, z1, z2, lift=0.): return [np.array([x, y0, z0]), np.array([x * 1.12, y0 - .34, z1]), np.array([x * 1.08, -UP + .36 + lift, z2]), np.array([x * 1.08, -UP + .085 + lift, z2 - .02])]
LEGS = dict(leg_fl=standing(.36, -.34, .40, .46, .50), leg_fr=[np.array([-.36, -.30, .42]), np.array([-.42, -.50, .74]), np.array([-.42, -.80, .90]), np.array([-.42, -.92, .90])], leg_bl=standing(.38, -.34, -.38, -.30, -.60), leg_br=standing(-.38, -.34, -.38, -.40, -.74))
def leg(J, R):
    def shapes(p):
        d, t = limb(p, J, R, 7); f = np.tile([0, -1., 0], (len(p), 1)); q = p - J[-1]; a, c = paws(q, (0, -.085, .02), .100, .078, .150, 4, .3, .020); d = melt(d, a, .04); bl = step(.34, .56, t)
        return [Shape(d - .005 * strands(p, f, 14, 4, 6), lambda i: lerp(furry(p[i], f[i], FD, FC, FT), furry(p[i], f[i], INK * .5, INK, INK * 2.1), bl[i]), lambda i: np.clip(.4 - .5 * hair(p[i], f[i]), 0, 1), FUR), Shape(c, INK * .6, None, (0, .3))]
    return shapes
def open_parts():
    S = [piece('body', lantern(.842, [((1.35, -.02), .56), ((-1.35, -.02), .56), ((2.55, .05), .46), ((-2.55, .05), .46)]), *BOX, .0092, 17000, 'body', detail=1.2, wear=(0, .05)), piece('neck', nape, (-.5, .1, .1), (.5, 1.15, 1.2), .011, 5000, 'head', detail=.7, wear=(0, 0)), *ruff(), carry(mon('collar'), CO, 'head', faces=8000, detail=1.2)]
    S += [carry(mon(k), HEAD, 'head', faces=f, detail=d) for k, f, d in (('head', 14000, 1.25), ('cheeks', 6000, .9))] + [carry(mon('tails'), TAIL, 'tail', faces=36000, detail=.78), carry(mon('lanterns'), TAIL, 'tail', faces=15000, detail=1.1)]
    for n, J in LEGS.items(): q = np.array(J); S.append(piece(n, leg(J, (.20, .135, .080, .070)), tuple(q.min(0) - [.26, .12, .26]), tuple(q.max(0) + [.26, .2, .32]), .0088, 6000, n, detail=1., wear=(0, .1)))
    return thin(S, 142000)
MOVES = dict(head=dict(at=(0, .40, .55), fold=(0, .30, .42), turn=(0, .10)), tail=dict(at=TA, fold=np.array([0, .10, -.30]), turn=(0, 1.0)))
for n, J in LEGS.items(): c = J[0]; MOVES[n] = dict(at=c, fold=c * [.55, 1, .55] + [0, .34, 0])
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.05, rough=.6)
