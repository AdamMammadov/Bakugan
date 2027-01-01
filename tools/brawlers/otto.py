"""
Otto Finley: Tidevane's brawler, and the smallest of them all. Straw ends sticking out from under a knitted hat with a bobble,
round cheeks, sea-grey eyes, a gap where a tooth was; a big duffle coat with wooden toggles, shorts, rubber boots, a satchel.
"""
from figure import *
SEA, LINING, WOOD, KNIT, MUST, SAND, BOOT, BROWN = A(34, 104, 138), A(232, 190, 104), A(176, 118, 66), A(244, 238, 226), A(236, 168, 52), A(178, 156, 124), A(238, 92, 62), A(122, 78, 52)

P = Person(who='otto', S=.153, HC=(0, 1.190, .012),
    F=Head(wide=[(-.05, .722), (-.18, .712), (-.32, .686), (-.44, .640), (-.55, .562), (-.65, .452), (-.74, .330), (-.80, .236), (-.845, .150), (-.868, .076)], front=[(-.36, .604), (-.47, .598), (-.55, .598), (-.63, .574), (-.71, .556), (-.79, .528)], nose=(-.395, .676), bridge_r=(.010, .015, .032), ear=.20),
    eyes=Eyes(at=(.315, -.185), size=(1.00, 1.22), slant=-.05, iris=(-.002, -.034, .130, .178), lash=(.012, .024, .028, .028, .026, .012), wing=(.246, .016), crease=[(-.110, .108), (-.020, .146), (.080, .154), (.170, .120)]),
    mouth=Mouth(at=(0, -.600), size=(.86, .96)), iris=dict(dark=(38, 66, 84), mid=(96, 146, 158), pale=(206, 236, 226), rays=13, pupil=(.40, .42), lights=((-.30, .40, .30, 1.15), (.34, -.34, .15, 1.), (.02, -.56, .08, 1.))),
    SKIN=A(255, 206, 176), RED=A(248, 124, 108), DEEP=A(222, 146, 120), PALE=A(255, 234, 214), LIP=A(226, 116, 106), DOT=A(206, 134, 96), rosy=1.9, lips=(.26, .090, .026), freckles=(40, .24, .060),
    shoulder=(.104, .968, -.014), arm=(.176, .158), armway=((.66, -.75, -.04), (.56, -.80, .20)), hip=(.060, .622, 0.), knee=(.070, .345, .010), ankle=(.076, .084, -.010), hand=.84, neck=(.044, .0365, .0370),
    brow=[(.120, .096), (.126, .146), (.300, .222), (.470, .190), (.310, .172)], browcol=A(92, 56, 40), BASE=A(112, 68, 44), SHEEN=A(172, 112, 68), ramp=((.05, .40, (178, 114, 66), .7),), hairline=(.46, 1.1, .44),
    more=dict(hoodB=('chest', (0, .985, -.085)), bob=('head', (0, 1.372, -.022)), bag=(None, (.118, .640, -.01)), skirtL=(None, (.085, .655, .0)), skirtR=(None, (-.085, .655, .0))),
    loose=dict(bob=('head', (0, .07, -.02), 160, .25), bag=('body', (.02, -.10, 0), 90, .15, dict(hang=.6)), skirtL=('body', (.03, -.16, 0), 120, .3, dict(leg='L', follow=.62)), skirtR=('body', (-.03, -.16, 0), 120, .3, dict(leg='R', follow=.62)), flapL=('head', (.02, -.14, 0), 90, .5, dict(hang=.7)), flapR=('head', (-.02, -.14, 0), 90, .5, dict(hang=.7))))
P.more |= dict(flapL=('head', tuple(P.out((.74, -.30, .02)))), flapR=('head', tuple(P.out((-.74, -.30, .02))))); P.__init__()

