"""
Soren Vale: Aeryx's brawler. Long and lean; moss-green hair the wind has thrown across to one side, cropped close over the
other ear; narrow jade eyes, a straight nose. A light wind jacket under the webbing of a glider's harness, a scarf that is
never still, close trousers, laced boots.
"""
from figure import *
STONE, MOSS, LIME, INK, WEB, SKYC, STEEL = A(226, 228, 214), A(104, 128, 100), A(190, 222, 96), A(42, 52, 60), A(58, 66, 74), A(132, 204, 190), A(150, 160, 170)

P = Person(who='soren', S=.160, HC=(0, 1.690, .014),
    F=Head(wide=[(-.05, .690), (-.18, .642), (-.32, .586), (-.44, .524), (-.55, .444), (-.65, .350), (-.74, .252), (-.80, .176), (-.86, .108), (-.905, .060), (-.925, .0)], front=[(-.24, .586), (-.36, .586), (-.47, .566), (-.55, .566), (-.63, .538), (-.71, .544), (-.79, .542), (-.86, .508), (-.925, .430)], back=[(-.925, .41)], nose=(-.420, .745), bridge_r=(.018, .018, .024), ear=.195),
    eyes=Eyes(at=(.292, -.140), size=(1.02, .80), slant=.11, iris=(-.006, -.018, .100, .126), lash=(.012, .026, .032, .034, .036, .016), wing=(.276, .050), crease=[(-.130, .096), (-.030, .138), (.090, .150), (.200, .110)]),
    mouth=Mouth(at=(0, -.620), size=(.92, .90)), iris=dict(dark=(14, 58, 50), mid=(40, 140, 108), pale=(178, 236, 178), rays=29, pupil=(.27, .36), lights=((-.34, .40, .20, 1.3), (.40, -.36, .08, 1.)), rim=.42),
    SKIN=A(232, 184, 142), RED=A(220, 118, 92), DEEP=A(184, 122, 92), PALE=A(252, 218, 184), LIP=A(198, 112, 96), DOT=A(168, 104, 78), rosy=.55, lips=(.34, .118, .026),
    shoulder=(.150, 1.426, -.018), arm=(.272, .250), hip=(.073, .968, 0.), knee=(.088, .535, .014), ankle=(.100, .112, -.016), hand=1.10, neck=(.058, .0480, .0480),
    brow=[(.070, .010), (.076, .058), (.300, .134), (.535, .150), (.310, .088)], browcol=A(48, 62, 50), BASE=A(74, 96, 72), SHEEN=A(146, 172, 126), ramp=((.05, .45, (158, 184, 128), .75), (.40, .62, (206, 222, 160), .6)), hairline=(.50, 1.2, .36),
    more=dict(scarf1=('chest', (-.050, 1.400, -.110)), scarf2=('scarf1', (-.075, 1.265, -.160)), scarf3=('scarf2', (-.100, 1.110, -.185)), scarg1=('chest', (.015, 1.395, -.115)), scarg2=('scarg1', (.020, 1.270, -.165))),
    loose=dict(scarf1=('chest', (-.02, -.14, -.05), 46, 1.9, dict(hang=.7)), scarf2=('scarf1', (-.02, -.15, -.03), 30, 2.8, dict(hang=.35)), scarf3=('scarf2', (-.02, -.14, -.01), 24, 3.4, dict(hang=.25)), scarg1=('chest', (.01, -.13, -.05), 52, 1.8, dict(hang=.7)), scarg2=('scarg1', (.01, -.14, -.02), 32, 2.6, dict(hang=.3)), hairT=('head', (.14, .02, .02), 120, .9), hairL=('head', (.10, -.13, .03), 90, 1.2), hairF=('head', (.10, -.10, .05), 120, .8), hairR=('head', (-.02, -.10, 0), 170, .4)))
P.scalpcol = A(64, 82, 62)

