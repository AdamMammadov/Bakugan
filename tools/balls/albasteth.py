"""
Albasteth's ball, the game's own design. Closed: a jewel for a temple: the enamelled feathers lie round it in rows like petals, from
the morning sun in front to a gold rosette behind, and before the sun is the cat's own face with its ears up and the bead collar
under its chin. Open: the round body of honey-veined alabaster stands on four ringed legs, the feathers have become
two wings and the sun hangs between them.
What is the same on the monster (tools/monsters/albasteth.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
B = load(os.path.join(HERE, 'yelvorn.py'), 'wrapkit')
C = load(os.path.join(HERE, '..', 'monsters', 'albasteth.py'), 'temple')
import beast
carry, piece, thin, at, ab, off, clip, Wrap, seeds, BOX = (getattr(B, k) for k in ('carry', 'piece', 'thin', 'at', 'ab', 'off', 'clip', 'Wrap', 'seeds', 'BOX'))
ALAB, HONEY, SHADE, GOLD, LAPIS, TURQ, CARN, LINEN, NIGHT, STONE, GILT, GLASS, HO = (getattr(C, k) for k in ('ALAB', 'HONEY', 'SHADE', 'GOLD', 'LAPIS', 'TURQ', 'CARN', 'LINEN', 'NIGHT', 'STONE', 'GILT', 'GLASS', 'HO'))
A = {}
def mon(name):
    if not A: P = C.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
# ---- closed: rows of feathers from the sun in front to the rosette behind
def plume():
    C_, S, H, K = [], [], [], []; g = np.random.default_rng(3); s = np.linspace(0, 1, 12)
    for i, (th, ln, n) in enumerate(((.56, .40, 26), (.80, .50, 32), (1.12, .52, 36), (1.46, .54, 36), (1.80, .52, 32), (2.12, .48, 26), (2.42, .44, 18))):
        for j in range(n):
            a = (j + .5 * (i % 2)) * 2 * np.pi / n; t = th - .06 + (ln + .02 * np.sin(j * 2.4)) * s; r = .922 - .034 * (1 - s)**1.5 + .010 * s + .003 * (j % 2); d = np.stack([np.sin(a) * np.sin(t), np.cos(a) * np.sin(t), np.cos(t)], 1); C_.append(d * r[:, None]); S.append(np.tile([np.cos(a), -np.sin(a), 0], (12, 1))); w = 2 * np.pi * np.sin(np.clip(t, .3, 2.95)) * .92 / n * .60; H.append(w * np.interp(s, [0, .15, .80, .93, 1], [.75, 1, 1, .72, .30])); K.append((i % 3, j + i))
    return Strips(np.array(C_), np.array(S), np.array(H), .0085), np.array(K)
PL, PK = plume()
def feathers(p): d, t, v, i = PL.at(p, 12); return [C.enamel(p, d, t, v, PK[i, 0], PK[i, 1])]
def core(p):
    """The gold body under them, the sun in front, the rosette behind."""
    r = np.linalg.norm(p, axis=1); n = p / np.maximum(r, 1e-6)[:, None]; th = np.arccos(np.clip(n[:, 2], -1, 1)); a = np.arctan2(n[:, 0], n[:, 1]); s = th * .92; ray = np.abs(((a * 24 / (2 * np.pi)) % 1) - .5) * 2; disc = np.maximum(r - .905, s - .50); rim = np.minimum(np.hypot(s - .515, r - .915) - .034, np.hypot((np.pi - th) * .92 - .245, r - .925) - .026)
    k_ = np.abs(((a * 9 / (2 * np.pi)) % 1) - .5) * 2; b = (np.pi - th) * .92; pet = np.maximum(r - .915 - .035 * np.sqrt(np.clip(1 - k_**2, 0, 1)) * step(.05, .12, b), b - .235); boss = np.linalg.norm(p - [0, 0, -.915], axis=1) - .075
    def sun(k): t = s[k] / .5; c = ramp(np.clip(t, 0, 1), (255, 252, 226), (255, 236, 160), (252, 206, 96), (236, 164, 52)); c = lerp(c, (255, 250, 220), .8 * step(.30, .16, ray[k]) * step(.5, .6, t)); return c, .85 * step(1.02, .1, t) + .12
    def petal(k): c = np.where((np.floor(a[k] * 9 / (2 * np.pi)) % 3 == 0)[:, None], CARN, np.where((np.floor(a[k] * 9 / (2 * np.pi)) % 3 == 1)[:, None], LAPIS, TURQ)); return lerp(c, GOLD, step(.80, .92, k_[k]))
    gold = lambda k: beaten(p[k], GOLD, .025, .35, 1.)
    return [Shape(r - .872, gold, None, GILT), Shape(disc, sun, lambda k: .4 * step(.10, .03, np.abs(ray[k] - .24)) * (s[k] > .30), (0, .3)), Shape(pet, petal, None, (.2, .2)), Shape(np.minimum(rim, boss), gold, None, GILT)]
FACE = Wrap(HO + [0, .04, .04], np.eye(3), at(0, -.04), (0, 1, 0), .884, 1.16, .40, lambda q: .26 * step(.12, .28, q[:, 1]))
def facecut(p): q = FACE.back(p) - HO; return np.maximum(np.maximum(-.02 - q[:, 2] - .8 * np.maximum(q[:, 1] - .08, 0), -.235 - q[:, 1]), np.abs(q[:, 0]) - .5)
def beads(p):
    """The collar under the chin: four rows of glass round the lower edge of the sun."""
    r = np.linalg.norm(p, axis=1); n = p / np.maximum(r, 1e-6)[:, None]; th = np.arccos(np.clip(n[:, 2], -1, 1)); a = np.arctan2(n[:, 0], -n[:, 1]); s = th * .93; u = (s - .335) / .36; row = np.floor(np.clip(u, 0, .999) * 5); f = np.clip(u, 0, .999) * 5 % 1; nn = 30 + row * 7; b = a * nn / (2 * np.pi); fb = np.abs(b % 1 - .5) * 2; bead = np.sqrt(np.clip(1 - fb**2, 0, 1) * np.clip(1 - (2 * f - 1)**2, 0, 1)); R = .952 - .02 * step(1.1, 1.6, np.abs(a)); end = np.abs(a) - 1.50 - .10 * (u - .5); d = np.maximum(np.maximum(np.abs(r - R + .012) - .018 - .013 * bead, np.maximum(-u, u - 1) * .36), end * s) * .85; cols = np.array([LAPIS, TURQ, GOLD, CARN, TURQ * .9]); hem = np.minimum(np.maximum(np.hypot((u - 1.03) * .36, r - R + .006) - .024, end * s), np.maximum(np.hypot(end * s, r - R + .008) - .024, np.maximum(-u - .03, u - 1.05) * .36))
    return [Shape(d, lambda k: lerp(cols[row[k].astype(int)] * (.86 + .24 * rnd(np.floor(b[k]) * 9 + row[k], 1))[:, None], NIGHT, .75 * step(.30, .05, bead[k])), lambda k: .8 * step(.35, .05, bead[k]), GLASS), Shape(hem, lambda k: beaten(p[k], GOLD, .02, .3, 1.), None, GILT)]
def closed_parts():
    n = 'all'; return thin([piece('core', clip(core, .985), *BOX, .0088, 14000, n, soft=.004, detail=1.1, wear=(0, .05)), piece('feathers', clip(feathers, .985), *BOX, .0078, 42000, n, soft=.003, detail=1.15, wear=(0, .05)), carry(mon('cat'), FACE, n, faces=17000, clip=.992, cut=facecut, detail=1.4), carry(mon('eyes'), FACE, n, faces=1800, clip=.992, detail=1.7), piece('beads', clip(beads, .985), *BOX, .0074, 14000, n, soft=.003, detail=1.2, wear=(0, .05))], 98000)

# ---- open
SC = .80; UP = 1.24; NECK = Move((0, 1.72, .62), np.eye(3), (0, .70, .36), rot((1, 0, 0), -.06), .98)
def alab(p):
    r = np.linalg.norm(p, axis=1); cr = C.veins(p); wn = np.abs(bumps(p * [1, 2.1, 1.2] + .3 * np.stack([bumps(p, 2)] * 3, 1), 2.3)); d = r - .870
    def paint(k): c = ramp(np.clip(.62 + .28 * bumps(p[k], 2.2) + .10 * speck(p[k], 7), 0, 1), HONEY * .98, ALAB * .97, ALAB, np.array([255, 252, 244.])); c = lerp(c, HONEY * .88, .75 * step(.11, .0, wn[k])); g = step(.050, .004, cr[k]) * (.35 + .65 * step(-.5, .5, bumps(p[k], 3.7))); c = lerp(c, np.array([214, 158, 96.]), .62 * g**1.6); return c, .10 * step(.2, .9, c[:, 0] / 255)
    a = np.arctan2(p[:, 0], p[:, 1]); z = p[:, 2] + .10; pl = np.abs(((z * 13) % 1) - .5) * 2; e = np.minimum(1.62 - np.abs(a), .30 - np.abs(z)); cl = np.maximum(np.abs(r - .888 - .012 * pl) - .012, -e) * .85
    def cloth(k): c = LINEN * (.97 + .03 * bumps(p[k], 9) - .10 * (1 - pl[k]))[:, None]; c = lerp(c, LAPIS, step(.110, .100, e[k])); c = lerp(c, GOLD, np.maximum(step(.012, .006, np.abs(e[k] - .105)), step(.024, .016, e[k]))); dia = np.abs(((np.where(np.abs(z[k]) > .19, a[k], z[k]) * 9) % 1) - .5) * .09 + np.abs(e[k] - .062); return np.where((dia < .022)[:, None], TURQ * 1.1, c)
    return [Shape(d, paint, None, STONE), Shape(cl, cloth, lambda k: .4 * step(.2, .0, pl[k]), (0, .86))]
def neckcut(p): q = NECK.back(p); return np.maximum(np.maximum(1.66 - q[:, 1] - .3 * (q[:, 2] - .6), .30 - q[:, 2]), -.9 - q[:, 2])
def collarcut(p): return -NECK.back(p)[:, 1] + 1.0
LG = {n: Move(L[0], np.eye(3), (.36 * np.sign(L[0][0]), L[0][1] * SC - UP, .46 if n[0] == 'f' else -.44), np.eye(3), SC) for n, L in C.LEGS.items()}
def legcut(i, n):
    m = LG[n]
    def cut(p): q = m.back(p); d, W, U = C.legs(q); return np.maximum(np.where(W == i, d - .010, .1), .012 - q[:, 0] * np.sign(C.LEGS[n][0][0]))
    return cut
def ringcut(i, n):
    m = LG[n]
    def cut(p): q = m.back(p); d, W, U = C.legs(q); return np.maximum(np.where(W == i, -.1, .1), q[:, 1] - 1.0)
    return cut
WG = Move((0, 1.74, .26), np.eye(3), (0, .72, .02), np.eye(3), .86); TLM = Move(C.TAIL[0], np.eye(3), (0, .22, -.76), rot((1, 0, 0), .10), .92)
def tailcut(p): q = TLM.back(p); return np.maximum(q[:, 2] + .93, 1.35 - q[:, 1])
def half(m, s): return lambda p: -s * m.back(p)[:, 0]
def open_parts():
    S = [piece('body', alab, (-1.,) * 3, (1.,) * 3, .0100, 16000, 'body', detail=1.2, wear=(0, .05)), carry(mon('cat'), NECK, 'head', faces=19000, cut=neckcut, detail=1.3), carry(mon('eyes'), NECK, 'head', faces=1800, detail=1.7), carry(mon('collar'), NECK, 'head', faces=17000, cut=collarcut, detail=1.3), carry(mon('rings'), NECK, 'head', faces=1500, cut=lambda p: 2.0 - NECK.back(p)[:, 1] + 9 * (NECK.back(p)[:, 2] < .4), detail=1.2), carry(mon('disc'), WG, 'disc', faces=9000, detail=1.2), carry(mon('cat'), TLM, 'tail', faces=6000, cut=tailcut, detail=1.), carry(mon('rings'), TLM, 'tail', faces=1500, cut=tailcut, detail=1.)]
    for s, e in ((1, 'l'), (-1, 'r')): S.append(carry(mon('wings'), WG, 'wing_' + e, 'wings_' + e, faces=22000, cut=half(WG, s), detail=1.))
    for i, n in enumerate(C.LEGS): S += [carry(mon('cat'), LG[n], 'leg_' + n, 'leg_' + n, faces=6500, cut=legcut(i, n), detail=1.), carry(mon('rings'), LG[n], 'leg_' + n, 'ring_' + n, faces=1400, cut=ringcut(i, n), detail=1.)]
    return thin(S, 150000)
MOVES = dict(head=dict(at=(0, .70, .36), fold=(0, -.10, .05)), disc=dict(at=(0, 1.9, -.3), fold=(0, .30, -.1)), tail=dict(at=(0, .22, -.80), fold=(0, .05, -.10)))
for s, e in ((1, 'l'), (-1, 'r')): MOVES['wing_' + e] = dict(at=(.12 * s, .74, .02), fold=(.04 * s, .05, 0))
for n, m in LG.items(): MOVES['leg_' + n] = dict(at=m.b, fold=m.b * [.4, 1, .4])
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.1, rough=.25)