# ---- what the hat leaves of the hair
def tufts():
    r = np.random.default_rng(3); L = []
    for x0, y0, x1, y1, w, b in ((-.06, .52, -.20, .10, .150, 'hairF'), (.12, .54, .06, .06, .165, 'hairF'), (.30, .50, .30, .12, .150, 'hairF'), (-.26, .48, -.44, .04, .160, 'hairF'), (.46, .42, .56, .06, .150, 'hairF'), (-.02, .56, -.06, .22, .100, 'hairF')):
        z = lambda x, y: np.sqrt(max(.05, 1 - (x / .80)**2 - (max(y, 0) / 1.3)**2)) * .74; L.append(lock(b, w, [(x0 * .8, y0 + .18, z(x0, y0) - .06), (x0, y0, z(x0, y0) + .06), ((x0 + x1) / 2, (y0 + y1) / 2, z(x1, .3) + .12), (x1, y1, z(x1, .05) + .09 + r.uniform(0, .05))]))
    for g, n in ((1, 'hairL'), (-1, 'hairR')):
        for az, y0, r1, y1, w in ((58, .30, .90, -.16, .150), (80, .26, 1.02, -.30, .165), (102, .20, 1.10, -.20, .170), (126, .14, 1.10, -.42, .180), (150, .10, 1.06, -.50, .185)): L.append(lock(n, w, ring(g * (az + r.uniform(-5, 5)), (.72, y0 + .20), (.84, y0 - .10), (.90, y1 + .12), (r1 + r.uniform(-.03, .08), y1)), 1.))
    L.append(lock('hairB', .19, ring(180, (.74, .24), (.86, -.05), (.90, -.34), (1.04, -.60)), 1.)); return L
P.hair(tufts(), strays=9, seed=2)
HAT = Turned.__call__
def hat(p):
    """Knitted in two colours, pulled down over the ears, its edge turned up; a bobble on top."""
    q = P.loc(p); t = unit(A(.05, .96, -.26)); h = (q - [0, .20, 0]) @ t; c = q - [0, .16, -.13]; a = np.arctan2(c[:, 0], c[:, 2]); rib = .5 + .5 * np.cos(a * 46); up = np.clip((h - .18) / .95, 0, 1); dome = np.linalg.norm(c / (A(.855, 1.06, .905) * (1 - .0 * up)[:, None]), axis=1) - 1; row = np.cos(h * 62) * .5 + .5; cable = np.abs(((a / (2 * np.pi) * 9) % 1) - .5)
    slouch = .030 * np.sin(a * 2 + 1.1) * up + .022 * speck(q, 4, 2); d = dome * .90 - .010 * rib - .018 * (1 - step(.10, .22, cable)) * (.6 + .4 * np.sin(h * 30 + 3 * np.sign(((a / (2 * np.pi) * 9) % 1) - .5))) + slouch; d = np.maximum(np.maximum(d, -(d + .10)), .20 - h)
    br = np.maximum(np.abs(np.linalg.norm(c[:, [0, 2]] / [.875, .925], axis=1) - 1 - .030 * np.sin(a * 2 + .6)) * .9 - .042 - .010 * rib, np.abs(h - .26 - .020 * np.sin(a * 3)) - .125) - .018
    b = q - P.loc(np.array([P.more['bob'][1]]))[0] - A(0, .10, .0); l = np.linalg.norm(b, axis=1); fl = speck(unit(b) * 2.6, 3, 4); bob = l - .225 - .035 * fl - .020 * speck(unit(b), 15, 5)
    if PLAIN[0]: return [Shape(d * P.S, MUST), Shape(br * P.S, KNIT), Shape(bob * P.S, KNIT)]
    def col(k): w = np.sin(a[k] * 18); z = np.abs(h[k] - .50 - .035 * w); return aged(paint(len(k), MUST, (z < .030, KNIT), (np.abs(h[k] - .63 - .035 * w) < .018, SEA), (np.abs(h[k] - .37 - .035 * w) < .018, SEA)), p[k], 1.3)
    return [Shape(d * P.S, col, lambda k: np.maximum((rib[k] < .18) * .45, (1 - step(.02, .05, np.abs(cable[k] - .16))) * .35), woven(JERSEY)), Shape(br * P.S, lambda k: aged(np.tile(KNIT, (len(k), 1)), p[k], 1.3), lambda k: (rib[k] < .2) * .30, woven(JERSEY)), Shape(bob * P.S, lambda k: aged(paint(len(k), KNIT, (step(-.2, .5, speck(unit(b[k]), 9, 7)), MUST)), p[k], 2.), lambda k: (speck(unit(b[k]), 26, 6) < -.35) * .5, woven(FLEECE))]
def mark(q, t, front):
    for g in (1, -1): t(A(255, 150, 134), .30 * glow(q, (g * .46, -.40, .46), (.10, .075, .3)) * front)
P.marks = mark

