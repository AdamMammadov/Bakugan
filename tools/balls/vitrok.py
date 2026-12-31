"""
Vitrok's ball, the game's own design. Closed: a glassmaker's paperweight, bands of ruby glass set with slices of cane, hot at
their edges; the scorpion is folded round it: its face at the front between its pincers, the beads of its tail laid over the
crown with the lamp hanging on its brow, its iron legs lying along the sides like the ribs of a cage. Open: it gets up on six
iron legs, the pincers go up and the tail swings up behind with the lamp alight.
What is the same on the monster (tools/monsters/vitrok.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
B = load(os.path.join(HERE, 'yelvorn.py'), 'wrapkit')
V = load(os.path.join(HERE, '..', 'monsters', 'vitrok.py'), 'scorpion')
import beast
carry, piece, thin, at, ab, clip, Wrap, BOX = (getattr(B, k) for k in ('carry', 'piece', 'thin', 'at', 'ab', 'clip', 'Wrap', 'BOX'))
hot, iron, cane, murrine, GLASS, MI, MILK, AMBER, SOOT = (getattr(V, k) for k in ('hot', 'iron', 'cane', 'murrine', 'GLASS', 'MI', 'MILK', 'AMBER', 'SOOT'))
A = {}
def mon(name):
    if not A: P = V.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]

def bands(R, rows, start, belly=9.):
    """The glass of the ball: bands across it from the brow over the back to the foot, each lapping the next, hot at its edge."""
    def shapes(p):
        r = np.linalg.norm(p, axis=1); u = unit(p); ph = np.arctan2(-u[:, 2], u[:, 1]) % (2 * np.pi); ph = np.where(ph > 2 * np.pi - start, ph - 2 * np.pi, ph); v = (ph + start) / (2 * np.pi) * rows; k = v % 1; la = np.arcsin(np.clip(u[:, 0], -1, 1)); edge = step(1.45, 1.25, np.abs(la)); h = (.010 + .052 * k**1.2) * step(1., .93, k) * step(0, .05, k) * edge + .030 * (1 - edge); hub = step(1.12, 1.16, np.abs(la)); low = step(-.62, -.72, u[:, 1]) * (belly < 1)
        def paint(i):
            kk = k[i]; g = .05 + .56 * step(.42, .98, kk) * edge[i] + .05 * bumps(p[i], 5); c = hot(g); mc, on = murrine(p, i, .150, 7); b = step(.12, .18, kk) * step(.66, .60, kk) * step(1.20, 1.10, np.abs(la[i])); c = lerp(c, mc, on * b); th = 1 - step(.014, .026, np.abs(kk - .73 - .035 * np.sin(la[i] * 22))); c = lerp(c, MILK, .95 * th * (1 - hub[i])); g_ = np.clip(g - .24, 0, 1) * 1.3 * (1 - th)
            an = np.arctan2(u[i, 1], u[i, 2]); w = cane(an / (2 * np.pi) * 9 + np.abs(la[i]) * 2.6, .10); w2 = cane(an / (2 * np.pi) * 9 + .45 + np.abs(la[i]) * 2.6, .07); hc = lerp(lerp(hot(.16 + .10 * bumps(p[i], 5)), AMBER, .9 * w2), MILK, .95 * w); return lerp(c, hc, hub[i]), g_ * (1 - hub[i])
        seam = Shape(r - R - .004, lambda i: (hot(.60 + .25 * bumps(p[i], 9)), .95), None, (0, .5)); hr = np.hypot(r - R - .020, (np.abs(la) - 1.14) * R) - .024
        return [Shape(r - R - h, paint, None, GLASS), seam, Shape(hr, lambda i: iron(p, i), lambda i: dents(p[i], .03) * .4, MI)]
    return shapes
def beads(C, rad):
    """Blown beads strung along a line, threads twisted round them, iron rings between: middle, which way it runs, how big."""
    C = np.asarray(C, float); n = len(C) - 1
    def shapes(p):
        b = np.full(len(p), 9.); u = np.zeros(len(p)); ring = b.copy(); e = np.zeros(len(p))
        for i in range(n):
            a, c = C[i], C[i + 1]; L = np.linalg.norm(c - a); into, M = frame((a + c) / 2, c - a, (a + c) / 2); q = into(p); r = np.hypot(q[:, 0], q[:, 1]); t = q[:, 2] / L; x = (np.sqrt((r / rad)**2 + (t * 2 / 1.02)**2 + 1e-9) - 1) * min(rad, L / 2) * .9; an = np.arctan2(q[:, 1], q[:, 0]); f = x < b; b = np.where(f, x, b); u = np.where(f, an / (2 * np.pi) * 5 + t * 1.5 * (-1)**i, u); e = np.where(f, np.abs(t), e); ring = np.minimum(ring, np.hypot(r - rad * .42, q[:, 2] + L / 2) - .024)
        def paint(i): g = .14 + .24 * step(.25, .5, e[i]) + .05 * bumps(p[i], 6); w, w2, w3 = cane(u[i], .085), cane(u[i] + .5, .11), cane(u[i] + .24, .03); return lerp(lerp(hot(g), AMBER, .9 * w2), MILK, np.maximum(w, .9 * w3)), .30 * w2 + .2 * g
        return [Shape(b, paint, None, GLASS), Shape(ring, lambda i: iron(p, i), lambda i: dents(p[i], .03) * .4, MI)]
    return shapes
def shank(J, R, gems):
    """An iron leg along these points, a glass bead at each joint named, a glass foot."""
    J = np.asarray(J, float)
    def shapes(p):
        d = np.min([chain(p, np.array([J[j], (J[j] + J[j + 1]) / 2, J[j + 1]]), np.array([R * .75, R, R * .66]))[0] for j in range(len(J) - 1)], 0); g = np.min([np.linalg.norm(p - J[j], axis=1) - r for j, r in gems], 0)
        return [Shape(d, lambda i: iron(p, i, .026), lambda i: dents(p[i], .026) * .4, MI), Shape(g, lambda i: (lerp(hot(.30 + .22 * bumps(p[i], 8)), MILK, cane(p[i] @ [5.5, 7, 4.], .10)), .45), None, GLASS)]
    return shapes

# ---- closed
FACE = Wrap((0, .790, .74), np.eye(3), at(0, -.10), (0, 1, 0), .800, 1.52, .62, lambda q: -1.1 * np.maximum(q[:, 2] - .22, 0)); FW = np.array([0, .790, .80])
def facecut(m, z0=.60): return lambda p: (z0 - m.back(p)[:, 2]) * m.s.min()
def handcut(m): return lambda p: (-.30 - V.hin(m.back(p))[:, 2]) * m.s.min()
def hand(s):
    """A pincer laid on the ball beside the face, its fingers towards the chin."""
    c = at(s * .92, -.34); to = unit(at(s * .15, -1.0) - c); M = np.stack([V.HM[:, 0], V.HM[:, 2], -V.HM[:, 1]], 1); return Wrap(V.HAND + V.HM @ [0, 0, .20], M, c, to, .815, .96, .80, lambda q: .11 * step(-.05, .35, q[:, 1]))
CROWN = [at(np.pi, a, .845) for a in (.10, .50, .90, 1.30)] + [at(0, a, .845) for a in (1.44, 1.06)]
LAMP = Move(V.LO, V.LM, at(0, .80, .830), frame((0, 0, 0), np.array([0, -.80, .60]), (1., 0, 0))[1], (.78, .78, .80))
def closed_parts():
    n = 'all'; P = [piece('glass', bands(.878, 10, .35), *BOX, .0092, 30000, n, soft=.004, detail=1.25, wear=(0, .12)), piece('beads', clip(beads(CROWN, .135), .988), *BOX, .0080, 13000, n, soft=.004, detail=1.1, wear=(0, .12)), carry(mon('lamp'), LAMP, n, faces=8000, clip=.990, detail=1.1), carry(mon('trunk'), FACE, n, faces=13000, clip=.985, cut=facecut(FACE), detail=1.3), carry(mon('fangs'), FACE, n, faces=3500, clip=.990, detail=1.1)]
    for s, e in ((1, 'l'), (-1, 'r')):
        m = hand(s); P.append(carry(mon('claw_' + e), m if s > 0 else Mirror(m), n, faces=10000, clip=.990, cut=handcut(hand(1)) if s > 0 else (lambda p: handcut(hand(1))(p * [-1, 1, 1])), detail=1.15))
        for j, (la, a, b) in enumerate(((.10, 1.18, 2.62), (-.22, 1.42, 2.70), (-.54, 1.52, 2.80))): L = [at(s * w, la - .10 * np.sin((w - a) / (b - a) * np.pi) * (j == 2), .925) for w in np.linspace(b, a, 9)]; P.append(piece(f'rib_{e}{j}', clip(shank(L, .040, [(0, .060), (4, .062), (8, .064)]), .990), *BOX, .0076, 3200, n, detail=1., wear=(.25, .3)))
    return thin(P, 100000)
class Mirror(Wrap):
    """The same laying on the other side; the piece itself is already the other hand."""
    def __init__(s, m): s.s, F = m.s, np.array([-1, 1, 1.]); W = hand(1); s.back = lambda p: W.back(p * F) * F; s.on = lambda q: W.on(np.asarray(q, float) * F) * F

# ---- open
UP = 1.18; HEAD = Move((0, .790, .62), np.eye(3), (0, .06, .70), np.eye(3), 1.42); TA = np.array([0, .30, -.76]); TAIL = Move((0, .87, -1.30), np.eye(3), TA, np.eye(3), .92)
ARM = {1: Move(V.ARM[0], np.eye(3), (.60, -.02, .60), np.eye(3), .92)}; ARM[-1] = Move(np.array(V.ARM[0]) * [-1, 1, 1], np.eye(3), (-.60, -.02, .60), np.eye(3), .92)
STAND = [[(.68, -.30, .34), (1.08, .06, .62), (1.26, -.52, .86), (1.34, -UP + .06, .98)], [(.74, -.30, .0), (1.20, .10, .0), (1.44, -.52, .02), (1.54, -UP + .06, .04)], [(.68, -.30, -.34), (1.08, .08, -.66), (1.28, -.52, -.92), (1.38, -UP + .06, -1.06)]]
def open_parts():
    S = [piece('body', bands(.835, 10, .35), *BOX, .0092, 30000, 'body', soft=.004, detail=1.2, wear=(0, .12)), carry(mon('trunk'), HEAD, 'head', faces=12000, cut=facecut(HEAD, .50), detail=1.25), carry(mon('fangs'), HEAD, 'head', faces=3000, detail=1.), carry(mon('tail'), TAIL, 'tail', faces=15000, detail=1.05), carry(mon('lamp'), TAIL, 'tail', faces=9000, detail=1.1)]
    for s, e in ((1, 'l'), (-1, 'r')):
        S.append(carry(mon('claw_' + e), ARM[s], 'arm_' + e, faces=13000, detail=1.05))
        for j, L in enumerate(STAND): J = np.array(L) * [s, 1, 1]; S.append(piece(f'leg_{e}{j}', shank(J, .056, [(1, .092), (2, .076), (3, .062)]), tuple(J.min(0) - .12), tuple(J.max(0) + .12), .0080, 4500, f'leg_{e}{j}', soft=.005, detail=1., wear=(.25, .3)))
    return thin(S, 134000)
MOVES = dict(head=dict(at=(0, .06, .60), fold=(0, .02, .38)), tail=dict(at=TA, fold=np.array([0, -.05, -.30]), turn=(0, 1.1)))
for s, e in ((1, 'l'), (-1, 'r')):
    c = np.array([s * .60, -.02, .60]); MOVES['arm_' + e] = dict(at=c, fold=c * [.45, 1, .55])
    for j, L in enumerate(STAND): c = np.array(L[0]) * [s, 1, 1]; MOVES[f'leg_{e}{j}'] = dict(at=c, fold=c * [.4, 1, .5] + [0, .25, 0])
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.1, rough=.2)
