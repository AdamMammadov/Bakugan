"""
Nilugor's ball, the game's own design. Closed: a pond at evening rolled up round. The lily pads lie over it edge on edge, the
lotus stands closed on its crown, and between the pads at the front the toad looks out with half shut eyes, hands and feet drawn
in under its chin. Open: it squats down on its long feet, the head comes forward, the lotus opens round its pearl of light and
the leaf goes up behind on its stem.
What is the same on the monster (tools/monsters/nilugor.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
B = load(os.path.join(HERE, 'yelvorn.py'), 'wrapkit')
N = load(os.path.join(HERE, '..', 'monsters', 'nilugor.py'), 'toad')
import beast
carry, piece, thin, at, ab, off, clip, Wrap, seeds, BOX = (getattr(B, k) for k in ('carry', 'piece', 'thin', 'at', 'ab', 'off', 'clip', 'Wrap', 'seeds', 'BOX'))
DEEP, TEAL, SEA, PALE, PAD, PADL, PADR, GLOW, WET = (getattr(N, k) for k in ('DEEP', 'TEAL', 'SEA', 'PALE', 'PAD', 'PADL', 'PADR', 'GLOW', 'WET'))
A = {}
def mon(name):
    if not A: P = N.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
def warted(d, p, high=1., belly=None):
    """The toad's skin on any shape: blue-green, clouded, warts of two sizes, a few alight."""
    e1, i1 = N.W1.near(p); r1 = .030 + .026 * rnd(i1, 1); a = np.clip(1 - (e1 / r1)**2, 0, 1)**.7 * (rnd(i1, 2) > .30); e2, i2 = N.W2.near(p); b = np.clip(1 - (e2 / (.015 + .009 * rnd(i2, 1)))**2, 0, 1)**.7 * (rnd(i2, 2) > .35) * (a <= 0); w = np.zeros(len(p)) if belly is None else belly; a, b = a * (1 - w) * high, b * (1 - w) * high
    def paint(k):
        u = .52 + .34 * bumps(p[k], 3.1) + .16 * speck(p[k], 9); c = ramp(np.clip(u, 0, 1), DEEP, TEAL * .9, TEAL * 1.25, SEA); c = lerp(c, SEA * 1.12, np.clip(.60 * a[k] + .35 * b[k], 0, 1)); s = step(.35, .9, a[k]) * (rnd(i1[k], 5) > .66); return lerp(lerp(c, GLOW, .85 * s), PALE * (.96 + .05 * bumps(p[k], 9))[:, None], w[k]), .95 * s
    return Shape(d - .030 * a - .010 * b, paint, lambda k: np.maximum(.5 * creases(p[k], .06, 3) * (1 - .8 * w[k]), .5 * (1 - step(0, .4, a[k])) * (a[k] > 0)), WET)

