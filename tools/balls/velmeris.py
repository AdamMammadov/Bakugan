"""
Velmeris's ball, the game's own design. Closed: a jewel box of the drowned ballroom. The bell lies round the upper half, the silver
arms of the chandelier are folded down over it with their candles, pearls hang from one to the next, the gown is gathered under
in three flounces, and between two of the arms the porcelain mask looks out. Open: the arms swing up and out and the candles
stand, the mask leans forward from under the brim, the four trains of the gown reach down, and it hangs there as if in water.
What is the same on the monster (tools/monsters/velmeris.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
B = load(os.path.join(HERE, 'yelvorn.py'), 'wrapkit')
V = load(os.path.join(HERE, '..', 'monsters', 'velmeris.py'), 'jelly')
import beast
from scipy.spatial import cKDTree
carry, piece, thin, at, ab, off, clip, Wrap, seeds, BOX = (getattr(B, k) for k in ('carry', 'piece', 'thin', 'at', 'ab', 'off', 'clip', 'Wrap', 'seeds', 'BOX'))
INKB, ULTRA, AQUA, ICE, LILAC, PLUM, SILVER, PEARL, WAX, GLOW, JELLY, MS = (getattr(V, k) for k in ('INKB', 'ULTRA', 'AQUA', 'ICE', 'LILAC', 'PLUM', 'SILVER', 'PEARL', 'WAX', 'GLOW', 'JELLY', 'MS'))
A = {}
def mon(name):
    if not A: P = V.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
U = unit(np.array([0, .97, -.24])); FR = unit(np.array([0, 0, 1.]) - U[2] * U); SD = np.cross(U, FR)
def polar(th, az, r): th, az, r = np.broadcast_arrays(th, az, r); return (U * np.cos(th)[..., None] + (FR * np.cos(az)[..., None] + SD * np.sin(az)[..., None]) * np.sin(th)[..., None]) * r[..., None]
def angles(p): r = np.linalg.norm(p, axis=1); n = p / np.maximum(r, 1e-6)[:, None]; return np.arccos(np.clip(n @ U, -1, 1)), np.arctan2(n @ SD, n @ FR), r
HEM = 1.70
def dome(p, R, deep=.05):
    """The bell round the upper half, scalloped below, a pearl in each point."""
    th, az, r = angles(p); s = az * 16 / (2 * np.pi); k = np.abs(s % 1 - .5) * 2; edge = HEM + .085 * np.sqrt(np.clip(1 - k**2, 0, 1)); low = step(1.1, 1.65, th); d = np.maximum(np.maximum(r - R - .018 * (1 - k)**2 * low, R - deep - r), (th - edge) * r * .8); w = (1 - k) * np.pi / 16 * r * np.sin(th); sp, si = grain(.115, 6).near(p); a = (np.arange(16) + .5) * 2 * np.pi / 16; pe = cKDTree(polar(HEM + .070, a, R + .004)).query(p)[0] - .040
    def paint(j):
        t = np.clip(1 - th[j] / 1.75, 0, 1); c = ramp(t, PLUM, ULTRA * 1.05, AQUA, (170, 220, 246), ICE); c = lerp(c, LILAC, .55 * step(.2, .7, bumps(p[j], 2.7)) * step(.9, .5, t)); can = step(.020, .008, w[j]) * step(.97, .85, t); dot = step(.030, .018, sp[j]) * (rnd(si[j], 1) > .45) * step(.25, .40, k[j]) * step(.92, .75, t) * step(.06, .16, t); return lerp(c, GLOW, np.maximum(.85 * can, .8 * dot)), .22 + .26 * t + .5 * can + .4 * dot
    return [Shape(d, paint, lambda j: .5 * step(.030, .010, w[j]), JELLY), Shape(pe, lambda j: PEARL * (.94 + .06 * bumps(p[j], 20))[:, None], None, (.05, .16))]

# ---- closed
N6 = np.pi / 3
def arms6(p):
    """One arm of the chandelier in every sixth of the ball: stem, scroll, cup, candle and flame lying along it."""
    th, az, r = angles(p); q = polar(th, (az / N6 % 1 - .5) * N6, r); L = lambda P, R: [polar(np.float64(a), np.float64(b), np.float64(R)) for a, b in P]
    stem = limb(q, L([(.44, 0), (.70, .05), (.98, -.05), (1.22, .03), (1.34, 0)], .930), (.044, .034, .030, .028, .034), 7)[0]; cu = np.minimum(limb(q, L([(.80, .05), (.86, .24), (1.00, .30), (1.08, .20), (1.00, .15)], .925), (.026, .023, .020, .017, .022), 7)[0], limb(q, L([(1.02, -.05), (1.00, -.22), (1.12, -.28), (1.21, -.20), (1.14, -.14)], .925), (.025, .022, .019, .016, .021), 7)[0]); o = L([(1.36, 0)], .918)[0]; x = unit(L([(1.42, 0)], .918)[0] - o); e = q - o; h = e @ x; rr = np.linalg.norm(e - h[:, None] * x, axis=1); cup = spun(rr, h, [(0, -.03), (.034, -.03), (.040, -.01), (.088, .03), (.100, .055), (.086, .060), (.050, .045), (.046, .07), (0, .07)])
    ring = np.minimum(np.hypot(r - .925, (th - .44) * r) - .044, np.maximum(np.abs(r - .915) - .040, np.abs(th - .43) - .055)); fin = spun(np.sin(th) * r, r * np.cos(th), [(0, .86), (.20, .86), (.19, .90), (.10, .925), (.075, .955), (.045, .965), (0, .972)]); wax = np.maximum(np.maximum(rr - .046 - .004 * np.sin(80 * h), .04 - h), h - .235); t = (h - .24) / .15; fl = (rr - .040 * np.clip(np.sin(np.pi * np.clip(t, 0, 1)**.62), 0, 1)) * .7; fl = np.maximum(fl, np.abs(h - .315) - .080)
    return [Shape(np.minimum(np.minimum(stem, cu), np.minimum(np.minimum(cup, ring), fin)), lambda k: beaten(p[k], SILVER, .030, .55), lambda k: dents(p[k], .03) * .3, MS), Shape(wax, lambda k: lerp(WAX, (160, 226, 246), .5 * step(.14, .23, h[k])), None, (0, .45)), Shape(fl, lambda k: (ramp(np.clip(t[k], 0, 1), (40, 110, 240), GLOW, (236, 255, 255)), np.full(len(k), 1.1)), None, (0, .6))]
def swagged(R=.925):
    P = []
    for i in range(6):
        for t in np.linspace(.03, .97, 13): P.append(polar(1.36 + .24 * np.sin(np.pi * t)**.8, (i + .5 + t) * N6, R))
        for t in np.linspace(.05, .95, 8): P.append(polar(.52 + .20 * np.sin(np.pi * t), (i + .5 + t) * N6, R - .003))
    return np.array(P)
SW = cKDTree(swagged())
def pearls(p): d = SW.query(p)[0] - .0290; return [Shape(d, lambda j: PEARL * (.94 + .06 * bumps(p[j], 20))[:, None], None, (.05, .16))]
FACE = Wrap(V.FO + [0, -.030, .11], np.eye(3), at(0, -.215), (0, 1, 0), .870, 1.30, .46)
def flounces(p):
    """The gown gathered under the ball: three flounces, each falling over the next."""
    th, az, r = angles(p); u = (th - 1.62) / (np.pi - 1.62) * 3.; a, b = off(p); near = step(1.25, .85, np.hypot(a / .40, (b + .235) / .50)); best = np.full(len(p), 9.); F, W, V_ = np.zeros(len(p)), np.zeros(len(p)), np.zeros(len(p), int)
    for i, n in enumerate((22, 15, 9)):
        ph = az * n + 1.3 * i + .8 * np.sin(az * 3 + i); w = np.sin(ph); f = u - i - .075 * w; R = .800 + .028 * (2 - i) + .070 * np.clip(f, 0, 1.2)**1.5 + .034 * w * np.clip(f, 0, 1) - .055 * near; d = np.maximum(np.maximum(r - R, R - .030 - r) * .7, (f - 1.08) * .40); c = d < best; best = np.where(c, d, best); F, W, V_ = np.where(c, f, F), np.where(c, w, W), np.where(c, i, V_)
    best = np.minimum(best, r - .800 + .05 * near)
    def paint(k): c = ramp(np.clip(.12 + .30 * V_[k] + .34 * F[k] + .10 * bumps(p[k], 5), 0, 1), (196, 214, 246), LILAC, PLUM * 1.25, ULTRA, INKB * 1.6); c = c * (.90 + .16 * W[k])[:, None]; e = step(.90, 1.02, F[k]); return lerp(c, ICE, .85 * e), .14 + .55 * e
    return [Shape(best, paint, None, JELLY)]
def facecut(p): q = FACE.back(p) - V.FO; return np.maximum((np.hypot(q[:, 0] / .27, (q[:, 1] + .03) / .34) - 1) * .3, -.02 - q[:, 2])
def closed_parts():
    n = 'all'; return thin([piece('dome', clip(lambda p: dome(p, .886, .09)), *BOX, .0092, 24000, n, soft=.004, detail=1., wear=(0, .05)), piece('flounces', clip(flounces, .965), *BOX, .0088, 24000, n, detail=.95, wear=(0, .05)), piece('arms', clip(arms6, .986), *BOX, .0072, 26000, n, soft=.004, detail=1.15, wear=(.2, .2)), piece('pearls', clip(pearls, .986), *BOX, .0080, 14000, n, detail=.7, wear=(0, .05)), carry(mon('face'), FACE, n, faces=9500, clip=.986, cut=facecut, detail=1.5)], 98000)

# ---- open
UP = 1.34; CROWN = Move(V.BO, V.BM, U * .235, V.BM, .80)
def core(p):
    """What the bell covers: the deep blue body, with a collar of frill under the brim."""
    th, az, r = angles(p); ph = az * 20 + .8 * np.sin(az * 3); w = np.sin(ph); u = (th - 1.72) / .42; f = u - .08 * w; R = .770 + .075 * np.clip(f, 0, 1.2) + .034 * w * np.clip(f, 0, 1); fr = np.maximum(np.maximum(r - R, R - .030 - r) * .7, (f - 1.05) * .30); dots = grain(.085, 8).near(p); g = step(.013, .006, dots[0]) * (rnd(dots[1]) > .4)
    return [Shape(r - .745, lambda k: (lerp(ramp(np.clip((p[k, 1] + .75) / .9, 0, 1), AQUA * .8, ULTRA * .9, INKB * 1.5), GLOW, .8 * g[k]), .14 + .7 * g[k]), None, JELLY), Shape(fr, lambda k: (lerp(ramp(np.clip(f[k], 0, 1), PLUM * 1.1, LILAC, (206, 220, 248)) * (.90 + .16 * w[k])[:, None], ICE, .85 * step(.88, 1.0, f[k])), .12 + .5 * step(.88, 1.0, f[k])), None, JELLY)]
def drops():
    g = np.random.default_rng(5); C, S, H, P = [], [], [], []
    for i in range(16):
        a = (i + .5) * 2 * np.pi / 16; a = (a + np.pi) % (2 * np.pi) - np.pi; ln = g.uniform(.62, .92) if abs(a) > .75 else .0
        if not ln: continue
        o = polar(np.float64(HEM + .10), np.float64(a), np.float64(.90)); w = unit(o * [1, 0, 1]); L = [o] + [o + w * .10 * np.sin(j * 1.3 + i) * j / 5 + np.array([0, -ln * j / 5, 0]) + g.normal(0, .018, 3) for j in range(1, 6)]; c = curve(L, 12); u = np.linspace(0, 1, len(c)); t = np.linspace(0, 1, 40); c = np.stack([np.interp(t, u, c[:, k]) for k in range(3)], 1); C.append(c); S.append(np.tile([.8, 0, .6], (40, 1))); H.append(np.linspace(.014, .008, 40)); P += [c[int(40 * f)] for f in (.18, .28, .52, .62)] + [c[-1]]
    return Strips(np.array(C), np.array(S), np.array(H), .0095), np.array(P)
DR, DP = drops(); DT = cKDTree(DP); DRR = np.array([.024, .032, .022, .028, .036] * 16)
def fringe(p):
    d, t, v, i = DR.at(p, 5); e, j = DT.query(p); last = j % 5 == 4; return [Shape(d, lambda k: (ramp(t[k], LILAC, AQUA, GLOW), .25 + .5 * t[k]), None, JELLY), Shape(e - DRR[j], lambda k: (np.where(last[k][:, None], GLOW, PEARL), np.where(last[k], 1., 0)), None, (.05, .16))]
HEAD = Move(V.FO, np.eye(3), (0, -.265, .800), rot((1, 0, 0), .10), 1.12)
def headcut(p): q = HEAD.back(p) - V.FO; return -.46 - q[:, 1]
ROOT = {'fl': (.30, -.56, .30), 'fr': (-.30, -.56, .30), 'bl': (.32, -.52, -.34), 'br': (-.32, -.52, -.34)}
def open_parts():
    S = [piece('dome', lambda p: dome(p, .905, .13), (-1.0,) * 3, (1.0,) * 3, .0094, 24000, 'body', soft=.004, detail=1., wear=(0, .05)), piece('core', core, (-.95,) * 3, (.95,) * 3, .0098, 15000, 'body', detail=.85, wear=(0, .05)), piece('fringe', fringe, (-1.25, -1.35, -1.25), (1.25, .5, 1.25), .0084, 13000, 'fringe', soft=.003, detail=.7, wear=(0, .05)), carry(mon('crown'), CROWN, 'crown', faces=34000, detail=1.15), carry(mon('face'), HEAD, 'head', faces=11000, cut=headcut, detail=1.5)]
    for e, o in ROOT.items():
        s = 1 if e[1] == 'l' else -1; src = np.array(V.GOWN['leg_' + e[0] + 'l'][0]) * [s, 1, 1]; S.append(carry(mon('gown_' + e), Move(src, np.eye(3), o, rot((0, 0, 1), .26 * s) @ rot((1, 0, 0), -.20 if e[0] == 'f' else .14), .66), 'leg_' + e, faces=11500, detail=.95))
    return thin(S, 145000)
MOVES = dict(crown=dict(at=U * .70, fold=U * .42), head=dict(at=(0, -.24, .55), fold=(0, -.12, .16)), fringe=dict(at=(0, .15, 0), fold=(0, .30, 0)))
for e, o in ROOT.items(): c = np.array(o); MOVES['leg_' + e] = dict(at=c, fold=c * [.4, .2, .4])
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.0, rough=.2)
