"""
Desmond Hale: Thalgrim's brawler, and the oldest of them: tall, straight-backed, deep brown skin, silver locs drawn half up
and held by a ring, a trimmed beard, eyes like ice under heavy brows. A long navy coat cut by a good tailor, a waistcoat with
a watch chain, a sea-green cravat, one hand always behind his back.
"""
from figure import *
NAVY, NAVYL, TEAL, GOLD, SHIRT, VESTC, GREYC, BLACK, LINING = A(46, 54, 78), A(66, 76, 104), A(44, 138, 138), A(214, 176, 100), A(240, 242, 246), A(116, 128, 146), A(70, 76, 92), A(34, 32, 40), A(52, 128, 136)

P = Person(who='desmond', S=.158, HC=(0, 1.716, .014),
    F=Head(wide=[(-.05, .698), (-.18, .668), (-.32, .628), (-.44, .590), (-.55, .536), (-.65, .456), (-.74, .366), (-.82, .286), (-.89, .190), (-.935, .110), (-.955, .0)], front=[(-.10, .580), (-.24, .588), (-.36, .594), (-.47, .580), (-.55, .586), (-.63, .562), (-.71, .566), (-.79, .566), (-.88, .530), (-.955, .445)], back=[(-.955, .41)], nose=(-.425, .732), bridge_r=(.020, .028, .046), wings=(.052, .058), ear=.20),
    eyes=Eyes(at=(.292, -.150), size=(.92, .70), slant=.00, iris=(.0, -.012, .098, .112), lash=(.008, .018, .022, .022, .018, .008), wing=(.246, .012), crease=[(-.130, .088), (-.030, .128), (.090, .136), (.200, .080)]),
    mouth=Mouth(at=(0, -.655), size=(1.08, .90)), iris=dict(dark=(36, 84, 120), mid=(104, 176, 206), pale=(222, 246, 250), rays=33, pupil=(.28, .32), lights=((-.34, .40, .18, 1.2), (.38, -.36, .08, 1.)), rim=.45),
    SKIN=A(122, 82, 64), RED=A(142, 70, 56), DEEP=A(80, 50, 44), PALE=A(172, 124, 98), LIP=A(140, 76, 66), DOT=A(96, 56, 40), NAIL=A(206, 156, 130), rosy=.35, lips=(.62, .165, .046), crease=(.20, .05, .05),
    shoulder=(.164, 1.446, -.020), arm=(.280, .256), hip=(.076, .985, 0.), knee=(.088, .545, .014), ankle=(.092, .112, -.016), hand=1.14, neck=(.066, .0560, .0560),
    brow=[(.072, .000), (.080, .072), (.300, .150), (.540, .126), (.320, .078)], browcol=A(116, 116, 128), BASE=A(150, 154, 168), SHEEN=A(226, 230, 238), ramp=((-.20, .30, (112, 116, 134), .55), (.42, .62, (236, 240, 246), .5)), hairline=(.56, 1.25, .40),
    more=dict(tailL=(None, (.110, .955, -.03)), tailR=(None, (-.110, .955, -.03)), tail2L=('tailL', (.150, .700, -.04)), tail2R=('tailR', (-.150, .700, -.04)), chain=('spine', (.030, 1.180, .125))),
    loose=dict(tailL=('body', (.035, -.25, -.01), 60, .5, dict(hang=.45, leg='L', follow=.55)), tailR=('body', (-.035, -.25, -.01), 60, .5, dict(hang=.45, leg='R', follow=.55)), tail2L=('tailL', (.02, -.24, -.01), 34, 1.0, dict(hang=.55)), tail2R=('tailR', (-.02, -.24, -.01), 34, 1.0, dict(hang=.55)), chain=('spine', (.03, -.03, .005), 120, .1, dict(hang=.5)), hairB=('head', (0, -.20, -.04), 46, .8), hairL=('head', (.03, -.22, 0), 50, .7), hairR=('head', (-.03, -.22, 0), 50, .7), hairT=('head', (0, .04, -.05), 200, .2)))
P.scalpcol = A(104, 82, 74)