# ---- a duffle coat bought to grow into: hood, toggles, big pockets, a checked lining
COAT = Turned([(.470, .196), (.500, .194), (.60, .172), (.70, .150), (.80, .142), (.88, .138), (.945, .124), (.980, .098), (1.022, .062)], [(.470, .158), (.500, .156), (.60, .140), (.70, .124), (.80, .114), (.88, .104), (.945, .084), (.985, .062), (1.022, .046)], [(.470, -.156), (.500, -.154), (.60, -.138), (.70, -.120), (.80, -.110), (.88, -.106), (.945, -.098), (.985, -.084), (1.022, -.066)], 2.2)
CG = P.sew('coat', lambda: sew(COAT, lambda p: COAT(p) + .016, (-.25, .45, -.21), (.25, 1.04, .21), long=lambda p: .016 + .050 * bell(p[:, 1], .74, .05) + .030 * bell(p[:, 1], .58, .07), wide=lambda p: .050 + .06 * step(.66, .52, p[:, 1]), hold=lambda p: (p[:, 1] > .950), stiff=.45, span=3.2, seed=31, uneven=.5))
TY = (.880, .795, .710)
def coat(p):
    G = CG(); x, y, z = p.T; s = G(p); m = np.abs(x); d = np.maximum(np.abs(s) - .0068, np.maximum(y - 1.005 + .32 * np.maximum(z, 0), .484 - y)) - .0008; lap = np.maximum(np.abs(s - .0095) - .0040, np.maximum(np.abs(x + .008) - .026, np.maximum(.486 - y, y - .962))) + 9 * (z < 0)
    a = np.arctan2(x, z); pk = np.minimum(*[np.maximum(box2((a - g * .74) * .165 - g * .0, y - .600, .046, .050, .012), np.abs(s - .0105) - .0055) for g in (1, -1)]) - .0015; fl = np.minimum(*[np.maximum(box2((a - g * .74) * .165, y - .648, .050, .016, .006), np.abs(s - .0175) - .0032) for g in (1, -1)]) - .0012
    if PLAIN[0]: return [Shape(e, SEA) for e in (d, lap, pk, fl)]
    out_ = s > -.002; f = G.rest(p); X, Y, Z = f.T; fa = np.arctan2(X, Z); yk = Y - .895 + .05 * np.abs(X); hem = np.abs(Y - .502); side = np.abs(np.abs(fa) - 1.60) * .16; U, V_ = np.abs(fa) * .17, Y
    def chk(k): a_, b_ = (fa[k] * .17 / .030) % 1, (Y[k] / .030) % 1; return paint(len(k), LINING, (a_ < .35, LINING * .80), (b_ < .35, LINING * .84), ((np.abs(a_ - .7) < .05) | (np.abs(b_ - .7) < .05), SEA))
    def col(k): c = np.where(out_[k][:, None], aged(np.tile(SEA, (len(k), 1)), p[k], 1.6), chk(k)); return lerp(c, (126, 150, 156), .22 * step(.53, .486, Y[k]) * (.5 + .5 * speck(p[k], 34, 6)) * out_[k])
    def ln(k): return out_[k] * np.maximum.reduce([line(yk[k], .0008) * .8, stitches(X[k], yk[k] + .0048) * .55, stitches(fa[k] * .17, hem[k]) * .6, line(side[k], .0008) * .6, stitches(Y[k], side[k] - .0045) * .45, line(X[k], .0008) * (Z[k] < 0) * (Y[k] < .90) * .7])
    wool = lambda k: woven(FLEECE, np.where(out_[k], dim(G.open(p[k]), .75), .25), len(k)); flat = lambda k: aged(np.tile(SEA * 1.05, (len(k), 1)), p[k], 1.6)
    return [Shape(d, col, ln, wool), Shape(lap, flat, lambda k: np.maximum(stitches(y[k], np.abs(x[k] + .008) - .0212) * .6, line(np.abs(x[k] + .008) - .026, .0008) * .5), woven(FLEECE)), Shape(pk, flat, lambda k: stitches(y[k] + a[k] * .1, box2((np.abs(a[k]) - .74) * .165, y[k] - .600, .046, .050, .012) + .0060) * .6, woven(FLEECE)), Shape(fl, lambda k: flat(k) * .93, lambda k: np.maximum(stitches(a[k] * .165, np.abs(y[k] - .648) - .0115) * .6, (np.hypot((np.abs(a[k]) - .74) * .165, y[k] - .648) < .0052) * .8), woven(FLEECE))]
