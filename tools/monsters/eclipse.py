"""
Eclipse Fenrakar, Fenrakar evolved: the wolf that ran after the sun until it had it. It stands on a broken block of the floor where it
was chained, head thrown up, the black sun held between its jaws' height and its back in the curve of its great tail: a dark disc
with the fire of the corona standing out all round. Where the chains ran, the light runs now, down neck and legs in burning lines.
"""
from creature import *
N = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fenrakar.py'), 'sunchaser'); P0 = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'fenrakar.py'), 'bound')
NIGHT, DUSK, MIST, SILV, STAR, AURA, IRON, RUST, INK, GOLDY, FUR, METAL = (getattr(N, k) for k in ('NIGHT', 'DUSK', 'MIST', 'SILV', 'STAR', 'AURA', 'IRON', 'RUST', 'INK', 'GOLDY', 'FUR', 'METAL')); FIRE, EMB, ROCK = np.array([255, 196, 92.]), np.array([236, 104, 40.]), np.array([84, 80, 98.])
P0.EYE = ((255, 255, 240), (255, 232, 150), (255, 176, 60), (176, 62, 14))             # it looked into the sun too long
A = {}
def mon(name):
    if not A: L = P0.parts(); fitted(L); A.update({q.name: q for q in L})
    return A[name]
# ---- standing high in front, both forepaws up on the stone
RY = .58                                                              # the top of the stone under its forepaws
N.SP = [(0, 2.16, .70), (0, 2.02, .36), (0, 1.74, -.10), (0, 1.56, -.54), (0, 1.44, -.90)]; N.T = Tube(N.SP, (.290, .400, .325, .290, .205), [(0, 1, -.2)] * 5, 10)
N.LEGS = LEGS = {'fl': [(.23, 1.90, .46), (.30, 1.46, .36), (.28, 1.06, .56), (.28, RY + .10, .62)], 'fr': [(-.23, 1.90, .46), (-.30, 1.56, .66), (-.28, 1.18, .92), (-.27, RY + .10, 1.06)], 'bl': [(.20, 1.30, -.70), (.32, .92, -.42), (.30, .54, -.90), (.30, .10, -.80)], 'br': [(-.20, 1.30, -.70), (-.33, .88, -.72), (-.31, .52, -1.28), (-.30, .10, -1.24)]}
N.NK = NK = [(0, 2.10, .46), (0, 2.46, .68), (0, 2.74, .80)]; DH = np.array([0, .68, -.20])
N.TAIL = TAIL = [(0, 1.46, -.96), (0, 1.36, -1.36), (.06, 1.56, -1.84), (.16, 2.10, -2.20), (.24, 2.74, -2.20), (.24, 3.26, -1.90), (.16, 3.60, -1.46)]; TRR = (.085, .085, .080, .074, .064, .050, .036)
def legs(p):
    d = np.full(len(p), 9.); W = np.zeros(len(p), int); cl = d.copy()
    for i, (n, L) in enumerate(LEGS.items()):
        up = np.array([0, L[3][1] - .10, 0]); e = limb(p, L, (.225, .138, .090, .084) if n[0] == 'f' else (.255, .180, .082, .084), 9)[0]; f, c = paws(p - up, np.array(L[3]) * [1, 0, 1] + [0, 0, .045], .118, .078, .195, 4, .12, .026); e = melt(e, f, .035); w = np.minimum(e, c) < np.minimum(d, cl); W = np.where(w, i, W); d, cl = np.minimum(d, e), np.minimum(cl, c)
    return d, cl, W
N.legs = legs
def trunk(p):
    m = fold(p); d = N.T.at(p)[0]; d = melt(d, ellipsoid(m, (.20, 1.92, .40), (.19, .34, .28)), .08); d = melt(d, ellipsoid(m, (.18, 1.26, -.70), (.20, .32, .34)), .08); return melt(d, limb(p, NK, (.365, .285, .225), 6)[0], .10)
N.trunk = trunk; N.flesh = lambda p: melt(melt(trunk(p), legs(p)[0], .08), limb(p, TAIL, TRR, 12)[0], .06)
def lie(p):
    y, z = p[:, 1], p[:, 2]; b = step(1.5, 1.1, y); f = np.stack([p[:, 0] * .3, -.62 - .5 * b, -1. * (1 - .7 * b)], 1); return unit(f)