# ---- the hair: a long sweep from its left... from the parting over the right eye across to the left, streaming
def sweep():
    L = []; a = lambda *k, **o: L.append(lock(*k, **o))
    for (x, y, z), w, b in (((.66, .40, .74), .190, 'hairF'), ((.44, .22, .86), .175, 'hairF'), ((.84, .10, .58), .200, 'hairL'), ((.20, .34, .90), .130, 'hairF')):   # the fringe, flung over the left brow
        a(b, w, [(-.34, .86, .36), (-.10, .98, .66), (x * .55, .80, .86), (x, y, z), (x * 1.16 + .04, y - .36, z - .06)], .8)
    a('hairR', .120, [(-.36, .84, .38), (-.50, .66, .62), (-.58, .34, .66), (-.60, .04, .62)], .3)
    for i, (y1, x2, y2, z2, w) in enumerate(((1.12, 1.34, .78, .26, .235), (1.16, 1.50, .44, .10, .245), (1.10, 1.44, .08, -.06, .235), (1.02, 1.30, -.26, .06, .220), (1.14, 1.62, .66, -.20, .240), (1.10, 1.56, .18, -.34, .240), (.98, 1.36, -.50, -.20, .225))):   # the long ones over the left side
        z0 = .30 - .09 * i; a('hairT' if y2 > .3 else 'hairL', w, [(-.36, .86, z0), (.12, y1, z0 + .04), (.74, (y1 + y2) / 2 + .16, (z0 + z2) / 2), (1.10, y2 + .10, z2), (x2, y2 - .04 * (i % 2), z2 - .04)], .9, prof=(.35, .85, 1., .95, .62, .03))
    for i, (x2, y2, z2, w) in enumerate(((.98, -.72, .24, .175), (1.10, -.62, .06, .190), (1.02, -.92, -.10, .200), (.84, -1.00, -.40, .205), (.52, -1.06, -.66, .215), (.18, -1.02, -.84, .215), (-.14, -.92, -.90, .205))):   # down behind the ear and over the nape
        t = np.radians((74, 92, 110, 130, 150, 168, 186)[i]); d = A(np.sin(t), 0, np.cos(t) * 1.02); a('hairL' if i < 4 else 'hairB', w, [(-.10, .98, -.06), tuple(d * .60 + A(0, .90, -.12)), tuple(d * .94 + A(0, .46, -.10)), tuple(d * .98 + A(0, -.02, -.08)), tuple(d * .90 + A(0, -.46, -.06)), (x2, y2, z2)], .8)
    for i, (x2, y2, z2, w) in enumerate(((.34, .78, -1.24, .250), (-.10, .84, -1.18, .240), (.72, .74, -1.02, .250), (.96, .96, -.60, .240), (.40, 1.20, -.72, .230), (-.02, 1.16, -.70, .215))): a('hairT', w, [(-.34, .88, .16 - .10 * i), (-.06, 1.08, -.10 - .06 * i), (x2 * .5, 1.00 + .1 * (y2 > 1), -.44 + z2 * .15), (x2, y2, z2)], .8, prof=(.35, .85, 1., .90, .55, .03))
    return L
P.hair(sweep(), strays=26, seed=6)
def side(q):   # the right side, from the parting down to the nape
    return np.maximum.reduce([q[:, 0] + .10, q[:, 1] - .99, q[:, 2] - .40 - .25 * np.clip(q[:, 1] - .1, 0, 1)])
P.bald = side; P.widow = .05
def mark(q, t, front):   # cropped short over the right ear, shorter and shorter towards the neck; a nick through the right brow, a small scar on the chin
    low = -.44 - .5 * np.clip(-q[:, 2] - .3, 0, 1); ear = np.hypot((q[:, 1] + .17) / 1.15, q[:, 2] + .10); nap = speck(q * [1, .5, .7], 75, 3); fine = speck(q * [1, .35, .6], 190, 5)
    k = step(.012, -.030 + .02 * nap.min(), side(q) + .016 * nap) * step(low + .02, low + .62, q[:, 1] + .03 * nap)**.75 * step(.235, .30, ear + .012 * nap); t(lerp(A(66, 92, 68), A(40, 58, 46), .5 + .5 * nap), np.clip(k * (.90 + .16 * fine), 0, .96))
    t(P.PALE, .8 * (1 - step(.006, .013, np.abs((q[:, 0] + .405) + .30 * (q[:, 1] - .10)))) * (np.abs(q[:, 1] - .10) < .09) * front); t(P.RED, .5 * (1 - step(.004, .010, np.abs(q[:, 0] - .09 - .5 * (q[:, 1] + .80)))) * (np.abs(q[:, 1] + .80) < .045) * front)