def toggles(p):
    """Three wooden toggles, each in a loop of cord sewn on with a leather patch."""
    x, y, z = p.T; G = CG(); s = G(p) if not PLAIN[0] else G(p); w = np.full(len(p), 9.); c = w.copy(); l = w.copy(); gr = np.zeros(len(p))
    for i, yy in enumerate(TY):
        zf = COAT.at(np.array([yy]))[1][0] + .020; t = .10 * (-1)**i; q = p - A(-.006, yy, zf + .004); u, v = q[:, 0] * np.cos(t) + q[:, 1] * np.sin(t), q[:, 1] * np.cos(t) - q[:, 0] * np.sin(t); wood = np.hypot(np.hypot(v, q[:, 2]), np.maximum(np.abs(u) - .016, 0)) - .0072 * (1 - .35 * np.clip(np.abs(u) / .024, 0, 1)**2); w = np.minimum(w, wood); gr = np.where(wood < .004, u, gr)
        for g in (1, -1):
            for h in (.0052, -.0052): K = np.array([(g * .058, yy + h, zf - .010), (g * .034, yy + h * 1.1, zf - .0015), (-.006 + g * .010, yy + h * .9, zf + .0005), (-.006, yy + h * .2, zf + .009 * (g > 0) + .001)]); c = np.minimum(c, limb(p, K, (.0026, .0026), 5)[0])
            l = np.minimum(l, np.maximum(box2(x - g * .060, y - yy, .0130, .0125, .004), np.abs(s - .0095) - .0034) - .0008 + 9 * (z < 0))
    return [Shape(w, lambda k: np.tile(WOOD, (len(k), 1)) * (1 + .16 * np.sin(gr[k] * 420 + 3 * speck(p[k], 90, 3)) + .08 * speck(p[k] * [1, 5, 5], 130, 2))[:, None], lambda k: (np.abs(np.abs(gr[k]) - .0045) < .0016) * .8, GLOSS), Shape(c, lambda k: np.tile(KNIT * .96, (len(k), 1)) * (.88 + .12 * np.sin(x[k] * 900))[:, None], None, woven(JERSEY)), Shape(l, BROWN, lambda k: stitches(x[k] + y[k], np.abs(np.abs(x[k]) - .060) - .0095, .004, .0006) * .7, woven(LEATHER, kind=1.))]
def hood(p):
    """The hood lies heavy on the back, its lining showing."""
    m = fold(p); x, y, z = m.T; bag = ellipsoid(p, (0, .975, -.110), (.108, .068, .066)); C = curve([(.0, 1.016, -.140), (.060, 1.020, -.108), (.094, 1.010, -.034), (.088, .992, .030), (.056, .956, .078), (.026, .925, .098)], 9); h, t = chain(m, C, thick(len(C), .034, .034, .030, .027, .022, .0150)); h = melt(h, bag, .032); a = np.arctan2(p[:, 0], p[:, 2] + .03); h = h - .0050 * pleats(t, a, .42, .26, 3.5, 1.1, None, seed=2.1)
    mouth = melt(ellipsoid(p, (0, 1.045, -.078), (.082, .058, .060)), limb(m, [(.054, 1.040, -.040), (.060, 1.020, .024), (.030, .962, .078)], (.034, .030, .022), 5)[0], .03); d = cut(h, mouth, .010); inn = mouth < .004; edge = line(mouth - .012, .0009); neck_ = np.hypot(np.hypot(x, (z + .018) * .96) - .0545, (y - 1.018 + .20 * np.maximum(z, 0)) * .75) - .0155; rib = .5 + .5 * np.cos(a * 40)
    return [Shape(d, lambda k: np.where(inn[k][:, None], paint(len(k), LINING, (((m[k, 0] + .2) / .030) % 1 < .35, LINING * .8), (((y[k] - z[k]) / .030) % 1 < .35, LINING * .84)), aged(np.tile(SEA, (len(k), 1)), p[k], 1.6)), lambda k: np.maximum(edge[k] * .6, line(x[k], .0009) * ~inn[k] * (z[k] < -.03) * .7), lambda k: np.c_[np.zeros(len(k)), np.where(inn[k], .30, 1.), np.full(len(k), FLEECE)]), Shape(neck_ - .0010 * rib, lambda k: aged(np.tile(KNIT, (len(k), 1)), p[k]), lambda k: (rib[k] < .25) * .5, woven(JERSEY))]
