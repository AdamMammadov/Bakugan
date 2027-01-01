"""
Piper Lowe: Scarion's brawler. A cloud of golden curls pushed up by a knitted band, brown skin, green-gold eyes, a beauty mark;
a short quilted vest over a striped jersey, cut-off denim over leggings, big soft trainers, a bag at the hip.
"""
from figure import *
YEL, CREAM, TEAL, NAVY, DENIM, GOLD = A(255, 190, 38), A(250, 240, 224), A(24, 112, 122), A(44, 46, 74), A(132, 164, 204), A(232, 176, 72)

P = Person(who='piper', S=.160, HC=(0, 1.462, .012),
    F=Head(wide=[(-.18, .672), (-.32, .634), (-.44, .574), (-.55, .486), (-.65, .376), (-.74, .268), (-.80, .184), (-.845, .110), (-.868, .052)], front=[(-.63, .566), (-.71, .552), (-.79, .528)], nose=(-.395, .692), wings=(.034, .046), ear=.165),
    eyes=Eyes(size=(1.0, 1.10), slant=.045, iris=(-.002, -.028, .128, .166), lash=(.014, .032, .040, .042, .040, .018), wing=(.272, .062), crease=[(-.120, .108), (-.020, .160), (.090, .174), (.196, .134)], extra=(((.120, .112), (.176, .158)), ((.160, .086), (.226, .122)))),
    mouth=Mouth(at=(0, -.592), size=(1.06, 1.06)), iris=dict(dark=(44, 58, 22), mid=(122, 142, 40), pale=(232, 226, 118), rays=17, pupil=(.35, .36), lights=((-.34, .42, .27, 1.1), (.36, -.36, .12, 1.), (.12, .56, .07, 1.))),
    SKIN=A(182, 116, 80), RED=A(202, 84, 62), DEEP=A(132, 72, 52), PALE=A(232, 172, 128), LIP=A(176, 72, 70), DOT=A(112, 62, 46), NAIL=A(236, 182, 154), rosy=1.15, lips=(.62, .140, .044), crease=(.13, .024, .022),
    shoulder=(.124, 1.222, -.016), arm=(.226, .204), hip=(.070, .830, 0.), knee=(.084, .456, .012), ankle=(.094, .100, -.014), hand=.97, neck=(.053, .0420, .0430),
    brow=[(.092, .066), (.102, .134), (.300, .216), (.515, .160), (.312, .152)], browcol=A(66, 36, 30), BASE=A(112, 58, 32), SHEEN=A(168, 96, 46), ramp=((-.52, -.16, (206, 134, 50), 1.), (-.10, .22, (246, 186, 88), .95), (.24, .44, (255, 222, 142), .8)), scalpcol=A(78, 40, 28), hairline=(.44, 1.1, .46),
    more=dict(bag=(None, (.086, .872, .084))), loose=dict(bag=('body', (.02, -.09, .01), 110, .2), hairT=('head', (.0, .14, 0), 120, .25), hairL=('head', (.14, -.05, 0), 110, .25), hairR=('head', (-.14, -.05, 0), 110, .25), hairB=('head', (0, -.05, -.14), 110, .25), hairF=('head', (0, -.05, .10), 130, .2)))

