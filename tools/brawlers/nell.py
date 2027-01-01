"""
Nell Ashby: Vesperoth's brawler. Small, pale, half hidden in a cardigan that was her aunt's: hair the colour of dusk cut in
one straight line, longer on one side, round glasses that will not stay up, heavy violet eyes with a shadow under them. A
moth of enamel keeps the hair out of her face.
"""
from figure import *
PLUM, PLUMD, WHITE_, INK, LILAC, WINE, BRASS, TIGHT = A(112, 66, 104), A(78, 44, 78), A(246, 242, 240), A(52, 44, 66), A(188, 172, 214), A(136, 44, 74), A(206, 168, 104), A(70, 62, 86)

P = Person(who='nell', S=.155, HC=(0, 1.348, .012),
    F=Head(wide=[(-.05, .692), (-.18, .656), (-.32, .598), (-.44, .518), (-.55, .416), (-.65, .302), (-.74, .196), (-.80, .124), (-.845, .066), (-.865, .0)], front=[(-.36, .596), (-.47, .580), (-.55, .584), (-.63, .552), (-.71, .548), (-.79, .520), (-.865, .405)], back=[(-.865, .38)], nose=(-.385, .664), bridge_r=(.008, .012, .020), ear=.18),
    eyes=Eyes(at=(.306, -.175), size=(1.02, 1.06), slant=-.13, iris=(.0, -.020, .128, .172), lash=(.014, .030, .036, .034, .030, .014), wing=(.262, -.010), crease=[(-.120, .090), (-.020, .124), (.090, .126), (.184, .080)], extra=[]),
    mouth=Mouth(at=(.0, -.610), size=(.70, .82)), iris=dict(dark=(54, 34, 92), mid=(126, 92, 176), pale=(214, 186, 240), rays=17, pupil=(.42, .42), lights=((-.32, .40, .26, 1.2), (.34, -.40, .16, 1.), (-.46, -.10, .07, 1.)), rim=.6),
    SKIN=A(252, 226, 218), RED=A(240, 150, 158), DEEP=A(206, 164, 178), PALE=A(255, 244, 240), LIP=A(206, 116, 132), DOT=A(200, 150, 150), NAIL=A(108, 74, 138), rosy=.9, lips=(.44, .088, .028),
    shoulder=(.118, 1.108, -.014), arm=(.200, .182), hip=(.066, .735, 0.), knee=(.072, .405, .010), ankle=(.072, .088, -.010), hand=.90, neck=(.046, .0385, .0390),
    brow=[(.110, .124), (.120, .160), (.300, .180), (.480, .112), (.310, .140)], browcol=A(120, 108, 140), BASE=A(150, 138, 172), SHEEN=A(212, 204, 228), ramp=((-.10, .55, (122, 104, 158), .55), (.50, .62, (226, 196, 232), .4)), hairline=(.52, 1.2, .40),
    more=dict(tieL=('chest', (.012, 1.108, .082)), tieR=('chest', (-.012, 1.108, .082)), skirtL=(None, (.085, .745, .0)), skirtR=(None, (-.085, .745, .0)), hemL=(None, (.095, .80, .0)), hemR=(None, (-.095, .80, .0))),
    loose=dict(tieL=('chest', (.01, -.12, .01), 80, .8, dict(hang=.5)), tieR=('chest', (-.01, -.12, .01), 84, .8, dict(hang=.5)), skirtL=('body', (.05, -.22, 0), 70, .5, dict(leg='L', follow=.72)), skirtR=('body', (-.05, -.22, 0), 70, .5, dict(leg='R', follow=.72)), hemL=('body', (.02, -.16, 0), 90, .3, dict(hang=.3, leg='L', follow=.35)), hemR=('body', (-.02, -.16, 0), 90, .3, dict(hang=.3, leg='R', follow=.35)), hairL=('head', (.03, -.18, 0), 84, .8), hairR=('head', (-.03, -.14, 0), 90, .7), hairB=('head', (0, -.16, -.03), 96, .6), hairF=('head', (0, -.08, .02), 150, .3)))