# ---- locs: each a rope of its own, no two of a length; the upper ones drawn back through a silver ring
KNOT = A(0, .56, -1.06)
def locs():
    L = []; r = np.random.default_rng(31); a = lambda *k, **o: L.append(lock(*k, **o))
    def rop(b, w, pts, tip, high=.05, **o):   # a little crooked, thick and thin, as they grow
        c = P.over(pts, high); n = len(c); k = np.linspace(0, 1, n); wv = np.cumsum(r.normal(0, .011, c.shape), 0); wv = wv - wv[0] - (wv[-1] - wv[0]) * k[:, None] * .4; c = c + wv * np.clip(k * 2 - .5, 0, 1)[:, None]; m = max(12, int(np.linalg.norm(np.diff(c, axis=0), axis=1).sum() / .105)); pf = 1 + r.uniform(-.15, .13, m); pf[0] *= .7; pf[-1] *= .55; a(b, w * r.uniform(.84, 1.18), c, tip, tuple(pf), rows=m + 2, sides=7, deep=1.0, tint=int(r.choice((0, 0, 0, 1, 2))), **o)
    for row, (y0, n, half) in enumerate(((.55, 10, 60), (.70, 10, 76), (.86, 8, 88), (.97, 7, 110))):   # drawn back from the brow
        for i in range(n):
            az = np.radians(np.interp(i, [0, n - 1], [-half, half]) + r.uniform(-3, 3)); rad = np.sqrt(max(.03, 1 - (y0 / 1.02)**2)) * .80; s0 = A(rad * np.sin(az), y0 - .05 * abs(np.sin(az)), rad * np.cos(az) * .98 - .06); mid = A(s0[0] * .95, .99 - .42 * s0[0]**2, -.42); rop('hairT' if row > 1 else 'head', .074, [s0, (s0 + mid) / 2 + A(0, .10, 0), mid, KNOT + A(s0[0] * .30, .10 + .04 * r.uniform(-1, 1), .18), KNOT + A(s0[0] * .12, .0, .04)], .0, (.010, .060, .065, .070, .09))
    for i in range(12):   # out of the ring, over the back of the head
        an = 2 * np.pi * i / 12; o = A(np.cos(an) * .10, np.sin(an) * .10, 0) * (1 if i < 8 else .4); ln = r.uniform(.95, 1.75); rop('hairB', .072, [KNOT + o * .8 + A(0, 0, .05), KNOT + o + A(0, .02, -.14), KNOT + o * 2.0 + A(0, -.18, -.28), KNOT + o * 2.9 + A(0, -.62, -.28), KNOT + o * 3.4 + A(0, -ln, -.16 + .10 * r.uniform(-1, 1))], r.uniform(.5, .9), .14)
    for lay, (y0, n, out) in enumerate(((.56, 17, .13), (.28, 15, .09), (.0, 12, .05), (.78, 13, .16))):   # the lower ones, to the shoulders and not one as long as the next
        for i in range(n):
            lim = (80, 92, 120, 74)[lay]; az = np.interp(i, [0, n - 1], [lim, 360 - lim]) + r.uniform(-6, 6); z = (az + 180) % 360 - 180; t = np.radians(az); s_, c_ = np.sin(t), np.cos(t); ln = -1.06 - .42 * bell(abs(z), 180, 70) + r.uniform(-.30, .26) + .10 * (lay % 3); rt = .86 * np.sqrt(1 - (y0 / 1.04)**2); fl = r.uniform(-.06, .16); q = lambda rr, y, tw=0.: (rr * np.sin(t + tw), y, rr * np.cos(t + tw) * 1.02 - .10); tw = r.uniform(-.12, .12)
            rop('hairB' if abs(z) > 132 else 'hairL' if z > 0 else 'hairR', .075, [q(rt, y0), q(rt + .16, y0 - .08), q(.95, min(y0 - .40, -.06)), q(.93, -.56, tw * .5), q(.90 + fl, ln, tw)], r.uniform(.4, .9), (.012, out, out, .05, .05))
    for g, ln in ((1, -.98), (-1, -.72)): rop('hairL' if g > 0 else 'hairR', .060, [(g * .60, .46, .40), (g * .76, .32, .44), (g * .80, -.06, .43), (g * .79, -.46, .42), (g * .74, ln, .42)], .8, (.012, .05, .05, .05))   # one by each temple
    return L