# ---- a cloud of ringlets: each turns so closely that its windings touch, and lies over the ones below it
M = A(0, .10, -.14)
def coils():
    r = np.random.default_rng(8); L = []
    def coil(ln, wide=.070, rad=.066, pitch=.150, bone=None, tip=.9):
        c = curve(ln, 8); d = unit(np.gradient(c, axis=0)); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))]; n = max(1.3, s[-1] / pitch); u = np.cross(d, unit(r.normal(size=3))); u = unit(u - (u * d).sum(1, keepdims=True) * d); w = np.cross(d, u); ph = r.uniform(0, 6.28); g = r.choice((-1, 1)); a = ph + g * 2 * np.pi * n * (s / s[-1]); k = rad * np.interp(s / s[-1], [0, .12, .75, 1], [.45, 1, .95, .35]); pts = c + (u * np.cos(a)[:, None] + w * np.sin(a)[:, None]) * k[:, None]; m = int(n * 9) + 4; x = np.linspace(0, 1, m); pts = np.stack([np.interp(x, s / s[-1], pts[:, i]) for i in range(3)], 1); e = unit(c[-1] - M)
        b = bone or ('hairT' if e[1] > .55 else 'hairB' if e[2] < -.50 else 'hairL' if e[0] > 0 else 'hairR'); L.append(lock(b, wide * r.uniform(.90, 1.10), pts, tip, (.55, .95, 1., 1., .86, .18), rows=int(n * 6.2) + 3, sides=6, deep=1.0))
    at = lambda el, az, R: M + A(np.sin(az) * np.cos(el), np.sin(el), np.cos(az) * np.cos(el)) * R * A(1.02, 1.0, .99)
    for el, n, off, long in ((84, 4, .1, .52), (70, 10, .3, .56), (57, 14, .7, .58), (44, 17, .2, .58), (30, 18, .1, .60), (13, 18, .55, .60), (-4, 17, .0, .60), (-21, 15, .5, .54), (-36, 12, .2, .46)):
        for i in range(n):
            az = (i + off) / n * 360 + r.uniform(-6, 6); az = (az + 180) % 360 - 180; f = abs(az); e0 = el + r.uniform(-5, 5); span = np.degrees(long) * r.uniform(.85, 1.12)
            if f < 46:                                  # over the brow they stop at the band and turn outwards
                if el < 66: continue
                span = e0 - 40
            elif f < 74 and e0 < 30 and e0 - span < -46: span = e0 + 46   # by the cheeks they reach the jaw
            if span < 12: continue
            a = np.linspace(0, 1, 7); E0, AZ = np.radians(e0), np.radians(az + r.uniform(-9, 9) * a); R = 1.00 + .14 * a**2 * r.uniform(.5, 1.4) + .05 * (el < 10); ln = np.array([at(E0 - np.radians(span) * k, z, q) for k, z, q in zip(a, AZ, R)]); ln[:, 1] -= .10 * a**2 * (el < 20)
            if 46 <= f < 80: ln[:, 0] = np.sign(ln[:, 0]) * np.maximum(np.abs(ln[:, 0]), .80)
            coil(ln, tip=r.uniform(.70, 1.))
    # pushed up by the band, these fall to both sides
    for el, a0, a1, lo in ((60, -6, -52, 14), (60, 10, 54, 12), (48, 2, -34, 8), (48, -24, -66, 20), (48, 14, 50, 8), (48, 34, 72, 20), (41, -10, -46, 5), (41, 4, 40, 4)):
        a = np.linspace(0, 1, 7); coil(np.array([at(np.radians(el - lo * k**1.5), np.radians(a0 + (a1 - a0) * k), 1.02 + .07 * np.sin(k * 3) + .06 * k) for k in a]), .066, .062, .145, tip=r.uniform(.8, 1.))
    # those that got away: out of the cloud, on the brow, before the ears
    for i in range(20): z, e = r.uniform(-np.pi, np.pi), r.uniform(-.3, 1.3); w = at(e, z, 1.) - M; o = M + w * 1.05; (abs(z) < .8 and e < .8) or coil(np.array([o, o + w * .14 + [0, .02, 0], o + w * .26 + r.normal(0, .05, 3), o + w * .34 + A(0, -.08, 0) + r.normal(0, .06, 3)]), .036, .042, .115)
    coil(np.array([(.17, .76, .70), (.24, .62, .84), (.28, .42, .90), (.27, .22, .88)]), .040, .038, .100, 'hairF'); coil(np.array([(-.46, .70, .56), (-.56, .56, .70), (-.62, .32, .72), (-.63, .06, .66)]), .044, .042, .110, 'hairF')
    for g in (1, -1): coil(np.array([(g * .78, .16, .24), (g * .84, -.16, .30), (g * .86, -.48, .30), (g * .82, -.80, .34)]), .052, .050, .125, 'hairL' if g > 0 else 'hairR')
    return L
P.hair(coils(), strays=0, deep=.80)
def puff(p):
    """What lies under the ringlets: hair too deep inside to tell apart."""
    q = P.loc(p); w = q - M; l = np.linalg.norm(w, axis=1); d = np.linalg.norm(w / [.99, .97, .96], axis=1); d = (d - 1) * .93 + .040 * speck(q, 9, 2) + .022 * speck(q, 19, 3); d = meet(d, np.maximum(.70 - q[:, 1] - 1.35 * np.clip(.46 - q[:, 2], 0, 2), -.62 - q[:, 1]), .05); return [Shape(d * P.S, lambda k: np.tile(A(134, 78, 40), (len(k), 1)) * (1 + .22 * speck(p[k], 160, 4) + .14 * speck(p[k], 420, 5))[:, None], None, (.7, .50))]