# ---- one straight line, cut with the kitchen scissors: to the jaw on the right, to the collarbone on the left
def length(az): return np.interp(az, [-180, -140, -100, -62, 62, 100, 140, 180], [-.86, -.80, -.74, -.72, -1.34, -1.24, -1.02, -.86])
def bob():
    L = []; r = np.random.default_rng(21); a = lambda *k, **o: L.append(lock(*k, **o)); end = (.45, .95, 1.02, 1.04, 1.0, .84); PART = A(.18, .99, .06)
    for lay, n, out, w in ((0, 17, .0, .190), (1, 14, .060, .180)):
        for i in range(n):
            az = np.interp(i + .5 * lay, [0, n - 1], [62, 298]) + r.uniform(-4, 4); z = (az + 180) % 360 - 180; t = np.radians(az); s_, c_ = np.sin(t), np.cos(t); y1 = length(z) + r.uniform(-.030, .030) + .10 * lay; R = .80 + out; bulge = .10 * bell(y1 * 0 + 0., 0, 1); q = lambda rr, y, zz=-.10: (rr * s_, y, rr * c_ * 1.05 + zz)
            a('hairB' if abs(z) > 125 else 'hairL' if z > 0 else 'hairR', w * r.uniform(.94, 1.1), [tuple(PART * .97 + A(s_ * .03, 0, c_ * .10 - .12 * (abs(z) > 90))), q(R * .62, .90 + .03 * lay), q(R + .02, .46), q(R + .08, -.10), q(R + .05, (y1 - .10) / 2 - .10), q(R - .02 + .05 * r.uniform(-1, 1), y1)], r.uniform(.3, .7), end, rows=16, deep=.72)
    # a fringe right across, a finger's breadth above the glasses
    for i, x in enumerate(np.linspace(-.60, .60, 11)):
        z = lambda yy: np.sqrt(max(.05, 1 - (x / .78)**2 - (max(yy, 0) / 1.25)**2)) * .80; y1 = .075 + .018 * r.uniform(-1, 1) - .05 * (abs(x) > .5); a('hairF', .125 * r.uniform(.92, 1.1), [(.16 + x * .25, .97, .30), (x * .62 + .05, .88, .56), (x * .92, .56, z(.56) + .07), (x, .30, z(.30) + .10), (x * 1.01, y1, z(.1) + .075)], r.uniform(.2, .6), (.4, .95, 1.05, 1.05, 1.0, .90), rows=12, deep=.62)
    for x0, z1, w in ((-.10, .30, .19), (-.34, .10, .20), (.40, .12, .20), (.08, -.44, .21), (-.30, -.42, .21), (.44, -.40, .21)): a('hairT', w, P.over([tuple(PART + A(-.04 if x0 < 0 else .04, -.02, z1 * .3)), (x0 * .8 + .06, .97, z1 * .8), (x0 * 1.5 + .04, .74, z1 * 1.5), (x0 * 1.75, .42, z1 * 1.75)], (.03, .09, .10, .06)), .0, (.5, 1., 1.05, .9, .4), rows=11, deep=.45)
    a('hairF', .060, [(.10, .90, .52), (-.02, .62, .78), (-.06, .30, .86), (-.03, .0, .82)], .9); a('hairR', .070, [(-.66, .50, .40), (-.76, .10, .44), (-.74, -.30, .44), (-.64, -.62, .48)], .9, (.4, 1., .95, .7, .05)); a('hairL', .085, [(.66, .50, .42), (.78, .10, .46), (.78, -.50, .46), (.70, -1.10, .50)], .9, (.4, 1., 1., .8, .05)); return L
P.hair(bob(), strays=15, seed=5, deep=.60); P.scalpcol = A(158, 148, 178)
def glasses(p):
    """Round glasses, thin as wire, slid a little down the nose."""
    q = P.loc(p); m = fold(q); tilt = .10; c = A(.302, -.208, .715); u = m - c; zz = u[:, 2] + .34 * np.maximum(u[:, 0], -.2)**1.0 * .55 + tilt * u[:, 1] * -.6; r = np.hypot(u[:, 0], u[:, 1]); rim = np.hypot(r - .262, zz) - .0155; br = limb(m, [(.0, -.150, .745), (.030, -.152, .738), (.052, -.176, .722)], (.0135, .0135), 5)[0]; arm = limb(m, [(.555, -.170, .612), (.690, -.140, .420), (.755, -.120, .02), (.770, -.20, -.16)], (.0130, .0130, .0140), 6)[0]; pad = ellipsoid(m, (.072, -.285, .690), (.014, .030, .016)); hinge = np.maximum(np.abs(u - A(.262, .035, -.082)).max(1) - .022, -9)
    return [Shape(np.minimum.reduce([rim, br, arm, hinge]) * P.S, BRASS, None, GLOSS), Shape(pad * P.S, WHITE_, None, GLOSS)]