P.tints = [(A(112, 114, 130), A(182, 186, 200)), (A(176, 178, 188), A(240, 242, 246))]
P.hair(locs(), strays=0, deep=1.0); P.flow = .25
def rings(p):
    """The ring his hair goes through, cuffs on single locs, a small ring in the ear."""
    q = P.loc(p); v = q - KNOT + [0, 0, .06]; r = np.hypot(v[:, 0], v[:, 1]); big = np.maximum(np.abs(r - .205) - .030, np.abs(v[:, 2]) - .075) - .012; d = np.full(len(p), 9.)
    for (x, y, z) in ((.795, -.30, .43), (-.795, -.34, .43), (-.785, -.44, .425)): d = np.minimum(d, np.maximum(np.abs(np.hypot(q[:, 0] - x, q[:, 2] - z) - .074) - .016, np.abs(q[:, 1] - y) - .040) - .004)
    e = np.hypot(np.hypot(q[:, 1] + .395, q[:, 2] + .060) - .048, q[:, 0] - .735) - .013; a = np.arctan2(v[:, 0], v[:, 1]); return [Shape(big * P.S, lambda k: np.tile(A(196, 202, 212), (len(k), 1)), lambda k: np.maximum(line(np.abs(v[k, 2]) - .052, .008), line(np.abs(((a[k] * 2.5) % 1) - .5) * .4 - .5 * np.abs(v[k, 2]) - .05, .010) * (np.abs(v[k, 2]) < .05)) * .6, GLOSS), Shape(np.minimum(d, e) * P.S, GOLD, None, GLOSS)]
BEARD = A(92, 90, 100)
def mark(q, t, front):   # a trimmed beard with silver in it; lines at the eyes that come from looking over water
    x, y, z = q.T; m = np.abs(x); h = speck(q * [1.6, .5, 1], 62, 5); g = speck(q * [1.6, .5, 1], 150, 2); my = -.655
    chin = poly(m, y, [(.0, -.765), (.070, -.755), (.155, -.735), (.185, -.640), (.170, -.545), (.205, -.540), (.235, -.650), (.285, -.760), (.260, -.990), (0, -1.02)]); mous = poly(m, y, [(.016, -.535), (.110, -.512), (.215, -.560), (.235, -.650), (.190, -.640), (.150, -.585), (.030, -.580)]); soul = poly(m, y, [(0, -.728), (.030, -.732), (.022, -.775), (0, -.79)])
    w = np.minimum.reduce([chin, mous, soul]); t(BEARD * .62, .92 * inside(w + .018 * h, .016) * front); t(A(196, 198, 208), .62 * inside(w + .020, .014) * step(.05, .45, g) * front * (.35 + .65 * step(-.72, -.92, y))); t(BEARD * .5, .28 * inside(poly(m, y, [(.60, -.10), (.72, -.10), (.60, -.62), (.30, -.90), (.24, -.80), (.52, -.55)]) + .02 * h, .05) * (z > -.1))
    for a, b in (((.545, -.135), (.625, -.095)), ((.550, -.175), (.640, -.170)), ((.540, -.210), (.620, -.240))): t(P.DEEP, .55 * (1 - step(.004, .010, np.abs(poly(m, y, [a, b, (b[0], b[1] + .002), (a[0], a[1] + .002)])))) * (z > .05))
    t(P.DEEP, .50 * (1 - step(.005, .013, np.abs(m - .235 - .16 * (-.45 - y) - .25 * np.maximum(-.52 - y, 0) * 0))) * (y < -.45) * (y > -.60) * front); t(P.DEEP, .30 * (1 - step(.005, .012, np.abs(y - .330 + .10 * x**2))) * (m < .26) * front)
P.marks = mark