def band(p):
    """A wide knitted band, tied up into the curls."""
    q = P.loc(p); t = unit(A(0, .995, -.09)); h = (q - [0, .325, .0]) @ t; s = Turned.__call__(P.F, q * [.965, .97, .955] + [0, -.005, -.012]); a = np.arctan2(q[:, 0], q[:, 2]); rib = .5 + .5 * np.cos(a * 74); d = np.maximum(np.abs(s - .030) - .030 - .004 * rib, np.abs(h - .16) - .105 + .02 * np.cos(a * 3)) - .012; return [Shape(d * P.S, lambda k: aged(paint(len(k), TEAL * 1.06, (np.abs(h[k] - .16) < .026, CREAM)), p[k], 1.4), lambda k: (rib[k] < .22) * .5, woven(JERSEY))]
def rings_(p):
    m = P.loc(fold(p)); o = A(.735, -.43, -.06); q = m - o; r = np.hypot(q[:, 1], q[:, 2] + .10 * q[:, 0]); d = np.hypot(r - .088, q[:, 0]) - .0135; return [Shape(d * P.S, A(255, 204, 92), None, GLOSS)]
def mark(q, t, front): t(A(62, 32, 28), .95 * (1 - step(.0085, .0125, np.hypot(q[:, 0] - .235, q[:, 1] + .535))) * front)
P.marks = mark

# ---- the jersey: thin stripes that bend with it, the sleeves pushed up
TOP = Turned([(.84, .104), (.90, .102), (.965, .098), (1.04, .103), (1.11, .114), (1.17, .121), (1.215, .112), (1.248, .080), (1.290, .050)], [(.84, .070), (.90, .068), (.965, .066), (1.04, .078), (1.09, .092), (1.13, .089), (1.19, .068), (1.245, .042), (1.290, .028)], [(.84, -.078), (.90, -.074), (.965, -.066), (1.04, -.074), (1.12, -.086), (1.19, -.082), (1.245, -.064), (1.290, -.050)], 2.2)
TG = P.sew('tee', lambda: sew(TOP, lambda p: TOP(p) + .010, (-.16, .82, -.13), (.16, 1.30, .13), long=lambda p: .03 + .09 * bell(p[:, 1], .925, .04), wide=.05, hold=lambda p: (p[:, 1] > 1.235) | (p[:, 1] < .862), stiff=.15, span=2.6, seed=12))
def stripes(v, pitch=.0165, w=.0026): return 1 - step(w, w + .0009, np.abs(((v / pitch) % 1 - .5) * pitch))
def tee(p):
    g = TG(); x, y, z = p.T; d = np.maximum(g(p), y - 1.276 + .50 * np.maximum(z, 0)); nk = np.hypot(np.hypot(x, (z + .020) * .95) - .0560, y - 1.264 + .34 * (z + .02)) - .0066
    if PLAIN[0]: return [Shape(d, CREAM), Shape(nk, CREAM)]
    f = g.rest(p); return [Shape(d, lambda k: aged(paint(len(k), CREAM, (stripes(f[k, 1]), TEAL)), p[k]), None, lambda k: woven(JERSEY, dim(g.open(p[k])), len(k))), Shape(nk, TEAL, None, woven(JERSEY))]
SL = {}
for g, n in ((1, 'L'), (-1, 'R')):
    w_ = unit(P.WR[g] - P.EL[g]); e_ = P.EL[g] + w_ * (.062 if g > 0 else .084); SL[g] = Tube(P, 'sleeve' + n, [P.SH[g] + [-g * .016, -.008, 0], (P.SH[g] + P.EL[g]) / 2 + [g * .003, .002, -.003], P.EL[g], (P.EL[g] + e_) / 2, e_], (.0480, .0470, .0440, .0440, .0430, .0370), (.036, .035, .030, .031, .029), long=lambda t: .025 + .17 * bell(t, .86, .12) + .05 * bell(t, .55, .10), wide=.05, side=(0, 0, 1.), sign=g, seed=21 + g)
def sleeve(g):
    w_ = unit(P.WR[g] - P.EL[g]); e_ = SL[g].C[-1]
    def shapes(p):
        d, t, a, L, op = SL[g].at(p) if not PLAIN[0] else (P.sewn['sleeveL' if g > 0 else 'sleeveR']()(p),) + (None,) * 4; q = (p - e_) @ w_; r = np.linalg.norm(p - e_ - q[:, None] * w_, axis=1); cf = np.maximum(np.abs(r - .0335) - .0055, np.abs(q) - .012) - .0018
        if PLAIN[0]: return [Shape(d, CREAM), Shape(cf, CREAM)]
        return [Shape(d, lambda k: aged(paint(len(k), CREAM, (stripes(L[k]), TEAL)), p[k]), None, lambda k: woven(JERSEY, dim(op(k)), len(k))), Shape(cf, TEAL, None, woven(JERSEY))]
    return shapes