def moth(p):
    """An enamel moth on the longer side of her hair."""
    q = P.loc(p); o = A(.60, .46, .66); n = unit(A(.62, .30, .72)); u = unit(np.cross([0, 1., 0], n)); v = np.cross(n, u); ca, sa = np.cos(.35), np.sin(.35); u, v = u * ca + v * sa, v * ca - u * sa; w = q - o; X, Y, Z = w @ u, w @ v, w @ n; m = np.abs(X); up = poly(m, Y, [(.012, .010), (.060, .105), (.190, .145), (.215, .095), (.150, .010), (.050, -.015)]); lo = poly(m, Y, [(.012, .0), (.090, -.010), (.135, -.060), (.100, -.125), (.050, -.105)]); wing = np.minimum(up, lo); z0 = Z - .10 * m; d = np.maximum(np.abs(z0) - .016, wing - .006) - .006; body = ellipsoid(np.c_[X, Y, Z], (0, -.010, .012), (.022, .085, .026)); spot = np.hypot(m - .132, Y - .078) - .026; feel = np.minimum(*[limb(np.c_[X, Y, Z], [(g * .008, .070, .012), (g * .045, .130, .020), (g * .070, .165, .010)], (.006, .004), 4)[0] for g in (1, -1)])
    return [Shape(d * P.S, lambda k: paint(len(k), A(156, 116, 200), (lo[k] < up[k], A(122, 88, 170)), (np.abs(wing[k]) < .012, BRASS), (spot[k] < 0, A(250, 232, 180)), (spot[k] < -.013, INK)), lambda k: line(up[k] - lo[k], .008) * .6, GLOSS), Shape(np.minimum(body, feel) * P.S, BRASS, None, GLOSS)]
def mark(q, t, front):   # the nights she reads through
    f = fold(q); t(A(176, 130, 172), .42 * glow(f, (.300, -.360, .56), (.150, .036, .25)) * front)
P.marks = mark

# ---- a blouse with a tied ribbon; a cardigan that reaches her thighs
BL = Turned([(.74, .084), (.80, .084), (.88, .090), (.96, .102), (1.03, .114), (1.08, .116), (1.115, .098), (1.145, .064)], [(.74, .066), (.80, .066), (.88, .074), (.96, .086), (1.01, .086), (1.06, .070), (1.115, .050), (1.145, .038)], [(.74, -.064), (.80, -.064), (.88, -.072), (.96, -.084), (1.03, -.090), (1.08, -.082), (1.115, -.070), (1.145, -.056)], 2.25)
def blouse(p):
    x, y, z = p.T; m = np.abs(x); d = np.maximum(BL(p), np.maximum(y - 1.145, .76 - y)) + .0016 * np.sin(x * 150 + 2 * np.sin(y * 24)) * (z > 0) * bell(y, 1.0, .10); plk = np.maximum(np.maximum(np.abs(x) - .0115, np.abs(BL(p) - .002) - .0024), y - 1.11) - .0006 + 9 * (z < 0); rr = np.hypot(x, (z + .016) * .97)
    s_ = BL(p); low = np.where(z > 0, 1.070 + 9. * (m - .036)**2, 1.086 + .0 * m); ed = np.minimum(y - low, np.where(z > 0, m - .0035, 9.)); c = np.maximum(np.maximum(np.abs(s_ - .0062 - .0030 * np.clip((y - low) / .03, 0, 1) * (1 - np.clip((y - low) / .05, 0, 1))) - .0024, -ed), y - 1.140) - .0014; ca = np.arctan2(x, z + .016); st = np.maximum(np.abs(rr - .0450) - .0040, np.abs(y - 1.140) - .0120) - .001   # a rounded collar, edged in lilac
    return [Shape(d, lambda k: aged(np.tile(WHITE_, (len(k), 1)), p[k], .6), lambda k: 0 * k, woven(CANVAS, .9)), Shape(plk, lambda k: aged(paint(len(k), WHITE_, (np.hypot(x[k], ((y[k] * 24) % 1 - .5) / 24) < .0042, LILAC)), p[k], .6), lambda k: stitches(y[k], np.abs(x[k]) - .0088) * .5, woven(CANVAS)), Shape(c, lambda k: aged(paint(len(k), WHITE_, ((ed[k] > .0035) & (ed[k] < .0065), A(166, 140, 200))), p[k], .5), lambda k: np.maximum(stitches(ca[k] * .07, ed[k] - .0056) * .4, 0 * ca[k]), woven(CANVAS)), Shape(st, WHITE_, None, woven(CANVAS))]