# ---- shirt, cravat, waistcoat
SHT = Turned([(1.34, .140), (1.40, .136), (1.450, .116), (1.490, .074)], [(1.34, .100), (1.40, .082), (1.450, .060), (1.490, .046)], [(1.34, -.10), (1.40, -.092), (1.450, -.080), (1.490, -.062)], 2.2)
def shirt(p):
    """A standing collar, and a cravat folded into it with a pin."""
    x, y, z = p.T; a = np.arctan2(x, z + .016); r = np.hypot(x, (z + .016) * .96); d = np.maximum(SHT(p), 1.345 - y); st = np.maximum(np.abs(r - .0655 - .06 * (y - 1.50)) - .0036, np.maximum(1.470 - y, y - 1.538 + .020 * (np.abs(a) < .5) * (1 - np.abs(a) * 2))) - .0012; gap_ = np.abs(a) * .066 - .012 - .18 * np.maximum(y - 1.505, 0); st = np.maximum(st, -gap_)
    wr = np.hypot(np.maximum(np.abs(y - 1.478 + .014 * np.cos(a)) - .012, 0), r - .0715) - .0105 + .0022 * np.sin((y - 1.478) * 480 + 2 * np.sin(a * 2)); kn = ellipsoid(p, (0, 1.452, .066), (.0250, .0200, .0170)) + .0020 * np.sin(x * 300 + 1.0); K = curve([(0, 1.452, .066), (0, 1.424, .084), (.002, 1.380, .096), (.002, 1.315, .101)], 9); i = cKDTree(K).query(p)[1]; T = unit(np.gradient(K, axis=0))[i]; v = p - K[i]; t = i / (len(K) - 1); w_ = np.interp(t, [0, .25, 1], [.018, .032, .036]); nz = np.cross(unit(np.cross(T, [0, 0, 1.])), T); fo = .0052 * np.sin(x * 210 + .9 * np.sin(y * 40)) * step(0, .2, t); fall = np.hypot(np.maximum(np.abs(x) - w_, 0), np.maximum(np.abs((v * nz).sum(1) - fo) - .0070, 0)) - .0040; fall = np.maximum(fall, np.abs((v * T).sum(1)) - .010); pin = ellipsoid(p, (.003, 1.408, .101), (.0062, .0062, .0050)); ring_ = np.hypot(np.hypot(x - .003, y - 1.404) - .0066, z - .098) - .0016
    sat = lambda k: np.tile(TEAL, (len(k), 1)) * (1 + .10 * np.sin(x[k] * 210 + .9 * np.sin(y[k] * 40)) + .03 * speck(p[k], 200, 2))[:, None]; dm = (np.hypot(((x + y) * 62) % 1 - .5, ((x - y) * 62) % 1 - .5) < .17)
    return [Shape(d, SHIRT, None, woven(CANVAS)), Shape(st, SHIRT, lambda k: stitches(a[k] * .066, y[k] - 1.530) * .4, woven(CANVAS)), Shape(melt(melt(wr, kn, .006), fall, .006), lambda k: np.where(dm[k][:, None], lerp(sat(k), GOLD, .55), sat(k)), None, (.45, 1.)), Shape(pin, A(188, 232, 246), None, GLOSS), Shape(ring_, GOLD, None, GLOSS)]
WC = Turned([(1.015, .126), (1.06, .128), (1.14, .132), (1.24, .146), (1.33, .156), (1.40, .148), (1.450, .118), (1.475, .090)], [(1.015, .096), (1.06, .098), (1.14, .101), (1.24, .113), (1.33, .114), (1.40, .094), (1.450, .070), (1.475, .058)], [(1.015, -.094), (1.06, -.096), (1.14, -.100), (1.24, -.112), (1.33, -.118), (1.40, -.108), (1.450, -.092), (1.475, -.080)], 2.25)
def waistcoat(p):
    x, y, z = p.T; m = np.abs(x); s = WC(p) + .0016 * np.sin(y * 130 + 9 * m) * bell(y, 1.12, .05); vee = np.where(z > 0, .004 + .070 * step(1.285, 1.475, y) - m, -9.); low = y - 1.030 + .30 * np.maximum(.045 - m, 0) * (z > 0) * 1.0 + .018 * (z < 0) * 0; d = np.maximum(np.maximum(np.abs(s) - .0055, vee), np.maximum(-low, y - 1.470)) - .0012; lap = np.maximum(np.maximum(np.abs(s - .0052) - .0032, np.abs(vee + .020 - .012 * step(1.30, 1.38, y)) - .019), np.maximum(1.292 - y, y - 1.462)) - .0010 + 9 * (z < 0); but = np.full(len(p), 9.)
    for yy in (1.270, 1.222, 1.174, 1.126, 1.078): zf = WC.at(np.array([yy]))[1][0]; q = p - A(.006, yy, zf + .007); but = np.minimum(but, np.maximum(np.hypot(q[:, 0], q[:, 1]) - .0078, np.abs(q[:, 2]) - .0040) - .0008)
    a = np.arctan2(x, z); tw = np.sin((x + y) * 900) * .03 + np.sin((x * 3.1 + y * .4) * 260) * .02; pk = np.minimum(np.abs(y - 1.118 + .12 * m), np.abs(y - 1.345 + .12 * m) + 9 * (x < 0)); on = (np.abs(m - .078) < .026) & (z > 0); K = curve([(.006, 1.172, .112), (.030, 1.140, .121), (.058, 1.120, .116), (.084, 1.118, .098)], 9); kd = cKDTree(K).query(p); lk = np.abs(np.hypot(kd[0], .004 * np.sin(kd[1] * 1.6)) - .0026) - .0015; fob = np.maximum(np.hypot(x - .046, (y - 1.100) * 1.0) - .0105, np.abs(z - .1225) - .0030) - .001
    return [Shape(d, lambda k: aged(np.where((s[k] < -.002)[:, None], LINING, np.tile(VESTC, (len(k), 1)) * (1 + tw[k])[:, None]), p[k], .8), lambda k: np.maximum.reduce([line(pk[k], .0016) * on[k], stitches(x[k], pk[k] - .0052) * on[k] * .6, stitches(y[k], vee[k] + .0065) * (z[k] > 0) * (y[k] < 1.30) * .5, line(np.abs(x[k] + .030) * 1. - 0, .0006) * 0 * y[k], line(np.abs(np.abs(a[k]) - 1.5) * .14, .0008) * .5]), woven(CANVAS)), Shape(lap, lambda k: aged(np.tile(VESTC * .86, (len(k), 1)), p[k]), lambda k: stitches(y[k], vee[k] + .034 - .012 * step(1.30, 1.38, y[k])) * .5, woven(CANVAS)), Shape(but, A(60, 62, 78), None, GLOSS), Shape(lk, GOLD, None, GLOSS), Shape(fob, GOLD, lambda k: line(np.hypot(x[k] - .046, y[k] - 1.100) - .0070, .0008) * .8, GLOSS)]