def wrist(g):
    """Woven bands on the left wrist, a hair tie on the right one."""
    w_ = P.HM[g][:, 1]; c = P.WR[g] - .030 * w_
    def shapes(p):
        q = (p - c) @ w_; v = p - c - q[:, None] * w_; r = np.linalg.norm(v, axis=1); a = np.arctan2(v @ P.HM[g][:, 0], v @ P.HM[g][:, 2])
        if g < 0: return [Shape(np.hypot(r - .0262, q - .1 * v @ P.HM[g][:, 2]) - .0034, lambda k: np.tile(A(236, 88, 74), (len(k), 1)) * (.86 + .14 * np.sin(a[k] * 30))[:, None], None, woven(JERSEY))]
        d = np.maximum(np.abs(r - .0262) - .0016, np.abs(q) - .0052) - .001; e = np.hypot(r - .0268, q - .0125) - .0030; return [Shape(d, lambda k: paint(len(k), YEL, (np.abs(np.abs(q[k]) * 3 - .010 * np.abs(((a[k] * 3) % 1) - .5)) < .0035, TEAL)), None, woven(CANVAS)), Shape(e, lambda k: paint(len(k), A(236, 88, 74), (np.sin(a[k] * 14) > 0, CREAM)), None, GLOSS)]
    return shapes

# ---- the vest: quilted in channels, each puffed up, drawn in at its seams
VEST = Turned([(.945, .126), (.975, .134), (1.06, .139), (1.13, .145), (1.185, .139), (1.222, .120), (1.262, .080)], [(.945, .090), (.975, .098), (1.06, .108), (1.12, .115), (1.18, .098), (1.225, .076), (1.262, .052)], [(.945, -.088), (.975, -.096), (1.06, -.104), (1.13, -.112), (1.19, -.106), (1.225, -.090), (1.262, -.070)], 2.25)
def vest(p):
    x, y, z = p.T; a = np.arctan2(x, z); m = np.abs(x); ch = (y - .958) / .0485; seam = np.abs(ch - np.round(ch)) * .0485; puff_ = np.abs(np.sin(np.pi * ch))**.55
    pull = np.exp(-seam / .012) * (np.sin(a * 46 + 2.1 * np.sin(a * 9 + np.round(ch) * 2.3)) * .5 + np.sin(a * 83 + np.round(ch) * 1.7) * .3); s = VEST(p) - .0135 * puff_ + .0022 * pull + .0012 * speck(p, 42, 2)
    shell = np.abs(s + .006) - .0095; gp = .010 + .052 * step(1.03, 1.245, y)**1.3; gape = np.where(z > -.02, gp - m, -9.); hole = np.minimum(*[limb(p, [P.SH[g] + [-g * .006, -.004, 0], P.SH[g] + unit(P.EL[g] - P.SH[g]) * .16], (.062, .072), 3)[0] for g in (1, -1)]); d = meet(meet(meet(shell, gape, .010), np.maximum(y - 1.252, .958 - y), .010), -hole, .008)
    rr = np.hypot(x, (z + .018) * .96); ca = np.arctan2(x, z + .018); col = np.hypot(rr - .0660 - .10 * (y - 1.27), (y - 1.276 + .10 * np.maximum(z, 0)) * .62) - .0185 + .0016 * np.sin(ca * 31 + np.sin(ca * 7)); col = meet(col, np.where(z > 0, gp * .80 - m, -9.), .008)
    hem = np.maximum(np.abs(VEST(p) - .002) - .0085, np.abs(y - .955) - .011) - .002; hem = np.maximum(hem, gape)
    if PLAIN[0]: return [Shape(d, YEL), Shape(col, YEL), Shape(hem, YEL)]
    out_ = s > -.004; yoke = y > .958 + .0485 * 4; zl = (z > 0) & (gape > -.0125); th = (z > 0) & (gape > -.0050); pock = np.abs((m - .092) + .30 * (y - 1.02)); pon = (np.abs(y - 1.02) < .034) & (z > 0) & out_
    def c_(k): c = paint(len(k), A(238, 150, 40), (out_[k], YEL), (out_[k] & yoke[k], CREAM), (zl[k], NAVY), (th[k], GREY)); return aged(lerp(c, A(206, 120, 20), .22 * np.exp(-seam[k] / .005) * out_[k] * ~yoke[k] * ~zl[k]), p[k], .8)
    def ln(k): return np.maximum.reduce([line(seam[k], .0009) * ~zl[k] * .8, stitches(a[k] * .12, seam[k] - .0022, .0052) * .35 * ~zl[k], line(pock[k], .0011) * pon[k], line(gape[k] + .0130, .0009) * (z[k] > 0), th[k] * (np.abs((y[k] * 190) % 1 - .5) < .22) * .9])
    return [Shape(d, c_, ln, lambda k: np.c_[np.where(th[k], 1., 0.), np.where(out_[k], 1., .2), np.where(th[k], 1., NYLON)]), Shape(col, lambda k: aged(paint(len(k), CREAM, (rr[k] < .0655, A(238, 150, 40))), p[k], .8), lambda k: line(y[k] - 1.274 + .10 * np.maximum(z[k], 0), .0009) * .7, woven(NYLON)), Shape(hem, NAVY, lambda k: (np.cos(a[k] * 70) < -.5) * .5, woven(JERSEY))]