SL = {}
for g, n in ((1, 'L'), (-1, 'R')):
    f_ = P.HM[g][:, 1]; e_ = P.WR[g] + f_ * (.030 if g > 0 else .006); SL[g] = Tube(P, 'sleeve' + n, [P.SH[g] + [-g * .014, -.006, 0], (P.SH[g] + P.EL[g]) / 2 + [g * .004, .004, -.003], P.EL[g], (P.EL[g] + e_) / 2 + [g * .002, 0, 0], e_], (.0500, .0520, .0500, .0490, .0480, .0470), (.038, .037, .034, .032, .031), long=lambda t: .02 + .06 * bell(t, .46, .09) + .15 * bell(t, .84, .12), wide=.045, hold=(.05, .975), sign=g, stiff=.36, span=3.0, seed=41 + g, uneven=.45)
def sleeve(g):
    e_ = SL[g].C[-1]; f_ = unit(SL[g].C[-1] - SL[g].C[-4]); back = P.HM[g][:, 2]; n = 'sleeveL' if g > 0 else 'sleeveR'
    def shapes(p):
        d, t, a, L, op = SL[g].at(p) if not PLAIN[0] else (P.sewn[n]()(p),) + (None,) * 4; q = (p - e_) @ f_; v = p - e_ - q[:, None] * f_; r = np.linalg.norm(v, axis=1); hole = np.maximum(r - .0375, -.045 - q); d = cut(d, hole, .006); cf = np.maximum(np.abs(r - .0445) - .0048, np.abs(q + .020) - .0190) - .0016; b = np.arctan2(v @ back, v @ np.cross(back, f_)); tab = np.maximum(np.maximum(np.abs(r - .0510) - .0026, np.abs(q + .020) - .0085), np.abs(ang(b - 1.2)) * .05 - .030) - .001; bt = np.hypot(np.hypot(ang(b - 1.55) * .051, q + .020), (r - .0545) * 1.6) - .0062
        if PLAIN[0]: return [Shape(d, SEA), Shape(cf, SEA), Shape(tab, SEA), Shape(bt, WOOD)]
        seam = np.abs(np.abs(a) - 2.6) * .05; return [Shape(d, lambda k: np.where((hole[k] < .003)[:, None], LINING, aged(np.tile(SEA, (len(k), 1)), p[k], 1.6)), lambda k: np.maximum(line(seam[k], .0008) * .6, stitches(L[k], seam[k] - .0044) * .45), lambda k: np.c_[np.zeros(len(k)), np.where(hole[k] < .003, .2, dim(op(k), .75)), np.full(len(k), FLEECE)]), Shape(cf, lambda k: aged(paint(len(k), SEA * .94, (r[k] < .0410, LINING)), p[k], 1.6), lambda k: stitches(b[k] * .045, np.abs(q[k] + .020) - .0145) * .6, woven(FLEECE)), Shape(tab, lambda k: aged(np.tile(SEA * 1.08, (len(k), 1)), p[k]), lambda k: stitches(b[k] * .05, np.abs(q[k] + .020) - .0055) * .6, woven(FLEECE)), Shape(bt, WOOD, None, GLOSS)]
    return shapes

# ---- shorts, scraped knees, striped socks, boots a size too big
SEAT = Turned([(.535, .050), (.560, .096), (.60, .110), (.64, .108), (.70, .100), (.74, .096)], [(.535, .026), (.560, .070), (.60, .086), (.64, .086), (.70, .082), (.74, .078)], [(.535, -.026), (.560, -.078), (.60, -.094), (.64, -.092), (.70, -.080), (.74, -.076)], 2.2)
SHO = Legs(P, 'shorts', SEAT, (.0700, .0710, .0720, .0730), (.050, .048, .046, .044), way=lambda g: [P.HP[g] + [0, .01, -.004], P.HP[g] * [1, 0, 1] + [g * .008, .520, .004], P.HP[g] * [1, 0, 1] + [g * .016, .400, .008]], long=lambda p: .03 + .07 * bell(p[:, 1], .48, .05), wide=.045, hold=lambda p: (p[:, 1] > .66), stiff=.30, seed=19, blend=.020)
def shorts(p):
    g = SHO.g(); d = np.maximum(g(p), .408 - p[:, 1]); y = p[:, 1]
    if PLAIN[0]: return [Shape(d, SAND)]
    f = g.rest(p); w, t, a, _ = SHO.which(f); side = np.abs(a) * .070; hem = f[:, 1] - .428; return [Shape(d, lambda k: aged(np.tile(SAND, (len(k), 1)), p[k], 1.6), lambda k: np.maximum.reduce([line(side[k], .0008) * .6, stitches(f[k, 1], side[k] - .0045) * .5, stitches(a[k] * .07, hem[k]) * .6]), lambda k: woven(CANVAS, dim(g.open(p[k])), len(k)))]