N.lie = lie; N.HERS = (*N.sky(), None); N.HERS = (*N.HERS[:3], cKDTree(N.HERS[0]))
# ---- the burning lines, where the chains lay
def wound():
    L = []
    for s in (1, -1):
        q = np.array([[.05 * s, 2.72, 1.3], [.30 * s, 2.40, 1.2], [.55 * s, 2.02, .70], [.60 * s, 1.72, .10], [.55 * s, 1.52, -.40], [.50 * s, 1.22, -.72], [.55 * s, .90, -.60]]); L.append(onto(N.flesh, curve(q, 8))[0]); q = np.array([[.55 * s, 2.02, .60], [.62 * s, 1.66, .44], [.62 * s, 1.32, .50], [.60 * s, 1.0, .70]]); L.append(onto(N.flesh, curve(q, 8))[0])
    return L
BURN = wound()
def burn(p): return np.min([chain(p, c, np.full(len(c), .0))[0] for c in BURN], 0) + .010 * bumps(p, 9)
def shade(p, f, k):
    c, g = SH(p, f, k); b = burn(p[k]); hot = step(.030, .008, b); gl = np.exp(-(np.maximum(b, 0) / .070)**2); h = hair(p[k], f[k]); c = lerp(c, EMB * (.55 + .5 * h)[:, None], .55 * gl); c = lerp(c, FIRE * 1.02, hot); return c, np.maximum(g, 1.0 * hot + .30 * gl)
SH, N.shade = N.shade, shade
# ---- the black sun
SC = np.array([.10, 3.02, -1.24]); SN = unit(np.array([.10, .10, 1.])); sin_, SM = frame(SC, SN); SRD = .50
def crown():
    """The corona: tongues of light, long at four sides and short between, each drawn out and bent a little as it goes."""
    g = np.random.default_rng(21); C, S, H = [], [], []; n = 46; t = np.linspace(0, 1, 16)
    for i in range(n): a = i / n * 2 * np.pi + g.normal(0, .03); L = (.17 + .20 * g.uniform()**2 + .16 * (np.cos(a * 3 + .6) > .55)) * (1 if i % 2 else .72); tw = g.uniform(-.5, .5); b = a + tw * t**1.6 * L; r = SRD - .05 + L * 1.25 * t; z = (.018 if i % 2 else -.018) + .05 * np.sin(t * 5 + i) * t; C.append(SC + SM[:, 0] * (np.sin(b) * r)[:, None] + SM[:, 1] * (np.cos(b) * r)[:, None] + SM[:, 2] * z[:, None]); S.append(SM[:, 0] * np.cos(b)[:, None] - SM[:, 1] * np.sin(b)[:, None]); H.append((.050 + .026 * g.uniform()) * np.clip(1.06 - t**1.25, .14, 1))
    return Strips(np.array(C), np.array(S), np.array(H), .0105)
CR = crown()
def sun(p):
    q = sin_(p); r = np.linalg.norm(q, axis=1); d = np.linalg.norm(q * [1, 1, 1.55], axis=1) - SRD; d = np.where(r > .9, r - SRD, d) * .8; e, t, v, i = CR.at(p, 9); rim = np.hypot(np.hypot(q[:, 0], q[:, 1]) - SRD - .004, q[:, 2]) - .026; a = np.arctan2(q[:, 0], q[:, 1]); bead = np.linalg.norm(q - np.array([.36, .36, .05]), axis=1) - .062; cr, ci = grain(.13, 5).near(q); pit = np.clip(1 - (cr / (.030 + .03 * rnd(ci, 1)))**2, 0, 1); d = d + .014 * pit * (rnd(ci, 2) > .4)
    def dark(k): R = np.hypot(q[k, 0], q[k, 1]) / SRD; c = ramp(np.clip(.4 + .4 * bumps(q[k], 4) + .2 * speck(q[k], 14), 0, 1), INK * .8, NIGHT * 1.3, DUSK * .9); ed = step(.86, 1.0, R); return lerp(c, EMB * .9, .75 * ed), .55 * ed
    def flame(k): u = t[k] + .25 * np.abs(v[k]); return ramp(np.clip(u, 0, 1), (255, 250, 226), (255, 226, 150), FIRE, EMB, (170, 60, 90)), 1.15 * step(1.05, .25, u) + .25
    return [Shape(d, dark, lambda k: .5 * step(.1, .5, pit[k]) * (rnd(ci[k], 2) > .4), (0, .7)), Shape(np.minimum(rim, bead), lambda k: (np.tile([255, 248, 224.], (len(k), 1)), np.full(len(k), 1.25)), None, (0, .4)), Shape(e, flame, None, (0, .5))]
# ---- the floor it broke loose from, a ring of its chain still let into it
def block(p):
    x, y, z = p.T; n = 1.02 + .10 * np.sin(np.arctan2(x, z - .75) * 3 + .8) + .05 * bumps(p * [1, 0, 1], 3); r = np.maximum(np.abs(x) / .74, np.abs(z - .78) / .70); base = np.maximum((np.maximum(np.hypot(x / .80, (z - .78) / .72) * .72, r * .62) - .66 * n + .10 * np.clip(y / RY, 0, 1)) * .72, y - RY - .004 - .016 * bumps(p, 2.2)); return np.maximum(base, -y)