P.marks = mark
def studs(p): q = P.loc(p); return [Shape((np.minimum(sphere(q, (-.735, -.36, -.055), .030), sphere(q, (-.765, -.27, -.085), .022))) * P.S, STEEL, None, GLOSS)]

# ---- a wind jacket, closed aslant, high at the neck
JK = Turned([(.955, .134), (.985, .140), (1.04, .140), (1.14, .138), (1.24, .150), (1.34, .160), (1.395, .154), (1.440, .124), (1.485, .070)], [(.955, .090), (.985, .098), (1.04, .098), (1.14, .100), (1.24, .108), (1.34, .104), (1.40, .084), (1.445, .060), (1.485, .044)], [(.955, -.092), (.985, -.100), (1.04, -.098), (1.14, -.098), (1.24, -.110), (1.34, -.116), (1.40, -.106), (1.445, -.090), (1.485, -.070)], 2.25)
def webs(p):
    """Where the harness lies: over both shoulders, round the chest, round the waist. Distance across each strap."""
    x, y, z = p.T; m = np.abs(x); up = m - .082 - .10 * (1.30 - y) * (z > 0) + .03 * (z < 0); return up, y - 1.235 - .02 * np.cos(np.arctan2(x, z)), y - 1.005
def tight(p): u, c, w = webs(p); return np.maximum.reduce([bell(u, 0, .020) * (p[:, 1] > 1.0), bell(c, 0, .018), bell(w, 0, .022)])
JG = P.sew('jacket', lambda: sew(lambda p: JK(p) + .0045 * tight(p), lambda p: JK(p) + .020, (-.20, .93, -.15), (.20, 1.50, .15), long=lambda p: .030 + .09 * bell(p[:, 1], 1.09, .05) + .04 * bell(p[:, 1], 1.32, .05), wide=.065, hold=lambda p: (p[:, 1] > 1.418) | (p[:, 1] < .982) | (tight(p) > .86), stiff=.16, span=2.5, seed=51))
def jacket(p):
    G = JG(); x, y, z = p.T; s = G(p); a = np.arctan2(x, z); hem = y < .984; rib = .5 + .5 * np.cos(a * 52); d = np.maximum(np.abs(s - .0015 * rib * hem) - .0050, np.maximum(y - 1.452 + .30 * np.maximum(z, 0), .958 - y)); cr = np.hypot(x, (z + .020) * .95); cl = np.maximum(np.abs(cr - .0640 - .10 * (y - 1.46)) - .0060, np.maximum(1.425 - y, y - 1.500 + .18 * np.maximum(z, 0) - .012 * (x < .02))) - .0015
    if PLAIN[0]: return [Shape(d, STONE), Shape(cl, STONE)]
    f = G.rest(p); X, Y, Z = f.T; zl = X - .050 + .30 * (Y - 1.40) * 1.0; front = Z > .0; zp = np.abs(zl) + 9 * ~front; yk = Y - 1.285 - .16 * np.abs(X) * front - .05 * ~front; fa = np.arctan2(X, Z); side = np.abs(np.abs(fa) - 1.6) * .15; low = (zl < 0) | ~front; wing = np.minimum.reduce([slash(X - .010 - i * .034, Y, 1.335 - .012 * i, .030 - .006 * i, .0085, .8) for i in range(3)]) + 9 * (Z > -.02); pk = box2((np.abs(fa) - 1.02) * .14, Y - 1.075 - .25 * (np.abs(fa) - 1.0) * .14, .034, .0055, .003) + 9 * ~front
    def col(k): return aged(paint(len(k), STONE, (step(-.0005, .0005, yk[k]), MOSS), (front[k] & (zl[k] > 0) & (yk[k] < 0), STONE * .93), (hem[k], INK), (zp[k] < .0058, INK), (zp[k] < .0024, STEEL), (pk[k] < 0, INK)), p[k])
    def ln(k): return np.maximum.reduce([line(yk[k] + .0008, .0007) * .8, stitches(fa[k] * .15, yk[k] + .0060) * .5, line(zp[k] - .0070, .0008) * .7, (zp[k] < .0026) * (np.abs((Y[k] * 230) % 1 - .5) < .22) * .9, line(side[k], .0007) * .6, stitches(Y[k], side[k] - .0044) * .45, line(pk[k], .0009) * .9, hem[k] * (rib[k] < .25) * .5])
    return [Shape(d, col, ln, lambda k: np.c_[np.where(zp[k] < .0024, 1., 0.), np.where(s[k] > -.001, dim(G.open(p[k])), .15), np.where(zp[k] < .0024, 1., np.where(hem[k], JERSEY, NYLON))]), Shape(cl, lambda k: aged(paint(len(k), MOSS, (cr[k] < .0630 + .10 * (y[k] - 1.46), LIME)), p[k]), lambda k: np.maximum(stitches(a[k] * .066, y[k] - 1.436) * .5, line(y[k] - 1.466, .0008) * .5), woven(NYLON))]