def ribbon(p):
    """Wine-red, tied by herself, one loop bigger than the other."""
    o = A(.002, 1.112, .078); q = p - o; kn = ellipsoid(q, (0, 0, .004), (.0105, .0110, .0085)); d = np.full(len(p), 9.); S_ = []
    for g, sz in ((1, 1.12), (-1, .96)):
        lp = curve([(g * .004, .0, .004), (g * .028 * sz, .016 * sz, .010), (g * .052 * sz, .008, .010), (g * .048 * sz, -.014, .008), (g * .022, -.008, .006), (g * .004, .0, .004)], 8); i = cKDTree(lp).query(q)[1]; T = unit(np.gradient(lp, axis=0))[i]; v = q - lp[i]; n = np.cross(T, [0, 0, 1.]); wv = np.hypot(np.maximum(np.abs(v[:, 2] + .0) - .0085, 0), (v * n).sum(1)) - .0018; d = np.minimum(d, np.maximum(wv, np.abs((v * T).sum(1)) - .006))
        en = curve([(g * .003, -.004, .004), (g * .014, -.040, .012), (g * .020, -.085, .016), (g * .030, -.128 * sz, .012)], 9); i = cKDTree(en).query(q)[1]; T = unit(np.gradient(en, axis=0))[i]; v = q - en[i]; sd = unit(np.cross(T, [0, 0, 1.])); t = i / (len(en) - 1); w_ = np.interp(t, [0, .3, 1], [.0060, .0110, .0135]); nz = np.cross(sd, T); e = np.hypot(np.maximum(np.abs((v * sd).sum(1)) - w_, 0), (v * nz).sum(1) - .0016 * np.sin(t * 9 + (v * sd).sum(1) * 200)) - .0017; S_.append(np.maximum(e, np.abs((v * T).sum(1)) - .006 + .6 * np.abs((v * sd).sum(1)) * (t > .98)))
    return [Shape(melt(d, kn, .003), WINE, lambda k: (np.sin(q[k, 0] * 500) > .8) * (np.abs(q[k, 0]) < .020) * .5, (.45, 1.)), Shape(np.minimum(*S_), lambda k: np.tile(WINE, (len(k), 1)) * (1 + .08 * np.sin(q[k, 1] * 60))[:, None], None, (.45, 1.))]
CD = Turned([(.585, .150), (.630, .148), (.660, .147), (.74, .140), (.82, .134), (.90, .132), (.98, .136), (1.04, .140), (1.085, .136), (1.118, .108), (1.145, .070)], [(.585, .118), (.630, .116), (.660, .114), (.74, .106), (.82, .102), (.90, .100), (.98, .104), (1.04, .100), (1.085, .078), (1.118, .060), (1.145, .046)], [(.585, -.126), (.630, -.124), (.660, -.121), (.74, -.114), (.82, -.102), (.90, -.098), (.98, -.104), (1.04, -.108), (1.085, -.098), (1.118, -.084), (1.145, -.068)], 2.2)
CG = P.sew('cardigan', lambda: sew(lambda p: CD(p) + .004, lambda p: np.maximum(np.minimum(BL(p), SK(p) * .9) - .004, .625 - p[:, 1]), (-.25, .56, -.21), (.25, 1.16, .21), long=lambda p: .030 + .13 * bell(p[:, 1], .74, .06) + .05 * bell(p[:, 1], .95, .06), wide=.055, hold=lambda p: p[:, 1] > 1.085, stiff=.42, span=3.1, thick=.006, seed=91))
def gap(y, z): return .010 + .090 * step(.915, 1.10, y)**1.2 + .016 * step(.70, .63, y)
def cable(u, v, w=.0135):
    """One cable of the knitting: two cords crossing over each other. u across it, v along it: (how high, where it is dark)."""
    ph = v / .040 * np.pi; a, b = np.sin(ph) * w * .48, -np.sin(ph) * w * .48; top = np.cos(ph) > 0; ha, hb = np.maximum(1 - ((u - a) / (w * .56))**2, 0), np.maximum(1 - ((u - b) / (w * .56))**2, 0); h = np.where(top, np.maximum(ha, hb * .7), np.maximum(hb, ha * .7)); return np.sqrt(h), (np.abs(np.abs(u) - w * 1.18) < w * .10) | ((np.abs(h - .0) < .12) & (np.abs(u) < w * 1.1))