# ---- the coat: close at the waist, wide at the hem, open all the way down
CT = Turned([(.460, .236), (.520, .232), (.58, .224), (.70, .200), (.82, .176), (.92, .160), (1.02, .150), (1.10, .147), (1.20, .157), (1.32, .176), (1.395, .174), (1.440, .150), (1.478, .104), (1.498, .078)], [(.460, .186), (.520, .182), (.58, .176), (.70, .158), (.82, .140), (.92, .128), (1.02, .120), (1.10, .116), (1.20, .125), (1.32, .128), (1.395, .112), (1.440, .088), (1.478, .066), (1.498, .054)], [(.460, -.216), (.520, -.212), (.58, -.204), (.70, -.178), (.82, -.152), (.92, -.132), (1.02, -.114), (1.10, -.110), (1.20, -.124), (1.32, -.134), (1.395, -.126), (1.440, -.108), (1.478, -.090), (1.498, -.080)], 2.25)
def under(p):
    lg = np.minimum(*[limb(p, [P.HP[g] + [0, -.02, 0], P.KN[g], P.KN[g] - [0, .2, 0]], (.100, .088, .080), 5)[0] for g in (1, -1)]); return np.maximum(np.minimum(np.minimum(np.maximum(WC(p) - .010, .99 - p[:, 1]), lg), np.maximum(CT(p) + .034, .99 - p[:, 1])), .505 - p[:, 1])