# ---- leggings with a pad at one knee, cut-off denim over them, turned up once
SEAT = Turned([(.735, .055), (.765, .108), (.81, .126), (.86, .123), (.92, .108), (.965, .100)], [(.735, .028), (.765, .070), (.81, .084), (.86, .082), (.92, .074), (.965, .069)], [(.735, -.028), (.765, -.082), (.81, -.102), (.86, -.098), (.92, -.078), (.965, -.069)], 2.2)
LG = Legs(P, 'leggings', SEAT, (.0680, .0655, .0570, .0465, .0452, .0468, .0392, .0310), (.061, .058, .050, .040, .039, .040, .032, .024), long=lambda p: .010 + .05 * bell(p[:, 1], .456, .045) + .05 * bell(p[:, 1], .215, .045), wide=.012, hold=lambda p: (p[:, 1] > .80) | (p[:, 1] < .175), top=.93, stiff=.12, seed=14, cell=.0055)
def leggings(p):
    if PLAIN[0]: d = np.maximum(LG.g()(p), p[:, 1] - .93); fl, who, t, a, L, op = p, 0, 0, 0, 0, 0
    else: d, fl, who, t, a, L, op = LG.at(p)
    w, u, an, r = LG.which(p); pad = np.maximum(box2((an - np.pi / 2) * .047, (u - .505) * LG.len, .034, .047, .018), np.abs(d - .0035) - .0065) - .002; pad = np.where(w > 0, pad, 9.)
    if PLAIN[0]: return [Shape(d, NAVY), Shape(pad, NAVY)]
    side = np.abs(a) * .046; return [Shape(d, lambda k: aged(paint(len(k), NAVY, ((side[k] < .0075) * (t[k] > .2), TEAL), ((np.abs(side[k] - .0092) < .0011) * (t[k] > .2), YEL)), p[k]), lambda k: np.maximum(line(side[k] - .0108, .0006) * .6, line(np.abs(np.abs(a[k]) - np.pi) * .046, .0006) * .5), lambda k: woven(JERSEY, dim(op(k)), len(k))), Shape(pad, lambda k: aged(paint(len(k), A(60, 62, 92), (np.abs((an[k] - np.pi / 2) * .047) < .0045, YEL)), p[k]), lambda k: np.maximum(line(box2((an[k] - np.pi / 2) * .047, (u[k] - .505) * LG.len, .034, .047, .018) + .0045, .0008), line(np.abs((u[k] - .505) * LG.len) - .016, .0008)) * .8, woven(NYLON))]
