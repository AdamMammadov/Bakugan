"""
Sahrakesh's ball, the game's own design. Closed: the serpent wound upon itself, turn over turn, till nothing is left but a round
of glazed scales; over the front it has laid its tiled hood like a door, and its head rests on it, watching. Open: the head comes
up out of the coils with the hood spread behind it, and the tail with its gold rings slips out at the side.
What is the same on the monster (tools/monsters/sahrakesh.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
B = load(os.path.join(HERE, 'yelvorn.py'), 'wrapkit')
S_ = load(os.path.join(HERE, '..', 'monsters', 'sahrakesh.py'), 'cobra')
import beast
carry, piece, thin, at, ab, off, clip, Wrap, seeds, BOX = (getattr(B, k) for k in ('carry', 'piece', 'thin', 'at', 'ab', 'off', 'clip', 'Wrap', 'seeds', 'BOX'))
GOLD, GILT, GLAZE = S_.GOLD, S_.GILT, S_.GLAZE
A = {}
def mon(name):
    if not A: P = S_.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
def wound(turns, lo, hi, R, n=64, tilt=.16, start=0.):
    """A line wound round and round the ball from low to high, a little askew."""
    t = np.linspace(0, 1, n); lat = lo + (hi - lo) * t; lon = start + 2 * np.pi * turns * t; q = np.stack([np.sin(lon) * np.cos(lat), np.sin(lat), np.cos(lon) * np.cos(lat)], 1); M = rot((.3, 0, 1.), tilt); return (q * R) @ M.T
def coils(L, rad): return Tube(L, rad, [unit(q) for q in L], 4)

# ---- closed
CL = wound(4.6, -1.42, 1.42, .722, 92); CR = [float(x) for x in np.interp(np.linspace(0, 1, 92), [0, .06, .20, .85, 1], [.17, .225, .246, .246, .20])]; CT = coils(CL, CR)
HB = -.02
def spread(p): a, b = off(p); x, y = a * 1.06, (b - HB) * 1.06; s = np.clip(-y, 0, 1.2); return x, y, np.where(y > 0, np.hypot(x / .84, y / .60), np.hypot(x / (.84 * (1 - .62 * np.clip(s, 0, 1)**1.35)), y / .96))
def ball(p):
    """The coils; where the hood lies on them they are pressed flat under it."""
    r = np.linalg.norm(p, axis=1); d, t, a, v = CT.at(p); s = S_.serpent(p, d, t, a, v, CR, 2.); lie = step(1.10, 1.0, spread(p)[2]) * step(0, .1, p[:, 2]); up = step(.42, .30, np.hypot(*(np.array(off(p)) - [[0], [.50]]))) * step(0, .1, p[:, 2]); s[0].d = np.maximum(np.minimum(s[0].d, r - .80), r - 1.02 + np.maximum(lie * .130, up * .150)); return s
def hood(p):
    r = np.linalg.norm(p, axis=1); x, y, rr = spread(p); d = np.maximum(np.abs(r - .925) - .030, (rr - 1) * .6); d = melt(d, np.hypot((rr - .985) * .6, r - .932) - .036, .02); return [Shape(d, lambda k: S_.hoodface(k, x, y, np.ones(len(p)), rr, p)[:2], lambda k: S_.hoodface(k, x, y, np.ones(len(p)), rr, p)[2], GLAZE)]
F, UPV = unit(np.array([0, -.14, .99])), unit(np.array([0, .99, .14])); HEAD = Wrap(S_.HC + F * .10 + UPV * .02, np.stack([np.array([1., 0, 0]), unit(UPV * .60 - F * .80), unit(UPV * .80 + F * .60)], 1), at(0, .36), (0, 1, 0), .900, 1.02, .42, lambda q: .10 * step(-.10, -.42, q[:, 1]) - .45 * np.maximum(q[:, 2] - .12, 0))
def headcut(p): q = HEAD.back(p); return 2.40 - q[:, 1] + 9 * (np.abs(q[:, 0]) > .45)
def closed_parts(): n = 'all'; return thin([piece('coils', clip(ball, .972), *BOX, .0092, 40000, n, soft=.004, detail=1.05, wear=(0, .08)), piece('hood', clip(hood, .984), *BOX, .0084, 18000, n, soft=.004, detail=1.45, wear=(0, .05)), carry(mon('head'), HEAD, n, faces=18000, clip=.992, cut=headcut, detail=1.35)], 98000)

# ---- open
UP = .985; NECK = Move(S_.HO, np.eye(3), (0, 1.36, .06), np.eye(3), .86)
OL = wound(4.3, -1.42, 1.25, .700, 86, start=2.2); OR_ = [float(x) for x in np.interp(np.linspace(0, 1, 86), [0, .06, .20, .85, 1], [.18, .235, .255, .255, .225])]; OT = coils(OL, OR_)
def heap(p): d, t, a, v = OT.at(p); s = S_.serpent(p, d, t, a, v, OR_, 2.); s[0].d = np.maximum(np.minimum(s[0].d, np.linalg.norm(p, axis=1) - .78), -(p[:, 1] + UP)); return s
def neckcut(p): q = NECK.back(p); return np.maximum((.775 - S_.T.at(q)[1]) * 2., .92 - q[:, 1])
TL = [(.55, -.78, -.35), (.92, -.80, -.62), (1.20, -.86, -.40), (1.42, -.90, .02), (1.58, -.84, .40), (1.52, -.66, .72)]; TR = (.20, .175, .135, .100, .070, .046); TT = Tube(TL, TR, [(0, 1, 0)] * 6, 12)
def tail(p):
    d, t, a, v = TT.at(p); s = S_.serpent(p, d, t, a, v, TR, 2.); s[0].d = np.maximum(s[0].d, -(p[:, 1] + UP)); return s
def rings(p):
    d, t, a, v = TT.at(p); r = np.interp(t, np.linspace(0, 1, len(TR)), TR); V1 = float(TT.at(np.array([TL[-1]], float))[3][0]); o = np.min([np.hypot(d, (v - c * V1) * r) for c in (.80, .88, .95)], 0) - .021; return [Shape(o, lambda k: beaten(p[k], GOLD, .02, .3, 1.), None, GILT)]
def open_parts():
    return thin([piece('coils', heap, (-1.02,) * 3, (1.02,) * 3, .0098, 44000, 'body', soft=.004, detail=.95, wear=(0, .08)), carry(mon('body'), NECK, 'neck', faces=16000, cut=neckcut, detail=1.1), carry(mon('hood'), NECK, 'neck', faces=26000, detail=1.4), carry(mon('head'), NECK, 'neck', faces=20000, detail=1.35), piece('tail', tail, (.2, -1.0, -1.), (1.8, -.3, 1.), .0094, 12000, 'tail', soft=.004, detail=.95, wear=(0, .08)), piece('rings', rings, (1., -1., -.3), (1.8, -.4, .95), .0070, 4000, 'tail', detail=.9, wear=(.2, .2))], 135000)
MOVES = dict(neck=dict(at=(0, .55, -.05), fold=(0, -.35, -.05)), tail=dict(at=TL[0], fold=(.30, -.45, -.15), turn=(1, .9)))
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.0, rough=.3)
