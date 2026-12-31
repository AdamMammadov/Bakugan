"""
Kaolith's ball, the game's own design. Closed: the porcelain guardian curled up round its lamp, the curls of its mane standing
round the face like rays, both forepaws on the lamp under its chin; the glazed white back, mended with gold, is the rest of
the ball, clouds brushed on it, and the honey-coloured flames of the tail lie up over it. Open: it gets up on its feet, lifts
its head, puts one paw on the lamp and the tail stands up behind.
What is the same on the monster (tools/monsters/kaolith.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
B = load(os.path.join(HERE, 'yelvorn.py'), 'wrapkit')
L = load(os.path.join(HERE, '..', 'monsters', 'kaolith.py'), 'lion')
import beast
carry, piece, thin, at, ab, clip, Wrap, seeds = (getattr(B, k) for k in ('carry', 'piece', 'thin', 'at', 'ab', 'clip', 'Wrap', 'seeds'))
BOX, HONEY, GOLD, MG, HO = B.BOX, L.HONEY, L.GOLD, L.MG, L.HO; RIM = .980
A = {}
def mon(name):
    if not A: P = L.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
def bk(a, b, r=1.): return ab(a, b, r) * [-1, 1, -1]   # the same on the far side

# ---- closed
FO = HO + [0, 0, .20]; FACE = Wrap(FO, np.eye(3), at(0, .27), (0, 1, 0), .835, 1.13, .42, lambda q: .30 * step(.22, .36, np.abs(q[:, 0])) + .10 * step(.20, .34, q[:, 1]))
def mask(p): q = FACE.back(unit(p) * .88) - FO; x, y = np.abs(q[:, 0]), q[:, 1]; return np.minimum((np.hypot(x / .40, (y - .11) / .37) - 1) * .36, (np.hypot(x / .25, (y + .18) / .25) - 1) * .24)
LP = at(0, -.66, .725); LS = .74   # the lamp
SPOTS = [(c * .92, c, R, h, t) for c, R, h, t in ((at(1.72, .28), .20, 1, (0, .1, -1.)), (at(-1.72, .22), .20, -1, (0, .1, -1.)), (at(1.95, -.38), .15, -1, (0, .3, -1.)), (at(-1.95, -.42), .15, 1, (0, .3, -1.)), (at(2.62, .62), .13, 1, (1, 0, .3)), (at(-2.62, .55), .13, -1, (-1, 0, .3)))]
def hollow(p): return .055 - np.minimum(mask(p), np.linalg.norm(p - LP, axis=1) - LR * LS)
LR = L.LR
def shell(p):
    r = np.linalg.norm(p, axis=1); m = fold(p); h = np.max([.052 * np.clip(1 - (np.arccos(np.clip(unit(m) @ at(a, b), -1, 1)) / w)**2, 0, 1) for a, b, w in ((1.62, .02, .62), (2.05, -.50, .60))], 0); d = np.maximum(r - .895 - h, hollow(p)); return L.china(d, p, L.scroll(p, SPOTS))
def bed(p): return [Shape(np.maximum(np.maximum(np.linalg.norm(p, axis=1) - .905, np.arccos(np.clip(unit(p)[:, 2] * .97 + unit(p)[:, 1] * .24, -1, 1)) - 1.16), np.maximum(hollow(p) + .02, .80 - np.linalg.norm(p, axis=1))), lambda k: np.asarray(HONEY[0]) * np.ones((len(k), 1)), None, L.GLAZE)]
LEG = np.array([ab(a, b, r) for a, b, r in ((1.30, -.02, .80), (1.08, -.40, .845), (.78, -.66, .860), (.56, -.74, .865))])
def curls():
    P, g = seeds(9000, 3, .01); w = mask(P * .9); a = np.arccos(np.clip(P @ at(0, .24), -1, 1)); ok = (w > .045) & (a < 1.17 + .10 * np.sin(5 * np.arctan2(P[:, 0], P[:, 1]))) & (np.linalg.norm(P * .9 - LP, axis=1) > .36) & (np.min([chain(fold(P * .9), LEG, np.full(4, .12))[0]], 0) > .055); P, w = P[ok], w[ok]; big = .098 + .030 * step(.05, .35, w); keep, big = L.packed(P * .9, big, rnd(np.arange(len(P)), 2) + step(.05, .12, w)); P = P[keep]; K = L.Curls(P * (RIM - .97 * big * 1.08)[:, None], P, big * 1.08, 3); return lambda p: [K.shape(p)]
def lying(L_, s=1): return [(np.array([bk(s * a, b, .972 - r) for (a, b), r in zip(P, R)]), R) for P, R in L_]
FLAMES = lying([([(0, -.62), (.02, -.15), (0, .32), (.06, .72), (.22, .98), (.40, .94), (.40, .80)], (.105, .118, .108, .084, .058, .038, .026))]) + sum([lying([([(.10, -.60), (.27, -.18), (.34, .20), (.42, .50), (.58, .70), (.74, .64), (.72, .52)], (.092, .104, .094, .074, .054, .036, .025)), ([(.18, -.62), (.46, -.32), (.64, -.02), (.78, .18), (.96, .28), (1.08, .20), (1.04, .09)], (.080, .088, .078, .062, .046, .033, .024))], s) for s in (1, -1)], [])
TC = [(0, -.74, .105), (.23, -.76, .095), (-.23, -.76, .095), (.11, -.95, .092), (-.11, -.95, .092), (.42, -.72, .082), (-.42, -.72, .082), (.33, -.94, .082), (-.33, -.94, .082)]; TK = L.Curls(np.array([bk(a, b, RIM - .97 * r) for a, b, r in TC]), np.array([bk(a, b) for a, b, _ in TC]), [r for *_, r in TC], 7)
def tail(p): return [L.tongues(p, FLAMES), TK.shape(p)]
def pawed(J, R, to, k=.80):
    """A leg along these points with its paw at the end, the toes turned `to`."""
    J = np.asarray(J, float); n = unit(J[-1]); z = unit(np.asarray(to, float) - (np.asarray(to, float) @ n) * n); M = np.stack([np.cross(n, z), n, z], 1)
    def shapes(p): a = limb(p, J, R, 7)[0]; q = (p - J[-1]) @ M / k; b, c = L.paw(q, np.zeros(3)); return L.china(melt(a, b * k, .05), p) + [Shape(c * k, lambda i: beaten(p[i], GOLD, .024, .2), None, MG)]
    return shapes
def leg(s): return pawed(LEG * [s, 1, 1], (.12, .125, .115, .105), LP - ab(s * .56, -.74, .865) + [0, 0, .02])
def hind(s): return pawed([at(s * a, b, r) for a, b, r in ((2.0, -.62, .80), (1.62, -.92, .835), (1.18, -1.05, .850))], (.13, .125, .105), [-s * .5, 0, 1.])
def closed_parts():
    n = 'all'; lamp = Move(L.LO, np.eye(3), LP, frame((0, 0, 0), at(0, -.30), (1., 0, 0))[1], LS)
    P = [piece('shell', shell, *BOX, .0092, 17000, n, soft=.004, detail=1.15, wear=(0, .1)), piece('bed', bed, *BOX, .012, 3000, n, detail=.4, wear=(0, 0)), piece('curls', clip(curls(), .986), *BOX, .0084, 30000, n, detail=1., wear=(0, .1)), piece('tail', clip(tail, .986), *BOX, .0084, 13000, n, detail=1., wear=(0, .1)), carry(mon('lamp'), lamp, n, faces=10000, detail=1.2)]
    P += [carry(mon(k), FACE, n, faces=f, clip=.988, detail=d) for k, f, d in (('head', 15000, 1.35), ('brows', 5500, 1.1), ('jaw', 6000, 1.2), ('beard', 3000, 1.))]
    return thin(P + [piece(f'fore_{e}', clip(leg(s), .990), *BOX, .0080, 6000, n, soft=.004, detail=1.1, wear=(0, .1)) for s, e in ((1, 'l'), (-1, 'r'))] + [piece(f'hind_{e}', clip(hind(s), .986), *BOX, .0084, 4500, n, soft=.004, detail=1., wear=(0, .1)) for s, e in ((1, 'l'), (-1, 'r'))], 104000)

# ---- open
UP = 1.26; HEAD = Move(HO, np.eye(3), (0, .56, .84), np.eye(3), 1.02); STAND = [(c * .85, c, R, h, t) for c, R, h, t in ((at(1.75, .22), .22, 1, (0, .1, -1.)), (at(-1.75, .22), .22, -1, (0, .1, -1.)), (at(2.35, -.30), .16, -1, (0, .3, -1.)), (at(-2.35, -.30), .16, 1, (0, .3, -1.)), (at(1.15, -.42), .12, -1, (0, -.3, -1.)), (at(-1.95, .66), .15, 1, (1, 0, -.4)), (at(2.55, .42), .13, -1, (.4, .2, 1.)))]
def ball(p): m = fold(p); return melt(np.linalg.norm(p, axis=1) - .845, ellipsoid(m, (.42, -.32, -.44), (.30, .40, .36)), .12)
def body(p): return L.china(ball(p), p, L.scroll(p, STAND))
TOP = [.42, .62, .83, 1.03, 1.22, 1.40]; SP = L.Curls(*(lambda q, w: (q - w * .022, w))(*onto(ball, np.array([[.03 * (-1)**i, np.cos(a) * .86, -np.sin(a) * .86] for i, a in enumerate(TOP)]))), np.linspace(.110, .088, len(TOP)), 4, (0, 0, -1.))
LAMP = np.array([-.47, -UP + .305, .96]); SUN = Move(L.SV[0], L.SM, (0, -.30, .855), frame((0, 0, 0), (0, -.22, 1.), (1., 0, 0))[1], 1.18)
def suncut(p): q = (SUN.back(p) - L.SV[0]) @ L.SM; return np.maximum(np.hypot(q[:, 0], q[:, 1] - .0) - .20, -q[:, 2] - .035)
def foot(J, R): 
    J = np.asarray(J, float)
    def shapes(p): a = limb(p, J, R, 7)[0]; b, c = L.paw((p - J[-1]) / 1.06, np.zeros(3)); d = melt(a, b * 1.06, .07); return L.china(np.maximum(d, -UP - p[:, 1]), p) + [Shape(np.maximum(c * 1.06, -UP + .004 - p[:, 1]), lambda i: beaten(p[i], GOLD, .024, .2), None, MG)]
    return shapes
FEET = dict(leg_fl=(((.42, -.30, .42), (.46, -.62, .48), (.46, -.86, .46), (.46, -UP + .155, .54)), (.24, .185, .150, .135)), leg_fr=(((-.42, -.26, .44), (-.47, -.40, .74), (-.47, -.545, .92)), (.24, .175, .125)), leg_bl=(((.44, -.36, -.46), (.50, -.62, -.40), (.48, -.88, -.62), (.48, -UP + .155, -.54)), (.26, .20, .145, .135)), leg_br=(((-.44, -.36, -.46), (-.50, -.62, -.48), (-.48, -.88, -.74), (-.48, -UP + .155, -.68)), (.26, .20, .145, .135)))
def open_parts():
    S = [piece('body', body, *BOX, .0092, 17000, 'body', detail=1.1, wear=(0, .1)), piece('spine', lambda p: [SP.shape(p)], (-.3, -.2, -1.1), (.3, 1.05, .2), .0086, 5000, 'body', detail=.95, wear=(0, .1)), carry(mon('collar'), SUN, 'body', faces=5000, cut=suncut, detail=1.25)]
    S += [carry(mon(k), HEAD, 'head', faces=f, detail=d) for k, f, d in (('head', 14000, 1.25), ('brows', 5000, 1.05), ('jaw', 5500, 1.1), ('beard', 3500, .95))] + [carry(mon('mane'), Move(HO, np.eye(3), (0, .57, .80), np.eye(3), (1.24, 1.16, 1.12)), 'head', faces=28000, detail=.95)] + [carry(mon('tail'), Move(L.TB, np.eye(3), (0, .34, -.76), np.eye(3), .98), 'tail', faces=13000, detail=.9), carry(mon('lamp'), Move(L.LO, np.eye(3), LAMP, np.eye(3), .305 / LR), 'leg_fr', faces=9500, detail=1.1)]
    for nm, (J, R) in FEET.items(): q = np.array(J); S.append(piece(nm, foot(J, R), tuple(q.min(0) - [.32, .24, .32]), tuple(q.max(0) + [.32, .3, .42]), .0088, 6500, nm, soft=.004, detail=1., wear=(0, .1)))
    return thin(S, 142000)
MOVES = dict(head=dict(at=(0, .40, .55), fold=(0, .37, .53), turn=(0, .06)), tail=dict(at=np.array([0, .34, -.76]), fold=np.array([0, -.10, .06]), turn=(0, .9)))
for n, (J, _) in FEET.items(): c = np.array(J[0]); MOVES[n] = dict(at=c, fold=c * [.55, 1, .55] + [0, .30, 0])
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.05, rough=.3)