CG = P.sew('coat', lambda: sew(lambda p: CT(p) + .0125 * np.sin(np.arctan2(p[:, 0], p[:, 2]) * 7 + 1.2) * step(.98, .62, p[:, 1]), under, (-.29, .44, -.27), (.29, 1.53, .24), long=lambda p: .010 + .05 * bell(p[:, 1], 1.10, .05) + .03 * bell(p[:, 1], 1.30, .05), wide=lambda p: .020 + .10 * step(1.0, .60, p[:, 1]), hold=lambda p: p[:, 1] > 1.40, stiff=.42, span=3.4, seed=101, uneven=.5, cell=.0066))
def open_(y): return np.interp(y, [.52, .80, 1.02, 1.14, 1.30, 1.42, 1.50], [.110, .074, .052, .048, .066, .078, .066])
def coat(p):
    x, y, z = p.T; m = np.abs(x); G = CG(); s = G(p); gape = np.where(z > 0, open_(y) - m, -9.); hem = .535; vent = np.where((z < 0) & (y < .93), .0035 - m, -9.); d = np.maximum(np.maximum(np.maximum(np.abs(s) - .0052, gape * .85), vent), np.maximum(y - 1.480, hem - y)) - .0014
    f = G.rest(p); X, Y, Z = f.T; fa = np.arctan2(X, Z); out_ = s > -.001; e = -gape; piv = np.interp(Y, [1.10, 1.16, 1.34, 1.385, 1.40, 1.48], [.0, .030, .082, .092, .060, .050]); notch = slash(e - .060, Y, 1.398, .006, .05, 0); lapel = np.maximum(np.maximum(np.abs(s - .0082) - .0036, np.maximum(e - piv, -e - .0016)), np.maximum(1.10 - Y, Y - 1.470)) - .0012 + 9 * (Z < 0); lapel = np.maximum(lapel, -(np.maximum(np.abs(Y - 1.396 + .30 * (e - .06)) - .0045, .045 - e) + .001)); a = np.arctan2(x, z + .018); r = np.hypot(x, (z + .018) * .97); col = np.maximum(np.maximum(np.abs(r - .0850 - .34 * (1.512 - y)) - .0048, np.abs(y - 1.486) - .0250), .30 - np.abs(a) * 1.0) - .0016
    princess = np.abs(np.abs(fa) - np.where(Z > 0, .98, np.pi - .66)) * .16; side = np.abs(np.abs(fa) - 1.70) * .17; wst = Y - 1.062; fl = np.maximum(box2((np.abs(fa) - 1.02) * .17, Y - 1.000 + .0, .050, .0215, .006), np.abs(s - .0090) - .0034) - .0010 + 9 * (Z < 0); but = np.full(len(p), 9.)
    for g in (1, -1):
        for yy in (1.190, 1.130): xx = g * (open_(np.array([yy]))[0] + .046); but = np.minimum(but, np.maximum(np.hypot(x - xx, y - yy) - .0115, np.abs(s - .0095) - .0045) - .0012 + 9 * (z < 0))
    mb = np.minimum(*[np.maximum(box2(x - g * .020, y - 1.062, .012, .011, .003), np.abs(z - CT.at(np.array([1.062]))[2][0] + .006) - .0035) for g in (1, -1)]) - .0006
    wave = np.minimum.reduce([np.abs(Y - .575 - .012 * i - .010 * np.abs(((fa * 7.5 + .5 * i) % 1) - .5)) for i in range(2)])
    def cloth_(k): return aged(np.tile(NAVY, (len(k), 1)) * (1 + .05 * np.sin((X[k] * 1.0 + Y[k]) * 1100))[:, None], p[k], 1.1)
    def lin(k): return np.tile(LINING, (len(k), 1)) * (1 + .10 * np.sin(Y[k] * 60 + 3 * np.sin(fa[k] * 4)))[:, None]
    def c_(k): return np.where(out_[k][:, None], paint(len(k), cloth_(k), (wave[k] < .0016, GOLD * .9)), lin(k))
    def ln(k): return out_[k] * np.maximum.reduce([line(princess[k], .0008) * .6, line(side[k], .0008) * .5, line(wst[k], .0009) * (np.abs(fa[k]) > 1.5) * .6, stitches(Y[k], e[k] - .0060) * .4, line(X[k], .0009) * (Z[k] < 0) * .7, stitches(fa[k] * .2, Y[k] - hem - .012) * .5])
    velvet = lambda k: np.tile(NAVY * .62, (len(k), 1)) * (1 + .06 * speck(p[k], 240, 2))[:, None]
    return [Shape(d, c_, ln, lambda k: np.c_[np.where(out_[k], 0., .45), np.where(out_[k], dim(G.open(p[k]), .7), .6), np.where(out_[k], FLEECE, 1.)]), Shape(lapel, lambda k: aged(np.tile(NAVYL, (len(k), 1)), p[k]), lambda k: np.maximum(stitches(Y[k], np.minimum(piv[k] - e[k], 9) - .0060) * .5, 0), (.45, 1.)), Shape(col, velvet, None, woven(FLEECE)), Shape(fl, cloth_, lambda k: stitches(fa[k] * .17, np.abs(Y[k] - 1.000) - .0160) * .5, woven(FLEECE)), Shape(np.minimum(but, mb), GOLD, lambda k: line(but[k] + .0035, .0010) * .5, GLOSS)]
def coat_w(p):
    o = P.top_w(p, .5); k = step(.990, .840, p[:, 1]); l = step(-.07, .07, p[:, 0]); k2 = step(.780, .620, p[:, 1]) * k; return {a: w * (1 - k) for a, w in o.items()} | dict(tailL=(k - k2) * l * .92, tailR=(k - k2) * (1 - l) * .92, tail2L=k2 * l, tail2R=k2 * (1 - l))
