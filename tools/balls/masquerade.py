"""
Masquerade Velmeris's ball, the game's own design. Closed: a globe of deep-sea glass shut up in the silver hoops of its own crinoline,
a pearl wherever two wires cross; the hat with the chandelier sits on the crown, and round the middle, each in its own pane, hang
the masks: its own pale face in front, the one that laughs and the one that weeps to either side, all held by one gathered frill.
Open: the globe floats over the four trains of its gown, the hat lifts with every candle burning, the face leans out of its ruff
and two long frilled arms hold up the masks.
What is the same on the monster (tools/monsters/masquerade.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
B = load(os.path.join(HERE, 'yelvorn.py'), 'wrapkit')
O = load(os.path.join(HERE, 'velmeris.py'), 'jellyball'); V = O.V
M = load(os.path.join(HERE, '..', 'monsters', 'masquerade.py'), 'masquerade')
import beast
carry, piece, thin, at, ab, off, clip, Wrap, BOX = (getattr(B, k) for k in ('carry', 'piece', 'thin', 'at', 'ab', 'off', 'clip', 'Wrap', 'BOX'))
INKB, ULTRA, AQUA, ICE, LILAC, PLUM, SILVER, PEARL, GLOW, JELLY, MS = (getattr(M, k) for k in ('INKB', 'ULTRA', 'AQUA', 'ICE', 'LILAC', 'PLUM', 'SILVER', 'PEARL', 'GLOW', 'JELLY', 'MS'))
A = {}
def mon(name):
    if not A: P = M.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
NB = 8; ROWS = (.60, -.50)
def cagey(p):
    """Where a spot lies in the silver cage: how far from a wire, from a crossing."""
    r = np.linalg.norm(p, axis=1); u = unit(p); la = np.arcsin(np.clip(u[:, 1], -1, 1)); lo = np.arctan2(u[:, 0], u[:, 2]); k = lo / (2 * np.pi) * NB + .5; x = np.abs(k - np.round(k)) / NB * 2 * np.pi * np.cos(la) * r; y = np.min([np.abs(la - b) for b in ROWS], 0) * r; return r, u, la, lo, x, y
def wires(R, th=.0200, low=-1.22, high=1.16):
    def shapes(p):
        r, u, la, lo, x, y = cagey(p); m = np.where((la > low) & (la < high), x, 9.); tw = .004 * np.sin(la * 60); d = np.minimum(np.hypot(m, r - R), np.hypot(y, r - R)) - th - tw * (m < y); ends = np.minimum(np.hypot((la - low) * r, r - R), np.hypot((la - high) * r, r - R)) - th * 1.5; pe = np.sqrt(x * x + y * y + (r - R - .018)**2) - .050
        return [Shape(np.minimum(d, ends), lambda k: beaten(p[k], SILVER, .030, .5), lambda k: dents(p[k], .03) * .3, MS), Shape(pe, lambda k: PEARL * (.94 + .06 * bumps(p[k], 20))[:, None], None, (.05, .16))]
    return shapes
def silk(R, puff=.040, rows=True):
    """Deep-sea glass gathered between the wires, lit from within; a sprinkle of lights in it."""
    def shapes(p):
        r, u, la, lo, x, y = cagey(p); n = np.clip(np.minimum(x, y if rows else 9) / .16, 0, 1); ga = np.sin(lo * 44 + 2.4 * np.sin(la * 3)) * np.cos(la); d = r - R - puff * np.sqrt(n) - .006 * ga; sp, si = grain(.105, 6).near(p)
        def cloth(k): t = np.clip((la[k] + 1.3) / 2.6 + .14 * bumps(p[k], 2.6), 0, 1); c = ramp(t, AQUA * .75, ULTRA * 1.05, PLUM * 1.15, LILAC * .95, AQUA); c = c * (.92 + .10 * ga[k])[:, None]; c = lerp(c, INKB * 1.3, .55 * step(.30, .0, n[k])); g = step(.017, .009, sp[k]) * (rnd(si[k], 1) > .5) * step(.3, .6, n[k]); return lerp(c, GLOW, .85 * g), .14 + .16 * n[k] + .6 * g
        return [Shape(d, cloth, lambda k: .4 * step(-.3, -1., ga[k]), JELLY)]
    return shapes

# ---- closed
FC = at(0, .05); FACE = Wrap(O.FACE.a, np.eye(3), FC, (0, 1, 0), .880, 1.28, .44)
def facecut(p): q = FACE.back(p) - V.FO; return np.maximum((np.hypot(q[:, 0] / .27, (q[:, 1] + .03) / .34) - 1) * .3, -.02 - q[:, 2])
def maskon(s): X = M.MF[s][1]; return Wrap(M.HND[s] + M.STK[s] * .56 + [0, 0, .03], X, at(s * .790, .05), (-.10 * s, 1, 0), .890, 1.28, .40)
MK = {s: maskon(s) for s in (1, -1)}
def maskcut(s):
    def cut(p): q = (MK[s].back(p) - MK[s].a) @ M.MF[s][1]; return np.maximum(np.hypot(q[:, 0] / .235, (q[:, 1] + .012) / .305) - 1, -.045 - q[:, 2]) * .25
    return cut
def frill():
    """One long frill round the ball under the masks, and another over them."""
    N = 620; t = np.linspace(0, 2 * np.pi, N); Q = []
    for j, (la, n, w, up) in enumerate(((-.50, 34, .190, -1), (.60, 28, .120, 1))): ph = n * t + j; e = np.stack([np.sin(t) * np.cos(la), np.sin(la) + 0 * t, np.cos(t) * np.cos(la)], 1); T = np.stack([-np.sin(t) * np.sin(la), np.cos(la) + 0 * t, -np.cos(t) * np.sin(la)], 1) * up; b = .60 * np.sin(ph); d = unit(T + e * (.35 + .55 * np.sin(ph))[:, None]); Q.append((e * (.868 + .030 * np.sin(ph))[:, None] + d * w * .5, d, np.full(N, w)))
    return Strips(*map(np.array, zip(*Q)), .0080)
FR = frill()
def frills(p):
    d, t, v, i = FR.at(p, 20)
    def paint(k): c = ramp(np.clip(.45 + .55 * v[k], 0, 1), PLUM, LILAC, ICE); e = step(.84, .97, v[k]); return lerp(c, GLOW, .8 * e), .14 + .7 * e
    return [Shape(d, paint, None, JELLY)]
def closed_parts():
    n = 'all'; P = [piece('silk', clip(silk(.850), .975), *BOX, .0092, 22000, n, soft=.004, detail=1.05, wear=(0, .05)), piece('wires', clip(wires(.905), .985), *BOX, .0070, 20000, n, soft=.003, detail=.95, wear=(.2, .2)), piece('frills', clip(frills, .982), *BOX, .0078, 20000, n, soft=.003, detail=.9, wear=(0, .05)), piece('crown', clip(crownlet, .988), *BOX, .0070, 11000, n, soft=.003, detail=1.1, wear=(.2, .2)), carry(O.mon('face'), FACE, n, faces=9500, clip=.988, cut=facecut, detail=1.5)]
    for s, e in ((1, 'l'), (-1, 'r')): P.append(carry(mon('mask_' + e), MK[s], n, faces=7000, clip=.988, cut=maskcut(s), detail=1.35))
    return thin(P, 98000)
def crownlet(p):
    """Six candles standing in a silver ring on the crown, their flames bent inwards to the ball."""
    r = np.linalg.norm(p, axis=1); u = unit(p); th = np.arccos(np.clip(u[:, 1], -1, 1)); az = np.arctan2(u[:, 0], u[:, 2]); f = (az / (np.pi / 3)) % 1 - .5; x = np.sin(f * np.pi / 3) * np.sin(th) * r; w = r - .925; t = (.70 - th) / .17; rr = np.hypot(x, w); ring = np.minimum(np.hypot(w - .004, (th - .90) * r) - .030, np.hypot(w, (th - .30) * r) - .026); cup = spun(rr, (.90 - th) * r, [(0, .0), (.050, .0), (.064, .035), (.040, .045), (0, .045)]); wax = np.maximum(rr - .038 - .004 * np.sin(70 * th), np.abs(th - .78) * r - .080); fl = np.maximum((rr - .040 * np.clip(np.sin(np.pi * np.clip(t, 0, 1)**.62), 0, 1)) * .7, np.abs(t - .5) * .17 - .085); kn = np.linalg.norm(p - np.array([0, .925, 0]), axis=1) - .070; sc = np.hypot(np.abs(np.abs(f) * np.pi / 3 * np.sin(th) * r - .17 + .9 * (th - .90)**2 * 6), w) - .016; sc = np.where((th > .62) & (th < .90) & (np.abs(f) > .12), sc, 9.)
    return [Shape(np.minimum(np.minimum(ring, cup), np.minimum(kn, sc)), lambda k: beaten(p[k], SILVER, .030, .55), lambda k: dents(p[k], .03) * .3, MS), Shape(wax, lambda k: lerp(V.WAX, (160, 226, 246), .5 * step(.76, .71, th[k])), None, (0, .45)), Shape(fl, lambda k: (ramp(np.clip(t[k], 0, 1), (40, 110, 240), GLOW, (236, 255, 255)), np.full(len(k), 1.1)), None, (0, .6))]

# ---- open
UP = 1.34; HO = M.HAT.on(V.BO[None])[0]; TOP = Move(HO, np.eye(3), (0, .96, -.10), rot((1, 0, 0), -.06), 1.06)
HEAD = Move(M.FM.on(V.FO[None])[0], np.eye(3), (0, .36, .86), rot((1, 0, 0), .06), 1.20)
def ruffs():
    """The ruff the face leans out of: two rounds of frill set on the front of the globe."""
    N = 360; t = np.linspace(0, 2 * np.pi, N); Q = []; c = np.array([0, .33, .70]); z = unit(np.array([0, .18, 1.])); x = np.array([1., 0, 0]); y = np.cross(z, x)
    for j, (R, h, n, w) in enumerate(((.205, .02, 15, .150), (.250, -.05, 19, .185))): e = x * np.cos(t)[:, None] + y * np.sin(t)[:, None]; ph = n * t + j; b = .55 * np.sin(ph) + .25; d = e * np.cos(b)[:, None] + z * np.sin(b)[:, None]; Q.append((c + z * h + e * R + d * w * .5, d, np.full(N, w)))
    return Strips(*map(np.array, zip(*Q)), .0080)
RU = ruffs()
def ruff(p):
    d, t, v, i = RU.at(p, 24); nk = limb(p, [(0, .26, .55), (0, .31, .76), (0, .30, .90)], (.24, .17, .11), 6)[0]
    def paint(k): c = ramp(np.clip(.45 + .55 * v[k], 0, 1), LILAC, ICE, ICE); e = step(.86, .97, v[k]); return lerp(c, GLOW, .8 * e), .14 + .7 * e
    return [Shape(d, paint, None, JELLY), Shape(nk, lambda k: (np.tile(INKB * 1.3, (len(k), 1)), .05), None, JELLY)]
ARM = {s: Move(np.array(M.ARMS[s][0]), np.eye(3), (.66 * s, .22, .36), rot((0, 1, 0), -.10 * s) @ rot((0, 0, 1), .10 * s), 1.02) for s in (1, -1)}
ROOT = O.ROOT
def open_parts():
    S = [piece('silk', silk(.835), *BOX, .0094, 19000, 'body', soft=.004, detail=1., wear=(0, .05)), piece('wires', wires(.892), *BOX, .0076, 16000, 'body', soft=.003, detail=.9, wear=(.2, .2)), carry(mon('hat'), TOP, 'hat', faces=14000, detail=.95), carry(mon('crown'), TOP, 'hat', faces=26000, detail=1.), carry(mon('face'), HEAD, 'head', faces=10000, detail=1.4), piece('ruff', ruff, (-.6, -.25, .4), (.6, .9, 1.2), .0078, 9500, 'head', soft=.003, detail=.95, wear=(0, .05))]
    for s, e in ((1, 'l'), (-1, 'r')): S += [carry(mon('sleeve_' + e), ARM[s], 'arm_' + e, faces=8500, detail=.85), carry(mon('mask_' + e), ARM[s], 'arm_' + e, faces=7000, detail=1.2)]
    for e, o in ROOT.items():
        s = 1 if e[1] == 'l' else -1; src = np.array(V.GOWN['leg_' + e[0] + 'l'][0]) * [s, 1, 1]; S.append(carry(O.mon('gown_' + e), Move(src, np.eye(3), o, rot((0, 0, 1), .32 * s) @ rot((1, 0, 0), -.26 if e[0] == 'f' else .20), .66), 'leg_' + e, faces=8500, detail=.9))
    return thin(S, 156000)
MOVES = dict(hat=dict(at=(0, .96, -.10), fold=(0, .52, -.06)), head=dict(at=(0, .30, .60), fold=(0, .06, .22)))
for s, e in ((1, 'l'), (-1, 'r')): MOVES['arm_' + e] = dict(at=(.66 * s, .22, .36), fold=np.array([.20 * s, .0, .10]))
for e, o in ROOT.items(): c = np.array(o); MOVES['leg_' + e] = dict(at=c, fold=c * [.4, .2, .4])
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.0, rough=.2)