def harness(p):
    """Webbing with steel rings and a clip at the breast."""
    x, y, z = p.T; s = JK(p); u, c, w = webs(p); m = np.abs(x); flat = np.abs(s - .0085) - .0022; d = np.minimum.reduce([np.maximum(np.maximum(flat, np.abs(u) - .0120), np.maximum(1.010 - y, y - 1.475)), np.maximum(flat - .0006, np.abs(c) - .0105), np.maximum(flat - .0004, np.abs(w) - .0155)]) - .0009; a = np.arctan2(x, z)
    zf = lambda yy: np.interp(yy, [1.0, 1.14, 1.24, 1.34], [.098, .100, .108, .104]) + .010; buck = np.maximum(box2(x, y - 1.255, .0170, .0130, .004), np.abs(z - zf(1.25) - .003) - .0055) - .001; hole = box2(x, y - 1.255, .0085, .0060, .002); wb = np.maximum(box2(x, y - 1.005, .0230, .0190, .005), np.abs(z - .112) - .0055) - .001; rings = np.full(len(p), 9.); slid = rings.copy()
    for g in (1, -1):
        cx = g * (.082 + .10 * (1.30 - 1.235)); cz = JK.at(np.array([1.235]))[1][0] * np.sqrt(max(0, 1 - (abs(cx) / .150)**2.2)) + .016; rings = np.minimum(rings, np.hypot(np.hypot(x - cx, y - 1.235) - .0165, z - cz) - .0034); q = p - A(cx, 1.130, cz - .002); slid = np.minimum(slid, np.maximum(box2(q[:, 0], q[:, 1], .0155, .0070, .002), np.abs(q[:, 2]) - .0045) - .0008)
    K = np.array([(.100, 1.215, .100), (.112, 1.180, .104), (.108, 1.135, .104), (.090, 1.140, .106), (.088, 1.190, .106), (.100, 1.215, .102)]); clip = limb(p, K, (.0042, .0042, .0042), 8)[0]; gate = limb(p, K[[3, 4]], (.0052, .0052), 4)[0]
    return [Shape(d, lambda k: aged(paint(len(k), WEB, (np.minimum(np.abs(u[k]) + 9 * (np.abs(c[k]) < .011) + 9 * (np.abs(w[k]) < .016), np.abs(w[k])) < .0022, LIME)), p[k], 1.3), lambda k: np.maximum(stitches(y[k] + a[k] * .1, np.abs(u[k]) - .0092) * .5, stitches(a[k] * .15, np.abs(c[k]) - .0080) * .5), woven(CANVAS)), Shape(buck, INK * 1.1, lambda k: line(hole[k], .0011) * .9, GLOSS), Shape(wb, STEEL, lambda k: line(box2(x[k], y[k] - 1.005, .0140, .0100, .003), .0012) * .9, GLOSS), Shape(rings, STEEL, None, GLOSS), Shape(slid, STEEL * .9, None, GLOSS), Shape(clip, A(86, 196, 178), None, GLOSS), Shape(gate, STEEL, None, GLOSS)]
