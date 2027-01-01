"""
Stormdrum Nilugor's ball, the game's own design. Closed: one great drum made round: red lacquer with bronze studs, a skin let in on
every side with the weather painted on it, rain, whirl and drops, and the rope of blue and white cloth wound about its middle with
the gong hanging in front; over the gong the old toad looks out with half shut eyes, the lotus shut on its crown, its two hands
laid on the rope. Open: it squats on its long feet, the hoop with the seven drums stands up behind it, and it lifts both sticks.
What is the same on the monster (tools/monsters/stormdrum.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
B = load(os.path.join(HERE, 'yelvorn.py'), 'wrapkit')
O = load(os.path.join(HERE, 'nilugor.py'), 'toadball'); N = O.N
D = load(os.path.join(HERE, '..', 'monsters', 'stormdrum.py'), 'stormdrum')
import beast
carry, piece, thin, at, ab, off, clip, Wrap, BOX = (getattr(B, k) for k in ('carry', 'piece', 'thin', 'at', 'ab', 'off', 'clip', 'Wrap', 'BOX'))
LAC, LACD, BRONZE, VERD, SKINC, NAVY, CLOTH, GOLD, WOOD, WOODD, MB = (getattr(D, k) for k in ('LAC', 'LACD', 'BRONZE', 'VERD', 'SKINC', 'NAVY', 'CLOTH', 'GOLD', 'WOOD', 'WOODD', 'MB'))
A = {}
def mon(name):
    if not A: P = D.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
# ---- the drum: skins let into the lacquer, each under its ring of studs
SKINS = [(ab(1.22, .42), .40), (ab(-1.22, .42), .40), (ab(2.20, .30), .44), (ab(-2.20, .30), .44), (at(np.pi, 1.02), .36), (ab(1.35, -.62), .33), (ab(-1.35, -.62), .33), (ab(2.55, -.60), .36), (ab(-2.55, -.60), .36)]
SF = [(frame((0, 0, 0), unit(c), np.cross([0, 1., 0], c))[1], unit(c), w) for c, w in SKINS]
def drum(R, skins=SF, holes=()):
    def shapes(p):
        r = np.linalg.norm(p, axis=1); u = unit(p); best = np.full(len(p), 9.); x, y, e, w_ = (np.zeros(len(p)) for _ in range(4)); i_ = np.zeros(len(p), int)
        for i, (M, c, w) in enumerate(skins):
            s = np.arccos(np.clip(u @ c, -1, 1)) * R; f = s - w < best; q = u[f] @ M; k = s[f] / np.maximum(np.hypot(q[:, 0], q[:, 1]), 1e-6); best[f] = (s - w)[f]; x[f], y[f] = q[:, 0] * k / w, q[:, 1] * k / w; e[f] = s[f] / w; w_[f] = w; i_[f] = i
        inn = step(.0, -.02, best); d = r - R + .030 * inn - .012 * np.clip(1 - e**2, 0, 1) * inn; a = np.arctan2(y, x); n = np.maximum(np.round(w_ * 2 * np.pi / .125), 8); an = np.round(a / (2 * np.pi) * n) / n * 2 * np.pi; stud = np.sqrt((np.sin(a - an) * (w_ + .050))**2 + (best - .050)**2 + (r - R)**2) - .026; lip = np.hypot(best, r - R + .004) - .017; cloud = i_ % 3
        def paint(k):
            g = strands(p[k], unit(np.cross(u[k], [0, 1., .01])), 30, 7); c = lerp(LAC * (.92 + .10 * g)[:, None], LACD, step(.2, .7, bumps(p[k], 4))); X, Y, E = x[k] * .25, y[k] * .25, e[k]; s = SKINC * (.94 + .06 * bumps(p[k], 9))[:, None]
            ri = np.min([np.abs(np.hypot(X - a_, Y - b_) - q_) for a_, b_, q_ in ((0, 0, .050), (0, 0, .095), (0, 0, .145))], 0) - np.interp(np.sin(a[k] + cloud[k] * 2), [-1, 1], [.004, .013]); sp = np.abs(((np.log(np.maximum(E, .05)) * 1.25 - a[k] / (2 * np.pi)) % 1) - .5) - .15; dr = np.min([np.hypot(X - a_, np.where(Y > b_, (Y - b_) * .55, Y - b_)) - .042 for a_, b_ in ((-.085, .02), (.085, .02), (0, -.085), (0, .100))], 0); m = np.where(cloud[k] == 0, ri, np.where(cloud[k] == 1, sp * .08, dr)); s = lerp(s, NAVY, step(.004, -.004, m) * (E < .72)); s = lerp(s, SKINC * .72, .6 * step(.75, 1., E)); s = lerp(s, LAC, step(.045, .030, np.abs(E - .84))); return lerp(c, s, inn[k])
        return [Shape(d, paint, None, (0, .34)), Shape(np.minimum(stud, lip), lambda k: beaten(p[k], BRONZE, .02, .3), lambda k: dents(p[k], .02) * .3, MB)]
    return shapes
def girdle(R, y0, sag, rad, gong, k=1.32, tilt=.10):
    """The rope about its middle; the gong and two tassels hang from it."""
    t = np.linspace(0, 2 * np.pi, 97); q = np.stack([np.sin(t), y0 + sag * np.cos(t), np.cos(t)], 1); q[:, [0, 2]] *= np.sqrt(np.maximum(R * R - q[:, 1]**2, .01))[:, None]
    gin, GM = frame(gong, unit(np.array([0, -tilt, 1.])), (1., 0, 0))
    def shapes(p):
        d, tw = rope(p, q, rad, 66); g = gin(p) / k; r = np.hypot(g[:, 0], g[:, 1]); z = g[:, 2]; a = np.arctan2(g[:, 1], g[:, 0]); s = np.maximum(r - .215, np.abs(z) - .022) - .008; s = s - .014 * step(.196, .204, r) - .016 * np.clip(1 - (r / .055)**2, 0, 1) * (z > 0) - .007 * step(.4, .8, np.sin(r * 95 - a * 2)) * (r > .07) * (r < .19) * (z > 0)
        return [Shape(d, lambda i: lerp(CLOTH * (.92 + .06 * tw[i])[:, None], NAVY * 1.1, step(-.1, .1, np.sin(np.arctan2(p[i, 0], p[i, 2]) * 17 + 3 * tw[i]))), lambda i: np.clip(.1 - .8 * tw[i], 0, 1), (0, .8)), Shape(s * k * .9, lambda i: lerp(beaten(p[i], BRONZE, .026, .3), VERD, .6 * step(.1, .6, bumps(p[i], 6)) * step(.05, .12, r[i])), lambda i: .5 * step(.2, -.4, np.sin(r[i] * 95 - a[i] * 2)) * (r[i] > .07) * (r[i] < .19) * (z[i] > 0), MB)]
    return shapes

# ---- closed
HC = O.HC; FACE = Wrap(HC, np.eye(3), at(0, .34), (0, 1, 0), .800, .98, .52, O.FACE.rise)
def facecut(p): q = FACE.back(p); return np.maximum((np.hypot(q[:, 0] / .74, (q[:, 1] - 1.03) / .56) - 1) * .5, .30 - q[:, 2])
TOP = unit(np.array([0, .975, -.22])); BU = N.bloom(TOP * .745, frame((0, 0, 0), TOP, (1., 0, 0))[1], .70, [(6, .40, .62, 0), (8, .46, .86, .4), (10, .46, 1.12, .1)], 5, 1.25)
def hand(s): return [ab(s * 1.16, -.04, .86), ab(s * .98, -.30, .895), ab(s * .74, -.40, .912)]
def closed_parts():
    n = 'all'; P = [piece('drum', clip(drum(.862), .985), *BOX, .0088, 30000, n, soft=.003, detail=1.25, wear=(.08, .12)), piece('rope', clip(girdle(.890, -.46, .05, .068, np.array([0, -.545, .795]), 1.30, .62), .988), *BOX, .0078, 15000, n, detail=1.15, wear=(.1, .1)), piece('bud', clip(lambda p: [N.petals(BU)(p)], .990), *BOX, .0078, 10000, n, soft=.004, detail=1.1, wear=(0, .05)), carry(O.mon('hide'), FACE, n, faces=20000, clip=.986, cut=facecut, detail=1.3)]
    for s, e in ((1, 'l'), (-1, 'r')): a = np.array([-.75, -.15, .45, 1.10]) * s; o = 1 if s > 0 else -1; P.append(piece('hand_' + e, clip(O.palm(hand(s), (.12, .105, .080), a[::o], np.array([.24, .31, .31, .25])[::o], .042, .058, [-s * .55, -.60, .3], k=.86), .990), *BOX, .0080, 5500, n, soft=.004, detail=1.05, wear=(0, .08)))
    return thin(P, 98000)

# ---- open
UP = 1.02; HEAD = Move((0, .96, .40), np.eye(3), (0, .34, .54), np.eye(3), 1.12)
def headcut(p): q = HEAD.back(p); return np.maximum(.22 - q[:, 2], (np.hypot(q[:, 0] / .74, (q[:, 1] - 1.0) / .58) - 1) * .6)
CROWN = np.array([0, .85, -.02]); LOTUS = Move(N.LT, N.LM, CROWN + [0, .04, 0], frame((0, 0, 0), unit(np.array([0, 1., .04])), (1., 0, 0))[1], .98)
HOOP = Move(D.HO, np.eye(3), (0, .92, -.66), rot((1, 0, 0), -.06), .74)
def hoopcut(p): q = HOOP.back(p); return .10 - np.linalg.norm(p - [0, 0, 0], axis=1) + .62 + 0 * q[:, 0]
LEG = O.LEGS['leg_bl']
ARM = {1: [(.60, -.06, .42), (1.06, -.20, .56), (1.02, .26, .84)], -1: [(-.60, -.06, .42), (-1.06, -.26, .60), (-.84, .06, 1.00)]}; SX = {1: unit(np.array([-.20, .86, .24])), -1: unit(np.array([.52, .66, .34]))}
def arm(s):
    J = [np.array(v) for v in ARM[s]]; H = J[2]; X = SX[s]
    def shapes(p):
        d = limb(p, J, (.235, .160, .105), 8)[0]; b = unit(J[2] - J[1]); d = melt(d, melt(ellipsoid(p, H - b * .03, (.105, .105, .09)), grasp(p, H + b * .05, X, .046, .040, 4, .074), .02), .05); q = p - H - b * .05; h = q @ X; r = np.linalg.norm(q - h[:, None] * X, axis=1); st = np.maximum(r - .046 - .010 * step(.46, .68, h), np.abs(h - .24) - .46) - .006; tip = h > .55
        return [O.warted(d, p, .8), Shape(st, lambda k: lerp(lerp(ramp(np.clip(.5 + .45 * strands(p[k], np.tile(X, (len(k), 1)), 34, 7), 0, 1), WOODD, WOOD, WOOD * 1.25), LAC, tip[k]), GOLD, step(.030, .022, np.abs(h[k] - .55))), None, (0, .45))]
    return shapes
OS = [(frame((0, 0, 0), unit(c), np.cross([0, 1., 0], c))[1], unit(c), w) for c, w in [(ab(1.50, .30), .40), (ab(-1.50, .30), .40), (ab(2.40, .0), .46), (ab(-2.40, .0), .46), (at(np.pi, .95), .30)]]
def open_parts():
    S = [piece('body', drum(.850, OS), *BOX, .0088, 24000, 'body', soft=.003, detail=1.2, wear=(.08, .12)), piece('belly', lambda p: [O.warted(melt(ellipsoid(p, (0, -.10, .26), (.66, .62, .66)), ellipsoid(fold(p), (.34, -.34, .10), (.50, .46, .58)), .12), p, 1., step(-.02, -.20, p[:, 1]) * step(.70, .5, np.abs(p[:, 0])) * step(.2, .4, p[:, 2]))], (-1.05,) * 3, (1.05,) * 3, .0098, 10000, 'body', detail=1., wear=(0, .08)), piece('rope', girdle(.955, -.40, .03, .070, np.array([0, -.60, 1.02]), 1.25, .12), (-1.15,) * 3, (1.15, 1., 1.3), .0086, 14000, 'body', detail=1.1, wear=(.1, .1))]
    S += [carry(O.mon('hide'), HEAD, 'head', faces=19000, cut=headcut, detail=1.2), carry(O.mon('lotus'), LOTUS, 'flower', faces=15000, detail=1.), carry(mon('drums'), HOOP, 'hoop', faces=34000, cut=hoopcut, detail=.95)]
    for s, e in ((1, 'l'), (-1, 'r')):
        J = np.array(LEG[0]) * [s, 1, 1]; S.append(piece('leg_b' + e, O.leg('leg_bl', s), tuple(J.min(0) - [.5, .3, .5]), tuple(J.max(0) + [.5, .3, .6]), .0092, 9000, 'leg_b' + e, detail=1., wear=(0, .08))); J = np.array(ARM[s]); S.append(piece('arm_' + e, arm(s), tuple(J.min(0) - [.5, .5, .4]), tuple(J.max(0) + [.5, .85, .5]), .0088, 9000, 'arm_' + e, detail=1., wear=(0, .08)))
    return thin(S, 152000)
MOVES = dict(head=dict(at=(0, .34, .45), fold=(0, .12, .22)), flower=dict(at=CROWN, fold=CROWN * .5), hoop=dict(at=(0, .60, -.66), fold=np.array([0, -.10, -.10])))
for s, e in ((1, 'l'), (-1, 'r')): c = np.array(LEG[0][0]) * [s, 1, 1]; MOVES['leg_b' + e] = dict(at=c, fold=c * [.4, 1, .55] + [0, .22, 0]); c = np.array(ARM[s][0]); MOVES['arm_' + e] = dict(at=c, fold=c * [.4, 1, .5])
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.05, rough=.34)
