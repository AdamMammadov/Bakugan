"""
Eclipse Fenrakar's ball, the game's own design. Closed: the black sun itself. In front it is dark, burnt stone with the light standing in
its cracks, and the wolf looks out of it with the sun in its eyes, the iron collar burst open round its ruff and the end of the chain
still on it; at the edge the white ring breaks out, with the one bright bead, and from there the fire of the corona streams back over the
whole ball. Open: the wolf stands free, burning lines where the chains were, and lifts the sun behind its head in the curve of its tail.
What is the same on the monster (tools/monsters/eclipse.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
B = load(os.path.join(HERE, 'yelvorn.py'), 'wrapkit')
O = load(os.path.join(HERE, 'fenrakar.py'), 'wolfball'); C = O.C
M = load(os.path.join(HERE, '..', 'monsters', 'eclipse.py'), 'eclipse')
import beast
C.EYE = M.P0.EYE                                                      # the sun in its eyes
carry, piece, thin, at, ab, off, clip, Wrap, BOX = (getattr(B, k) for k in ('carry', 'piece', 'thin', 'at', 'ab', 'off', 'clip', 'Wrap', 'BOX'))
NIGHT, DUSK, MIST, SILV, INK, IRON, RUST, FUR, METAL, FIRE, EMB = (getattr(M, k) for k in ('NIGHT', 'DUSK', 'MIST', 'SILV', 'INK', 'IRON', 'RUST', 'FUR', 'METAL', 'FIRE', 'EMB'))
A = {}
def mon(name):
    if not A: P = M.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
FC = unit(at(0, .08)); FX = np.array([1., 0, 0]); FY = np.cross(FC, FX); COLL, EDGE = .655, 1.20
def polar(p): u = unit(p); w = np.arccos(np.clip(u @ FC, -1, 1)); return u, w, np.arctan2(u @ FX, u @ FY)
def spot(w, a, r=1.): return (FC * np.cos(w) + (FX * np.sin(a) + FY * np.cos(a)) * np.sin(w)) * r
# ---- the black sun: dark in front, glowing crust behind
CRACK = grain(.44, 8); PIT = grain(.15, 5)
def stone(R):
    def shapes(p):
        r = np.linalg.norm(p, axis=1); u, w, a = polar(p); e, i = CRACK.at(u * .9 + .05 * np.stack([bumps(u, 3), bumps(u[:, [1, 2, 0]], 3), bumps(u[:, [2, 0, 1]], 3)], 1)); cr, ci = PIT.near(u * .9); pit = np.clip(1 - (cr / (.030 + .034 * rnd(ci, 1)))**2, 0, 1) * (rnd(ci, 2) > .35); back = step(EDGE - .04, EDGE + .04, w); wid = .016 + .022 * back; d = r - R + .030 * step(wid * 2.2, 0, e) + .017 * pit + .010 * bumps(p, 5) + .005 * speck(p, 15) + .020 * back
        def paint(k):
            c = ramp(np.clip(.40 + .36 * bumps(u[k], 4) + .2 * speck(u[k], 14) + .18 * (rnd(i[k], 3) - .5), 0, 1), INK * .8, NIGHT * 1.35, DUSK * 1.05); c = lerp(c, EMB * .55, .55 * back[k]); ed = step(EDGE - .20, EDGE, w[k]) * (1 - back[k]); c = lerp(c, EMB * .9, .65 * ed); hot = step(wid[k], wid[k] * .3, e[k]); gl = np.exp(-(e[k] / (.045 + .05 * back[k]))**2); c = lerp(c, EMB, .55 * gl); return lerp(c, FIRE * 1.02, hot), np.clip(1.0 * hot + .34 * gl + .35 * ed + .22 * back[k], 0, 1.1)
        return [Shape(d, paint, lambda k: np.maximum(.5 * step(.1, .5, pit[k]), .4 * np.clip(-speck(p[k], 24), 0, 1)), (0, .75))]
    return shapes
def corona():
    """Tongues of light streaming back from the edge, no two alike, in three lengths one over the other."""
    g = np.random.default_rng(21); C_, S_, H, K = [], [], [], []; t = np.linspace(0, 1, 18)
    for row, (n, w0, l0, l1, h, R) in enumerate(((34, 1.60, .62, 1.15, .130, .902), (38, 1.30, .50, 1.15, .112, .922), (44, EDGE - .01, .26, .62, .082, .938))):
        for i in range(n):
            a = (i + .5 * (row % 2)) / n * 2 * np.pi + g.normal(0, .035); L = l0 + (l1 - l0) * g.uniform()**1.4 + .25 * (np.cos(a * 3 + .6) > .6) * (row == 1); L = min(L, 2.95 - w0); tw = g.uniform(-.34, .34) + .10; w = w0 + L * t; an = a + tw * t**1.5 + .05 * np.sin(t * 6 + i); q = FC * np.cos(w)[:, None] + (FX * np.sin(an)[:, None] + FY * np.cos(an)[:, None]) * np.sin(w)[:, None]; rr = R - .020 * t + .016 * np.sin(t * 7 + i * 1.7) * t + .006 * (i % 2); C_.append(q * rr[:, None]); T = np.gradient(C_[-1], axis=0); S_.append(unit(np.cross(T, q))); H.append(h * g.uniform(.80, 1.15) * np.clip(1.04 - t**1.35, .10, 1) * np.clip(np.sin(w) / .9, .32, 1)); K.append(row)
    return Strips(np.array(C_), np.array(S_), np.array(H), .0115), np.array(K)
CR, CK = corona()
def fire(p):
    e, t, v, i = CR.at(p, 12); r = np.linalg.norm(p, axis=1); u, w, a = polar(p); rim = np.hypot((w - EDGE) * .92, r - .905) - .034 - .006 * np.sin(a * 9 + 2 * np.sin(a * 4)); bead = np.linalg.norm(p - spot(EDGE - .02, .78, .915), axis=1) - .082; av = np.abs(v)
    def flame(k): q = .88 * t[k] + .34 * av[k]**2 + .10 * (CK[i[k]] == 0) + .06 * bumps(p[k], 6); return ramp(np.clip(q, 0, 1), (255, 250, 226), (255, 226, 150), FIRE, EMB, (186, 60, 60), (120, 44, 84)), 1.10 * step(1.10, .20, q) + .22
    return [Shape(e, flame, lambda k: .35 * step(.16, .04, av[k]) * (t[k] > .1), (0, .5)), Shape(np.minimum(rim, bead), lambda k: (np.tile([255, 248, 224.], (len(k), 1)), np.full(len(k), 1.2)), None, (0, .4))]
# ---- closed: coat, collar, the end of the chain
def coat(p):
    s = O.night(.899)(p)[0]; u, w, a = polar(p); s.d = np.maximum(s.d, (w - COLL) * .9); return [s]
GAP = 2.50
def collar(p):
    r = np.linalg.norm(p, axis=1); u, w, a = polar(p); s = (w - COLL - .03) * .92; d = np.maximum(np.abs(r - .915) - .034, np.abs(s) - .078) - .010; d = np.minimum(d, np.hypot(r - .938, np.abs(s) - .078) - .022); k_ = np.round(a / (np.pi / 6)) * np.pi / 6; d = np.minimum(d, np.sqrt((np.sin(a - k_) * np.sin(w) * .95)**2 + s**2 + (r - .958)**2) - .034); da = (a - GAP + np.pi) % (2 * np.pi) - np.pi; gap = (.17 - np.abs(da + .05 * np.sin(s * 60))) * .58; d = np.maximum(d, gap); ck = np.abs(np.sin((a - 5.35) / 2) * 2 * .58 + .028 * np.sin(s * 52)) - .010; d = np.maximum(d, -ck); lk = np.minimum(links(p, CHN, .118, .038, .037, .0170), np.hypot(np.hypot((u - unit(CHN[0])) @ _e1, r - .945) - .050, (u - unit(CHN[0])) @ _e2) - .017); G = np.minimum(np.abs(gap), np.abs(ck)); rust = step(.10, .62, bumps(p, 5) + .45 * speck(p, 13))
    def iron(k): c = lerp(beaten(p[k], IRON * 1.1, .040, .4), RUST * (.9 + .3 * speck(p[k], 26))[:, None], .6 * rust[k]); hot = np.exp(-(G[k] / .045)**2); return lerp(c, FIRE, .85 * hot), .9 * hot
    return [Shape(d, iron, lambda k: dents(p[k], .035) * .4, METAL), Shape(lk, lambda k: lerp(beaten(p[k], IRON * 1.1, .02, .4), RUST, .55 * step(.05, .6, bumps(p[k], 5))), None, METAL)]
CHN = curve([spot(COLL + .14, np.pi, .925), spot(COLL + .28, np.pi + .05, .935), spot(COLL + .42, np.pi - .10, .930), spot(COLL + .54, np.pi - .34, .935)], 10); _e1 = unit(np.cross(unit(CHN[0]), FX)); _e2 = FX
FACE = Wrap(O.FACE.a, O.FACE.A, at(0, .03), (0, 1, 0), .908, 1.36, .46, O.FACE.rise)
def ruffled(seed):
    def out(q, w): e = q - (q @ FC)[:, None] * FC; return unit(unit(e) + .16 * w)
    return O.locks('ruff', lambda p: np.linalg.norm(p, axis=1) - .893, lambda q: (np.arccos(np.clip(unit(q) @ FC, -1, 1)) > .43) & (np.arccos(np.clip(unit(q) @ FC, -1, 1)) < .575) & (np.abs(polar(q)[2]) > .78), out, .17, (.028, .042), .056, seed, 9000, 'all', O.DARK_, .970)
def closed_parts():
    n = 'all'; return thin([piece('stone', clip(stone(.886), .970), *BOX, .0092, 22000, n, soft=.004, detail=1.25, wear=(0, .10)), piece('fire', clip(fire, .985), *BOX, .0080, 34000, n, soft=.003, detail=.95, wear=(0, .05)), piece('coat', clip(coat, .975), (-.7, -.6, .4), (.7, .75, 1.), .0092, 5000, n, detail=1.1, wear=(0, .05)), ruffled(5), piece('collar', clip(collar, .990), (-1., -1.02, .0), (1., 1., 1.02), .0074, 15000, n, soft=.004, detail=1.1, wear=(.2, .25)), carry(O.mon('head'), FACE, n, faces=17000, clip=.993, cut=O.facecut, detail=1.4)], 98000)

# ---- open
SC, UP = O.SC, O.UP; NECK = O.NECK; I3 = np.eye(3)
LINES = [curve([unit(np.array(q) * [s, 1, 1]) * .872 for q in L], 10) for s in (1, -1) for L in ([(.16, .66, .74), (.52, .52, .66), (.80, .30, .42), (.90, .04, .0), (.80, .10, -.50), (.46, .22, -.86)], [(.80, .30, .42), (.74, -.10, .58), (.52, -.42, .70)], [(.90, .04, .0), (.82, -.34, -.30), (.52, -.60, -.52)])]
def scorched(p):
    s = O.night(.866)(p)[0]; b = np.min([chain(p, c, np.zeros(len(c)))[0] for c in LINES], 0) + .010 * bumps(p, 9); old = s.paint if hasattr(s, 'paint') else s.col; s.d = s.d + .010 * step(.05, .01, b); f = O.flow(p)
    def paint(k):
        q = old(k); c, g = q if isinstance(q, tuple) else (q, 0 * b[k]); hot = step(.030, .008, b[k]); gl = np.exp(-(np.maximum(b[k], 0) / .070)**2); h = hair(p[k], f[k]); c = lerp(c, EMB * (.55 + .5 * h)[:, None], .55 * gl); return lerp(c, FIRE * 1.02, hot), np.maximum(g, 1.0 * hot + .30 * gl)
    return [Shape(s.d, paint, lambda k: np.clip(.42 - .5 * hair(p[k], f[k]), 0, 1), FUR)]
TLM = Move(M.TAIL[0], I3, (0, .30, -.72), rot((1, 0, 0), .10), .70); COL = Move(M.CO, M.CMx, NECK.on(np.array([C.CO]))[0], rot((1, 0, 0), .04) @ C.CMx, .92)
def tailcut(p): q = TLM.back(p); return np.maximum(q[:, 2] + .95, .95 - q[:, 1])
LG = {n: Move(L[0], I3, (.38 * np.sign(L[0][0]), -UP + (L[0][1] - (M.RY if n[0] == 'f' else 0)) * SC, .44 if n[0] == 'f' else -.44), I3, SC) for n, L in M.LEGS.items()}
def legcut(i, n):
    def cut(p): q = LG[n].back(p); d, cl, W = M.legs(q); return np.maximum(np.where(W == i, np.minimum(d, cl) - .010, .1), .012 - q[:, 0] * np.sign(M.LEGS[n][0][0]))
    return cut
def cuffcut(i, n):
    def cut(p): q = LG[n].back(p); W = np.argmin([np.linalg.norm(q - (np.array(L[2]) + np.array(L[3])) / 2, axis=1) for L in M.LEGS.values()], 0); return np.maximum(np.where(W == i, -.1, .1), q[:, 1] - 1.55)
    return cut
def open_parts():
    crest = lambda q: (np.abs(q[:, 0]) < .20) & (q[:, 1] > .1) & (q[:, 2] < .35); belly = lambda q: (q[:, 1] < -.66)
    S = [piece('coat', scorched, (-1.,) * 3, (1.,) * 3, .0098, 20000, 'body', detail=1.2, wear=(0, .05)), O.locks('crest', O.ball, crest, lambda q, w: unit(O.flow(q) + .35 * w), .26, (.030, .046), .060, 6, 9000, 'body', O.DARK_), O.locks('belly', O.ball, belly, lambda q, w: unit(O.flow(q) + .20 * w), .18, (.028, .042), .066, 8, 5000, 'body', O.PALE), carry(O.mon('hide'), NECK, 'head', faces=6000, cut=O.neckcut, detail=1.), carry(O.mon('head'), NECK, 'head', faces=18000, detail=1.4), carry(O.mon('mane'), NECK, 'head', faces=15000, detail=.9), carry(mon('irons'), COL, 'head', 'collar', faces=8000, cut=lambda p: 1.90 - COL.back(p)[:, 1], detail=1.1), carry(mon('hide'), TLM, 'tail', 'dock', faces=3500, cut=tailcut, detail=.8), carry(mon('brush'), TLM, 'tail', faces=16000, detail=.9), carry(mon('sun'), TLM, 'sun', faces=16000, detail=1.05)]
    for i, n in enumerate(M.LEGS): S += [carry(mon('hide'), LG[n], 'leg_' + n, 'leg_' + n, faces=7000, cut=legcut(i, n), detail=1.), carry(mon('irons'), LG[n], 'leg_' + n, 'cuff_' + n, faces=2000, cut=cuffcut(i, n), detail=1.)]
    return thin(S, 156000)
MOVES = dict(head=dict(at=(0, .44, .40), fold=(0, -.05, .10)), tail=dict(at=(0, .30, -.76), fold=(0, .05, -.12)), sun=dict(at=(0, 1.30, -.80), fold=(0, .20, -.10)))
for n, m in LG.items(): MOVES['leg_' + n] = dict(at=m.b, fold=m.b * [.4, 1, .4])
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.0, rough=.7)
