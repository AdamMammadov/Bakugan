"""
Seraph Kaolith's ball, the game's own design. Closed: the winged guardian with its wings shut round it, so most of the ball is
feathers of coloured glass in gold leading, laid one over the next from the shoulders to the back; the crowned face looks out
of a sun of straight mane, the rose window lies under its chin between two forepaws in gold cuffs, and behind, where the wings
meet, the tail is curled round the lamp. Open: it stands with one paw lifted, throws the wings up and holds the lamp high.
What is the same on the monster (tools/monsters/seraph.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
K = load(os.path.join(HERE, 'kaolith.py'), 'lionball')
S = load(os.path.join(HERE, '..', 'monsters', 'seraph.py'), 'seraph_')
import beast
L, B = S.L, K.B; carry, piece, thin, at, ab, clip, Wrap, bk = K.carry, K.piece, K.thin, K.at, K.ab, K.clip, K.Wrap, K.bk
BOX, HONEY, GOLD, MG, H2, TILT = B.BOX, S.HONEY, S.GOLD, S.MG, S.H2, S.TILT; RIM = .980; w0 = dict(wear=(0, .1))
A = {}
def mon(name):
    if not A: P = S.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]

# ---- closed
FO = H2 + TILT @ np.array([0, 0, .20]); FACE = Wrap(FO, TILT, at(0, .30), (0, 1, 0), .835, 1.04, .42, lambda q: .30 * step(.22, .36, np.abs(q[:, 0])) + .06 * step(.20, .34, q[:, 1]))
ROSE = Move(S.RV[0] + S.RW[0] * .052, S.RM, at(0, -.60, .915), frame((0, 0, 0), at(0, -.60), (1., 0, 0))[1], 1.0)
def rosecut(p): q = (ROSE.back(p) - S.RV[0] - S.RW[0] * .052) @ S.RM; return np.maximum(np.hypot(q[:, 0], q[:, 1]) - .312, -q[:, 2] - .075)
def mask(p): q = FACE.back(unit(p) * .88) - FO; x, y = np.abs(q[:, 0]), q[:, 1]; return np.minimum((np.hypot(x / .38, (y - .10) / .36) - 1) * .36, (np.hypot(x / .24, (y + .18) / .24) - 1) * .24)
LP = bk(0, -.12, .735); LR = L.LR; LS = .235 / LR
def shell(p):
    r = np.linalg.norm(p, axis=1); d = np.maximum(r - .872, np.maximum(.050 - mask(p), .235 + .018 - np.linalg.norm(p - LP, axis=1))); return S.lit(L.china(d, p))
class Round(S.Feathers):
    """The same feathers laid on a ball: each from a spot on it, along it, leaning on the next one."""
    def __init__(s, B_, way, ln, W, r, bend, lean, seed=0, P=.19):
        s.O = unit(np.asarray(B_, float)); way = np.asarray(way, float); s.X = unit(way - (way * s.O).sum(1)[:, None] * s.O); s.Y = np.cross(s.O, s.X); s.r, s.lean = np.asarray(r, float), lean; s.L = np.asarray(ln, float); s.W = np.asarray(W, float); s.k = np.stack([np.asarray(bend, float), 0 * s.W], 1); s.B = s.O * s.r[:, None]; s.seed, s.P = seed, P
    def local(s, i, p):
        r = np.linalg.norm(p, axis=1); u = p / np.maximum(r, 1e-6)[:, None]; a = np.arcsin(np.clip(u @ s.Y[i], -1, 1)); t = np.arctan2(u @ s.X[i], u @ s.O[i]); return t * .92, a * .92, r - s.r[i] - s.lean * a - .9 * a * a
def wing(sg):
    lat = np.linspace(1.02, -.62, 10); lon = 1.02 + .24 * np.cos(lat * 1.2) ; O = np.array([at(sg * (x + .10 * (y < -.3)), y) for x, y in zip(lon, lat)]); end = np.array([at(sg * (np.pi - .10 - .12 * (i % 2)), y) for i, y in enumerate(np.linspace(.92, -.86, 10))]); ln = np.arccos(np.clip((O * end).sum(1), -1, 1)) * .92 + .075; n = len(O)
    F = Round(O, end - O, ln, np.full(n, .128), np.full(n, .915), np.linspace(.05, -.05, n) * sg, -.13 * sg, 0 if sg > 0 else 4)
    lc = np.linspace(1.10, -.60, 9); oc = np.array([at(sg * (.94 + .24 * np.cos(y * 1.2) + .10 * (y < -.3)), y) for y in lc]); ec = np.array([at(sg * 2.7, y * .92) for y in lc]); C = Round(oc, ec - oc, np.full(9, .54), np.full(9, .106), np.full(9, .950), np.zeros(9), -.13 * sg, 1 if sg > 0 else 5, .17); return F, C
WINGS = {s: wing(s) for s in (1, -1)}
def wingbone(s):
    P = np.array([at(s * a, b, r) for a, b, r in ((.98, -.60, .880), (1.02, -.20, .890), (1.10, .22, .890), (1.04, .66, .885), (.78, 1.02, .875), (.25, 1.24, .860))]); C = curve(P, 9)
    def shapes(p):
        d, t = chain(p, C, thick(len(C), .070, .092, .096, .092, .080, .060)); j = np.min([np.maximum(np.abs(np.linalg.norm(p - c, axis=1) - .105) - .030, d - .020) for c in P[[1, 2, 3, 4]] + 0], 0); j = np.maximum(d - .018, np.min([np.abs((p - P[i]) @ unit(P[i + 1] - P[i - 1])) - .022 for i in (1, 2, 3, 4)], 0) + 9 * (np.min([np.linalg.norm(p - P[i], axis=1) for i in (1, 2, 3, 4)], 0) > .16)); return S.lit(L.china(d, p, None, None, .7)) + [Shape(j, lambda k: beaten(p[k], GOLD, .024, .25), lambda k: dents(p[k], .024) * .3, MG)]
    return shapes
def sun():
    """The mane laid flat round the face."""
    g = np.random.default_rng(4); c = at(0, .28); X = np.array([1., 0, 0]); Y = np.cross(c, X); O = []
    for r0, n, ln, r, off, lift in ((.62, 24, .56, .052, .5, .0), (.48, 23, .54, .055, 0., .010), (.35, 21, .46, .052, .5, .020)):
        for i in range(n):
            a = 2 * np.pi * (i + off + g.uniform(-.14, .14)) / n; e = np.sin(a) * X + np.cos(a) * Y; low = np.clip(-np.cos(a), 0, 1)
            if low > .93: continue
            q = np.cross(c, e); l = ln * (1 + g.uniform(-.13, .13)) * (1 - .25 * low); sd = (1 if np.sin(a) > 0 else -1) * (1 if i % 3 else -.7); P = []
            for f, v, h in ((0, 0, .0), (.32, .07, 1.), (.68, -.05, 1.), (.93, .06, 1.), (1.0, .17, 1.)): b = r0 + f * l; o = unit(np.cos(b) * c + np.sin(b) * unit(e + q * sd * v * l / max(np.sin(b), .3))); P.append(o * (.915 + lift - .03 * (1 - h)))
            O.append((P, np.array([.92, 1., .82, .55, .34]) * r * g.uniform(.9, 1.1)))
    C = np.array([np.mean(P, 0) for P, _ in O]); R = np.array([np.linalg.norm(np.array(P) - m, axis=1).max() + .16 for (P, _), m in zip(O, C)]); return lambda p: [S.near_tongues(p, O, C, R), Shape(np.maximum(np.maximum(np.abs(np.linalg.norm(p, axis=1) - .860) - .024, np.arccos(np.clip(unit(p) @ c, -1, 1)) - .80), np.maximum(.060 - mask(p), .30 - np.linalg.norm(p - at(0, -.60, .915), axis=1))), lambda k: np.asarray(HONEY[0]) * np.ones((len(k), 1)), None, S.GLAZE)]
TC = curve([bk(a, b, r) for a, b, r in ((-.05, -1.10, .84), (.30, -.92, .875), (.50, -.52, .885), (.47, -.08, .885), (.22, .26, .885), (-.10, .30, .885), (-.12, .17, .875))], 10)
def tail(p):
    d, t = chain(p, TC, thick(len(TC), .105, .098, .092, .084, .076, .066, .058)); j = t * 11; f = np.abs(j % 1 - .5) * 2; d = d - .010 * (1 - f**2.5); r = np.maximum(d - .010, (1 - f) * .09 - .011) + 9 * (t > .97) + 9 * (t < .03); cap = ellipsoid(p, TC[-1], (.075, .075, .075)); return S.lit(L.china(d, p, None, None, .7)) + [Shape(np.minimum(r, cap), lambda k: beaten(p[k], GOLD, .024, .25), lambda k: dents(p[k], .024) * .3, MG)]
FORE = np.array([ab(a, b, r) for a, b, r in ((1.26, -.42, .82), (1.02, -.72, .850), (.74, -.86, .860), (.50, -.80, .865))])
def cuffed(P, R, make):
    P = np.asarray(P, float); v = unit(P[-1] - P[-2])
    def shapes(p):
        Q = make(p); d = limb(p, P, R, 7)[0]; g = np.full(len(p), 9.)
        for f, W in ((.22, .016), (.40, .030), (.58, .016)): c = P[-2] + (P[-1] - P[-2]) * f; g = np.minimum(g, np.maximum(np.abs((p - c) @ v) - W, np.abs(d - .006) - .018) + 9 * (np.linalg.norm(p - c, axis=1) > .20))
        return Q + [Shape(g, lambda k: beaten(p[k], GOLD, .024, .2), lambda k: dents(p[k], .024) * .3, MG)]
    return shapes
def fore(s): P = FORE * [s, 1, 1]; R = (.115, .118, .108, .098); return cuffed(P, R, K.pawed(P, R, at(0, -.62, .9) - P[-1] + [0, -.10, 0], .78))
def lid(p, k=.050): return np.maximum(k - mask(p), .325 - np.linalg.norm(p - at(0, -.60, .915), axis=1))   # nothing over the face or the window
def under(shapes, *keep, k=.050):
    """Cut away under the face, the window, the tail."""
    def cut(p):
        Q = shapes(p); c = lid(p, k)
        for f in keep: c = np.maximum(c, f(p))
        for q in Q: q.d = np.maximum(q.d, c)
        return Q
    return cut
def lampcut(p): return .235 + .02 - np.linalg.norm(p - LP, axis=1)
def closed_parts():
    n = 'all'; P = [piece('shell', shell, *BOX, .0098, 9000, n, soft=.004, detail=.9, **w0), piece('sun', clip(under(sun(), k=.006), .990), *BOX, .0084, 21000, n, detail=1., **w0), piece('tail', clip(tail, .990), *BOX, .0084, 6500, n, soft=.004, detail=1., **w0), carry(mon('lamp'), Move(S.LP, np.eye(3), LP, frame((0, 0, 0), bk(0, -.12), (1., 0, 0))[1], .235 / (LR * .78)), n, faces=7000, detail=1.1), carry(mon('rose'), ROSE, n, faces=8500, cut=rosecut, detail=1.35)]
    P += [carry(mon(k), FACE, n, faces=f, clip=.990, detail=d) for k, f, d in (('head', 13000, 1.35), ('crown', 5000, 1.2), ('brows', 4500, 1.1), ('jaw', 5000, 1.2))]
    for s, e in ((1, 'l'), (-1, 'r')):
        F, C = WINGS[s]; P += [piece(f'glass_{e}', clip(under(F.shapes, lampcut), .984), *BOX, .0090, 17000, n, soft=.003, detail=1.15, **w0), piece(f'cover_{e}', clip(under(lambda p, C=C: C.shapes(p, True)), .992), *BOX, .0088, 6500, n, soft=.003, detail=1., **w0), piece(f'arm_{e}', clip(under(wingbone(s)), .990), *BOX, .0086, 4500, n, soft=.004, detail=1., **w0), piece(f'fore_{e}', clip(fore(s), .990), *BOX, .0084, 5500, n, soft=.004, detail=1.1, **w0), piece(f'hind_{e}', clip(K.hind(s), .984), *BOX, .0088, 3500, n, soft=.004, detail=.9, **w0)]
    return thin(P, 118000)

# ---- open
UP = 1.26; HEAD = Move(H2, np.eye(3), (0, .70, .80), np.eye(3), .98); WS = .74; RO = Move(S.RV[0] + S.RW[0] * .052, S.RM, (0, -.30, .875), frame((0, 0, 0), (0, -.24, 1.), (1., 0, 0))[1], 1.0)
def rocut(p): q = (RO.back(p) - S.RV[0] - S.RW[0] * .052) @ S.RM; return np.maximum(np.hypot(q[:, 0], q[:, 1]) - .312, -q[:, 2] - .075)
def body(p): return S.lit(L.china(K.ball(p), p, L.scroll(p, K.STAND)))
def wmove(s): return Move((s * .22, 2.00, -.04), np.eye(3), (s * .46, .60, -.16), np.eye(3), WS)
FEET = dict(K.FEET); FEET['leg_fr'] = (((-.42, -.28, .44), (-.48, -.44, .76), (-.48, -.62, .98)), (.24, .170, .122))
def leg(J, R, up=False):
    J = np.asarray(J, float); make = K.foot(J, R)
    return cuffed(J, R, make)
def open_parts():
    P = [piece('body', body, *BOX, .0092, 16000, 'body', detail=1.1, **w0), carry(mon('rose'), RO, 'body', faces=8500, cut=rocut, detail=1.3)]
    P += [carry(mon(k), HEAD, 'head', faces=f, detail=d) for k, f, d in (('head', 13000, 1.25), ('brows', 4000, 1.), ('jaw', 5000, 1.1), ('crown', 5000, 1.15), ('beard', 4000, .95), ('mane', 26000, .9))]
    T = Move(S.TB, np.eye(3), (0, .30, -.78), np.eye(3), .74); P += [carry(mon('tail'), T, 'tail', faces=6500, detail=1.), carry(mon('lamp'), T, 'tail', faces=6500, detail=1.), carry(mon('plume'), T, 'tail', faces=4500, detail=.95)]
    for s, e, x in ((1, 'l', ''), (-1, 'r', '_r')): P += [carry(mon(k + x), wmove(s), 'wing_' + e, faces=f, detail=d) for k, f, d in (('wing_glass', 15500, 1.2), ('wing_cover', 7000, 1.05), ('wing_arm', 4500, 1.))]
    for nm, (J, R) in FEET.items(): q = np.array(J); P.append(piece(nm, leg(J, R), tuple(q.min(0) - [.32, .24, .32]), tuple(q.max(0) + [.32, .3, .42]), .0088, 6000, nm, soft=.004, detail=1., **w0))
    return thin(P, 160000)
MOVES = dict(head=dict(at=(0, .46, .55), fold=(0, .16, .18), turn=(0, .20)), tail=dict(at=np.array([0, .30, -.78]), fold=np.array([0, -.08, .02]), turn=(0, .7)), wing_l=dict(at=np.array([.46, .60, -.16]), fold=np.array([.30, .32, -.10]), turn=(2, -.75)), wing_r=dict(at=np.array([-.46, .60, -.16]), fold=np.array([-.30, .32, -.10]), turn=(2, .75)))
for n, (J, _) in FEET.items(): c = np.array(J[0]); MOVES[n] = dict(at=c, fold=c * [.55, 1, .55] + [0, .30, 0])
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.05, rough=.3)
