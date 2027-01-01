"""
Citadel Pangrell's ball, the game's own design. Closed: a walled town made round. Below it is all masonry with slits of light in it,
eight towers stand in the wall with their roofs drawn up against the ball, and the oak gate is shut in front; over the battlements
lie the tiled roofs and the houses of the upper town, and the pangolin looks out over its own gate. Open: it gets up under its town
on two strong legs, its tail behind it, the gate on one arm for a shield and the great key in the other hand.
What is the same on the monster (tools/monsters/citadel.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
B = load(os.path.join(HERE, 'yelvorn.py'), 'wrapkit')
O = load(os.path.join(HERE, 'pangrell.py'), 'townball'); G = O.G
C = load(os.path.join(HERE, '..', 'monsters', 'citadel.py'), 'citadel')
import beast
carry, piece, thin, at, ab, off, clip, Wrap, BOX = (getattr(B, k) for k in ('carry', 'piece', 'thin', 'at', 'ab', 'off', 'clip', 'Wrap', 'BOX'))
CLAY, BRICK, SAND, UMBER, MOSS, GLAZE, WALL, STONE, LAMP, TILE, SKIN, IRON, RUST = (getattr(C, k) for k in ('CLAY', 'BRICK', 'SAND', 'UMBER', 'MOSS', 'GLAZE', 'WALL', 'STONE', 'LAMP', 'TILE', 'SKIN', 'IRON', 'RUST'))
A = {}
def mon(name):
    if not A: P = C.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
# ---- the wall round the lower half, its towers and its battlements
NT = 8; TOP = .15
def wall(R, lift=0., foot=-.60, tr=.108, skirt=True):
    def shapes(p):
        r = np.linalg.norm(p, axis=1); u = unit(p); la = np.arcsin(np.clip(u[:, 1], -1, 1)); lo = np.arctan2(u[:, 0], u[:, 2]); h = la * R; cs = np.cos(la); cren = (np.cos(lo * 32) > .15) * .060; w = np.maximum(np.abs(r - R - .016) - .040, np.maximum(h - TOP * R - cren, -.10 - h + TOP * R)); low = np.maximum(r - R, h - TOP * R + .05) if skirt else np.full(len(p), 9.)
        k = np.round(lo / (2 * np.pi) * NT - .5) + .5; x = np.sin(lo - k * 2 * np.pi / NT) * cs * r; z = r - R + .004; rr = np.hypot(x, z); t = np.maximum(rr - tr - .016 * step(TOP * R + .075, TOP * R + .095, h), np.maximum(foot * R - h, h - TOP * R - .165)); cn = np.maximum((rr - (tr + .052) * (1 - (h - TOP * R - .150) / .30)) * .84, np.maximum(TOP * R + .150 - h, h - TOP * R - .44)); d = np.minimum(np.minimum(w, low), t); tow = t < np.minimum(w, low)
        s = np.where(tow, np.arctan2(x, z) * tr, lo * cs * R); row = np.floor(h / .060); fr = h / .060 - row; br = np.minimum(fr, 1 - fr) * .060; wide = np.where(tow, .075, .115); col = s / wide + .5 * (row % 2); jb = np.minimum(br, np.minimum(col % 1, 1 - col % 1) * wide); ss = (lo / (2 * np.pi) * 24) % 1 - .5; slit = np.where(tow, np.maximum(np.abs(np.arctan2(x, z)) * tr - .016, np.abs(h - TOP * R - .050) - .045), np.maximum(np.abs(ss) * 2 * np.pi / 24 * cs * R - .013, np.minimum(np.abs(la + .22), np.abs(la + .62)) * R - .048)); d = d - .007 * step(.004, .016, jb) + .012 * (slit < 0)
        def stone(i): c = STONE * (.84 + .30 * rnd(row[i] * 7 + np.floor(col[i]) + 31 * tow[i], 2) + .10 * bumps(p[i], 9))[:, None]; c = lerp(c, WALL * .96, .30); c = lerp(c, MOSS, .6 * step(.1, .6, bumps(p[i], 3.4)) * step(.05, -.35, la[i])); c = lerp(c, UMBER * .8, .7 * step(.008, .002, jb[i])); wn = slit[i] < 0; return np.where(wn[:, None], LAMP, c), 1. * wn
        def roof(i): rw = (h[i] - TOP * R - .15) / .042; return ramp(rnd(np.floor(rw) * 13 + np.floor(np.arctan2(x[i], z[i]) * 4) * 7 + k[i], 1), BRICK, CLAY, SAND * .95)
        return [Shape(d * .9, stone, lambda i: .8 * step(.009, .002, jb[i]), (0, .85)), Shape(cn, roof, lambda i: 1 - step(0, .25, np.abs(((h[i] - TOP * R - .15) / .042) % 1)), TILE)]
    return shapes
def over(R, pits, low=.0):
    """The tiles of the upper half."""
    def shapes(p): s = O.shell(p, R, pits=pits); la = np.arcsin(np.clip(unit(p)[:, 1], -1, 1)); s.d = np.maximum(s.d, (low - la) * R); return [s]
    return shapes

# ---- closed
HILL = [(.66, 1.06, .098, .088, .4, 1), (-.66, 1.06, .098, .088, -.2, 1), (0, 1.30, .118, .084, .1, 0), (.62, 1.56, .100, .086, .3, 0), (-.62, 1.60, .100, .086, -.3, 0), (1.18, 1.30, .088, .080, .2, 0), (-1.18, 1.30, .088, .080, .6, 0), (.10, 1.86, .110, .086, .2, 1), (-.95, 2.02, .090, .082, 0, 0), (1.0, 2.0, .092, .082, .1, 0), (.28, 2.40, .098, .084, .3, 0), (-.40, 2.34, .092, .084, .0, 0)]
PITS = [(unit(ab(a, b)), w * 1.95, .125) for a, b, w, *_ in HILL] + [(at(0, .46), .44, .085)]
FACE = Wrap(O.FACE.a, O.FACE.A, at(0, .50), (0, 1, 0), .876, 1.04, .62, O.FACE.rise)
def facecut(p): q = FACE.back(p); return np.maximum(np.maximum(1.10 - q[:, 2], np.abs(q[:, 0]) - .32), (-.02 - p[:, 1]) * .8)
def upright(): X, Y, Z = C.GM.T; return C.GM if Y[1] > 0 else np.stack([-X, -Y, Z], 1)
GATE = Wrap(C.GO, upright(), at(0, -.36), (0, 1, 0), .880, .640, .55)
def closed_parts():
    n = 'all'; return thin([piece('wall', clip(wall(.872), .988), *BOX, .0078, 32000, n, soft=.003, detail=1.25, wear=(0, .12)), piece('roofs', clip(over(.852, PITS, .04), .975), *BOX, .0092, 17000, n, soft=.004, detail=1.1, wear=(0, .10)), piece('town', clip(O.houses(HILL), .992), *BOX, .0070, 16000, n, soft=.003, detail=1.5, wear=(0, .10)), carry(mon('gate'), GATE, n, faces=14000, clip=.990, detail=1.45), carry(O.mon('hide'), FACE, n, faces=11000, clip=.988, cut=facecut, detail=1.4)], 98000)

# ---- open
UP = O.UP
HIGH = [(.0, 1.66, .150, .215, .1, 0), (.46, 1.46, .110, .150, .3, 1), (-.46, 1.46, .110, .170, -.2, 1), (.52, 1.96, .112, .120, .3, 0), (-.52, 1.96, .112, .110, -.3, 0), (.05, 2.16, .110, .130, .2, 1), (1.05, 1.62, .096, .090, .2, 0), (-1.05, 1.62, .096, .095, .6, 0), (.95, 2.20, .092, .080, 0, 0), (-.95, 2.22, .092, .085, .1, 0), (.36, 2.52, .096, .080, .3, 0), (-.34, 2.56, .090, .084, 0, 0)]
def under(p):
    """What shows of the body below the wall: hide."""
    r = np.linalg.norm(p, axis=1); return [Shape(np.maximum(r - .858, p[:, 1] - .10), lambda k: lerp(hide(p[k], C.HIDE, .050), C.TAN, .7 * step(.0, -.5, p[k, 1])), lambda k: .7 * creases(p[k], .05), SKIN)]
HEAD = Move((0, 1.12, 1.16), np.eye(3), (0, .40, .78), rot((1, 0, 0), .06), 1.10)
def headcut(p): q = HEAD.back(p); return np.maximum(1.02 - q[:, 2], .74 - q[:, 1] - .3 * (q[:, 2] - 1.02))
ARM = {1: [(.62, -.10, .44), (1.00, -.34, .60), (.90, -.30, .98)], -1: [(-.62, -.10, .44), (-1.04, -.38, .58), (-1.06, -.18, .98)]}
SH = Move(C.GO, upright(), np.array(ARM[1][2]) + [.02, .02, .20], frame((0, 0, 0), unit(np.array([.34, .02, 1.])), (1., 0, 0))[1], .78)
KU = unit(np.array([-.06, 1., .02])); KH = np.array(ARM[-1][2]) + [0, .02, .10]; KEY = Move(G.KEY[0], frame((0, 0, 0), G.KEY[1] - G.KEY[0], (0, -.9, .5))[1], KH - KU * .80, frame((0, 0, 0), KU, (-.92, 0, .40))[1], 1.34)
def arm(s):
    J = [np.array(v) for v in ARM[s]]; H = J[2]; X = KU if s < 0 else SH.on(C.GO[None] + C.GM[:, 0][None])[0] - SH.on(C.GO[None])[0]; X = unit(X); g = KH if s < 0 else H + [.0, .0, .10]
    def shapes(p):
        d = limb(p, J, (.190, .140, .100), 8)[0]; d = melt(d, ellipsoid(p, H + [0, 0, .0], (.095, .100, .080)), .04); c = grasp(p, g, X, .050 if s < 0 else .030, .034, 3, .070)
        return [Shape(d, lambda k: hide(p[k], C.HIDE, .045), lambda k: .7 * creases(p[k], .05), SKIN), Shape(c, lambda k: ramp(np.clip(.45 + .4 * bumps(p[k], 9), 0, 1), C.CLAW * .55, C.CLAW, C.CLAW * 1.7), None, (0, .42))]
    return shapes
def open_parts():
    S = [piece('wall', wall(.868, foot=-.16, skirt=False), (-1.05,) * 3, (1.05,) * 3, .0084, 24000, 'body', soft=.003, detail=1.2, wear=(0, .12)), piece('under', under, (-1.,) * 3, (1.,) * 3, .0100, 9000, 'body', detail=.9, wear=(0, .08)), piece('roofs', over(.846, (), .04), (-1.05,) * 3, (1.05,) * 3, .0096, 14000, 'body', soft=.004, detail=1., wear=(0, .10)), piece('town', O.houses(HIGH, 1.15, 1.75), (-1.35,) * 3, (1.35,) * 3, .0080, 20000, 'town', soft=.003, detail=1.25, wear=(0, .10)), carry(O.mon('hide'), HEAD, 'head', faces=14000, cut=headcut, detail=1.3), piece('tail', O.tailopen, (-.7, -1.12, -2.3), (.7, .5, -.2), .0098, 14000, 'tail', soft=.004, detail=1., wear=(0, .10)), carry(mon('gate'), SH, 'arm_l', faces=14000, detail=1.2), carry(O.mon('key'), KEY, 'arm_r', faces=6000, detail=1.1)]
    for s, e in ((1, 'l'), (-1, 'r')): J = np.array(ARM[s]); S += [piece('leg_' + e, O.hind(s), (min(.95 * s, .1 * s), -O.UP - .02, -.55), (max(.95 * s, .1 * s), -.05, .60), .0096, 8500, 'leg_' + e, soft=.005, detail=1., wear=(0, .10)), piece('arm_' + e, arm(s), tuple(J.min(0) - .28), tuple(J.max(0) + .28), .0084, 6500, 'arm_' + e, soft=.005, detail=1., wear=(0, .10))]
    return thin(S, 156000)
MOVES = dict(town=dict(at=(0, .62, -.05), fold=(0, .12, -.05)), head=dict(at=(0, .30, .60), fold=(0, .12, .20)), tail=dict(at=O.TS[0], fold=(0, -.05, -.10), turn=(1, .8)))
for s, e in ((1, 'l'), (-1, 'r')): MOVES['leg_' + e] = dict(at=O.LG[s][0], fold=np.array(O.LG[s][0]) * [.4, .3, 1]); MOVES['arm_' + e] = dict(at=ARM[s][0], fold=(.22 * s, .02, .10))
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.0, rough=.5)