# the scarf: wound twice, loosely, both ends thrown back
def scarf(p):
    x, y, z = p.T; a = np.arctan2(x, z + .018); r = np.hypot(x, (z + .018) * .96); d = np.full(len(p), 9.); W = np.zeros(len(p))
    for i, (yy, rr, tx, tz, tk, hh) in enumerate(((1.436, .094, .20, -.26, .0155, .036), (1.462, .083, -.30, -.10, .0150, .034), (1.420, .104, -.06, -.34, .0135, .030))):
        h = y - yy - tx * x * .5 - tz * (z + .018) * .55 + .0035 * np.sin(a * 2 + i * 2); u = np.hypot(np.maximum(np.abs(h) - hh * .55, 0), (r - rr - .10 * h - .0045 * np.sin(a * 3 + i * 1.7)) * 1.05) - tk; u = u + .0036 * np.sin(h * 300 + 3 * np.sin(a * 1.5 + i) + i) * step(.0, .6, np.cos(a * 1.5 + i) * .5 + .5) + .0018 * np.sin(h * 560 + a * 5); W = np.where(u < d, h + i, W); d = np.minimum(d, u)
    knot = ellipsoid(p, (-.040, 1.428, -.118), (.032, .028, .026)) + .0025 * np.sin(x * 260 + y * 120); return [Shape(melt(d, knot, .010), lambda k: aged(paint(len(k), SKYC, (np.abs(((W[k] + 9) * 26) % 1 - .5) < .07, STONE)), p[k], 1.4), None, woven(JERSEY))]
TAILS = (([(-.045, 1.425, -.120), (-.052, 1.395, -.142), (-.075, 1.265, -.170), (-.100, 1.110, -.192), (-.128, .955, -.196)], .050), ([(-.030, 1.425, -.125), (.015, 1.395, -.146), (.022, 1.270, -.172), (.034, 1.120, -.180)], .046))
def tail(i):
    K, w = TAILS[i]; C = curve(K, 14); T = unit(np.gradient(C, axis=0)); S_ = unit(np.cross(T, [0, 0, -1.])); N = np.cross(S_, T); tr = cKDTree(C); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(C, axis=0), axis=1))]
    def shapes(p):
        j = tr.query(p)[1]; v = p - C[j]; l = L[j] + (v * T[j]).sum(1); u = (v * S_[j]).sum(1); n = (v * N[j]).sum(1); t = l / L[-1]; wd = w * np.interp(t, [0, .10, .5, 1], [.45, .72, .95, 1.06]); wav = (.0095 * np.sin(u / w * 2.6 + l * 9 + i * 2) + .0045 * np.sin(u / w * 6.5 - l * 14)) * step(.0, .3, t); d = np.hypot(np.maximum(np.abs(u) - wd, 0), np.maximum(np.abs(n - wav) - .0022, 0)) - .0020; d = np.maximum(d, np.maximum(-l, l - L[-1] + .0)); fr = np.maximum(np.maximum(np.abs(n - wav) - .0022, np.abs(u) - wd), np.maximum(L[-1] - .004 - l, l - L[-1] - .030 - .006 * np.sin(u * 900))) + np.where((u / .0075) % 1 < .42, .004, 0); d = np.minimum(d, fr)
        return [Shape(d, lambda k: aged(paint(len(k), SKYC, (np.abs(u[k] / .026 - np.round(u[k] / .026)) < .07, STONE), ((l[k] > L[-1] - .060) & (l[k] < L[-1] - .044), MOSS), ((l[k] > L[-1] - .036) & (l[k] < L[-1] - .028), MOSS)), p[k], 1.4), None, woven(JERSEY))]
    def w_(p):
        j = tr.query(p)[1]; t = L[j]; n = ('scarf1', 'scarf2', 'scarf3') if i == 0 else ('scarg1', 'scarg2'); piv = [L[tr.query(P.more[b][1])[1]] for b in n]; o = {}; left = np.ones(len(p))
        for c in range(len(n)): k = step(piv[c] - .030, piv[c] + .040, t); nx = step(piv[c + 1] - .030, piv[c + 1] + .040, t) if c + 1 < len(n) else 0 * k; o[n[c]] = np.maximum(k - nx, 0)
        o['chest'] = 1 - sum(o.values()); return o
    return shapes, w_