LEGR = (.0500, .0490, .0420, .0380, .0400, .0390, .0330, .0270)
def legs(p):
    C = {g: curve([P.HP[g] + [0, -.10, 0], (P.HP[g] + P.KN[g]) / 2 + [g * .004, 0, .006], P.KN[g] + [0, 0, .004], (P.KN[g] + P.AN[g]) / 2 + [0, .010, -.012], P.AN[g] + [0, .04, 0]], 9) for g in (1, -1)}; d = np.full(len(p), 9.); t, a = np.zeros((2, len(p)))
    for g in (1, -1): e, u = chain(p, C[g], thick(len(C[g]), .046, .043, .0375, .0385, .0365, .0300, .0255)); f = e < d; d = np.where(f, e, d); t = np.where(f, u, t); a = np.where(f, np.arctan2(p[:, 0] - P.KN[g][0], p[:, 2]), a)
    y = p[:, 1]; d = np.minimum(d, np.minimum(*[ellipsoid(p, P.KN[g] + [0, .002, .018], (.0290, .0300, .0260)) for g in (1, -1)])); sk = y < .262; rib = .5 + .5 * np.cos(a * 34); s = d - (.0030 + .0006 * rib) * sk; roll = np.minimum(*[np.hypot(np.hypot(p[:, 0] - P.KN[g][0] - g * .0005, p[:, 2] + .004) - .0385, y - .262) - .0075 - .0008 * rib for g in (1, -1)])
    pl = A(P.KN[1][0] + .008, .352, 0); u, v = (p[:, 0] - pl[0]) * .88 + (y - pl[1]) * .47, (y - pl[1]) * .88 - (p[:, 0] - pl[0]) * .47; pb = box2(u, v, .0200, .0068, .005) + 9 * (p[:, 2] < .01)
    def col(k):
        c = s_ = P.flesh(len(k), p[k]); kn = np.minimum(*[np.linalg.norm((p[k] - P.KN[g] - [0, .004, .034]) * [1, 1, .4], axis=1) for g in (1, -1)]); c = lerp(c, P.RED, .42 * np.exp(-(kn / .020)**2)); scr = (speck(p[k] * [1, .3, 1], 260, 4) > .55) * (kn < .016) * (p[k, 0] < 0); c = lerp(c, A(206, 82, 74), scr * .7); c = lerp(c, A(244, 216, 186), inside(pb[k], .0004)); c = lerp(c, A(214, 178, 146), inside(pb[k], .0006) * line(np.abs(u[k]) - .0070, .0004)); st = (y[k] / .030) % 1; return np.where(sk[k][:, None], paint(len(k), KNIT, (st < .42, SEA * 1.1)), c)
    return [Shape(s, col, lambda k: sk[k] * (rib[k] < .2) * .45, lambda k: np.c_[np.where(sk[k], 0., .35), np.ones(len(k)), np.where(sk[k], JERSEY, 1.)]), Shape(roll, lambda k: aged(np.tile(KNIT, (len(k), 1)), p[k]), lambda k: (rib[k] < .2) * .45, woven(JERSEY))]