# ---- the pads
def roof(L, lift=.012, r0=.905):
    """Lily pads lying on the ball at these places (a, b, how broad, which way the slit runs), each a little over the last."""
    U = [(unit(ab(a, b)), R, s, r0 + lift * (n % 4)) for n, (a, b, R, s) in enumerate(L)]; F = [(frame((0, 0, 0), u, (np.cos(s) + .01, np.sin(s), .1))[1], u, R, h) for u, R, s, h in U]
    def shapes(p):
        n = unit(p); rr = np.linalg.norm(p, axis=1); best = np.full(len(p), 9.); R_ = np.zeros(len(p)); A_ = np.zeros(len(p)); W_ = np.zeros(len(p)); Z_ = np.zeros(len(p))
        for i, (M, u, R, h) in enumerate(F):
            c = n @ u; m = c > .55
            if not m.any(): continue
            w = np.arccos(np.clip(c[m], -1, 1)); q = n[m] @ M; k = w / np.maximum(np.sin(w), .05) * .92; x, y = q[:, 0] * k, q[:, 1] * k; r = np.hypot(x, y); a = np.arctan2(y, x); z = rr[m] - h - .030 * np.clip(r / R, 0, 1.1)**3; sl = (.014 + .11 * r - np.abs(y)) * (x > 0) - 9 * (x <= 0); d = np.maximum(np.maximum(r - R * (1 + .03 * np.sin(a * 5 + i)), sl), np.abs(z) - .012) * .85
            f = d < best[m]; j = np.flatnonzero(m)[f]; best[j], R_[j], A_[j], W_[j], Z_[j] = d[f], (r / R)[f], a[f], i, z[f]
        far = best > 8; best = np.where(far, .3, best); br = np.array([R for *_, R, _ in F])[W_.astype(int)]; s = np.abs(((A_ / (2 * np.pi) * 14) % 1) - .5) * 2 * np.pi / 14 * R_ * br / .25; fv = np.minimum(s, np.where(R_ > .55, np.abs(s - .20 * np.clip(R_ - .55, 0, 1)), 9))
        def paint(k):
            g = rnd(W_[k], 1); c = lerp(PAD * (.80 + .4 * g)[:, None], PADL, np.clip(.30 + .25 * bumps(p[k], 8) + .3 * R_[k]**3, 0, 1)); c = lerp(c, PADL * 1.12, .75 * (1 - step(.008, .022, fv[k]))); c = lerp(c, PADR, np.maximum(step(.90, .98, R_[k]) * .8, .75 * (Z_[k] < -.004))); return lerp(c, np.array([176, 160, 70.]), .5 * step(.45, .7, speck(p[k], 7, 4)) * step(.4, .8, R_[k]))
        return [Shape(best, paint, lambda k: .55 * (1 - step(0, .016, fv[k])), (0, .34))]
    return shapes
def spread(n, keep, size, seed):
    """Places for pads all over the ball where keep(a, b) says, none too near another."""
    P, g = seeds(2600, seed, .03); a, b = off(P); ok = keep(a, b); P, a, b = P[ok], a[ok], b[ok]; o = g.permutation(len(P)); k = spaced(P[o], n); return [(a[i], b[i], g.uniform(*size), g.uniform(0, 6.28)) for i in o[k]]

# ---- closed
HC = np.array([0, 1.02, .70]); FACE = Wrap(HC, np.eye(3), at(0, .16), (0, 1, 0), .800, .98, .52, lambda q: .30 * step(.24, .56, np.abs(q[:, 0])) - .55 * np.maximum(q[:, 2] - .26, 0) - .30 * step(.05, -.28, q[:, 1]) * 0)
def facecut(p):
    """Of the toad's hide only the head and the throat."""
    q = FACE.back(p); return np.maximum((np.hypot(q[:, 0] / .74, (q[:, 1] - 1.03) / .56) - 1) * .5, .30 - q[:, 2])
def hand(s): return [ab(s * 1.05, -.42, .85), ab(s * .82, -.72, .875), ab(s * .52, -.80, .885)]
def palm(J, R, angs, lens, r, tip, to, web=False, k=1.):
    """A limb lying on the ball along these points, a hand spread at the end of it towards `to`."""
    J = np.asarray(J, float); n = unit(J[-1]); z = unit(np.asarray(to, float) - (np.asarray(to, float) @ n) * n); M = np.stack([np.cross(n, z), n, z], 1); o = J[-1] - n * .05
    def shapes(p):
        d = limb(p, J, R, 7)[0]; q = (p - o) @ M / k; rr = np.hypot(q[:, 0], q[:, 2]); q = np.c_[q[:, 0], q[:, 1] + .52 * rr**2 * k, q[:, 2]]; f, far = N.fingers(q, angs, lens, r, tip, web); return [warted(melt(d, f * k, .04), p, .55, .85 * step(.012, -.02, far))]
    return shapes