def buttons(o=[]):
    """Where the buttons lie: on the band, wherever the cloth has settled there."""
    if not o:
        for yy in (.885, .825, .765, .705): x = -gap(np.array([yy]), 1)[0] - .013; z = np.linspace(.02, .24, 400); s = CG()(np.c_[np.full(400, x), np.full(400, yy), z]); o.append((x, yy, z[np.nonzero(s < 0)[0].max()] if (s < 0).any() else CD.at(np.array([yy]))[1][0]))
    return o
def cardigan(p):
    G = CG(); x, y, z = p.T; m = np.abs(x); s = G(p); a = np.arctan2(x, z); gp = gap(y, z); gape = np.where(z > 0, gp - m, -9.); hem = .645
    f = G.rest(p); fa = np.arctan2(f[:, 0], f[:, 2]); U = fa * .135; best, dark = np.zeros((2, len(p)))
    for c in (-.300, -.215, -.130, .130, .215, .300, .385, -.385): h_, k_ = cable(U - c, f[:, 1]); near = np.abs(U - c) < .018; best = np.where(near, h_, best); dark = np.where(near, k_, dark)
    rb = .5 + .5 * np.cos(fa * 58); low = f[:, 1] < .690; d = np.maximum(np.maximum(np.abs(s - .0034 * best * ~low - .0016 * rb * low) - .0075, gape * .8), np.maximum(y - 1.120 + .25 * np.maximum(z, 0), hem - y)) - .001; bd = np.maximum(np.maximum(np.abs(s - .0030) - .0085, np.abs(gape * .85 + .0135) - .0125), np.maximum(y - 1.118 + .25 * np.maximum(z, 0), hem - .002 - y)) - .0015; rb2 = .5 + .5 * np.cos(y * 900)
    nk = np.hypot(np.hypot(x / 1.06, (z + .018) * .96) - .0700, y - 1.118) - .0135 + 9 * ((z > .012)); pk = np.maximum(box2(np.abs(U) - .100, f[:, 1] - .745, .034, .040, .008), np.abs(s - .0125) - .0055) - .002 + 9 * (z < 0); but = np.full(len(p), 9.)
    for bx, yy, zf in buttons(): q = p - A(bx, yy, zf); but = np.minimum(but, np.maximum(np.hypot(q[:, 0], q[:, 1]) - .0105, np.abs(s - .0150) - .0035) - .001 + 9 * (np.abs(q[:, 2]) > .03))
    wool = lambda k: aged(np.tile(PLUM, (len(k), 1)) * (1 + .05 * speck(p[k], 300, 3))[:, None], p[k], 1.2)
    return [Shape(d, lambda k: np.where((s[k] < -.002)[:, None], PLUMD, wool(k) * (1 - .16 * dark[k] * ~low[k])[:, None]), lambda k: np.maximum(dark[k] * ~low[k] * .40, (rb[k] < .22) * low[k] * .5), lambda k: np.c_[np.zeros(len(k)), np.where(s[k] > -.002, dim(G.open(p[k]), .7), .2), np.full(len(k), JERSEY)]), Shape(np.minimum(bd, nk), lambda k: wool(k) * .90, lambda k: (rb2[k] < .22) * .45 * (np.minimum(bd[k], 9) <= nk[k]) + (np.cos(a[k] * 60) < -.5) * .4 * (nk[k] < bd[k]), woven(JERSEY)), Shape(pk, wool, lambda k: np.maximum(line(box2(np.abs(U[k]) - .100, f[k, 1] - .745, .034, .040, .008) + .003, .0011) * .6, (rb[k] < .22) * (f[k, 1] > .768) * .5), woven(JERSEY)), Shape(but, A(64, 40, 62), lambda k: (np.hypot((np.abs(x[k] + gap(y[k], 0) + .013)) - .0030, ((y[k] - .705 + .030) % .060) - .030) < .0016) * .9, GLOSS)]