SL = {}
for g, n in ((1, 'L'), (-1, 'R')):
    f_ = P.HM[g][:, 1]; e_ = P.WR[g] - .026 * f_; SL[g] = Tube(P, 'sleeve' + n, [P.SH[g] + [-g * .016, -.010, 0], (P.SH[g] + P.EL[g]) / 2 + [g * .004, .004, -.004], P.EL[g], (P.EL[g] + e_) / 2, e_], (.0600, .0600, .0560, .0530, .0500, .0390), (.045, .043, .037, .035, .030, .028), long=lambda t: .025 + .10 * bell(t, .53, .09) + .09 * bell(t, .88, .08) + .03 * bell(t, .2, .08), wide=.055, sign=g, stiff=.16, span=2.5, seed=61 + g)
def sleeve(g):
    e_ = SL[g].C[-1]; f_ = P.HM[g][:, 1]; n = 'sleeveL' if g > 0 else 'sleeveR'
    def shapes(p):
        d, t, a, L, op = SL[g].at(p) if not PLAIN[0] else (P.sewn[n]()(p),) + (None,) * 4; q = (p - e_) @ f_; v = p - e_ - q[:, None] * f_; r = np.linalg.norm(v, axis=1); cf = np.maximum(np.abs(r - .0315) - .0062, np.abs(q + .002) - .0165) - .002; ca = np.arctan2(v @ P.HM[g][:, 0], v @ P.HM[g][:, 2]); tab = np.maximum(np.maximum(np.abs(r - .0400) - .0024, np.abs(q + .002) - .0080), np.abs(ang(ca - .5)) * .04 - .024) - .001
        if PLAIN[0]: return [Shape(d, STONE), Shape(cf, MOSS), Shape(tab, INK)]
        out_ = np.abs(a - .0) * .055; pan = np.abs(ang(a + 1.3)) * .055 - .016 - .012 * t; seam = np.abs(np.abs(a) - 2.7) * .055
        return [Shape(d, lambda k: aged(paint(len(k), STONE, (inside(pan[k], .0006) * (t[k] > .04), MOSS), ((t[k] < .105) & (p[k, 1] > 1.300), MOSS), (((t[k] > .300) & (t[k] < .335)), LIME)), p[k]), lambda k: np.maximum.reduce([line(pan[k], .0008) * .7 * (t[k] > .105), stitches(L[k], pan[k] - .0045) * .5 * (t[k] > .105), line(t[k] - .105, .0032) * .7, line(seam[k], .0007) * .6, line(np.abs(t[k] - .3175) - .0175, .0012) * .5]), lambda k: woven(NYLON, dim(op(k)), len(k))), Shape(cf, lambda k: aged(np.tile(MOSS * .92, (len(k), 1)), p[k]), lambda k: stitches(ca[k] * .032, np.abs(q[k] + .002) - .0125) * .6, woven(NYLON)), Shape(tab, INK, lambda k: stitches(ca[k] * .04, np.abs(q[k] + .002) - .0055, .004, .0006) * .6, woven(CANVAS))]
    return shapes