SEAT2 = Turned([(.700, .060), (.735, .118), (.79, .136), (.845, .131), (.90, .114), (.935, .106)], [(.700, .030), (.735, .076), (.79, .091), (.845, .088), (.90, .079), (.935, .074)], [(.700, -.030), (.735, -.090), (.79, -.110), (.845, -.105), (.90, -.084), (.935, -.075)], 2.2)
def shorts_way(g): return [P.HP[g] + [0, .01, -.004], P.HP[g] * [1, 0, 1] + [g * .006, .745, .004], P.HP[g] * [1, 0, 1] + [g * .021, .655, .010]]
SH_ = Legs(P, 'shorts', SEAT2, (.0800, .0780, .0740, .0715), (.070, .069, .066, .060), way=shorts_way, over=lambda p: LG.cut(p) - .0085, long=lambda p: .02 + .05 * bell(p[:, 1], .80, .03), wide=.045, hold=lambda p: (p[:, 1] > .90), stiff=.34, seed=9, blend=.022)
def shorts(p):
    g = SH_.g(); x, y, z = p.T; d = np.maximum(g(p), .668 - y + 0 * x); who, t, a, r = SH_.which(p)
    cuff = np.maximum(np.abs(r - .0728) - .0066, np.abs(y - .674) - .0135) - .0022; waist = np.maximum(np.abs(SEAT2(p) - .002) - .0055, np.abs(y - .922 - .02 * z) - .0135) - .0015
    if PLAIN[0]: return [Shape(d, DENIM), Shape(cuff, DENIM), Shape(waist, DENIM)]
    fl = g.rest(p); X, Y, Z = fl.T; w2, t2, a2, _ = SH_.which(fl); side = np.abs(a2) * .079; fly = X - .004; slit = np.abs(X) - .066 - .55 * (.905 - Y); on = (Z > .02) & (Y > .836) & (Y < .905); pock = np.maximum(np.abs(np.abs(X) - .062) - .030, np.abs(Y - .812) - .034 + .18 * np.abs(np.abs(X) - .062)) + 9 * (Z > -.02); wash = .5 + .5 * speck(p, 34, 5); pale = np.clip(.45 * bell(y, .79, .05) * (np.abs(z) > .03) + .30 * wash * (.6 + .4 * speck(p, 90, 6)), 0, 1); frays = speck(np.c_[a * 9, 0 * a, 0 * a], 7, 2)
    def c_(k): return aged(lerp(np.tile(DENIM * .88, (len(k), 1)), A(206, 222, 240), pale[k] * .8), p[k], 1.6)
    def ln(k): return np.maximum.reduce([line(side[k] - .003, .0007) * .6, stitches(Y[k], side[k] - .0070) * .5, line(fly[k], .0008) * (Z[k] > 0) * .8, stitches(Y[k], fly[k] + .018) * (Z[k] > 0) * (Y[k] > .83) * .6, line(slit[k], .0012) * on[k], stitches(Y[k], slit[k] + .0045) * on[k] * .6, line(pock[k], .0008) * .8, stitches(X[k] + Y[k], pock[k] + .0035) * .6, line(X[k], .0008) * (Z[k] < -.02) * .6])
    return [Shape(d, c_, ln, lambda k: woven(CANVAS, dim(g.open(p[k])), len(k))), Shape(cuff, lambda k: aged(np.tile(A(198, 214, 234), (len(k), 1)), p[k], 1.8), lambda k: np.maximum(stitches(a[k] * .078, y[k] - .680) * .6, line(side[k], .0008) * .5), woven(CANVAS)), Shape(waist, lambda k: c_(k) * .94, lambda k: np.maximum(stitches(np.arctan2(x[k], z[k]) * .11, np.abs(y[k] - .922 - .02 * z[k]) - .0100) * .6, line(np.hypot(x[k] - .004, y[k] - .9245) - .0066, .0009) * (z[k] > 0)), woven(CANVAS))]
def bag(p):
    """A round-cornered bag on a webbing belt, worn to one side, with a ball in its pocket."""
    x, y, z = p.T; a = np.arctan2(x, z); b_ = np.maximum(np.abs(SEAT2(p) - .0105) - .0030, np.abs(y - .893 - .16 * x) - .0110) - .001; c = A(.092, .852, .100); n = unit(A(.60, .04, .80)); u = unit(np.cross([0, 1., 0], n)); q = p - c; U, V_, W = q @ u, q[:, 1], q @ n; body = np.maximum(box2(U, V_, .052, .034, .018), np.abs(W - .012) - .020) - .005; flap_ = np.maximum(box2(U, V_ - .012, .054, .026, .016), np.abs(W - .038) - .0025) - .002; ball = sphere(p, c + n * .030 + u * .052 + A(0, .018, 0), .0315); zip_ = line(V_ + .006, .0016); dot = np.hypot(U, V_ - .010)
    return [Shape(b_, lambda k: aged(np.tile(NAVY * 1.05, (len(k), 1)), p[k]), lambda k: stitches(a[k] * .12, np.abs(y[k] - .893 - .16 * x[k]) - .0078) * .6, woven(CANVAS)), Shape(body, lambda k: aged(np.tile(TEAL, (len(k), 1)), p[k]), lambda k: np.maximum(line(box2(U[k], V_[k], .052, .034, .018) + .003, .0009) * .7, zip_[k] * (W[k] > .02)), woven(CANVAS)), Shape(flap_, lambda k: aged(paint(len(k), TEAL * 1.12, (dot[k] < .0115, YEL), (dot[k] < .0060, CREAM)), p[k]), lambda k: stitches(U[k] + V_[k], box2(U[k], V_[k] - .012, .054, .026, .016) + .0045) * .6, woven(CANVAS)), Shape(ball, lambda k: paint(len(k), A(246, 206, 92), (np.abs(V_[k] - .018) < .0035, A(255, 250, 232))), lambda k: line(np.abs(V_[k] - .018) - .0045, .0007), GLOSS)]