SL = {}
for g, n in ((1, 'L'), (-1, 'R')):
    f_ = P.HM[g][:, 1]; e_ = P.WR[g] + f_ * .030; SL[g] = Tube(P, 'sleeve' + n, [P.SH[g] + [-g * .014, -.008, 0], (P.SH[g] + P.EL[g]) / 2 + [g * .006, .002, -.004], P.EL[g] + [g * .004, 0, 0], (P.EL[g] + e_) / 2 + [g * .002, 0, 0], e_], (.0520, .0540, .0530, .0540, .0520, .0400), (.036, .035, .031, .030, .029), long=lambda t: .03 + .08 * bell(t, .48, .10) + .22 * bell(t, .84, .10), wide=.06, hold=(.05, .975), sign=g, stiff=.34, span=2.9, thick=.006, seed=95 + g)
def sleeve(g):
    e_ = SL[g].C[-1]; f_ = unit(SL[g].C[-1] - SL[g].C[-4]); n = 'sleeveL' if g > 0 else 'sleeveR'
    def shapes(p):
        q = (p - e_) @ f_; v = p - e_ - q[:, None] * f_; r = np.linalg.norm(v, axis=1); b = np.arctan2(v @ P.HM[g][:, 0], v @ P.HM[g][:, 2]); rb = .5 + .5 * np.cos(b * 26); cf = np.maximum(np.abs(r - .0335 - .06 * np.clip(q + .01, 0, 1)) - .0052 - .0012 * rb, np.abs(q + .004) - .0240) - .002
        if PLAIN[0]: return [Shape(np.maximum(P.sewn[n]()(p), .084 - g * p[:, 0] - 9 * ((p[:, 1] < 1.0) & (g * p[:, 0] < .084))), PLUM), Shape(cf, PLUM)]
        d, t, a, L, op = SL[g].at(p); h_, k_ = cable(a * .050, L); near = np.abs(a * .050) < .018; h_, k_ = h_ * near, k_ * near; d = np.maximum(np.maximum(d - .0030 * h_, q + .004), .084 - g * p[:, 0] + 9 * (p[:, 1] < 1.0) * (g * p[:, 0] < .084) * -1); return [Shape(d, lambda k: aged(np.tile(PLUM, (len(k), 1)) * (1 + .05 * speck(p[k], 300, 3))[:, None], p[k], 1.2) * (1 - .16 * k_[k])[:, None], lambda k: np.maximum(k_[k] * .4, line(np.abs(np.abs(a[k]) - np.pi) * .05, .0008) * .5), lambda k: woven(JERSEY, dim(op(k), .7), len(k))), Shape(cf, lambda k: aged(paint(len(k), PLUM * .90, (r[k] < .0310 + .06 * np.clip(q[k] + .01, 0, 1), PLUMD)), p[k]), lambda k: (rb[k] < .2) * .5, woven(JERSEY))]
    return shapes