# ---- close trousers, straps round both thighs, boots laced up the shin
SEAT = Turned([(.865, .058), (.895, .112), (.945, .128), (.99, .125), (1.04, .118), (1.075, .114)], [(.865, .030), (.895, .074), (.945, .086), (.99, .086), (1.04, .082), (1.075, .080)], [(.865, -.030), (.895, -.084), (.945, -.102), (.99, -.100), (1.04, -.086), (1.075, -.082)], 2.2)
TR = Legs(P, 'trousers', SEAT, (.0760, .0730, .0660, .0560, .0540, .0510, .0400, .0340), (.064, .062, .054, .045, .043, .041, .032, .029), long=lambda p: .016 + .09 * bell(p[:, 1], .535, .055) + .06 * bell(p[:, 1], .400, .045) + .03 * bell(p[:, 1], .89, .04), wide=.030, hold=lambda p: (p[:, 1] > 1.02) | (p[:, 1] < .300), top=1.045, stiff=.22, seed=53)
def trousers(p):
    if PLAIN[0]: d = np.maximum(TR.g()(p), p[:, 1] - 1.045)
    else: d, f, who, t, a, L, op = TR.at(p)
    w, u, an, r = TR.which(p); st = np.maximum(np.maximum(np.abs(r - np.interp(u, np.linspace(0, 1, 8), TR.rad) - .0020) - .0058, np.abs((u - .205) * TR.len - .012 * np.sin(an)) - .0115), -9) - .0008; bk = np.maximum(box2((an - 1.25) * .072, (u - .205) * TR.len - .012, .0150, .0150, .003), np.abs(r - .0785) - .0060) - .0008; pad = np.maximum(box2((an - np.pi / 2) * .054, (u - .535) * TR.len, .040, .062, .020), np.abs(d - .0028) - .0050) - .002
    if PLAIN[0]: return [Shape(e, INK) for e in (d, st, bk, pad)]
    side = np.abs(a) * .064; inn = np.abs(np.abs(a) - np.pi) * .064; X, Y, Z = f.T; fly = X - .005
    return [Shape(d, lambda k: aged(np.tile(INK * 1.18, (len(k), 1)), p[k], 1.3), lambda k: np.maximum.reduce([line(side[k], .0008) * .7, stitches(L[k], side[k] - .0046) * .5, line(inn[k], .0007) * .6 * (t[k] > .1), line(fly[k], .0008) * (Y[k] > .92) * (Z[k] > 0) * .7]), lambda k: woven(CANVAS, dim(op(k)), len(k))), Shape(st, lambda k: aged(paint(len(k), WEB, (np.abs((u[k] - .205) * TR.len - .012 * np.sin(an[k])) < .0020, LIME)), p[k]), None, woven(CANVAS)), Shape(bk, STEEL, lambda k: line(box2((an[k] - 1.25) * .072, (u[k] - .205) * TR.len - .012, .0085, .0080, .002), .0010) * .9, GLOSS), Shape(pad, lambda k: aged(np.tile(MOSS * .78, (len(k), 1)), p[k]), lambda k: np.maximum(line(np.abs((u[k] - .535) * TR.len) - .020, .0009), stitches(an[k] * .054 + u[k], box2((an[k] - np.pi / 2) * .054, (u[k] - .535) * TR.len, .040, .062, .020) + .0050) * .7) * .8, woven(NYLON))]
def boot(g):
    z0 = 1.0
    def shapes(p):
        x, y, z, c, mid, foot = last(P, g, p, z0, .22, .96); q = np.c_[x, y, z]; lug = .004 * (np.abs((z * 46) % 1 - .5) < .22) * (y < .012); top = .026 + .016 * step(-.004, -.012, z); sole = np.maximum(foot - .0075 + lug, np.maximum(-y, y - top)) - .0015; toe = ellipsoid(np.c_[x - mid, y, z], (0, .042, .104), (.0440, .0400, .0540)); body = limb(q, [(0, .066, -.022), (0, .072, .028), (0, .050, .092)], (.0420, .0410, .0355), 5)[0]; hi = .290
        leg = limb(q, [(0, .070, -.014), (0, .170, -.010), (0, .300, -.018)], (.0430, .0440, .0560), 6)[0] + .0016 * np.sin(y * 210 + 2 * np.arctan2(x, z)) * bell(y, .105, .03); u = np.maximum(melt(melt(toe, body, .028), np.maximum(leg, y - hi), .030), .016 - y); rim = np.hypot(np.hypot(x, z + .017) - .0545, y - hi + .10 * (z + .017)) - .0075; fr = lambda yy: np.interp(yy, [.06, .085, .115, .15, .20, .25, .30], [.086, .0720, .0545, .0450, .0400, .0385, .0390]); tg = np.maximum(limb(q, [(0, .080, .062), (0, .130, .036), (0, .210, .024), (0, .298, .026)], (.0200, .0200, .0205, .0170), 6)[0], np.abs(x) - .0225); lc = laces(q, 9, .0215, .074, .0232, fr, .0025, .0030); st = np.maximum(np.maximum(np.abs(u - .0035) - .0030, np.abs(y - .262 + .10 * (z + .017)) - .0110), -z - .030) - .0008
        if PLAIN[0]: return [Shape(e * z0, INK) for e in (u, sole, rim, tg, lc, st)]
        cap = z > .102 - 7 * (x - mid)**2; eye = (np.abs(np.abs(x) - .0245) < .0070) & (z > -.02) & (y > .070); hl = (z < -.020 + .25 * np.maximum(y - .09, 0)) & (y < .150); sc = step(.060, .015, y) * (.4 + .6 * speck(p, 50, 7)); LEA = A(128, 96, 70)
        return [Shape(u * z0, lambda k: aged(lerp(paint(len(k), LEA, (cap[k] | hl[k], LEA * .74), (eye[k], LEA * .86)), A(150, 138, 120), np.clip(sc[k], 0, 1) * .4), p[k], 2.2), lambda k: np.maximum.reduce([line(z[k] - .102 + 7 * (x[k] - mid[k])**2, .0011) * (y[k] < .08), stitches(x[k], z[k] - .097 + 7 * (x[k] - mid[k])**2) * .7, line(np.abs(np.abs(x[k]) - .0245) - .0070, .0009) * (z[k] > -.01) * (y[k] > .07), line(z[k] + .020 - .25 * np.maximum(y[k] - .09, 0), .0010) * (y[k] < .15), stitches(y[k], np.abs(x[k]) - .034) * (y[k] > .15) * .5]), woven(LEATHER, kind=0.)), Shape(sole * z0, lambda k: paint(len(k), INK * .9, ((y[k] > .016) & (y[k] < .021), LIME)), lambda k: line(y[k] - top[k] + .004, .0009) * .7), Shape(rim * z0, MOSS * .9, None, woven(NYLON)), Shape(tg * z0, lambda k: aged(np.tile(MOSS * .9, (len(k), 1)), p[k]), None, woven(NYLON)), Shape(lc * z0, LIME * .96, None, woven(JERSEY)), Shape(st * z0, LEA * .66, lambda k: stitches(x[k] + z[k], np.abs(y[k] - .262 + .10 * (z[k] + .017)) - .0080) * .7, woven(LEATHER, kind=1.))]
    return shapes