SL = {}
for g, n in ((1, 'L'), (-1, 'R')):
    f_ = P.HM[g][:, 1]; e_ = P.WR[g] - .014 * f_; SL[g] = Tube(P, 'sleeve' + n, [P.SH[g] + [-g * .016, -.010, 0], (P.SH[g] + P.EL[g]) / 2 + [g * .004, .004, -.004], P.EL[g], (P.EL[g] + e_) / 2, e_], (.0640, .0630, .0560, .0530, .0500, .0480), (.052, .049, .042, .038, .034), long=lambda t: .012 + .07 * bell(t, .52, .08) + .02 * bell(t, .9, .08), wide=.035, hold=(.05, .93), sign=g, stiff=.34, span=3.0, seed=111 + g)
def sleeve(g):
    e_ = SL[g].C[-1]; f_ = P.HM[g][:, 1]; n = 'sleeveL' if g > 0 else 'sleeveR'
    def shapes(p):
        d, t, a, L, op = SL[g].at(p) if not PLAIN[0] else (P.sewn[n]()(p),) + (None,) * 4; q = (p - e_) @ f_; v = p - e_ - q[:, None] * f_; r = np.linalg.norm(v, axis=1); b = np.arctan2(v @ P.HM[g][:, 0], v @ P.HM[g][:, 2]); d = cut(d, np.maximum(r - .0400, -.03 - q), .004); cf = np.maximum(np.abs(r - .0520 - .05 * (q + .04)) - .0042, np.abs(q + .046) - .0420) - .0018; sh = np.maximum(np.abs(r - .0365) - .0040, np.abs(q - .004) - .0125) - .0012; bt = np.full(len(p), 9.)
        for qq in (-.070, -.048, -.026): bt = np.minimum(bt, np.hypot(np.hypot(ang(b + g * 1.2) * .054, q - qq), (r - .0555 - .05 * (qq + .04)) * 1.5) - .0060)
        if PLAIN[0]: return [Shape(d, NAVY), Shape(cf, NAVY), Shape(sh, SHIRT), Shape(bt, GOLD)]
        seam = np.abs(np.abs(a) - 2.6) * .055; cl = lambda k: aged(np.tile(NAVY, (len(k), 1)) * (1 + .05 * np.sin((p[k, 0] + p[k, 1]) * 1100))[:, None], p[k], 1.1); return [Shape(d, cl, lambda k: line(seam[k], .0008) * .6, lambda k: woven(FLEECE, dim(op(k), .7), len(k))), Shape(cf, lambda k: np.where((r[k] < .0505 + .05 * (q[k] + .04))[:, None], LINING, cl(k) * .92), lambda k: np.maximum(stitches(b[k] * .05, np.abs(q[k] + .046) - .0360) * .5, 0), woven(FLEECE)), Shape(sh, SHIRT, None, woven(CANVAS)), Shape(bt, GOLD, None, GLOSS)]
    return shapes

# ---- pressed trousers, polished shoes
SEAT = Turned([(.880, .058), (.912, .114), (.965, .130), (1.01, .126), (1.06, .121), (1.09, .118)], [(.880, .030), (.912, .078), (.965, .092), (1.01, .093), (1.06, .090), (1.09, .088)], [(.880, -.030), (.912, -.090), (.965, -.108), (1.01, -.104), (1.06, -.092), (1.09, -.088)], 2.2)
TR = Legs(P, 'trousers', SEAT, (.0800, .0770, .0700, .0620, .0600, .0580, .0560, .0545), (.066, .064, .056, .047, .045, .043, .037, .034), long=lambda p: .012 + .04 * bell(p[:, 1], .545, .06) + .09 * bell(p[:, 1], .165, .03), wide=.028, hold=lambda p: (p[:, 1] > 1.04) | (p[:, 1] < .135), top=1.07, foot=.000, stiff=.34, span=3.2, seed=121)
def trousers(p):
    if PLAIN[0]: return [Shape(np.maximum(TR.g()(p), np.maximum(p[:, 1] - 1.07, .100 - p[:, 1])), GREYC)]
    d, f, who, t, a, L, op = TR.at(p); d = np.maximum(d, .100 - p[:, 1]); cr = np.minimum(np.abs(ang(a - np.pi / 2)), np.abs(ang(a + np.pi / 2))) * .06; side = np.abs(a) * .066; st = np.sin(a * 62) > .93; return [Shape(d, lambda k: aged(np.tile(GREYC, (len(k), 1)) * (1 + .10 * st[k])[:, None], p[k], .9), lambda k: np.maximum(line(cr[k], .0011) * .55 * (t[k] > .12), line(side[k], .0007) * .5), lambda k: woven(CANVAS, dim(op(k)), len(k)))]
