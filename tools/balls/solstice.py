"""
Solstice Chamerune's ball, the game's own design. Closed: the great calendar stone of the temple, drawn round into a ball. In front shines
the sunstone, with the keeper's tail curled once about it; from it go out the rings of the year, beads, signs and steps, cut in the grey
stone with the light standing in every cut; moss lies in the joints, vines hang over the top, and above the sun the keeper looks out
with its three horns laid back. Open: it stands on the ground with the three gates raised on its back and holds the sunstone up in its tail.
What is the same on the monster (tools/monsters/solstice.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
B = load(os.path.join(HERE, 'yelvorn.py'), 'wrapkit')
O = load(os.path.join(HERE, 'chamerune.py'), 'lizardball'); C = O.C
M = load(os.path.join(HERE, '..', 'monsters', 'solstice.py'), 'solstice')
import beast
carry, piece, thin, at, ab, off, clip, Wrap, BOX = (getattr(B, k) for k in ('carry', 'piece', 'thin', 'at', 'ab', 'off', 'clip', 'Wrap', 'BOX'))
LEAF, LIME, TEAL, ORNG, DEEP, CREAM, ROCK, MOSS, SIGN, VINE, SKIN, STONE, SUN, AMBER = (getattr(M, k) for k in ('LEAF', 'LIME', 'TEAL', 'ORNG', 'DEEP', 'CREAM', 'ROCK', 'MOSS', 'SIGN', 'VINE', 'SKIN', 'STONE', 'SUN', 'AMBER')); TERRA = np.array([168, 70, 44.]); BLUE = np.array([46, 128, 134.])
A = {}
def mon(name):
    if not A: P = M.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
# ---- the calendar stone: everything is measured round the sun in front
SUNAT = unit(np.array([0, -.30, .954])); SX = np.array([1., 0, 0]); SY = np.cross(SUNAT, SX); RINGS = ((.60, .74, 0, 36), (.765, 1.03, 1, 14), (1.055, 1.20, 2, 30), (1.225, 1.56, 1, 18), (1.585, 1.76, 0, 52), (1.79, 2.12, 3, 16), (2.145, 2.30, 2, 18), (2.325, 2.62, 1, 8), (2.645, 2.90, 0, 12))
def polar(p): n = unit(p); return np.arccos(np.clip(n @ SUNAT, -1, 1)), np.arctan2(n @ SX, n @ SY)
def calendar(R, sink=None):
    def shapes(p):
        r = np.linalg.norm(p, axis=1); w, a = polar(p); sw = np.sin(w); chip = .016 * bumps(p, 7) + .008 * speck(p, 16); H = np.zeros(len(p)); G = np.full(len(p), 9.); K = np.full(len(p), -1); J = np.full(len(p), 9.); I_ = np.zeros(len(p), int)
        for i, (lo, hi, kind, n) in enumerate(RINGS):
            on = (w > lo - .012) & (w <= hi + .018); f = a / (2 * np.pi) * n + .5 * (i % 2); c = np.round(f); x = (f - c) * 2 * np.pi / n * sw; y = w - (lo + hi) / 2; hh = (hi - lo) / 2; ww = np.pi / n * sw; e = np.minimum(hh - np.abs(y), ww - np.abs(x) if kind in (1, 3) else 9); id_ = (c.astype(int) % n) + i * 97
            if kind == 0: b = np.hypot(x, y) - np.minimum(hh * .66, ww * .78); h = -.022 + .052 * np.sqrt(np.clip(-b / .05, 0, 1)); g = np.full(len(p), 9.)
            elif kind == 1: s = np.minimum(hh, ww) * .70; g = np.full(len(p), 9.); k = np.flatnonzero(on & (r > R - .12)); 
            elif kind == 2: st = np.abs(y) / hh + np.abs(((f * 1.) % 1) - .5) * 2; g = np.abs(np.maximum(np.abs(np.round((1 - np.abs(x) / ww) * 3) / 3 * hh * 1.5 - hh * .75 - y), 0)); h = np.where(y < np.floor((1 - np.abs(x) / np.maximum(ww, 1e-6)) * 3.999) / 3 * hh * 1.6 - hh * .8, .014, -.010); g = np.full(len(p), 9.)
            else: u = np.hypot(x * 1.05, y) - np.minimum(hh, ww) * .78; v = np.hypot(x - ww * .0, y) ; h = .010 + .030 * np.sqrt(np.clip(-u / .09, 0, 1)); sp = np.abs(((v / .052 - np.arctan2(x, y) / (2 * np.pi) * np.where(c % 2 == 0, 1, -1)) % 1) - .5) * .052; g = np.where((u < -.02) & (v > .018), sp, 9.)
            if kind == 1:
                for q in np.unique(id_[k]): m = k[id_[k] == q]; g[m] = C.wind(x[m] / s[m], y[m] / s[m], int(q)) * s[m]
                h = .012 + .012 * rnd(id_, 3)
            H, G, K, I_ = np.where(on, h, H), np.where(on, g, G), np.where(on, kind, K), np.where(on, id_, I_); J = np.where(on, np.minimum(e, J), J)
        edge = np.min([np.abs(w - v) for lo, hi, *_ in RINGS for v in (lo - .0125, hi + .0125)], 0); rim = K < 0; H = np.where(rim, .020, H); H = np.where(w < .60, -.05, H); gap = np.where((K == 1) | (K == 3), np.minimum(J, edge), edge); H = H - .030 * step(.016, .004, gap); R_ = R - (0 if sink is None else sink(unit(p))); cut = step(.0165, .0095, G); d = (r - R_ - H + .034 * cut + chip * .5) * .8
        def paint(k):
            c = ROCK * (.90 + .20 * bumps(p[k], 4) + .14 * speck(p[k], 19) + .16 * (rnd(I_[k], 5) - .5))[:, None]; c = lerp(c, np.array([184, 166, 122.]), .6 * step(.2, .9, rnd(I_[k], 6) + .3 * bumps(p[k], 3.1))); old = step(.55, -.25, bumps(p[k], 5.5) + .5 * speck(p[k], 21)); c = lerp(c, TERRA, .62 * old * (K[k] == 2) * (H[k] > 0)); c = lerp(c, BLUE, .55 * old * (K[k] == 0) * (H[k] > 0)); c = lerp(c, MOSS * (.85 + .4 * speck(p[k], 34))[:, None], .9 * step(.20, .62, bumps(p[k], 5) + .45 * speck(p[k], 13) + .40 * step(.040, .010, gap[k]) + .22 * p[k, 1])); li = cut[k] * (1 - .35 * step(.2, .7, bumps(p[k], 4.3))); return lerp(c, SUN * [1, 1.03, 1.1], li), 1.0 * li + .20 * step(.045, .015, G[k]) * (1 - li)
        return [Shape(d, paint, lambda k: np.maximum(.5 * np.clip(-speck(p[k], 26), 0, 1), .75 * step(.014, .004, gap[k])), STONE)]
    return shapes
def sunstone(p):
    w, a = polar(p); r = np.linalg.norm(p, axis=1); x = w; ray = np.abs(((a * 12 / (2 * np.pi)) % 1) - .5) * 2; gr = np.minimum(np.abs(x - .185), np.where((x > .205) & (x < .325), np.abs(ray - .5) * .07 + .002, 9)); eye = np.abs(x - .070); gr = np.minimum(gr, eye); d = np.maximum(r - .928 - .030 * np.clip(1 - (x / .18)**2, 0, 1) + .012 * step(.013, .004, gr), (x - .355) * .9) - .004
    return [Shape(d, lambda k: (lerp(ramp(np.clip(x[k] / .36 + .12 * bumps(p[k], 7), 0, 1), (255, 250, 214), SUN, AMBER, AMBER * .8), np.array([150, 82, 24.]), .7 * step(.013, .004, gr[k])), np.clip(1.15 - 2.0 * x[k], .35, 1.1)), None, (0, .25))]

# ---- closed
def rnd_(w, a, R): return (SUNAT * np.cos(w) + (SX * np.sin(a) + SY * np.cos(a)) * np.sin(w)) * R
TA = np.linspace(-.62, 2 * np.pi - .95, 40); TW = np.interp(np.linspace(0, 1, 40), [0, .1, .85, 1], [.50, .46, .455, .47]); CP = [rnd_(w, a, R) for w, a, R in zip(TW, TA, np.interp(np.linspace(0, 1, 40), [0, .15, 1], [.84, .895, .915]))]; CR = [float(v) for v in np.linspace(.108, .046, 40)]; CT = Tube(CP, CR, [unit(q) for q in CP], 6)
def coil(p): d, t, a, v = CT.at(p); return [O.coat(d * .9, p, np.sin(t * 46 + bumps(p, 5)), np.clip(.80 - .30 * np.abs(a) / 1.6 + .12 * bumps(p, 3.5), 0, 1), .8)]
FACEAT = .50
def under(n): e = n - at(0, FACEAT); return .10 * step(1.10, .88, np.hypot(e[:, 0] / .42, (n - at(0, FACEAT)) @ unit(np.array([0, .89, -.45])) / .36)) * (n[:, 2] > -.2)
LAY = Wrap((0, 0, 0), np.eye(3), at(0, FACEAT), (0, 1, 0), .86, 1.); EYEAT = np.array([.262, .030, .040])
def face(p):
    """The chameleon looking out of the stone under its horns: made for the ball, for laid flat its own head is all side and no front."""
    q = LAY.back(p); m = fold(q); x, y, z = m.T; d = melt(ellipsoid(m, (0, .02, -.02), (.345, .285, .115)), ellipsoid(m, (0, -.095, .040), (.205, .150, .078)), .07); d = melt(d, ellipsoid(m, (0, -.205, .0), (.170, .075, .085)), .05)
    for L, R in (([(.045, -.02, .100), (.125, .115, .085), (.235, .245, .060), (.300, .330, .030)], (.022, .030, .036, .034)), ([(0, .03, .085), (0, .17, .090), (0, .34, .060)], (.016, .030, .030))): d = melt(d, limb(m, [np.array(o) for o in L], R, 6)[0], .035)
    left = q[:, 0] > 0; T = []
    for look in ((.16, .30, 1.), (.34, -.22, 1.)):
        N_ = frame((0, 0, 0), unit(np.array(look)), (0, 1, 0))[1]; e = (m - EYEAT) @ N_; r = np.hypot(e[:, 0], e[:, 1]); l = np.linalg.norm(e, axis=1); ring = np.arctan2(r, e[:, 2]); dome = l - .112 - .0055 * np.cos(ring * 24) * step(.35, .5, ring); dome = -melt(-dome, np.maximum(r - .047, .070 - e[:, 2]), .009); T.append((dome, np.linalg.norm(e - [0, 0, .066], axis=1) - .050, e, ring))
    tu, bead, e, ring = [np.where(left if i.ndim == 1 else left[:, None], i, j) for i, j in zip(*T)]
    d = melt(d, tu, .022); mo = y + .168 - 1.15 * x * x - 2.2 * np.maximum(x - .17, 0)**1.5; line = np.maximum(np.abs(mo) - .0065, x - .262); d = -melt(-d, line, .010); d = -melt(-d, np.linalg.norm((m - [.052, -.045, .118]) * [1, 1, .6], axis=1) - .015, .008); knob = np.min([np.linalg.norm(m - np.array(o), axis=1) - w for o, w in (((.105, .085, .112), .017), ((.160, .155, .100), .019), ((.215, .222, .088), .018), ((0, .10, .112), .016), ((0, .17, .120), .018), ((0, .245, .108), .017))], 0); d = melt(d, knob, .008)
    S = O.coat(d * .95, p, np.sin(x * 15 + y * 6 + 1.1 * bumps(p, 4)) - .25, np.clip(.45 + 1.1 * y + .15 * bumps(p, 4), 0, 1), .7); base = S.col; eyed = tu < .012
    def paint(k):
        c = base(k); c = lerp(c, CREAM * (.92 + .12 * speck(p[k], 12))[:, None], .80 * step(.0, -.02, mo[k])); rc = ramp(.5 + .5 * np.cos(ring[k] * 12), TEAL, LIME, ORNG); c = np.where(eyed[k][:, None], lerp(rc, DEEP * .5, step(.52, .42, ring[k])), c); c = lerp(c, ORNG * 1.05, step(.006, -.002, knob[k])); return lerp(c, DEEP * .45, step(.010, .004, np.maximum(np.abs(mo[k]), x[k] - .262)))
    iris_ = lambda k: (lerp(ramp(np.clip(np.hypot(e[k, 0], e[k, 1]) / .043, 0, 1), (12, 16, 12), (14, 18, 12), (255, 214, 90), (232, 142, 36), (110, 60, 20)), (255, 255, 250), step(.012, .008, np.hypot(e[k, 0] + .012, e[k, 1] - .015))), .30 * step(.015, .022, np.hypot(e[k, 0], e[k, 1])))
    return [Shape(S.d, paint, lambda k: np.maximum(.45 * step(.010, .003, np.abs(line[k])), .5 * eyed[k] * step(.44, .36, ring[k])), SKIN), Shape(bead, iris_, None, (0, .04))]
def horns(p):
    """The three horns, laid back along the stone."""
    m = fold(p); L = [[at(.38, .76, .90), at(.47, .99, .955), at(.58, 1.21, .965), at(.75, 1.42, .950)], [at(0, .84, .93), at(0, 1.03, .975), at(0, 1.25, .970), at(0, 1.48, .950)]]; D = [limb(m, L[0], (.092, .078, .062, .044), 8), limb(p, L[1], (.072, .064, .052, .038), 8)]; f = D[0][0] < D[1][0]; d, t = np.where(f, D[0][0], D[1][0]), np.where(f, D[0][1], D[1][1]); s = t * 6.2; e = np.abs((s % 1) - .5) * .12; d = d + .012 * step(.014, .006, e) * (t > .10) * (t < .93) + .006 * bumps(p, 9); g = np.where((t > .10) & (t < .93), e, 9.); return [Shape(d * .95, M.rocky(p, g, t), lambda k: .5 * np.clip(-speck(p[k], 26), 0, 1), STONE)]
def vines():
    g = np.random.default_rng(31); V = [curve([ab(a, b, .962) for a, b in A_], 12) for A_ in ([(.52, .62), (.95, .78), (1.30, .55), (1.62, .72), (2.10, .48), (2.7, .66)], [(-.52, .66), (-.90, .52), (-1.22, .78), (-1.75, .60), (-2.3, .80), (-2.75, .58)], [(1.30, .55), (1.24, .20), (1.36, -.14), (1.28, -.44)], [(-1.22, .78), (-1.34, .30), (-1.20, .0), (-1.32, -.30), (-1.22, -.62)], [(2.10, .48), (2.02, .05), (2.16, -.30)], [(-2.3, .80), (-2.2, .30), (-2.36, -.10), (-2.24, -.44)])]; R, W, U, L, H = [], [], [], [], []
    for c in V:
        T = unit(np.gradient(c, axis=0))
        for i in range(3, len(c) - 1, 5): o = unit(c[i]); R.append(c[i]); W.append(unit(T[i] * g.choice([-1, 1]) * .7 + np.cross(o, T[i]) * g.choice([-1, 1]) * .9)); U.append(o); L.append(g.uniform(.10, .16)); H.append(g.uniform(.034, .050))
    return V, leaves(np.array(R), np.array(W), np.array(U), np.array(L), np.array(H), lift=.05, droop=.10, seed=4, thick=.006)
VI, LV = vines()
def creep(V, K):
    def shapes(p): d = np.min([chain(p, c, np.linspace(.019, .010, len(c)))[0] for c in V], 0); return [leafy(K, p, (LEAF * .7, LEAF, LIME * .95, LIME * 1.1), CREAM, ORNG, .12), Shape(d, lambda k: ramp(np.clip(.5 + .5 * speck(p[k], 14), 0, 1), VINE * .6, VINE, VINE * 1.4), None, (0, .7))]
    return shapes
def closed_parts():
    n = 'all'; return thin([piece('calendar', clip(calendar(.902, under), .970), *BOX, .0080, 40000, n, soft=.003, detail=1.4, wear=(0, .10)), piece('sunstone', clip(sunstone, .985), (-.5, -.8, .5), (.5, .2, 1.02), .0070, 4000, n, soft=.003, detail=1.2, wear=(0, .05)), piece('coil', clip(coil, .990), *BOX, .0084, 9000, n, soft=.004, detail=1.1, wear=(0, .08)), piece('face', clip(face, .992), (-.62, .0, .25), (.62, .98, 1.02), .0066, 17000, n, detail=1.45, wear=(0, .06)), piece('horns', clip(horns, .992), *BOX, .0080, 7000, n, soft=.004, detail=1.1, wear=(0, .08)), piece('vines', clip(creep(VI, LV), .992), *BOX, .0078, 14000, n, detail=.95, wear=(0, .08))], 98000)

# ---- open
SC = .84; UP = 1.20; HC = O.C.HO; HEAD = Move((0, 1.72, 1.10), np.eye(3), (0, .22, .66), rot((1, 0, 0), .04), 1.12); HZ = Move(M.HO + M.UPW, np.eye(3), HEAD.on(np.array([HC]))[0], rot((1, 0, 0), .04), 1.12)
def body(p):
    r = np.linalg.norm(p, axis=1); return [O.coat(r - .862, p, np.sin(p[:, 2] * 8.2 + 1.1 * bumps(p, 2.4) + p[:, 1] * 2.2), np.clip((p[:, 1] + .45) / .9 + .12 * bumps(p, 3.5), 0, 1))]
def gates():
    """The three gates standing on the ball, one behind the other, the middle one highest."""
    L = []
    for i, (z, w, h) in enumerate(((.40, .30, .46), (.02, .36, .72), (-.38, .30, .50))):
        up = unit(np.array([0, 1., z * .55])); f = unit(np.array([0, -up[2], up[1]])); M_ = np.stack([np.cross(up, f), up, f], 1); tops = []
        for s in (1, -1): y = np.sqrt(max(.87**2 - w * w - z * z, .04)); base = np.array([s * w, y - .10, z]); lean = unit(up + M_[:, 0] * -.06 * s); m = np.stack([np.cross(lean, f), lean, f], 1); L.append(((lambda b, m: lambda p: (p - b) @ m)(base, m), .084, .080, h + .10, (i * 2 + (s > 0)) % 6, False)); tops.append(base + lean * h)
        mid = (tops[0] + tops[1]) / 2; x = unit(tops[0] - tops[1]); u = unit(np.cross(f, x)); ln = np.linalg.norm(tops[0] - tops[1]) + .32; m = np.stack([u, x, np.cross(u, x)], 1); L.append(((lambda b, m: lambda p: (p - b) @ m)(mid - x * ln / 2 + u * .16, m), .084, .108, ln, (i * 2 + 3) % 6, True))
    return L
GT = gates()
def temple(p): b, C_, H, W = M.blocks(p, GT); return [Shape(b, M.rocky(p, C_, H), lambda k: .5 * np.clip(-speck(p[k], 26), 0, 1), STONE)]
LGS = {(s, e): Move((.18 * s, 1.56 + M.G, .78) if e == 'f' else (.18 * s, 1.48 + M.G, -.62), np.eye(3), (.36 * s, .28, .40 if e == 'f' else -.36), np.eye(3), .76) for s in (1, -1) for e in 'fb'}
def legcut(s, e):
    m = LGS[s, e]
    def cut(p): q = m.back(p) - M.UPW; d, toe, w, u = M.legs(fold(q)); return np.maximum(np.maximum(np.minimum(d, toe) - .012, -s * q[:, 0]), (.3 - q[:, 2]) if e == 'f' else (q[:, 2] - .3))
    return cut
TAIL = Move(np.array(M.SP[4]) + M.UPW, np.eye(3), (0, .16, -.74), np.eye(3), .74)
def tailcut(p): q = TAIL.back(p) - M.UPW; return np.maximum(M.T.at(q)[0] - .035, q[:, 2] + .84)
def opengrowth():
    V, K = O.VO, O.LO; return V, K
def open_parts():
    S = [piece('body', body, (-.95,) * 3, (.95,) * 3, .0098, 19000, 'body', detail=1.1, wear=(0, .08)), piece('temple', temple, (-.8, .2, -1.1), (.8, 2.1, 1.1), .0090, 20000, 'gates', soft=.004, detail=1.1, wear=(0, .10)), carry(O.mon('hide'), HEAD, 'head', faces=21000, cut=O.headcut, detail=1.3), carry(mon('horns'), HZ, 'head', faces=8000, detail=1.1), carry(mon('hide'), TAIL, 'tail', 'tail', faces=17000, cut=tailcut, detail=1.1), carry(mon('sunstone'), TAIL, 'tail', faces=4000, detail=1.1), piece('vines', creep(O.VO, O.LO), (-1.1,) * 3, (1.1,) * 3, .0080, 12000, 'body', detail=1., wear=(0, .08))]
    for (s, e), m in LGS.items(): S.append(carry(mon('hide'), m, 'leg_' + e + 'lr'[s < 0], 'leg_' + e + 'lr'[s < 0], faces=8500, cut=legcut(s, e), detail=1.1))
    return thin(S, 156000)
MOVES = dict(gates=dict(at=(0, .8, 0), fold=(0, -.55, 0)), head=dict(at=(0, .22, .60), fold=(0, .06, .22)), tail=dict(at=(0, .16, -.74), fold=(0, .05, -.10)))
for (s, e), m in LGS.items(): MOVES['leg_' + e + 'lr'[s < 0]] = dict(at=m.b, fold=m.b * [.4, 1, .4])
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.0, rough=.55)