FT = lambda s: [at(s * 2.1, -.50, .82), at(s * 1.62, -.62, .86), at(s * 1.24, -.70, .885)]
BUD = [((0, 0, 0), 1.35, [(6, .40, .42, 0), (8, .43, .50, .4)])]
TOP = unit(np.array([0, .985, -.16])); BU = N.bloom(TOP * .760, frame((0, 0, 0), TOP, (1., 0, 0))[1], .74, [(6, .40, .62, 0), (8, .46, .86, .4), (10, .46, 1.12, .1)], 5, 1.25)
ROOF = spread(.34, lambda a, b: (np.hypot(a / .98, (b - .10) / .80) > 1.12) & (ab(a, b) @ TOP < .90) & ~((b < -.35) & (np.abs(a) < 1.0)), (.185, .285), 4)
def closed_parts():
    n = 'all'; P = [piece('ball', lambda p: [warted(np.linalg.norm(p, axis=1) - .872, p, .8, .9 * step(-.45, -.7, unit(p)[:, 1]) * step(-.2, .3, p[:, 2]))], *BOX, .0098, 12000, n, detail=.9, wear=(0, .08)), piece('pads', clip(roof(ROOF), .985), *BOX, .0080, 26000, n, soft=.003, detail=1.05, wear=(0, .08)), piece('bud', clip(lambda p: [N.petals(BU)(p)], .990), *BOX, .0078, 11000, n, soft=.004, detail=1.1, wear=(0, .05)), carry(mon('hide'), FACE, n, faces=19000, clip=.986, cut=facecut, detail=1.3)]
    for s, e in ((1, 'l'), (-1, 'r')):
        a = np.array([-.75, -.15, .45, 1.10]) * s; b = np.array([-.35, .02, .38, .78, 1.25]) * s; o = 1 if s > 0 else -1
        P += [piece('hand_' + e, clip(palm(hand(s), (.12, .105, .080), a[::o], np.array([.24, .31, .31, .25])[::o], .042, .058, [-s, -.25, .3], k=.86), .988), *BOX, .0080, 5500, n, soft=.004, detail=1.05, wear=(0, .08)), piece('foot_' + e, clip(palm(FT(s), (.15, .12, .085), b[::o], np.array([.34, .46, .52, .44, .30])[::o], .038, .050, [-s * .6, -.5, 1.], True, .80), .986), *BOX, .0080, 6500, n, soft=.004, detail=1.05, wear=(0, .08))]
    return thin(P, 98000)

# ---- open
UP = 1.02; HEAD = Move((0, .96, .40), np.eye(3), (0, .20, .56), np.eye(3), 1.12)
def headcut(p): q = HEAD.back(p); return np.maximum(.22 - q[:, 2], (np.hypot(q[:, 0] / .74, (q[:, 1] - 1.0) / .58) - 1) * .6)
CROWN = np.array([0, .84, -.10]); LOTUS = Move(N.LT, N.LM, CROWN + [0, .03, .0], frame((0, 0, 0), unit(np.array([0, 1., -.05])), (1., 0, 0))[1], 1.05)
STALK = [(0, .55, -.62), (-.10, 1.20, -.98), (.04, 1.70, -.80)]; PIN = Move((.02, 2.46, -.84), frame((0, 0, 0), (.10, .93, .34), (1, 0, 0))[1], STALK[-1], frame((0, 0, 0), (.08, .90, .40), (1, 0, 0))[1], 1.10); PF = lambda p: N.PARA(PIN.back(p))
def parasol(p):
    d, r, a, z = N.leafdisc(PF(p), .50, 3, -.9, .045); d = d * 1.10; ve = np.abs(((a / (2 * np.pi) * 14) % 1) - .5) * 2 * np.pi / 14 * r; st, u = limb(p, STALK, (.050, .036, .028), 8); bs, bu = limb(p, [(.26, .60, -.58), (.46, 1.00, -.80), (.44, 1.30, -.72)], (.036, .028, .024), 7)
    return [Shape(d, lambda k: lerp(lerp(lerp(PAD, PADL, np.clip(.30 + .25 * bumps(p[k], 8) + .3 * r[k]**3, 0, 1)), PADL * 1.12, .75 * (1 - step(.010, .026, ve[k]))), PADR, np.maximum(step(.90, .98, r[k]) * .8, .6 * (z[k] < -.003))), lambda k: .55 * (1 - step(0, .02, ve[k])), (0, .34)), Shape(np.minimum(st, bs), lambda k: ramp(np.clip(u[k] + .15 * speck(p[k], 30), 0, 1), PAD * .7, PAD * 1.1, PADL * .9), None, (0, .45))]