# ---- a pleated skirt to the knee, tights, shoes with a strap
SKT = Turned([(.455, .186), (.50, .178), (.60, .154), (.70, .124), (.76, .096), (.79, .088)], [(.455, .160), (.50, .153), (.60, .130), (.70, .102), (.76, .078), (.79, .070)], [(.455, -.168), (.50, -.160), (.60, -.138), (.70, -.108), (.76, -.082), (.79, -.072)], 2.1)
def SK(p): return SKT(p)
def skirt(p):
    x, y, z = p.T; a = np.arctan2(x, z); n = 26; u = (a / (2 * np.pi) * n + .10 * np.sin(y * 16 + a * 3)) % 1; k_ = step(.79, .50, y); saw = np.where(u < .80, u / .80, (1 - u) / .20); d0 = SKT(p) - (.0015 + .0125 * k_) * (saw - .5) - .0035 * np.sin(a * 5 + 1.) * k_; y0 = .462 + .006 * np.sin(a * 4 + .5); d = np.maximum(np.abs(d0 + .002) - .0050, np.maximum(y - .785, y0 - y)) - .0008; h = y - y0; U = a * n / 6.283
    def pl(k): yy, uu = h[k], U[k]; s1 = np.abs((uu * .5) % 1 - .5) < .030; c = paint(len(k), INK, (np.abs((uu * .5 + .25) % 1 - .5) < .14, A(84, 70, 104)), (np.abs((yy / .064) % 1 - .5) < .14, A(84, 70, 104)), ((np.abs((uu * .5 + .25) % 1 - .5) < .14) & (np.abs((yy / .064) % 1 - .5) < .14), A(116, 96, 140)), (s1, WINE * .9), (np.abs((yy / .064 + .5) % 1 - .5) < .030, WINE * .9)); return aged(c * (1 - .26 * step(.80, .86, u[k]))[:, None], p[k], .8)
    return [Shape(d, lambda k: np.where((d0[k] < -.004)[:, None], INK * .7, pl(k)), lambda k: np.maximum(line(u[k] - .80, .030) * .7 * (d0[k] > -.004), stitches(a[k] * .17, h[k] - .010) * .5), lambda k: np.c_[np.zeros(len(k)), np.where(d0[k] > -.004, 1 - .45 * step(.78, .88, u[k]), .15), np.full(len(k), CANVAS)])]
def tights(p):
    C = {g: curve([P.HP[g] + [0, -.04, 0], (P.HP[g] + P.KN[g]) / 2 + [g * .004, 0, .006], P.KN[g] + [0, 0, .004], (P.KN[g] + P.AN[g]) / 2 + [0, .012, -.012], P.AN[g] + [0, .01, 0]], 9) for g in (1, -1)}; d = np.full(len(p), 9.); t, a = np.zeros((2, len(p)))
    for g in (1, -1): e, u = chain(p, C[g], thick(len(C[g]), .056, .051, .0405, .0370, .0385, .0300, .0240, .0245)); f = e < d; d = np.where(f, e, d); t = np.where(f, u, t); a = np.where(f, np.arctan2(p[:, 0] - P.KN[g][0], p[:, 2]), a)
    d = np.minimum(d, np.minimum(*[ellipsoid(p, P.KN[g] + [0, .002, .018], (.0285, .0300, .0250)) for g in (1, -1)])); wr = .0008 * np.sin(p[:, 1] * 420 + 3 * np.sin(a + 1)) * (bell(p[:, 1], .405, .03) + bell(p[:, 1], .120, .025)); d = d + wr; kn = bell(p[:, 1], .405, .05) * (p[:, 2] > 0) + .6 * bell(p[:, 1], .26, .05); rb = .5 + .5 * np.cos(a * 40); return [Shape(d, lambda k: aged(lerp(np.tile(TIGHT, (len(k), 1)), A(150, 128, 150), .30 * np.clip(kn[k], 0, 1)), p[k], .8), lambda k: (rb[k] < .14) * .28, woven(JERSEY))]