_d = unit(np.array([.60, 0, .80])); _t = np.linspace(.2, 1.3, 400); _q = np.array([0, .30, .78]) + _t[:, None] * _d; STAPLE = _q[np.flatnonzero(block(_q) < 0)[-1]]
def slab(p):
    x, y, z = p.T; w = grain(.62, 8); base = block(p); e, i = w.at(p * [1, .8, 1]); crack = step(.030, .006, e) * step(-.02, -.08, y - RY - .02 * 0 + .0) ; d = base + .030 * step(.045, .0, e) + .012 * bumps(p, 6) + .006 * speck(p, 15); rn = p - STAPLE; f = _d; a, b, c_ = rn @ f, rn[:, 1], rn @ np.cross(f, [0, 1., 0]); ring = np.minimum(np.hypot(np.hypot(c_, b + .07) - .085, a - .05) - .020, np.linalg.norm(rn, axis=1) - .060); lk = links(p, hang, .100, .032, .034, .0150)
    def stone(k): c = ROCK * (.82 + .30 * bumps(p[k], 3.4) + .16 * speck(p[k], 18) + .16 * rnd(i[k], 2))[:, None]; c = lerp(c, NIGHT * 1.6, .6 * step(.4, .0, y[k] / RY)); b_ = step(.030, .006, e[k]); return lerp(c, FIRE * [1, .86, .7], .9 * b_), .85 * b_
    return [Shape(d, stone, lambda k: .6 * np.clip(-speck(p[k], 24), 0, 1), (0, .9)), Shape(np.minimum(ring, lk), lambda k: lerp(beaten(p[k], IRON, .03, .4), RUST, .6 * step(.05, .6, bumps(p[k], 7))), lambda k: dents(p[k], .03) * .3, METAL)]
hang = curve([STAPLE + _d * .055 + [0, -.145, 0], STAPLE + _d * .13 + [.02, -.215, .02], STAPLE + [.24, .050 - .30, .20], STAPLE + [.38, .050 - .30, .10], STAPLE + [.46, .050 - .30, -.10]], 10)
# ---- what is left of the irons: the cuffs, split and glowing, and the collar broken open
CO = np.array([0, 2.34, .62]); CU = unit(np.array([0, .88, .48])); cin, CMx = frame(CO, CU, (1, 0, 0))
def irons(p):
    q = cin(p); r = np.hypot(q[:, 0], q[:, 1] * 1.04); h = q[:, 2]; a = np.arctan2(q[:, 0], -q[:, 1]); d = np.maximum(np.abs(r - .415) - .036, np.abs(h) - .098) - .008; d = np.minimum(d, np.hypot(r - .430, np.abs(h) - .098) - .026); k_ = np.round(a / (np.pi / 5)) * np.pi / 5; st = np.sqrt((r * np.sin(a - k_))**2 + h**2 + (r * np.cos(a - k_) - .460)**2) - .044; d = np.minimum(d, st); gap = (.20 - np.abs(a + .035 * np.sin(h * 46))) * .40; d = np.maximum(d, gap); G = np.abs(gap); cu = np.full(len(p), 9.); cg = cu.copy()
    for n, L in LEGS.items(): X, Y = np.array(L[2]), np.array(L[3]); ax = unit(Y - X); o = X + (Y - X) * .50; w = p - o; hh = w @ ax; rr = np.linalg.norm(w - hh[:, None] * ax, axis=1); u = unit(np.cross(ax, [1., 0, 0])); an = np.arctan2(w[:, 0], w @ u); e = np.minimum(np.maximum(np.abs(rr - .112) - .021, np.abs(hh) - .074) - .006, np.hypot(rr - .123, np.abs(hh) - .072) - .018); ck = np.abs(np.sin((an - .9) / 2) * 2 * .112 + .020 * np.sin(hh * 60)) - .012; e = np.maximum(e, -ck); f = e < cu; cu = np.where(f, e, cu); cg = np.where(f, ck, cg)
    both = np.minimum(d, cu); gg = np.where(d < cu, G, cg); rust = step(.10, .62, bumps(p, 5) + .45 * speck(p, 13))
    def iron(k): c = lerp(beaten(p[k], IRON, .040, .4), RUST * (.9 + .3 * speck(p[k], 26))[:, None], .6 * rust[k]); hot = np.exp(-(np.maximum(gg[k], 0) / .035)**2); return lerp(c, FIRE, .85 * hot), .9 * hot
    return [Shape(both, iron, lambda k: dents(p[k], .035) * .4, METAL)]