def boot(g):
    z0 = .84
    def shapes(p):
        x, y, z, c, mid, foot = last(P, g, p, z0, .10, 1.16); q = np.c_[x, y, z]; top = .024 + .012 * step(-.005, -.030, z); sole = np.maximum(foot - .0120, np.maximum(-y, y - top)) - .002; toe = ellipsoid(np.c_[x - mid, y, z], (0, .046, .100), (.0560, .0520, .0640)); body = limb(q, [(0, .070, -.016), (0, .078, .030), (0, .054, .090)], (.0480, .0470, .0460), 5)[0]; top_ = .232
        bend = .0035 * np.sin(y * 150 + 3 * np.sin(np.arctan2(x, z) + .6)) * bell(y, .105, .030); leg = limb(q, [(0, .070, -.010), (0, .150, -.008), (0, .250, -.006)], (.0490, .0520, .0590), 6)[0] + bend; leg = np.maximum(leg, y - top_); u = np.maximum(melt(melt(toe, body, .030), leg, .034), .012 - y); hole = np.maximum(np.hypot(x, z + .006) - .0425 - .11 * (y - .15), .165 - y); u = cut(u, hole, .004); rim = np.hypot(np.hypot(x, z + .006) - .0535, y - top_) - .0062; band_ = np.maximum(np.abs(u - .0015) - .0030, np.abs(y - .205) - .0050); pull = np.minimum(*[np.maximum(np.hypot(np.hypot(z + .004, y - top_ + .006) - .0165, 0 * x) - .0036, np.abs(np.abs(x) - .0560) - .0040) for _ in (0, 1)]) - .0006
        cap = z > .104 - 8 * (x - mid)**2; mud = step(.060, .012, y) * (.5 + .5 * speck(p, 40, 7)); splash = (speck(p, 120, 8) > .62) * step(.12, .03, y)
        return [Shape(u * z0, lambda k: lerp(aged(paint(len(k), BOOT, (hole[k] < .002, KNIT * .9)), p[k], .8), A(150, 118, 92), np.clip(mud[k] * .42 + splash[k] * .5, 0, .7)), lambda k: np.maximum(line(z[k] - .104 + 8 * (x[k] - mid[k])**2, .0012) * (y[k] < .085), line(np.abs(x[k]), .0008) * (z[k] < -.03) * .5), lambda k: np.c_[np.where(hole[k] < .002, 0., 1.), np.where(hole[k] < .002, .2, 1.), np.ones(len(k))]), Shape(sole * z0, lambda k: lerp(paint(len(k), KNIT * .98, (y[k] < .010, A(126, 88, 68))), A(140, 112, 90), mud[k] * .6), lambda k: np.maximum(line(y[k] - top[k] + .005, .0008) * .7, (np.abs((z[k] * 52) % 1 - .5) < .12) * (y[k] < .014) * .7)), Shape(rim * z0, KNIT, None, GLOSS), Shape(band_ * z0, KNIT, None, GLOSS), Shape(pull * z0, KNIT, None, GLOSS)]
    return shapes
def satchel(p):
    """A canvas satchel worn across him, with a fish-shaped patch sewn on by somebody at home."""
    x, y, z = p.T; G = COAT(p); c = A(.203, .580, -.018); n = unit(A(.97, .10, .10)); u = unit(np.cross([0, 1., 0], n)); v = np.cross(n, u); q = p - c; U, V_, W = q @ u, q @ v, q @ n; body = np.maximum(box2(U, V_, .066, .050, .012), np.abs(W) - .020) - .004; flap_ = np.maximum(box2(U, V_ - .018, .070, .038, .014), np.abs(W - .0265) - .0030) - .0015; buck = np.minimum(*[np.maximum(box2(U - g * .036, V_ + .024, .0075, .0105, .003), np.abs(W - .0325) - .0024) for g in (1, -1)]) - .0006
    fx, fy = U + .004, V_ - .022; fish = np.minimum(np.hypot(fx / .020, fy / .0115) - 1, 9) * .0115; tail = poly(fx, fy, [(.016, 0), (.030, .010), (.027, 0), (.030, -.010)]); fish = np.minimum(fish, tail); K = curve([(.200, .630, .030), (.142, .760, .120), (.040, .885, .124), (-.040, .972, .078), (-.060, 1.000, -.015), (-.030, .945, -.116), (.060, .800, -.134), (.160, .680, -.108), (.203, .630, -.055)], 20)
    i = cKDTree(K).query(p)[1]; T = unit(np.gradient(K, axis=0))[i]; w = p - K[i]; nn = unit(K[i] * [1, 0, 1] - [0, 0, -.01]); sd = np.cross(T, nn); st = np.maximum(np.abs((w * sd).sum(1)) - .0110, np.abs((w * nn).sum(1) - .006) - .0026) - .0008; st = np.maximum(st, np.abs((w * T).sum(1)) - .008)
    return [Shape(body, lambda k: aged(np.tile(SAND * .96, (len(k), 1)), p[k], 1.8), lambda k: line(box2(U[k], V_[k], .066, .050, .012) + .004, .0008) * .6, woven(CANVAS)), Shape(flap_, lambda k: aged(paint(len(k), SAND * 1.10, (inside(fish[k], .0004), SEA * 1.15), (np.hypot(fx[k] + .011, fy[k] - .002) < .0020, KNIT)), p[k], 1.8), lambda k: np.maximum(stitches(U[k] + V_[k], box2(U[k], V_[k] - .018, .070, .038, .014) + .0050) * .6, stitches(fx[k] + fy[k], fish[k] - .0014, .0036, .0006) * .8), woven(CANVAS)), Shape(buck, GREY, None, GLOSS), Shape(st, lambda k: aged(np.tile(BROWN * 1.1, (len(k), 1)), p[k], 1.4), lambda k: stitches(i[k] * .006, np.abs((w[k] * sd[k]).sum(1)) - .0080) * .6, woven(LEATHER, kind=1.))]