def shoe(g):
    z0 = .83
    def shapes(p):
        x, y, z, c, mid, foot = last(P, g, p, z0, .08, .98); q = np.c_[x, y, z]; top = np.where(z > -.006, .020, .020); hl = (z < .004) | (z > .030); sole = np.maximum(foot - .0045, np.maximum(.012 * ((z > .004) & (z < .030)) - y, y - top)) - .0015; toe = ellipsoid(np.c_[x - mid, y, z], (0, .036, .104), (.0480, .0360, .0520)); body = limb(q, [(0, .056, -.022), (0, .050, .030), (0, .040, .092)], (.0395, .0385, .0360), 5)[0]; u = np.maximum(melt(toe, body, .026), .014 - y); open_ = np.maximum(ellipsoid(q, (0, .096, .016), (.0340, .060, .060)), -9); d = cut(u, open_, .004); rim = line(open_ - .0035, .0011); st = np.maximum(np.maximum(np.abs(melt(u, limb(q, [(0, .056, -.022), (0, .120, -.016)], (.0330, .0300), 3)[0], .02) - .0030) - .0026, np.abs(y - .078 + .30 * (z - .036)) - .0075), -z - .0) - .0008; bk = np.hypot(np.hypot(y - .066 + .30 * (z - .036), z - .032), (x - .037) * 1.2) - .0075; sock = limb(q, [(0, .060, -.014), (0, .036, .040), (0, .032, .088)], (.0300, .0270, .0240), 5)[0]; br = (np.hypot((x * 150) % 1 - .5, (z * 150) % 1 - .5) < .22) & (z > .100) & (z < .128) & (np.abs(np.abs(x - mid) - .014) < .010)
        return [Shape(d * z0, lambda k: aged(np.tile(A(56, 34, 48), (len(k), 1)), p[k], 1.2), lambda k: np.maximum.reduce([rim[k] * .7, line(z[k] - .096 + 6 * (x[k] - mid[k])**2, .0010) * (y[k] < .07) * .7, br[k] * .8]), GLOSS), Shape(sole * z0, lambda k: paint(len(k), A(38, 28, 36), (y[k] > .015, A(150, 104, 80))), None), Shape(st * z0, A(56, 34, 48), lambda k: stitches(x[k], np.abs(y[k] - .078 + .30 * (z[k] - .036)) - .0052) * .5, GLOSS), Shape(bk * z0, BRASS, None, GLOSS), Shape(sock * z0, TIGHT, None, woven(JERSEY))]
    return shapes
def card_w(p):
    o = P.top_w(p, .5); k = step(.850, .700, p[:, 1]) * .85; l = step(-.05, .05, p[:, 0]); return {a: w * (1 - k) for a, w in o.items()} | dict(hemL=k * l, hemR=k * (1 - l))
def skirt_w(p): k = step(.775, .640, p[:, 1]); l = step(-.06, .06, p[:, 0]); return dict(skirtL=k * l, skirtR=k * (1 - l))

def parts():
    b = lambda *a: tuple(P.out(a)); O = P.body(); O.append(cel('glasses', glasses, b(-.85, -.55, -.25), b(.85, .1, .85), .0016, 3600, 'head', ink=.35, detail=1.2)); O.append(cel('moth', moth, b(.35, .2, .45), b(.9, .72, .95), .0013, 1600, 'head', ink=.5, detail=1.6))
    O.append(cel('blouse', blouse, (-.13, .75, -.11), (.13, 1.17, .12), .0036, 6000, lambda p: P.top_w(p, .2))); O.append(cel('ribbon', ribbon, (-.08, .95, .05), (.09, 1.15, .12), .0016, 2600, lambda p: (lambda k: dict(chest=1 - k, tieL=k * (p[:, 0] > .002), tieR=k * (p[:, 0] <= .002)))(step(1.105, 1.06, p[:, 1])), ink=.7, detail=1.2))
    q = cel('cardigan', cardigan, (-.23, .62, -.19), (.23, 1.16, .19), .0040, 16000, card_w, detail=1.2); O.append(q)
    for g, n in ((1, 'L'), (-1, 'R')): O.append(cel('sleeve' + n, sleeve(g), tuple(SL[g].C.min(0) - .07), tuple(SL[g].C.max(0) + .07), .0040, 7000, P.arm_w(g), detail=1.1)); O.append(cel('shoe' + n, shoe(g), (P.AN[g][0] - .07, -.01, -.08), (P.AN[g][0] + .07, .12, .15), .0028, 5000, P.boot_w(g, .030, .025), detail=1.2))
    O += P.hands(L=dict(polish=A(108, 74, 138)), R=dict(polish=A(108, 74, 138))); O.append(cel('skirt', skirt, (-.22, .44, -.20), (.22, .80, .20), .0038, 12000, skirt_w, detail=1.1)); O.append(cel('tights', tights, (-.14, .06, -.10), (.14, .75, .10), .0042, 5000, P.leg_w)); return O
if __name__ == '__main__': P.bake(parts, 1.52, 64000)