BLOB = N.bloom(np.array([.44, 1.28, -.72]), frame((0, 0, 0), (.05, .95, .25), (1, 0, 0))[1], 1.1, [(5, .27, .30, 0), (6, .29, .40, .5)], 8, 1.35)
BACK = spread(.31, lambda a, b: (ab(a, b)[:, 2] < .30) & (ab(a, b)[:, 1] > -.30), (.20, .29), 9)
LEGS = {'leg_fl': ([(.56, -.30, .50), (.94, -.42, .66), (.84, -UP + .13, .88)], (.24, .165, .110), (-.75, -.15, .45, 1.10), (.24, .31, .31, .25), .044, .060, False), 'leg_bl': ([(.62, -.26, -.34), (1.18, .02, .02), (.98, -.70, -.52), (1.06, -UP + .10, -.26)], (.32, .255, .150, .085), (-.35, .02, .38, .78, 1.25), (.34, .46, .52, .44, .30), .040, .052, True)}
def leg(n, s):
    J, R, an, ln, r, tip, web = LEGS[n]; J = np.array(J)
    def shapes(p): m = p * [s, 1, 1]; d = limb(m, J, R, 8)[0]; f, far = N.fingers(m - [J[-1][0], -UP, J[-1][2]], an, ln, r, tip, web); return [warted(melt(d, f, .06), p, .8 * step(-UP + .10, -UP + .25, p[:, 1]), .8 * step(.012, -.02, far))]
    return shapes
def open_parts():
    S = [piece('body', lambda p: [warted(melt(np.linalg.norm(p, axis=1) - .850, ellipsoid(fold(p), (.30, -.30, .10), (.56, .52, .62)), .10), p, 1., step(-.10, -.42, p[:, 1]) * step(.95, .7, np.abs(p[:, 0])))], (-1.05,) * 3, (1.05,) * 3, .0098, 16000, 'body', detail=1., wear=(0, .08)), piece('pads', roof(BACK, .014, .885), (-1.15,) * 3, (1.15,) * 3, .0082, 20000, 'body', soft=.003, detail=1., wear=(0, .08)), carry(mon('hide'), HEAD, 'head', faces=20000, cut=headcut, detail=1.2), carry(mon('lotus'), LOTUS, 'flower', faces=17000, detail=1.05), piece('parasol', parasol, (-1., .4, -2.1), (1., 2.3, -.1), .0084, 8500, 'leaf', soft=.004, detail=1., wear=(0, .08)), piece('bud', lambda p: [N.petals(BLOB)(p)], (.1, 1.1, -1.1), (.8, 1.8, -.3), .0076, 3500, 'leaf', detail=1., wear=(0, .05))]
    for s, e in ((1, 'l'), (-1, 'r')):
        for n in ('leg_fl', 'leg_bl'): J = np.array(LEGS[n][0]) * [s, 1, 1]; S.append(piece(n[:-1] + e, leg(n, s), tuple(J.min(0) - [.5, .3, .5]), tuple(J.max(0) + [.5, .3, .6]), .0092, 8500, n[:-1] + e, detail=1., wear=(0, .08)))
    return thin(S, 140000)
MOVES = dict(head=dict(at=(0, .20, .45), fold=(0, .06, .22)), flower=dict(at=CROWN, fold=CROWN * .5), leaf=dict(at=np.array(STALK[0]), fold=np.array([0, -.10, -.10]), turn=(0, 1.0)))
for n in ('leg_fl', 'leg_bl'):
    for s, e in ((1, 'l'), (-1, 'r')): c = np.array(LEGS[n][0][0]) * [s, 1, 1]; MOVES[n[:-1] + e] = dict(at=c, fold=c * [.4, 1, .55] + [0, .22, 0])
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.0, rough=.3)