def strings(p):
    """Cords tied round the left wrist, and a small whistle on a cord at the neck of the jacket."""
    g = 1; w_ = P.HM[g][:, 1]; c = P.WR[g] + .002 * w_; q = (p - c) @ w_; v = p - c - q[:, None] * w_; r = np.linalg.norm(v, axis=1); tl = v @ P.HM[g][:, 2]; d = np.minimum(np.hypot(r - .0272, q - .10 * tl) - .0024, np.hypot(r - .0272, q - .0062 + .08 * tl) - .0020); return [Shape(d, lambda k: paint(len(k), A(206, 108, 70), (np.sin(np.arctan2(tl[k], v[k] @ P.HM[g][:, 0]) * 12) > .2, SKYC)), None, woven(JERSEY))]

def parts():
    b = lambda *a: tuple(P.out(a)); O = P.body(); O.append(cel('studs', studs, b(-.9, -.5, -.2), b(-.6, -.1, .1), .0016, 300, 'head', ink=.4))
    O.append(cel('jacket', jacket, (-.2, .94, -.15), (.2, 1.52, .15), .0046, 12000, P.top_w, detail=1.1)); O.append(cel('harness', harness, (-.18, .97, -.15), (.18, 1.48, .16), .0030, 9000, lambda p: P.top_w(p, .3), ink=.8, detail=1.1)); O.append(cel('scarf', scarf, (-.15, 1.36, -.17), (.15, 1.52, .13), .0036, 6500, 'chest'))
    for i in (0, 1): f, w = tail(i); O.append(cel(f'tail{i}', f, (-.22, .88, -.25), (.12, 1.45, -.08), .0030, 4200, w))
    for g, n in ((1, 'L'), (-1, 'R')): O.append(cel('sleeve' + n, sleeve(g), tuple(SL[g].C.min(0) - .07), tuple(SL[g].C.max(0) + .07), .0046, 7000, P.arm_w(g))); O.append(cel('shoe' + n, boot(g), (P.AN[g][0] - .09, -.01, -.10), (P.AN[g][0] + .09, .33, .18), .0034, 10000, P.boot_w(g, .035, .035), detail=1.3))
    O += P.hands(R=dict(glove=dict(fingers=.33, col=A(96, 72, 56), trim=MOSS))); O.append(cel('strings', strings, tuple(P.WR[1] - .05), tuple(P.WR[1] + .05), .0018, 700, 'foreL', ink=.5)); O.append(cel('trousers', trousers, (-.2, .18, -.13), (.2, 1.06, .13), .0050, 13000, P.leg_w)); return O
if __name__ == '__main__': P.bake(parts, 1.88, 62000)