def strap_w(p):
    """The strap lies on the coat, the bag hangs at its end."""
    c = P.trunk_w(p); k = step(.700, .655, p[:, 1]) * (p[:, 0] > .09); return {'chest': c['chest'] * (1 - k), 'spine': c['spine'] * (1 - k), 'bag': k}
def coat_w(p):
    """Its skirts swing, and lie on the legs they cover (in front above all)."""
    o = P.top_w(p, .5); k = step(.675, .570, p[:, 1]); l = step(-.05, .05, p[:, 0]); g = .40 + .46 * step(-.03, .07, p[:, 2]); return {a: w * (1 - k) for a, w in o.items()} | dict(skirtL=k * l * .94 * (1 - g), skirtR=k * (1 - l) * .94 * (1 - g), legL=k * l * .94 * g, legR=k * (1 - l) * .94 * g)
def ear_flaps(p):
    """Cords from the hat's ear flaps, each with a tassel."""
    q = P.loc(p); m = fold(q); fl = ellipsoid(m, (.800, -.10, -.02), (.085, .36, .30)); fl = np.maximum(fl, np.abs(np.abs(m[:, 0] - .80 - .10 * m[:, 1]) - .0) - .060); C = A(.800, -.42, .02); cord, t = limb(m, [(.80, -.40, .0), (.82, -.66, .02), (.80, -.92, .05)], (.028, .028), 6); tas = limb(m, [(.80, -.90, .05), (.80, -1.14, .06)], (.040, .068), 4)[0] + .010 * np.cos(np.arctan2(m[:, 0] - .80, m[:, 2] - .05) * 11); rib = .5 + .5 * np.cos(m[:, 2] * 60)
    return [Shape(fl * P.S, lambda k: aged(np.tile(MUST, (len(k), 1)), p[k], 1.3), lambda k: (rib[k] < .2) * .45, woven(JERSEY)), Shape(cord * P.S, lambda k: paint(len(k), KNIT, (np.sin(t[k] * 46) > 0, SEA)), None, woven(JERSEY)), Shape(tas * P.S, lambda k: aged(np.tile(KNIT, (len(k), 1)), p[k]), None, woven(FLEECE))]
def flap_w(p): q = P.loc(p); k = step(-.34, -.70, q[:, 1]); return dict(head=1 - k, flapL=k * (q[:, 0] > 0), flapR=k * (q[:, 0] <= 0))
def hat_w(p): k = step(P.more['bob'][1][1] - .012, P.more['bob'][1][1] + .016, p[:, 1]); return dict(head=1 - k, bob=k)

def parts():
    b = lambda *a: tuple(P.out(a)); O = P.body(); O.append(cel('hat', hat, b(-1.1, -.1, -1.2), b(1.1, 2.1, 1.0), .0046, 9500, hat_w, detail=1.1)); O.append(cel('earflaps', ear_flaps, b(-1.1, -1.3, -.5), b(1.1, .4, .5), .0036, 2600, flap_w, ink=.7))
    q = cel('coat', coat, (-.25, .46, -.21), (.25, 1.03, .21), .0044, 14000, coat_w, detail=1.1); O.append(q); q = cel('toggles', toggles, (-.09, .68, .03), (.09, .91, .17), .0022, 4200, P.trunk_w, ink=.6, detail=1.2); q.uses = ('coat',); O.append(q); O.append(cel('hood', hood, (-.17, .88, -.2), (.17, 1.07, .13), .0036, 7000, 'chest'))
    for g, n in ((1, 'L'), (-1, 'R')): O.append(cel('sleeve' + n, sleeve(g), tuple(SL[g].C.min(0) - .07), tuple(SL[g].C.max(0) + .07), .0036, 7000, P.arm_w(g))); O.append(cel('shoe' + n, boot(g), (P.AN[g][0] - .09, -.01, -.09), (P.AN[g][0] + .09, .23, .17), .0034, 6500, P.boot_w(g, .060, .030), detail=1.2))
    O += P.hands(); O.append(cel('shorts', shorts, (-.2, .39, -.13), (.2, .72, .13), .0050, 4000, P.leg_w)); O.append(cel('legs', legs, (-.13, .12, -.09), (.13, .47, .09), .0040, 4200, P.leg_w)); O.append(cel('satchel', satchel, (-.1, .52, -.16), (.23, 1.01, .15), .0034, 7000, strap_w)); return O
if __name__ == '__main__': P.bake(parts, 1.45, 62000)