def shoe(g):
    z0 = 1.02
    def shapes(p):
        x, y, z, c, mid, foot = last(P, g, p, z0, .18, .90); z_ = np.where(z > .09, .09 + (z - .09) * .86, z); q = np.c_[x, y, z_]; hl = z < -.002; top = .0135 + .0085 * hl; sole = np.maximum(np.hypot(np.maximum(foot, 0), 0) - .0045, np.maximum(-y + .010 * ((z > -.002) & (z < .032)), y - top)) - .0015; toe = ellipsoid(np.c_[x - mid, y, z_], (0, .034, .104), (.0400, .0320, .0560)); body = limb(q, [(0, .058, -.022), (0, .060, .026), (0, .040, .092)], (.0385, .0375, .0320), 5)[0]; leg = np.maximum(limb(q, [(0, .060, -.016), (0, .130, -.014)], (.0385, .0390), 4)[0], y - .098); u = np.maximum(melt(melt(toe, body, .026), leg, .030), .010 - y); fr = lambda yy: np.interp(yy, [.05, .070, .088, .11], [.078, .060, .0450, .0380]); lc = laces(q, 3, .0150, .060, .0125, fr, .0020, .0022); tipc = z - .098 + 5 * (x - mid)**2
        return [Shape(u * z0, lambda k: np.tile(A(44, 34, 38), (len(k), 1)) * (1 + .30 * step(.06, .0, y[k]) * (z[k] > .10))[:, None], lambda k: np.maximum.reduce([line(tipc[k], .0010) * (y[k] < .07), (np.hypot((x[k] * 170) % 1 - .5, 0) < .24) * (np.abs(tipc[k] - .0045) < .0016) * (y[k] < .07), line(np.abs(np.abs(x[k]) - .020) - .0, .0009) * (y[k] > .058) * (z[k] > .03) * .8, line(z[k] + .030 - .30 * np.maximum(y[k] - .05, 0), .0009) * (y[k] < .08)]), GLOSS), Shape(sole * z0, lambda k: paint(len(k), BLACK, ((y[k] > top[k] - .0035), A(120, 84, 62))), None), Shape(lc * z0, BLACK * 1.2, None, woven(JERSEY))]
    return shapes

def parts():
    b = lambda *a: tuple(P.out(a)); O = P.body(); O.append(cel('rings', rings, b(-.95, -.6, -1.35), b(.95, .95, .6), .0022, 1800, lambda p: dict(head=1.), ink=.5))
    O.append(cel('shirt', shirt, (-.16, 1.33, -.12), (.16, 1.56, .15), .0034, 6500, 'chest')); O.append(cel('waistcoat', waistcoat, (-.18, 1.0, -.14), (.18, 1.49, .14), .0040, 9000, P.trunk_w, detail=1.1)); O.append(cel('coat', coat, (-.27, .51, -.25), (.27, 1.53, .22), .0050, 20000, coat_w, detail=1.1))
    for g, n in ((1, 'L'), (-1, 'R')): O.append(cel('sleeve' + n, sleeve(g), tuple(SL[g].C.min(0) - .07), tuple(SL[g].C.max(0) + .07), .0044, 7000, P.arm_w(g))); O.append(cel('shoe' + n, shoe(g), (P.AN[g][0] - .08, -.01, -.10), (P.AN[g][0] + .08, .12, .18), .0032, 5000, P.boot_w(g, .025, .025), detail=1.2))
    gl = dict(fingers=1., thick=.0030, cuff=-.050, col=A(74, 62, 66), trim=A(74, 62, 66)); O += P.hands(R=dict(glove=gl), L=dict(glove=gl)); O.append(cel('trousers', trousers, (-.2, .09, -.13), (.2, 1.08, .13), .0052, 9000, P.leg_w)); return O
if __name__ == '__main__': P.bake(parts, 1.90, 66000)
