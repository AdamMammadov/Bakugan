"""
Pangrell's ball, the game's own design. Closed: what a pangolin does when the hill slides: it has rolled itself up, roof tiles all
round, and the little houses lie snug in the hollows between the rows with their lamps lit; the tail comes round from behind and
its tip rests under the nose, and the key of the gate lies across the front in its claws. Open: it uncurls to a round-backed
traveller on two strong legs, with the town standing up on top.
What is the same on the monster (tools/monsters/pangrell.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
B = load(os.path.join(HERE, 'yelvorn.py'), 'wrapkit')
G = load(os.path.join(HERE, '..', 'monsters', 'pangrell.py'), 'town')
import beast
carry, piece, thin, at, ab, off, clip, Wrap, seeds, BOX = (getattr(B, k) for k in ('carry', 'piece', 'thin', 'at', 'ab', 'off', 'clip', 'Wrap', 'seeds', 'BOX'))
CLAY, BRICK, SAND, UMBER, HIDE, TAN, MOSS, GLAZE, WALL, STONE, LAMP, CYP, RUST, CLAW, SKIN, TILE = (getattr(G, k) for k in ('CLAY', 'BRICK', 'SAND', 'UMBER', 'HIDE', 'TAN', 'MOSS', 'GLAZE', 'WALL', 'STONE', 'LAMP', 'CYP', 'RUST', 'CLAW', 'SKIN', 'TILE'))
A = {}
def mon(name):
    if not A: P = G.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
def tilepaint(p, who, y, x, e):
    def paint(k):
        g, m = rnd(who[k], 1), rnd(who[k], 2); c = ramp(np.clip(g + .12 * bumps(p[k], 6), 0, 1), BRICK, CLAY * .92, CLAY, SAND); c = np.where((m > .93)[:, None], GLAZE * (.9 + .3 * g)[:, None], c); c = c * (.92 + .12 * speck(p[k], 40) - .20 * step(.35, .0, y[k]) - .10 * step(.4, .9, np.abs(x[k])))[:, None]; ms = step(.05, .45, bumps(p[k], 3.3) + .35 * speck(p[k], 14, 2) - .25 * y[k]); c = lerp(c, MOSS * (.8 + .4 * speck(p[k], 30, 5))[:, None], .85 * ms * (m < .93)); return lerp(c, UMBER, .7 * step(.05, .0, e[k]))
    return paint
# ---- the roof all round: rows of tiles running from the brow over the crown to the tail
def roll(p):
    """Along the back (0 at the brow, upwards and over), across it, and how far from the middle."""
    r = np.linalg.norm(p, axis=1); n = p / np.maximum(r, 1e-6)[:, None]; return np.arctan2(n[:, 1], n[:, 2]) % (2 * np.pi), np.arcsin(np.clip(n[:, 0], -1, 1)), r
def shell(p, R=.880, rows=22, pits=()):
    v, u, r = roll(p); who, y, x, e = scales(u / .235, -v / (2 * np.pi) * rows, .62); fade = step(1.52, 1.30, np.abs(u)); hump = np.sqrt(np.clip(1 - x**2, 0, 1)); R = R - sum(h * step(w, w * .84, np.linalg.norm(p / np.maximum(r, 1e-6)[:, None] - c, axis=1)) for c, w, h in pits); d = r - R - (.012 + .046 * y + .022 * hump) * step(0, .10, e) * fade; return Shape(d, tilepaint(p, who, y, x, e), lambda k: np.maximum(1 - step(0, .12, e[k]), .30 * np.clip(-speck(p[k], 34), 0, 1)), TILE)
# ---- the houses, set in hollows, their walls leaning out no further than the ball
def houses(L, wide=1., tall=1.):
    F = []
    for i, (a, b, w, h, t, kind) in enumerate(L): o = ab(a, b); F.append((frame(o * G_R, unit(o), np.cross([np.sin(t), np.cos(t), .1], o))[0], w * wide, h * tall + .024, kind))
    def shapes(p):
        N = len(p); wall = np.full(N, 9.); roof = wall.copy(); wn = np.zeros(N, int); Q = np.zeros((N, 3))
        for i, (into, w, h, kind) in enumerate(F):
            q = into(p); x, z_, y = q[:, 0], q[:, 1], q[:, 2]; r = np.hypot(x, z_) if kind == 1 else np.maximum(np.abs(x), np.abs(z_)); a = np.maximum(np.maximum(r - w, y - h), -.10 - y) - .004; rh = w * (.95 if kind == 1 else .80); k = (y - h) / rh; e = np.maximum((r - w * 1.30 * (1 - k)) * .74, np.maximum(h - .012 - y, y - h - rh * .96)); f = np.minimum(a, e) < np.minimum(wall, roof); wn = np.where(f, i, wn); Q = np.where(f[:, None], q, Q); wall = np.minimum(wall, a); roof = np.minimum(roof, e)
        W = np.array([f[1] for f in F])[wn]; H = np.array([f[2] for f in F])[wn]; K = np.array([f[3] for f in F])[wn]; x, z_, y = Q.T; side = np.abs(x) > np.abs(z_); s = np.where(K == 1, np.arctan2(x, z_) * W, np.where(side, z_, x)); cw = W * np.pi / 3; u = np.where(K == 1, ((s / cw + .5) % 1 - .5) * cw, s); yy = y - H * .56; pane = np.maximum(np.abs(u) - W * .24, np.abs(yy) - W * .30); pane = np.where(yy > W * .10, np.hypot(u, yy - W * .10) - W * .24, pane); lit = rnd(wn * 7 + side * 5 + np.sign(Q).sum(1), 3) > .2
        def walls(k): c = lerp(WALL * (.92 + .10 * bumps(p[k], 11) + .06 * speck(p[k], 34))[:, None], STONE, step(.05, .02, y[k])); beam = (np.abs(y[k] - H[k] + .016) < .009) | ((np.abs(np.abs(s[k]) - W[k] * .92) < .009) & (K[k] != 1)); c = np.where(beam[:, None], UMBER * 1.1, c); c = np.where((pane[k] < .009)[:, None], UMBER * .9, c); g = (pane[k] < 0) & lit[k]; c = np.where(g[:, None], LAMP, np.where(((pane[k] < 0) & ~lit[k])[:, None], (44, 40, 48), c)); return c, 1.0 * g
        def roofs(k): rw = (y[k] - H[k]) / .030; c = ramp(rnd(np.floor(rw) * 13 + np.floor(s[k] / .024 + .5 * (np.floor(rw) % 2)) * 7 + wn[k], 1), BRICK, CLAY, SAND * .95); return lerp(c, MOSS, .7 * step(.35, .7, bumps(p[k], 8)))
        return [Shape(wall, walls, lambda k: .8 * (np.abs(pane[k]) < .005) + .3 * np.clip(-speck(p[k], 40), 0, 1), (0, .8)), Shape(roof, roofs, lambda k: np.maximum(1 - step(.0, .22, np.abs(((y[k] - H[k]) / .030) % 1)), .6 * (1 - step(.0, .16, np.abs((s[k] / .024 + .5 * (np.floor((y[k] - H[k]) / .030) % 2)) % 1)))), TILE)]
    return shapes
G_R = .800

# ---- closed
VILLAGE = [(.52, 1.02, .100, .082, .4, 0), (-.62, .98, .092, .090, -.2, 1), (-.02, 1.42, .108, .082, .1, 0), (.95, 1.55, .094, .085, .5, 1), (-1.10, 1.50, .098, .082, -.3, 0), (.10, 2.12, .100, .082, .3, 0), (1.16, .82, .088, .080, .2, 0), (-1.22, .74, .090, .080, .6, 0), (.86, 2.35, .092, .080, .2, 0), (-.80, 2.20, .090, .085, 0, 1)]
PITS = [(unit(ab(a, b)), w * 1.95, .125) for a, b, w, *_ in VILLAGE] + [(unit(np.array([0, .30, 1.])), .46, .090)]
SN = unit(np.array([0, -.46, .89])); FACE = Wrap((0, 1.06, 1.44), np.stack([(1., 0, 0), -unit(SN * .92 - np.array([0, .89, .46]) * .40), unit(np.array([0, .89, .46]) * .92 + SN * .40)], 1), at(0, .24), (0, 1, 0), .876, 1.08, .62, lambda q: .055 * step(.06, .13, np.abs(q[:, 0])) * step(.10, .18, q[:, 1]))
def facecut(p): q = FACE.back(p); return np.maximum(1.10 - q[:, 2], np.abs(q[:, 0]) - .32)
TL = [ab(.05, -3.1, .62), ab(.52, -2.1, .830), ab(.90, -1.40, .860), ab(.76, -.98, .880), ab(.32, -.80, .895), ab(-.12, -.76, .900)]; TT = Tube(TL, (.22, .25, .215, .165, .118, .070), [unit(q) for q in TL], 14)
def tail(p):
    d, t, a, v = TT.at(p); who, y, x, e = scales(a / (2 * np.pi) * 7, -v / .80, .6); hump = np.sqrt(np.clip(1 - x**2, 0, 1)); d = d - (.006 + .030 * y + .014 * hump) * step(0, .10, e) * np.interp(t, [0, 1], [1, .5]); return [Shape(d, tilepaint(p, who, y, x, e), lambda k: 1 - step(0, .12, e[k]), TILE)]
KA, KB = ab(.66, -.36, .945), ab(-.62, -.50, .945); KM = unit(KA + KB); KEYM = Wrap((G.KEY[0] + G.KEY[1]) / 2, frame((0, 0, 0), (0, .5, .85), G.KEY[1] - G.KEY[0])[1], KM, np.cross(KM, KB - KA), .948, .74, .62)
def claws(p):
    d = np.full(len(p), 9.); arm = d.copy()
    for s in (1, -1):
        o = ab(.40 * s, -.44 + .06 * s, .925); n = unit(o); ax = unit(np.cross(n, [0, 1., .0])) ; up = np.cross(ax, n)
        for i in (-1, 0, 1): d = np.minimum(d, limb(p, [o + ax * .078 * i + up * .13 - n * .04, o + ax * .076 * i + up * .075 + n * .052, o + ax * .076 * i - up * .01 + n * .064, o + ax * .076 * i - up * .085 + n * .012], (.042, .046, .040, .026), 6)[0])
        arm = np.minimum(arm, limb(p, [ab(1.02 * s, -.05, .82), ab(.76 * s, -.06, .85), ab(.44 * s, -.18, .86)], (.12, .105, .085), 6)[0])
    return [Shape(arm, lambda k: hide(p[k], HIDE, .045), lambda k: .7 * creases(p[k], .05), SKIN), Shape(d, lambda k: ramp(np.clip(.45 + .4 * bumps(p[k], 9), 0, 1), CLAW * .55, CLAW, CLAW * 1.7), None, (0, .42))]
def closed_parts():
    n = 'all'; return thin([piece('shell', clip(lambda p: [shell(p, .866, pits=PITS)], .975), *BOX, .0092, 28000, n, soft=.004, detail=1.1, wear=(0, .10)), piece('town', clip(houses(VILLAGE), .992), *BOX, .0070, 15000, n, soft=.003, detail=1.5, wear=(0, .10)), carry(mon('hide'), FACE, n, faces=12000, clip=.985, cut=facecut, detail=1.4), piece('tail', clip(tail, .984), *BOX, .0088, 15000, n, soft=.004, detail=1.1, wear=(0, .10)), carry(mon('key'), KEYM, n, faces=5000, clip=.990, detail=1.2), piece('claws', clip(claws, .990), *BOX, .0080, 7000, n, soft=.005, detail=1.1, wear=(0, .10))], 98000)

# ---- open
UP = 1.10; TOWN = Move(np.array([0, 1.92, -.02]), np.eye(3), (0, .985, -.10), rot((1, 0, 0), -.08), 1.0)
def towncut(p): q = TOWN.back(p); return np.maximum(.55 - q[:, 1], np.where(q[:, 1] < 1.5, -1.08 - q[:, 2], -1))
def back(p):
    """The round body: tiles on the back and sides, hide in front and below."""
    v, u, r = roll(p); s = shell(p, .858); ap = np.maximum(p[:, 2] * .8 - .42 - .25 * p[:, 1], -.62 - p[:, 1]); bare = ap > -.02; hd = r - .862; s.d = np.where(bare, 9., s.d)
    return [s, Shape(hd, lambda k: lerp(hide(p[k], HIDE, .050), TAN, .8 * step(.1, -.4, p[k, 1])), lambda k: .7 * creases(p[k], .05), SKIN)]
HEAD = Move((0, 1.12, 1.16), np.eye(3), (0, .16, .74), rot((1, 0, 0), .10), 1.10)
def headcut(p): q = HEAD.back(p); return np.maximum(1.02 - q[:, 2], .74 - q[:, 1] - .3 * (q[:, 2] - 1.02))
LG = {1: [(.40, -.42, .02), (.64, -.60, .26), (.56, -.88, .02), (.56, -UP + .09, .10)], -1: [(-.40, -.42, .02), (-.64, -.58, .10), (-.56, -.88, -.12), (-.56, -UP + .09, -.04)]}
def hind(s):
    L = LG[s]
    def shapes(p):
        m = p * [s, 1, 1]; Q = np.array(L) * [s, 1, 1]; d = limb(m, Q[:3], (.30, .215, .130), 8)[0]; d = melt(d, limb(m, Q[2:], (.130, .115), 4)[0], .04); f = np.array([Q[3][0], -UP, Q[3][2]]); d = np.maximum(melt(d, ellipsoid(m - f, (0, .068, .06), (.145, .088, .195)), .05), -(m[:, 1] + UP)); c = np.full(len(p), 9.)
        for x in (-.088, .0, .088): c = np.minimum(c, limb(m - f, [(x, .078, .185), (x * 1.25, .083, .28), (x * 1.35, .030, .345)], (.052, .048, .029), 6)[0])
        return [Shape(d, lambda k: hide(p[k], HIDE, .050), lambda k: .7 * creases(p[k], .05), SKIN), Shape(np.maximum(c, -(m[:, 1] + UP)), lambda k: ramp(np.clip(.45 + .4 * bumps(p[k], 9), 0, 1), CLAW * .55, CLAW, CLAW * 1.7), None, (0, .42))]
    return shapes
KEYO = Move((G.KEY[0] + G.KEY[1]) / 2, np.eye(3), (0, -.36, 1.10), np.eye(3), .92)
def arm(s):
    h = KEYO.on(G.KEY[0][None] + (unit(G.KEY[1] - G.KEY[0]) * ((.33 * s - .62) / unit(G.KEY[1] - G.KEY[0])[0]))[None])[0]; ax = KEYO.on(G.KEY[1][None])[0] - KEYO.on(G.KEY[0][None])[0]; ax = unit(ax)
    def shapes(p):
        d = limb(p, [(.60 * s, -.06, .46), (.72 * s, -.34, .74), h + [.04 * s, .055, -.12], h + [0, .05, -.05]], (.150, .115, .090, .075), 8)[0]; c = np.full(len(p), 9.)
        for i in (-1, 0, 1): c = np.minimum(c, limb(p, [h + ax * .070 * i + [0, .095, -.05], h + ax * .078 * i + [0, .090, .010], h + ax * .078 * i + [0, .050, .090], h + ax * .078 * i + [0, -.050, .083], h + ax * .078 * i + [0, -.095, .022]], (.052, .048, .042, .033, .022), 6)[0])
        return [Shape(d, lambda k: hide(p[k], HIDE, .045), lambda k: .7 * creases(p[k], .05), SKIN), Shape(c, lambda k: ramp(np.clip(.45 + .4 * bumps(p[k], 9), 0, 1), CLAW * .55, CLAW, CLAW * 1.7), None, (0, .42))]
    return shapes
TS = [(0, -.10, -.62), (0, -.34, -.98), (0, -.66, -1.36), (.05, -.90, -1.74), (.16, -.98, -2.06)]; TO_ = Tube(TS, (.44, .36, .27, .175, .085), [(0, 1, -.5)] * 5, 12)
def tailopen(p):
    d, t, a, v = TO_.at(p); who, y, x, e = scales(a / (2 * np.pi) * 9, -v / .72, .6); hump = np.sqrt(np.clip(1 - x**2, 0, 1)); d = d - (.008 + .036 * y + .016 * hump) * step(0, .10, e) * np.interp(t, [0, 1], [1, .45]); return [Shape(np.maximum(d, -(p[:, 1] + UP)), tilepaint(p, who, y, x, e), lambda k: 1 - step(0, .12, e[k]), TILE)]
def open_parts():
    S = [piece('back', back, (-1.0,) * 3, (1.0,) * 3, .0094, 30000, 'body', soft=.004, detail=1., wear=(0, .10)), carry(mon('town'), TOWN, 'town', faces=30000, cut=towncut, detail=1.3), carry(mon('hide'), HEAD, 'head', faces=15000, cut=headcut, detail=1.3), piece('tail', tailopen, (-.7, -1.12, -2.3), (.7, .5, -.2), .0098, 15000, 'tail', soft=.004, detail=1., wear=(0, .10)), carry(mon('key'), KEYO, 'arm_l', faces=6000, detail=1.1)]
    for s, e in ((1, 'l'), (-1, 'r')): S += [piece('leg_' + e, hind(s), (min(.95 * s, .1 * s), -UP - .02, -.55), (max(.95 * s, .1 * s), -.05, .60), .0096, 9000, 'leg_' + e, soft=.005, detail=1., wear=(0, .10)), piece('arm_' + e, arm(s), (min(.95 * s, .05 * s), -.70, .25), (max(.95 * s, .05 * s), .20, 1.35), .0082, 7000, 'arm_' + e, soft=.005, detail=1.1, wear=(0, .10))]
    return thin(S, 145000)
MOVES = dict(town=dict(at=(0, .80, -.05), fold=(0, .10, -.05)), head=dict(at=(0, .16, .60), fold=(0, .10, .20)), tail=dict(at=TS[0], fold=(0, -.05, -.10), turn=(1, .8)))
for s, e in ((1, 'l'), (-1, 'r')): MOVES['leg_' + e] = dict(at=LG[s][0], fold=np.array(LG[s][0]) * [.4, .3, 1]); MOVES['arm_' + e] = dict(at=(.60 * s, -.06, .46), fold=(.22 * s, .02, .10))
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.0, rough=.5)