# ---- big soft trainers on a thick sole, socks that have slid down
def shoe(g):
    z0 = .90; wide = 1.04
    def shapes(p):
        x, y, z, c, mid, foot = last(P, g, p, z0, .20, wide); q = np.c_[x, y, z]; wave = .004 * np.sin(z * 62 + .6)
        top = .050 + .008 * step(.08, .165, z) + .012 * step(-.01, -.065, z); sole = np.maximum(foot - .0135 - .0035 * np.cos((y - .024) * 105), np.maximum(-y, y - top)) - .003
        toe = ellipsoid(np.c_[x - mid, y, z], (0, .050, .104), (.0490, .0470, .0580)); body = limb(q, [(0, .074, -.022), (0, .080, .026), (0, .060, .092)], (.0470, .0460, .0410), 5)[0]; leg = np.maximum(limb(q, [(0, .076, -.014), (0, .176, -.006)], (.0450, .0465), 4)[0], y - .158 - .30 * np.maximum(-z, 0)); u = np.maximum(melt(melt(toe, body, .030), leg, .032), .034 - y)
        fr = lambda yy: np.interp(yy, [.07, .09, .115, .14, .18], [.093, .081, .0655, .0570, .0510]); tg = limb(q, [(0, .100, .068), (0, .150, .054), (0, .196, .066)], (.022, .021, .018), 5)[0]; tg = np.maximum(tg, np.abs(x) - .024); pad = np.hypot(np.hypot(x, z + .006) - .0445, y - .158 - .28 * np.maximum(-z, 0)) - .0125; pad = np.maximum(pad, z - .030); tab = np.maximum(box2(x, y - .172, .0095, .024, .006), np.abs(z + .062 - .10 * (y - .17)) - .0035) - .001; lc = np.minimum(laces(q, 4, .0245, .084, .0175, fr, .0032, .0036), bow(q, (0, .158, fr(.158) + .008), .024, .0030))
        sx = p[:, 0] - P.AN[g][0]; sz = p[:, 2] - P.AN[g][2]; rr = np.hypot(sx, sz + .004); sa = np.arctan2(sx, sz); sock = 9. * np.ones(len(p))
        for i, (yy, r, tk, sl) in enumerate(((.158, .0420, .0105, .10), (.176, .0430, .0110, -.12), (.195, .0410, .0100, .08), (.212, .0385, .0085, -.05))): sock = np.minimum(sock, np.hypot(rr - r - .0025 * np.sin(sa * 3 + i), p[:, 1] - yy - sl * sz - .002 * np.sin(sa * 2 + i * 2)) - tk) if i == 0 else melt(sock, np.hypot(rr - r - .0025 * np.sin(sa * 3 + i), p[:, 1] - yy - sl * sz - .002 * np.sin(sa * 2 + i * 2)) - tk, .006)
        if PLAIN[0]: return [Shape(e, CREAM) for e in (u * z0, sole * z0, tg * z0, pad * z0, tab * z0, lc * z0, sock)]
        cap = z > .104 - .9 * np.abs(x - mid)**2 / .05; heel = z < -.034 + .22 * (y - .06); sw = np.abs(y - .083 - .016 * np.sin((z - .02) * 48)) - .0085 * step(.085, .0, z) * step(-.045, -.01, z); sw = np.where((z < .085) & (z > -.04), sw, 9.); eye = (z > .036) & (z < .100) & (y > .078) & (np.abs(x) < .030); scuff = (step(.2, .8, speck(p, 60, 12)) * .5 + .15) * step(.075, .030, y)
        def col(k): return aged(lerp(paint(len(k), CREAM, (heel[k], YEL), (sw[k] < 0, TEAL), (cap[k], A(255, 214, 110)), (eye[k], A(255, 226, 150))), A(168, 150, 130), scuff[k] * .45), p[k])
        def ln(k): return np.maximum.reduce([line(z[k] - .104 + .9 * np.abs(x[k] - mid[k])**2 / .05, .0011) * (y[k] < .100), stitches(x[k], z[k] - .099 + .9 * np.abs(x[k] - mid[k])**2 / .05) * .6, line(z[k] + .034 - .22 * (y[k] - .06), .0011), line(sw[k], .0009) * .9, stitches(z[k], sw[k] - .0030) * .5, (np.hypot((x[k] * 110) % 1 - .5, (z[k] * 110) % 1 - .5) < .20) * (z[k] > .114) * .7])
        return [Shape(u * z0, col, ln, woven(LEATHER, kind=0.)), Shape(sole * z0, lambda k: lerp(paint(len(k), A(250, 246, 236), ((y[k] > .020 + wave[k]) & (y[k] < .030 + wave[k]), YEL), (y[k] < .011, NAVY)), A(160, 146, 130), scuff[k] * .7), lambda k: np.maximum(line(y[k] - top[k] + .0055, .0009) * .8, (np.abs((z[k] * 38) % 1 - .5) < .10) * (y[k] < .016) * .6)), Shape(tg * z0, lambda k: aged(paint(len(k), TEAL, (y[k] > .176, YEL)), p[k]), None, woven(NYLON)), Shape(pad * z0, YEL, None, woven(NYLON)), Shape(tab * z0, TEAL, lambda k: stitches(y[k], np.abs(x[k]) - .0062) * .7, woven(CANVAS)), Shape(lc * z0, A(255, 250, 240), None, woven(JERSEY)), Shape(sock, lambda k: aged(paint(len(k), A(240, 96, 80), (p[k, 1] > .206, CREAM)), p[k]), lambda k: (np.cos(sa[k] * 34) < -.45) * .45, woven(JERSEY))]
    return shapes

