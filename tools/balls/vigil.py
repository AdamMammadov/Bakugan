"""
Vigil Fanarix's ball, the game's own design. Closed: the fox has drawn all nine of its tails forward round the ball, turned a
little like a wheel, and looks out from the middle of them as out of a flower; between every two tails a small paper lantern
burns on the blue of the coat, and under the chin hangs the bell. Open: the coat of the lantern bearers stands up on black legs,
tied with its straw rope, the pole with its three tiers of lanterns goes up behind the shoulder and the nine tails open.
What is the same on the monster (tools/monsters/vigil.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
B = load(os.path.join(HERE, 'yelvorn.py'), 'wrapkit')
O = load(os.path.join(HERE, 'fanarix.py'), 'foxball'); F = O.F
V = load(os.path.join(HERE, '..', 'monsters', 'vigil.py'), 'vigil')
import beast
carry, piece, thin, at, ab, off, clip, Wrap, BOX = (getattr(B, k) for k in ('carry', 'piece', 'thin', 'at', 'ab', 'off', 'clip', 'Wrap', 'BOX'))
NAVY, WHITE, RED, STRAW, BRASS, PAPER, INK, FUR, MB = (getattr(V, k) for k in ('NAVY', 'WHITE', 'RED', 'STRAW', 'BRASS', 'PAPER', 'INK', 'FUR', 'MB'))
A = {}
def mon(name):
    if not A: P = V.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
# ---- the coat, made round: fire climbs up from its hem, the mark of its street on the back
def coat(R, hem, high, lap=False):
    def shapes(p):
        r = np.linalg.norm(p, axis=1); u = unit(p); la = np.arcsin(np.clip(u[:, 1], -1, 1)); lo = np.arctan2(u[:, 0], u[:, 2]); pl = np.sin(lo * 11 + .9 * np.sin(lo * 4)) * np.cos(la); ga = np.maximum(step(.15, -.35, la), lap * .8 * np.exp(-(np.maximum(la + .10, 0) / .30)**2)); d = r - R - .014 * pl * ga; x = np.abs(lo) * np.cos(la); edge = np.where((la < .62) & (u[:, 2] > 0), x - np.interp(la, [-.05, .62], [.03, .27]), np.arccos(np.clip(u @ at(0, .95), -1, 1)) - .42) if lap else np.full(len(p), 9.); on = la > -.02
        def cloth(k):
            n = 15; v_ = lo[k] / (2 * np.pi) * n; i = np.floor(v_); f = v_ - i - .5; h = high * (.8 + .5 * rnd(i % n, 3)); v = (la[k] - hem) / h; fl, inn = V.flame_(f, v, .40, i); wv = .5 + .5 * np.sin(p[k] @ np.array([210., 40., 160.])); wf = .5 + .5 * np.sin(p[k, 1] * 330); c = NAVY * (.86 + .12 * wv * wf + .10 * bumps(p[k], 5) - .16 * step(-.2, -.95, pl[k]))[:, None]
            c = lerp(c, lerp(np.tile(RED, (len(k), 1)), (244, 108, 34), np.clip(v * 1.1, 0, 1)), step(.03, -.03, fl)); c = lerp(c, lerp(np.tile((255, 224, 130), (len(k), 1)), (255, 176, 66), np.clip(v * 1.6, 0, 1)), step(.03, -.03, inn)); c = lerp(c, RED * .9, step(hem - .02, hem - .05, la[k]))
            bx, by = off(p[k] * [1, 1, -1]); w = np.hypot(bx, by - .16); b1, b2 = V.flame_(bx / .17, (by - .02) / .31, .46, .6); back = u[k, 2] < 0; c = lerp(c, WHITE, (np.abs(w - .25) < .024) * back); c = lerp(c, WHITE, step(.03, -.03, b1) * back * (b2 > 0)); return lerp(c, WHITE * .97, step(.060, .052, np.abs(edge[k] - .03)) * on[k])
        return [Shape(d + .016 * np.clip(1 - np.abs(edge) / .012, 0, 1) * on, cloth, lambda k: .5 * step(-.35, -.95, pl[k]) * ga[k], (0, .82))]
    return shapes
LA = np.array([[0, .12], [0, .135], [.030, .142], [.095, .120], [.125, .062], [.130, 0], [.125, -.062], [.095, -.120], [.030, -.142], [0, -.135], [0, -.12]])
def little(C, k=1.):
    """Small round lanterns lying at these places, their tops turned to the crown of the ball."""
    C = np.array(C); N = unit(C); U = unit(np.array([0, 1., 0]) - N * N[:, 1:2]); X = np.cross(U, N); tr = cKDTree(C)
    def shapes(p):
        w = tr.query(p)[1]; q = (p - C[w]) / k; x, y, z = (q * X[w]).sum(1), (q * U[w]).sum(1), (q * N[w]).sum(1); r = np.hypot(x, z); rib = np.abs((y / .030) % 1 - .5) * 2; b = np.hypot(r, y * .92) - .128 + .0055 * (1 - rib**2); b = np.maximum(b, np.abs(y) - .122); cap = np.maximum(r - .062, np.abs(np.abs(y) - .120) - .016); ts = np.maximum(r - np.interp(-y, [.13, .17, .20, .28], [.014, .030, .018, .034]), np.abs(y + .20) - .075); f1, f2 = V.flame_(np.arctan2(x, z) * .13 / .05, (y + .085) / .17, .95, w * 1.)
        def paper(i): c = lerp(PAPER * (.97 + .05 * speck(p[i], 40))[:, None], (255, 230, 160), np.clip(1 - np.abs(y[i]) / .10, 0, 1) * .8); m = step(.06, -.06, f1[i]) * (f2[i] > 0); return lerp(c, RED * .95, m), .95 * (1 - .55 * m) * (.66 + .34 * rib[i])
        return [Shape(b * k, paper, lambda i: .5 * step(.35, .0, rib[i]), (0, .55)), Shape(cap * k, INK, None, (0, .4)), Shape(ts * k, lambda i: RED * (.86 + .2 * np.sin(np.arctan2(x[i], z[i]) * 9))[:, None], None, (0, .75))]
    return shapes
BELL = ab(0, -.80, .905)

# ---- closed: nine tails for a flower
def petal(i):
    f = (i - 4) * 2 * np.pi / 9; W = np.array([2.85, 2.35, 1.82, 1.34, .92, .69]); R = (.050, .105, .150, .165, .125, .045); a = f + .34 * (W - .69); return [tuple(ab(w * np.sin(t), w * np.cos(t), .900 - .30 * r)) for w, t, r in zip(W, a, R)], R
def flower():
    T = []; g = np.random.default_rng(8); Q, W, U, L, H, K_ = [], [], [], [], [], []
    for i in range(9):
        C, R = petal(i); C = np.array(C); t = Tube(C, R, unit(C), 9); T.append(t); n = 250; x = g.uniform(.06, .97, n); a = g.uniform(-1.7, 1.7, n); q, u, w = t.on(x, a, -.012); Q.append(q); U.append(u); W.append(w + u * .10); L.append(np.interp(x, [0, .3, .7, 1], [.14, .21, .23, .15]) * g.uniform(.75, 1.2, n)); H.append(np.interp(x, [0, .3, .7, 1], [.016, .026, .028, .016])); K_.append(x)
    K_ = np.concatenate(K_); K = Locks(np.concatenate(Q), np.concatenate(W), np.concatenate(L), np.concatenate(H), .26, np.concatenate(U), 8)
    def shapes(p):
        R = [t.at(p) for t in T]; D = np.stack([b[0] for b in R]); w = D.argmin(0); i = np.arange(len(p)); d, t = D[w, i], np.stack([b[1] for b in R])[w, i]; f = np.stack([e.T[e.tree.query(p)[1]] for e in T])[w, i]; dl, tl, j = K.at(p); fl = K.way[j]; tt = np.clip(K_[j] + .10 * tl, 0, 1)
        return [Shape(d, lambda k: V.shade(t[k], f[k], p[k]) * .8, lambda k: np.clip(.5 - .5 * hair(p[k], f[k]), 0, 1), FUR), Shape(dl, lambda k: V.shade(tt[k] + .02 * (rnd(j[k]) - .5), fl[k], p[k]) * (.76 + .30 * tl[k] + .16 * (rnd(j[k], 2) - .5))[:, None], lambda k: np.clip(.5 - .5 * hair(p[k], fl[k]), 0, 1), FUR)]
    return clip(shapes, .985)
GAP = [(w * np.sin(t), w * np.cos(t)) for i in range(8) for w in (1.20,) for t in [(i - 3.5) * 2 * np.pi / 9 + .34 * (w - .69)]]
def closed_parts():
    n = 'all'; bl = Move(F.BE, np.eye(3), BELL, frame((0, 0, 0), at(0, -.55), (1., 0, 0))[1], 1.30)
    return thin([piece('coat', coat(.846, -.62, .50), *BOX, .0095, 12000, n, detail=1., wear=(0, .08)), piece('tails', flower(), *BOX, .0088, 44000, n, detail=.95, wear=(0, .05)), piece('lanterns', clip(little([ab(a, b, .885) for a, b in GAP], .92), .985), *BOX, .0070, 15000, n, detail=1.25, wear=(0, .05)), carry(O.mon('collar'), bl, n, faces=4500, clip=.990, cut=O.bellcut(bl), detail=1.2)]
        + [carry(mon(k), FACE, n, faces=f, clip=.988, detail=d) for k, f, d in (('head', 15000, 1.35), ('cheeks', 6000, 1.))], 98000)
_w = O.FACE; FACE = Wrap(V.HM.on(F.HO), V.HM.on(F.HO[None] + np.eye(3)) - V.HM.on(F.HO), at(0, .03), (0, 1, 0), .845, 1.58 / 1.16, .35 / 1.16, _w.rise and (lambda q: 1.16 * _w.rise(q / 1.16)))

# ---- open
UP = 1.26; HEAD = Move(V.HM.on(F.HO), V.HM.on(F.HO[None] + np.eye(3)) - V.HM.on(F.HO), (.02, .95, .82), rot((0, 1, 0), .16), 1.16)
def belt(p):
    t = np.linspace(0, 2 * np.pi, 96); q = np.stack([.885 * np.sin(t), -.14 + .05 * np.cos(t), .885 * np.cos(t)], 1); d, tw = rope(p, q, .066, 70); kn = np.array([0, -.10, .915]); hs = np.full(len(p), 9.); d2, t2 = rope(p, curve([kn, kn + [.17, .11, .0], kn + [.27, -.02, -.03], kn + [.05, -.05, .05], kn + [-.17, .11, .0], kn + [-.27, -.02, -.03], kn + [-.01, -.01, .06]], 7), .042, 42); d = np.where(d2 < d, d2, d); tw = np.where(d2 <= d, t2, tw)
    for s in (1, -1): a = kn + [.08 * s, -.05, .05]; b = a + [.08 * s, -.40, -.04]; e = b - a; u = np.clip(((p - a) @ e) / (e @ e), 0, 1); w = p - a - u[:, None] * e; an = np.arctan2(w[:, 0], w[:, 2]); hs = np.minimum(hs, np.linalg.norm(w, axis=1) - np.interp(u, [0, .15, .25, .35, 1], [.028, .044, .026, .037, .062]) - .005 * np.sin(an * 12))
    h = strands(p, np.tile([0, -1., .1], (len(p), 1)), 50, 8); return [Shape(d, lambda k: STRAW * (.82 + .20 * tw[k] + .16 * speck(p[k], 46))[:, None], lambda k: np.clip(.2 - .8 * tw[k] + .3 * speck(p[k], 60), 0, 1), (0, .82)), Shape(hs * .9, lambda k: STRAW * (.86 + .24 * h[k])[:, None], lambda k: np.clip(.5 - .6 * h[k], 0, 1), (0, .85))]
PO = V.pole_at(1.62); POLE = Move(PO, np.eye(3), (-.44, .52, -.50), rot((0, 0, 1), -.16) @ rot((1, 0, 0), -.10), .60)
def polecut(p): return PO[1] - POLE.back(p)[:, 1]
TA = np.array([0, .30, -.72]); TAIL = Move((0, 1.10, -.44), np.eye(3), TA, rot((1, 0, 0), .10), .66)
S_ = O.standing; LEGS = dict(leg_fl=[np.array([.36, -.30, .42]), np.array([.44, -.54, .72]), np.array([.43, -.90, .74]), np.array([.43, -UP + .085, .76])], leg_fr=S_(-.36, -.34, .40, .50, .44), leg_bl=S_(.38, -.34, -.38, -.44, -.78), leg_br=S_(-.38, -.34, -.38, -.28, -.56))
def open_parts():
    bl = Move(F.BE, np.eye(3), (0, -.34, .94), np.eye(3), 1.5)
    P = [piece('body', coat(.846, -.66, .44, True), *BOX, .0092, 16000, 'body', detail=1.25, wear=(0, .08)), piece('belt', belt, (-1.05, -.75, -1.05), (1.05, .15, 1.15), .0088, 11000, 'body', detail=1.1, wear=(.1, .1)), carry(O.mon('collar'), bl, 'body', 'bell', faces=3500, cut=O.bellcut(bl), detail=1.1), piece('neck', O.nape, (-.5, .1, .1), (.5, 1.15, 1.2), .011, 5000, 'head', detail=.7, wear=(0, 0)), *O.ruff()]
    P += [carry(mon(k), HEAD, 'head', faces=f, detail=d) for k, f, d in (('head', 14000, 1.25), ('cheeks', 6000, .9))] + [carry(mon('tails'), TAIL, 'tail', faces=40000, detail=.72)] + [carry(mon(k), POLE, 'pole', faces=f, cut=polecut, detail=d) for k, f, d in (('pole', 5000, 1.), ('lanterns', 17000, 1.1), ('finial', 2500, 1.1))]
    for n, J in LEGS.items(): q = np.array(J); P.append(piece(n, O.leg(J, (.20, .135, .080, .070)), tuple(q.min(0) - [.26, .12, .26]), tuple(q.max(0) + [.26, .2, .32]), .0088, 6000, n, detail=1., wear=(0, .1)))
    return thin(P, 150000)
MOVES = dict(head=dict(at=(0, .40, .55), fold=(0, .30, .42), turn=(0, .10)), tail=dict(at=TA, fold=np.array([0, .10, -.30]), turn=(0, 1.0)), pole=dict(at=(-.44, .52, -.50), fold=(-.16, -.30, -.20)))
for n, J in LEGS.items(): c = J[0]; MOVES[n] = dict(at=c, fold=c * [.55, 1, .55] + [0, .34, 0])
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.05, rough=.6)