HM = Move((0, 2.06, 1.02), np.eye(3), (0, 2.74, .80), rot((1, 0, 0), -.16), 1.14)
NAMES = ('leg_fl', 'leg_fr', 'leg_bl', 'leg_br')
BONES = Bones(dict(neck=(None, NK[0], .24), head=('neck', (0, 2.72, .74), .15), jaw=('head', (0, 2.8, 1.1), .0), leg_fl=(None, LEGS['fl'][0], .14), leg_fr=(None, LEGS['fr'][0], .14), leg_bl=(None, LEGS['bl'][0], .32), leg_br=(None, LEGS['br'][0], .32), tail=(None, TAIL[0], .10), tail_tip=('tail', TAIL[2], .12)))
def bend(p):
    lg, cl, W = legs(p); dT = trunk(p); up = (p[:, 1] - 2.38) * .88 + (p[:, 2] - .62) * .48; n = step(-.10, .14, up) * (p[:, 2] > -.3); h = step(.24, .36, up) * n; t = step(-.98, -1.12, p[:, 2]) * (limb(p, TAIL, TRR, 12)[0] < np.minimum(lg, cl)); e = step(1.55, 1.85, p[:, 1]) * t; k = step(-.02, .12, dT - np.minimum(lg, cl)) * (1 - n) * (1 - t); o = {m: k * (W == i) for i, m in enumerate(NAMES)}; o.update(neck=n * (1 - h), head=h, tail=t * (1 - e), tail_tip=e); return o
N.bend = bend
def cuffs(p): n = (p[:, 1] > 1.85) * 1.; W = np.argmin([np.linalg.norm(p - (np.array(L[2]) + np.array(L[3])) / 2, axis=1) for L in LEGS.values()], 0); return dict(neck=n, **{m: (1 - n) * (W == i) for i, m in enumerate(NAMES)})
def parts():
    mane = lambda q: (q[:, 2] > -.10) & (q[:, 1] > 1.86) & ((q[:, 1] - 2.38) * .88 + (q[:, 2] - .62) * .48 < .30); back = lambda q: (np.abs(q[:, 0]) < .17) & (q[:, 1] > 1.55) & (q[:, 2] < 0) & (q[:, 2] > -.98); thigh = lambda q: (q[:, 1] > .84) & (q[:, 1] < 1.30) & (q[:, 2] < -.78) & (q[:, 2] > -1.4); tail = lambda q: (q[:, 2] < -1.16) & (q[:, 1] > 1.2); TC = curve(TAIL, 12); TT_ = unit(np.gradient(TC, axis=0)); tt = cKDTree(TC)
    def along(q, o): return unit(TT_[tt.query(q)[1]] + .46 * o)
    S = (MIST * .8, SILV * .85, SILV)
    return [forge('hide', N.coat, (-.7, 0, -2.5), (.7, 3.1, 1.6), .0116, 42000, bend, detail=1.05, wear=(0, .05)), carry(mon('head'), HM, 'head', faces=19000, detail=1.45), N.shag('mane', mane, .31, 5, ((-.7, 1.7, -.3), (.7, 3.0, 1.2)), ((-1., 1.3, -.8), (1., 3.3, 1.5)), 24000, bend, (.030, .046), .058, way=lambda q, o: unit(np.array([0, -.62, -.66]) + .62 * o)), N.shag('crest', back, .20, 6, ((-.3, 1.4, -1.1), (.3, 2.5, .1)), ((-.5, 1.1, -1.5), (.5, 2.7, .3)), 9000, bend), N.shag('breeches', thigh, .19, 8, ((-.7, .7, -1.4), (.7, 1.4, -.6)), ((-.9, .4, -1.7), (.9, 1.6, -.4)), 7000, bend, cols=S), N.shag('brush', tail, .44, 9, ((-.3, 1.1, -2.5), (.6, 3.8, -1.0)), ((-.8, .8, -2.95), (1.0, 4.3, -.7)), 27000, bend, (.040, .060), .056, way=along),
        forge('irons', irons, (-.7, .1, -1.5), (.7, 2.8, 1.4), .0086, 14000, cuffs, soft=.004, detail=1.05, wear=(.2, .25)), forge('sun', sun, SC - [1.05, 1.1, .5], SC + [1.05, 1.1, .5], .0092, 20000, 'tail', soft=.004, detail=1., wear=(0, .06)), forge('slab', slab, (-1.1, -.01, -.2), (1.4, .75, 1.75), .0112, 17000, 'body', soft=.005, detail=.95, wear=(0, .12))]
if __name__ == '__main__': run(parts, BONES, (), 3.7, faces=182000)