def parts():
    b = lambda *a: tuple(P.out(a)); O = P.body(); O.append(cel('puff', puff, b(-1.5, -1.2, -1.6), b(1.5, 1.7, 1.), .0075, 3000, 'head', ink=0, clear=True, detail=.5)); O.append(cel('band', band, b(-.9, .0, -1.1), b(.9, .95, .9), .0036, 3200, 'head', ink=.8)); O.append(cel('earrings', rings_, b(-.85, -.6, -.3), b(.85, -.25, .2), .0016, 700, 'head', ink=.4))
    O.append(cel('tee', tee, (-.17, .84, -.13), (.17, 1.30, .13), .0050, 4000, P.trunk_w)); O.append(cel('vest', vest, (-.19, .92, -.16), (.19, 1.32, .16), .0038, 15000, lambda p: P.top_w(p, .30), detail=1.15))
    for g, n in ((1, 'L'), (-1, 'R')):
        lo, hi = SL[g].C.min(0) - .06, SL[g].C.max(0) + .06; O.append(cel('sleeve' + n, sleeve(g), tuple(lo), tuple(hi), .0044, 5000, P.arm_w(g))); O.append(cel('arm' + n, P.bare_arm(g, .55, 1., (.038, .036, .0305, .0315, .0265, .0225)), tuple(np.minimum(P.EL[g], P.WR[g]) - .05), tuple(np.maximum(P.EL[g], P.WR[g]) + .05), .0036, 1600, P.arm_w(g)))
        O.append(cel('wrist' + n, wrist(g), tuple(P.WR[g] - .05), tuple(P.WR[g] + .05), .0020, 1400, 'fore' + n, ink=.5)); O.append(cel('shoe' + n, shoe(g), (P.AN[g][0] - .09, -.01, -.10), (P.AN[g][0] + .09, .24, .19), .0034, 9500, P.boot_w(g, .085, .03), detail=1.3))
    O += P.hands(L=dict(polish=A(255, 204, 70)), R=dict(polish=A(255, 204, 70))); O.append(cel('leggings', leggings, (-.2, .15, -.13), (.2, .95, .13), .0050, 9000, P.leg_w)); O.append(cel('shorts', shorts, (-.2, .64, -.14), (.2, .95, .14), .0044, 7500, P.leg_w)); O.append(cel('bag', bag, (-.14, .80, -.13), (.18, .93, .17), .0032, 5200, lambda p: (lambda k: dict(bag=k))(.7 * step(.085, .100, p[:, 2] + .25 * p[:, 0]) * (p[:, 0] > 0)))); return O
if __name__ == '__main__': P.bake(parts, 1.66, 62000)
