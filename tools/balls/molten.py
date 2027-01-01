"""
Molten Vitrok's ball, the game's own design. Closed: a furnace globe: hot clear glass blown out between the bars of a riveted iron
basket, with flames standing in every pane; the scorpion's face is set in front and all its drawn-glass curls are combed back over
the crown, and its two tails come round from behind, a lamp at the end of each under its chin. Open: the globe stands on eight iron
legs, the head goes up with its crest about it, both tails rise, and the small arms hold the pipe with the white-hot gather.
What is the same on the monster (tools/monsters/molten.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
B = load(os.path.join(HERE, 'yelvorn.py'), 'wrapkit')
O = load(os.path.join(HERE, 'vitrok.py'), 'scorpionball'); V = O.V
M = load(os.path.join(HERE, '..', 'monsters', 'molten.py'), 'molten')
import beast
carry, piece, thin, at, ab, off, clip, Wrap, BOX = (getattr(B, k) for k in ('carry', 'piece', 'thin', 'at', 'ab', 'off', 'clip', 'Wrap', 'BOX'))
hot, iron, cane, murrine, GLASS, MI, MILK, AMBER, TEAL = (getattr(M, k) for k in ('hot', 'iron', 'cane', 'murrine', 'GLASS', 'MI', 'MILK', 'AMBER', 'TEAL'))
A = {}
def mon(name):
    if not A: P = M.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
# ---- the globe: eight panes between iron bars, a flame in each; above and below them wound glass
HI, LO = .66, -.58
def globe(R, n=8):
    def shapes(p):
        r = np.linalg.norm(p, axis=1); u = unit(p); la = np.arcsin(np.clip(u[:, 1], -1, 1)); lo = np.arctan2(u[:, 0], u[:, 2]); k = lo / (2 * np.pi) * n + .5; i = np.floor(k) % n; x = (k - np.floor(k) - .5); side = (.5 - np.abs(x)) * 2 * np.pi / n * np.cos(la) * R; mid = (la < HI) & (la > LO); ends = np.minimum(np.abs(la - HI), np.abs(la - LO)) * R; pad = np.sqrt(np.clip(np.minimum(np.where(mid, side, 9.), ends), 0, .16) / .16); d = r - R - .034 * pad - .006 * np.cos(lo * 24 + 5 * la) * ~mid
        bar = np.where(mid, side, 9.); wide = np.minimum(bar, ends); ir = np.maximum(wide - .020, np.abs(r - R - .012) - .020) - .006; an = np.round(lo / (np.pi / 12)) * np.pi / 12; bolt = np.sqrt(((lo - an) * np.cos(la) * R)**2 + ends**2 + (r - R - .032)**2) - .020; v = (la - LO) / (HI - LO)
        def blown(j):
            h_ = .74 + .26 * rnd(i[j], 4); y = v[j] / h_; fx = np.abs(x[j] * 2 + .16 * np.sin(y * 7 + i[j] * 2.1)) / (.62 * np.interp(y, [0, .22, .5, 1.], [.62, 1., .62, .05])); f = step(1.25, .15, fx + .22 * bumps(p[j], 11)) * step(1.06, .84, y); g = .48 + .50 * f; cl = hot(g) * (1 - .12 * step(.3, .0, pad[j]))[:, None]
            sw = lo[j] / (2 * np.pi) * 8 + la[j] * 2.6; w, w2, w3 = cane(sw, .085), cane(sw + .5, .11), cane(sw + .24, .03); c = lerp(lerp(hot(.15 + .10 * bumps(p[j], 4)), AMBER, .88 * w2), MILK, np.maximum(w, .9 * w3)); mc, on = murrine(p, j, .13, 7); c = lerp(c, mc, on * (la[j] < LO)); m = mid[j]; return np.where(m[:, None], cl, c), np.where(m, .46 + .52 * f, .14 * w2)
        return [Shape(d, blown, None, GLASS), Shape(np.minimum(ir, bolt), lambda j: iron(p, j, .03), lambda j: dents(p[j], .03) * .4, MI)]
    return shapes
def drawn(CR, clipped=None):
    def shapes(p):
        d, t, w, g = CR.at(p)
        def paint(k):
            tt = t[k]; b = rnd(w[k], 1); c = hot(.24 + .66 * step(.15, .95, tt) + .10 * (b - .5)); sw = p[k] @ np.array([4., 5.5, 3.]) + tt * 9; c = lerp(c, MILK, .85 * cane(sw, .06) * step(.75, .55, tt) * (b > .35)); return lerp(c, TEAL * 1.2, step(.965, .975, tt) * (b < .30)), .85 * step(.30, 1., tt) + .06
        return [Shape(d, paint, None, GLASS)]
    return clip(shapes, clipped) if clipped else shapes

# ---- closed
FC = np.array([0, .04]); FACE = Wrap((0, .790, .74), np.eye(3), at(*FC), (0, 1, 0), .800, 1.56, .62, lambda q: -1.1 * np.maximum(q[:, 2] - .22, 0))
def combed():
    """The curls laid back over the crown, each ending in a turn of its own."""
    g = np.random.default_rng(5); L, R = [], []
    for i in range(19):
        f = (i / 18 - .5) * 4.3; lap = i % 2; w0, w1 = .50, g.uniform(1.05, 1.22) + .34 * lap; bend = .22 * np.sin(f) + g.uniform(-.06, .06); P = lambda w, t: FC + np.array([w * np.sin(t), w * np.cos(t)]); c = [P(w0, f), P(w0 + (w1 - w0) * .5, f + bend * .5), P(w1, f + bend)]; rad = .155 * g.uniform(.9, 1.12); dr = unit(c[2] - c[1]); sd = np.array([dr[1], -dr[0]]) * (1 if f > 0 else -1) * (-1 if i % 3 == 1 else 1); cen = c[2] + sd * rad
        for k in range(1, 10): th = k * .62; r = rad * (1 - .075 * k); c.append(cen + (-sd * np.cos(th) + dr * np.sin(th)) * r)
        L.append([ab(*q, .905 + .030 * (1 - lap) * (j < 3)) for j, q in enumerate(c)]); R.append((.050, .054, .050, .044, .038, .032, .028, .036))
    return L, R
TAILS = {s: [at(s * 2.95, -.30, .850), at(s * 2.45, -.40, .855), at(s * 2.0, -.46, .860), at(s * 1.56, -.50, .865), at(s * 1.16, -.56, .865)] for s in (1, -1)}
def lamp(s): c = ab(s * .66, -.70); return Move(V.LO, V.LM, c * .835, frame((0, 0, 0), ab(s * .30, -.86) - ab(s * 1.06, -.56), (0, 1., 0))[1], (.80, .80, .84))
def closed_parts():
    n = 'all'; P = [piece('globe', clip(globe(.855), .985), *BOX, .0092, 28000, n, soft=.004, detail=1.2, wear=(.05, .15)), piece('curls', drawn(Vines(*combed(), n=5), .990), *BOX, .0078, 24000, n, soft=.004, detail=1.05, wear=(0, .10)), carry(O.mon('trunk'), FACE, n, faces=13000, clip=.988, cut=O.facecut(FACE), detail=1.35), carry(O.mon('fangs'), FACE, n, faces=3500, clip=.990, detail=1.1)]
    for s, e in ((1, 'l'), (-1, 'r')): P += [piece('beads_' + e, clip(O.beads(TAILS[s], .118), .988), *BOX, .0080, 7500, n, soft=.004, detail=1.05, wear=(0, .12)), carry(O.mon('lamp'), lamp(s), n, 'lamp_' + e, faces=7500, clip=.990, detail=1.1)]
    return thin(P, 100000)

# ---- open
UP = 1.22; HD = np.array([0, 1.00, .74]); HEAD = Move((0, .790, .62), np.eye(3), HD, rot((1, 0, 0), .10), 1.34); CREST = Move((0, 2.36, .34), np.eye(3), HD + [0, -.04, -.10], rot((1, 0, 0), .06), .92)
TL = {s: Move((0, .87, -1.30), np.eye(3), (.26 * s, .22, -.76), rot((0, 0, 1), -.34 * s) @ rot((0, 1, 0), -.40 * s), .84) for s in (1, -1)}
def neck(p):
    """A neck of wound glass with an iron collar at either end."""
    C = curve([(0, .44, .52), (0, .74, .68), HD + [0, -.06, -.04]], 8); d, t = chain(p, C, thick(len(C), .30, .205, .19)); a = np.arctan2(p[:, 0], p[:, 2] - .55); sw = a / (2 * np.pi) * 6 + t * 2.2; d = d - .010 * np.cos(a * 9 + 6 * t); hoop = np.hypot(np.abs(d - .006), (t - .40) * .7) - .036
    return [Shape(d, lambda i: (lerp(lerp(hot(.18 + .12 * bumps(p[i], 4)), AMBER, .88 * cane(sw[i] + .5, .11)), MILK, cane(sw[i], .08)), .15 * cane(sw[i] + .5, .11)), None, GLASS), Shape(hoop, lambda i: iron(p, i, .03), lambda i: dents(p[i], .03) * .4, MI)]
SMALL = Move((0, 1.50, .30), np.eye(3), (0, -.02, .68), np.eye(3), .92); CLAW = {s: Move(np.array(V.ARM[0]), np.eye(3), (.66 * s, .30, .48), np.diag([s, 1., 1.]) @ rot((0, 1, 0), .22) @ rot((1, 0, 0), .06), .96) for s in (1, -1)}
STAND = [[(.52, -.40, .52), (.84, -.02, .96), (.96, -.56, 1.22), (1.02, -UP + .06, 1.34)], [(.70, -.36, .20), (1.16, .02, .40), (1.38, -.56, .50), (1.48, -UP + .06, .56)], [(.70, -.36, -.18), (1.16, .02, -.34), (1.40, -.56, -.44), (1.50, -UP + .06, -.50)], [(.52, -.40, -.50), (.86, .0, -.96), (1.00, -.56, -1.22), (1.06, -UP + .06, -1.34)]]
def open_parts():
    S = [piece('body', globe(.840), *BOX, .0092, 28000, 'body', soft=.004, detail=1.2, wear=(.05, .15)), piece('neck', neck, (-.5, .1, .1), (.5, 1.2, 1.2), .0086, 4500, 'head', soft=.004, detail=1., wear=(0, .1)), carry(O.mon('trunk'), HEAD, 'head', faces=12000, cut=O.facecut(HEAD, .42), detail=1.25), carry(O.mon('fangs'), HEAD, 'head', faces=3000, detail=1.), carry(mon('crest'), CREST, 'crest', faces=22000, detail=.9), carry(mon('pipe'), SMALL, 'pipe', faces=6500, detail=.9), *(carry(mon('arm_' + e), SMALL, 'pipe', faces=3500, detail=.8) for e in 'lr')]
    for s, e in ((1, 'l'), (-1, 'r')):
        S += [carry(O.mon('tail'), TL[s], 'tail_' + e, faces=10000, detail=.9), carry(O.mon('lamp'), TL[s], 'tail_' + e, faces=7000, detail=1.), carry(O.mon('claw_l'), CLAW[s], 'arm_' + e, 'claw_' + e, faces=10000, detail=.95)]
        for j, L in enumerate(STAND): J = np.array(L) * [s, 1, 1]; S.append(piece(f'leg_{e}{j}', O.shank(J, .052, [(1, .086), (2, .070), (3, .060)]), tuple(J.min(0) - .12), tuple(J.max(0) + .12), .0084, 3400, f'leg_{e}{j}', soft=.005, detail=.9, wear=(.25, .3)))
    return thin(S, 156000)
MOVES = dict(head=dict(at=HD, fold=(0, .18, .42)), crest=dict(at=HD, fold=(0, .22, .20)), pipe=dict(at=(0, -.02, .68), fold=(0, -.12, .28)))
for s, e in ((1, 'l'), (-1, 'r')):
    MOVES['tail_' + e] = dict(at=(.26 * s, .22, -.76), fold=np.array([.10 * s, -.05, -.30]), turn=(0, 1.0)); c = np.array([s * .66, .30, .48]); MOVES['arm_' + e] = dict(at=c, fold=c * [.45, .6, .55])
    for j, L in enumerate(STAND): c = np.array(L[0]) * [s, 1, 1]; MOVES[f'leg_{e}{j}'] = dict(at=c, fold=c * [.4, 1, .5] + [0, .25, 0])
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.1, rough=.2)
