"""
Kilnar, the game's own Pyrus Bakugan of the second six: a great ape who is his own forge. Crimson hair, an ash-grey back,
a furnace door in his beaten copper breastplate, two iron flues burning on his back, and iron hammer-gauntlets he
leans his weight on.
"""
from creature import *

FUR, FURD, FURT = np.array([150, 34, 24.]), np.array([48, 9, 12.]), np.array([214, 92, 50.])
ASH, ASHD, ASHT = np.array([150, 140, 136.]), np.array([62, 52, 54.]), np.array([214, 206, 200.])
SKIN, COPPER, BRASS = np.array([92, 74, 74.]), np.array([206, 114, 62.]), np.array([226, 168, 84.])
IRON, LEATHER, HOT, SUN = np.array([98, 96, 106.]), np.array([104, 62, 36.]), np.array([255, 116, 20.]), np.array([255, 206, 84.])
BONE, NAIL = np.array([232, 218, 190.]), np.array([44, 36, 38.])
MC, MI, ML = (.38, .40), (.34, .46), (0, .74)   # surfaces: copper, iron, leather

# where the joints are (left; the right arm stands a little further back)
S0 = np.array([.76, 1.50, .02]); ARM = {1: (S0, np.array([1.07, 1.03, .10]), np.array([1.00, .47, .40])), -1: (S0, np.array([1.09, 1.00, .02]), np.array([.98, .47, .24]))}
HIP, KNEE, ANK = np.array([.31, .80, -.28]), np.array([.52, .53, .06]), np.array([.47, .17, -.16])
HC, HS = np.array([0, 1.83, .44]), 1.28   # the head: where, how big
BONES = Bones(dict(neck=(None, (0, 1.60, .10), .5), head=('neck', (0, 1.76, .32), .5), jaw=('head', tuple(HC + HS * np.array([0, -.07, .02])), .55),
    leg_fl=(None, tuple(S0), .55), leg_fr=(None, tuple(S0 * [-1, 1, 1]), .55), leg_bl=(None, tuple(HIP), .3), leg_br=(None, tuple(HIP * [-1, 1, 1]), .3)))

SLIT = .0128   # how wide the eyes are open
# ---- the body under the hair
def core(m, soft=1.):
    d = ellipsoid(m, (0, .82, -.32), (.40, .30, .33)); d = melt(d, ellipsoid(m, (0, 1.04, -.10), (.44, .34, .38)), .10); d = melt(d, ellipsoid(m, (0, 1.38, -.05), (.60, .40, .43)), .10); return melt(d, ellipsoid(m, (0, 1.62, -.14), (.44, .25, .32)), .12)
def torso(p):
    m = fold(p); d = core(m)
    d = melt(d, ellipsoid(m, (.25, 1.45, .22), (.27, .20, .18)), .045); d = melt(d, ellipsoid(m, (.47, 1.22, -.14), (.18, .34, .27)), .07)
    for y, r in ((1.16, .125), (1.00, .120), (.86, .11)): d = melt(d, ellipsoid(m, (.105, y, .19 - .22 * (1.1 - y)), (r, .080, .085)), .03)
    return melt(d, ellipsoid(m, (.36, 1.66, -.02), (.24, .13, .20)), .08)
def armflesh(p, s):
    q = p * [s, 1, 1]; S, E, W = ARM[s]; A = unit(E - S); side = np.array([.8, .5, 0])
    d = ellipsoid(q, S + [-.01, .01, 0], (.265, .265, .265)); u = limb(q, [S, (S + E) / 2 + [.02, 0, 0], E], (.21, .195, .165))[0]; d = melt(d, u, .07)
    d = melt(d, limb(q, [S + [.02, -.16, .13], (S + E) / 2 + [.0, .0, .10], E + [-.02, .10, .06]], (.07, .125, .06))[0], .05); d = melt(d, limb(q, [S + [.10, -.12, -.12], (S + E) / 2 + [.06, .04, -.10], E + [.02, .08, -.06]], (.07, .120, .06))[0], .05)
    return melt(d, limb(q, [E, E * .5 + W * .5, W], (.165, .165, .125))[0], .05)
def legflesh(m):
    d = limb(m, [HIP + [.02, -.02, 0], (HIP + KNEE) / 2 + [.05, .03, .02], KNEE], (.27, .235, .165))[0]; d = melt(d, limb(m, [KNEE, (KNEE + ANK) / 2 + [.02, 0, -.05], ANK], (.155, .150, .105))[0], .05); return melt(d, ellipsoid(m, (.33, .84, -.36), (.23, .24, .24)), .08)
NECK = [(0, 1.56, .02), (0, 1.70, .20), (0, 1.80, .40)]
def flesh(p):
    d = torso(p); d = melt(d, limb(p, NECK, (.30, .255, .22))[0], .10); m = fold(p); d = melt(d, legflesh(m), .07); return melt(d, np.where(p[:, 0] > 0, armflesh(p, 1), armflesh(p, -1)), .08)
def flow(p):
    """Which way the hair lies: down the back and the limbs, off the chest to the sides."""
    x, y, z = p.T; s = np.sign(x); a = step(.55, .95, np.abs(x)); f = np.stack([s * .30 * step(1.0, 1.6, y) + s * .15, -np.ones(len(p)), -.35 * step(.9, 1.5, y) * (z < .1)], 1); g = np.stack([s * .42, -np.ones(len(p)), .15 + 0 * x], 1); return unit(f * (1 - a[:, None]) + g * a[:, None])
def bare(p):
    """How bare the skin is: the breast and belly."""
    x, y, z = p.T; return step(.0, .09, z - .06 - .5 * (np.abs(x) / .5)**2 * .22 + .05 * speck(p, 9)) * (1 - step(.34, .46, np.abs(x) + .03 * speck(p, 14, 1))) * step(.66, .76, y) * (1 - step(1.60, 1.70, y))
def ashen(p):
    x, y, z = p.T; e = np.abs(x) / .62 + ((y - 1.12) / .62)**2 * .8 + .22 * speck(p, 7) + .10 * strands(p, (0, -1., 0), 22, 5); return (1 - step(.75, 1.10, e)) * step(.02, -.14, z)
def body(p):
    d = flesh(p); h = [None]
    def fur(m): return hair(p[m], flow(p[m]))
    d = d - (0 if PLAIN[0] and len(p) < 1 else .009 * strands(p, flow(p), 15, 4, 6) * (1 - bare(p)))
    def paint(m):
        q = p[m]; f = flow(q); h = hair(q, f); c = furry(q, f, FURD, FUR, FURT, h); a = ashen(q); c = c * (1 - a[:, None]) + furry(q, f, ASHD, ASH, ASHT, h) * a[:, None]; b = bare(q); return c * (1 - b[:, None]) + hide(q, SKIN * 1.12) * b[:, None]
    def relief(m): q = p[m]; b = bare(q); return np.clip(.5 - .55 * fur(m), 0, 1) * (1 - b) + creases(q) * b * .8
    return [Shape(d, paint, relief, (0, .86))]
def bend(p):
    """Bones for the soft body: arms from the shoulder, the neck."""
    x, y, z = p.T; out = {}
    for s, n in ((1, 'leg_fl'), (-1, 'leg_fr')): S, E, W = ARM[s]; q = p * [s, 1, 1] - S; out[n] = step(-.14, .16, q @ unit(E - S + [.35, .25, 0])) * step(.42, .56, p[:, 0] * s) * step(.03, -.03, armflesh(p, s) - legflesh(fold(p)))
    t = (p - NECK[0]) @ unit(np.subtract(NECK[2], NECK[0])); near = step(.42, .26, np.linalg.norm(np.cross(p - NECK[0], unit(np.subtract(NECK[2], NECK[0]))), axis=1)); out['neck'] = step(.02, .30, t) * near * (1 - out['leg_fl'] - out['leg_fr']); return out

# ---- the head (its own frame: chin tucked, looking ahead)
hin, HM = frame(HC, (0, -.10, 1)); LH = lambda p: hin(p) / HS
def skull(q):
    m = fold(q); d = ellipsoid(m, (0, .055, -.045), (.172, .175, .205)); d = melt(d, ellipsoid(m, (0, .185, -.10), (.052, .115, .165)), .07); d = melt(d, ellipsoid(m, (.108, -.030, .085), (.070, .070, .085)), .04)
    d = melt(d, limb(m, [(0, .040, .186), (.048, .050, .188), (.104, .078, .162), (.166, .070, .078)], (.031, .036, .038, .030))[0], .036); d = melt(d, ellipsoid(m, (0, -.070, .150), (.118, .085, .110)), .04)
    d = melt(d, limb(m, [(0, .060, .175), (0, .0, .210), (0, -.030, .235)], (.030, .030, .036))[0], .03); d = melt(d, ellipsoid(m, (.036, -.034, .232), (.038, .030, .036)), .016)
    d = melt(d, ellipsoid(m, (0, -.100, .215), (.098, .034, .056)), .025); eye = ellipsoid(m, (.070, .010, .196), (.040, .025, .046)); d = -melt(-d, eye, .016)
    return -melt(-d, ellipsoid(m, (.031, -.044, .268), (.0165, .0125, .030)), .008)
def face(q):
    """Bare face (1) against the hair round it."""
    x, y, z = fold(q).T; return step(.178, .150, np.hypot(x / (1.10 + .40 * step(.02, .07, y)), (y + .010) / 1.16) + .012 * speck(q, 40)) * step(-.01, .04, z + .06 * step(.03, .07, y))
def head(p):
    q = LH(p); m = fold(q); d = skull(q); d = np.maximum(d, -(np.maximum(-.120 - q[:, 1], .03 - q[:, 2]) * -1) if False else np.where(q[:, 2] > .0, -(q[:, 1] + .128 + .10 * np.maximum(.10 - q[:, 2], 0)), -9)); way = unit(np.stack([np.sign(q[:, 0]) * .8, -.35 * np.ones(len(q)), -.9 * np.ones(len(q))], 1))
    d = d - .0045 * strands(q, way, 24, 4, 6) * (1 - face(q))
    def paint(k):
        r = q[k]; f = face(r)[:, None]; x, y, z = fold(r).T; s = hide(r, SKIN, .034, 12) * (1 + .20 * step(.03, .07, y) * step(.12, .17, z) + .16 * step(-.02, -.06, y) - .45 * step(.050, .022, np.hypot(x - .070, (y - .010) * 1.3)))[:, None]; lip = step(-.075, -.100, y) * step(.15, .19, z); s = lerp(s, SKIN * [.98, .72, .74], lip * .8); return furry(r, way[k], FURD, FUR, FURT) * (1 - f) + s * f
    def relief(k):
        r = q[k]; f = face(r); x, y, z = fold(r).T; w = np.zeros(len(r))
        for c, a in ((-.052, .30), (-.070, .42), (-.088, .50)): w = np.maximum(w, (1 - step(.0015, .0055, np.abs(y - c + a * (x - .035)))) * step(.050, .068, x) * step(.115, .095, x) * step(.10, .14, z))   # folds beside the nose
        for c in (.105, .122, .138): w = np.maximum(w, .7 * (1 - step(.001, .005, np.abs(y - c - .05 * np.sin(x * 22)))) * step(.10, .06, x))   # and on the brow
        return np.clip(.5 - .55 * hair(r, way[k]), 0, 1) * (1 - f) + np.maximum(creases(r, .034, 12) * .6, w) * f
    eye = sphere(m, (.068, .008, .160), .0325) * HS; r = np.hypot(m[:, 0] - .0690, q[:, 1] - .008)
    def iris(k): t = r[k]; c = ramp(np.clip(t / .030, 0, 1), (255, 226, 130), (255, 184, 56), HOT, (150, 34, 8), (52, 12, 10)); g = 1 - .8 * step(.018, .028, t); b = t < .0082; c = np.where(b[:, None], 14, c); return c, np.where(b, 0, g)
    sl = q[:, 1] - .006 - .42 * (m[:, 0] - .068); lid = np.maximum(np.abs(ellipsoid(m, (.068, .008, .160), (.0375, .0360, .0385))) - .0050, -(np.abs(sl) - SLIT + 3.0 * (m[:, 0] - .068)**2)) * HS
    ear = np.maximum(ellipsoid(m, (.186, .020, -.035), (.022, .052, .040)), -ellipsoid(m, (.203, .020, -.026), (.016, .036, .026))) * HS
    # upper teeth: a row of flat ones, a blunt fang at each side
    a = np.arctan2(m[:, 0], q[:, 2] - .10); arc = np.hypot(m[:, 0] / .86, q[:, 2] - .10); tooth = np.abs((a / .23) % 1 - .5) * .23 * .12; row = np.maximum.reduce([np.abs(arc - .128) - .010, np.abs(q[:, 1] + .131) - .016, a - 1.0, .0022 - (.23 * .12 / 2 - tooth)]) * HS * .8
    roof = ellipsoid(m, (0, -.112, .13), (.095, .020, .115)) * HS
    return [Shape(d * HS, paint, relief, (0, .72)), Shape(eye, iris, None, (0, .12)), Shape(lid, SKIN * .55, None, (0, .6)), Shape(ear, lambda k: hide(q[k], SKIN * .95, .034), None, (0, .7)), Shape(row, BONE * .94, None, (0, .35)), Shape(roof, (74, 14, 18), None, (0, .4))]
def jaw(p):
    q = LH(p); m = fold(q); d = ellipsoid(m, (0, -.165, .115), (.108, .055, .125)); d = melt(d, ellipsoid(m, (0, -.180, .195), (.070, .042, .048)), .035); d = melt(d, limb(m, [(.0, -.150, .238), (.062, -.146, .212), (.100, -.135, .135)], (.020, .020, .018))[0], .018); d = melt(d, limb(m, [(.098, -.150, .10), (.135, -.09, .02), (.140, -.03, -.03)], (.045, .045, .04))[0], .04)
    d = np.maximum(d, np.where(q[:, 2] > .02, q[:, 1] + .133 - .03 * step(.0, .06, .085 - q[:, 2]) - .042 * step(.062, .092, m[:, 0]) * step(.185, .125, q[:, 2]), -9)); d = -melt(-d, ellipsoid(m, (0, -.135, .125), (.074, .022, .085)), .008); beard = step(.02, .06, np.maximum(-.166 - q[:, 1], .10 - q[:, 2]) + .01 * speck(q, 30)); way = unit(np.array([0, -.8, -.5])); d = d - .006 * strands(q, way, 24, 4, 6) * beard
    def paint(k): r = q[k]; b = beard[k][:, None]; s = hide(r, SKIN * 1.08, .034, 12); s = lerp(s, SKIN * [.98, .72, .74], step(-.166, -.150, r[:, 1]) * step(.13, .17, r[:, 2]) * .8); return s * (1 - b) + furry(r, way, FURD, FUR, FURT) * b
    a = np.arctan2(m[:, 0], q[:, 2] - .10); arc = np.hypot(m[:, 0] / .84, q[:, 2] - .10); tooth = np.abs((a / .23) % 1 - .5) * .23 * .12; row = np.maximum.reduce([np.abs(arc - .112) - .009, np.abs(q[:, 1] + .134) - .014, a - .62, .0022 - (.23 * .12 / 2 - tooth)]) * HS * .8
    t, at = limb(m, [(.066, -.152, .190), (.082, -.112, .232), (.098, -.068, .246), (.106, -.034, .236)], (.0225, .0235, .0190, .0125)); cap = np.maximum(t - .005, np.abs(at - .36) - .085); tongue = ellipsoid(m, (0, -.142, .125), (.055, .016, .080))
    return [Shape(d * HS, paint, lambda k: np.clip(.5 - .55 * hair(q[k], way), 0, 1) * beard[k] + creases(q[k], .034, 12) * .6 * (1 - beard[k]), (0, .72)), Shape(row, BONE * .92, None, (0, .35)), Shape(t * HS, lambda k: BONE * (1.05 - .34 * (1 - at[k]) + .05 * np.sin(at[k] * 60))[:, None], None, (0, .35)), Shape(cap * HS, lambda k: beaten(p[k], BRASS, .02), None, MC), Shape(tongue * HS, (150, 44, 44), None, (0, .4))]
def crown(m): return melt(ellipsoid(m, (0, .055, -.045), (.172, .175, .205)), ellipsoid(m, (0, .185, -.10), (.052, .115, .165)), .07)
def helm(p):
    """An iron band across the brow and a copper keel over the crest."""
    q = LH(p); m = fold(q); x, y, z = m.T; s = skull(q); lon = np.arctan2(x, z + .03); out = []
    d2 = np.maximum(np.abs(y - .122 - .055 * (x / .14)**2 * (z > 0) + .03 * np.maximum(-z, 0)) - .024, 0) ; cap = crown(m); band = np.maximum(np.abs(cap - .008) - .013, np.abs(y - (.140 - .22 * np.maximum(-z, 0))) - .025)
    keel = np.maximum(np.abs(s - .013) - .014, np.maximum(x - np.interp(z, [-.28, -.1, .1, .19], [.020, .040, .044, .030]), .118 - y + 1.5 * np.maximum(-.16 - z, 0) * 0)); ridge = np.maximum(s - .044 - .012 * np.cos(z * 34), np.maximum(x - .0115, .135 - y))
    riv = np.min([sphere(m, c, .0085) for c in RIV], 0)
    return [Shape(band * HS, lambda k: beaten(p[k], IRON, .035, .3), lambda k: dents(p[k], .035) * .3, MI), Shape(keel * HS, lambda k: beaten(p[k], COPPER, .035, .2, .5), lambda k: dents(p[k], .035) * .35, MC), Shape(ridge * HS, lambda k: beaten(p[k], BRASS, .035, .2), None, MC), Shape(riv * HS, BRASS, None, MC)]
def on(f, ds, out, o=(0, .05, -.03)):
    """Spots on a skin, looked for from inside, along these directions."""
    o = np.array(o); r = []
    for d in unit(np.asarray(ds, float)):
        a, b = 0., .6
        for _ in range(30): t = (a + b) / 2; a, b = (t, b) if f((o + d * t)[None])[0] < out else (a, t)
        r.append(o + d * a)
    return r
RIV = [on(crown, [(np.sin(a), 0, np.cos(a))], .020, (0, y, -.045))[0] for a, y in ((.55, .140), (1.02, .140), (1.55, .134), (2.10, .115), (2.65, .100))] + on(skull, [(.14, .85, .8), (.17, 1.5, .5), (.17, 1.6, -.3), (.14, 1.1, -.9)], .026)

# ---- armour
def plate_skin(m): return core(m) if False else melt(core(m), ellipsoid(m, (.23, 1.44, .20), (.28, .21, .18)), .14)
def front_at(y):
    a, b = 0., 1.2
    for _ in range(40): t = (a + b) / 2; a, b = (t, b) if plate_skin(np.array([[0, y, t]]))[0] < .055 else (a, t)
    return np.array([0, y, a])
FC = front_at(1.33); _a, _b = front_at(1.45), front_at(1.21); FN = unit(np.cross([1., 0, 0], _a - _b) * [1, 1, 1]); fin, FM = frame(FC, FN)
OUT = [(-.30, 1.66), (0, 1.66), (.16, 1.69), (.34, 1.69), (.50, 1.60), (.56, 1.44), (.52, 1.27), (.40, 1.13), (.24, 1.05), (.12, 1.02), (0, 1.01), (-.30, 1.01)]
BOLT = [(np.cos(a) * .196, np.sin(a) * .196) for a in np.arange(12) * np.pi / 6 + np.pi / 12]
def breast(p):
    m = fold(p); x, y, z = m.T; s = plate_skin(m); o = poly(x, y, OUT); q = fin(p); u, v, w = q.T; r = np.hypot(u, v); shell = np.abs(s - .040) - .017; d = np.maximum(np.maximum(shell, o), np.maximum(-z, .17 - r)); trim = np.maximum(np.maximum(np.abs(s - .044) - .026, np.abs(o + .014) - .014), -z)
    seam = np.minimum(np.abs(x - .30 - .25 * (y - 1.33)), np.abs(o + .055)); rv = np.min([np.linalg.norm(m - c, axis=1) for c in BRIV], 0) - .016
    ring = slab(np.abs(r - .196) - .040, w - .008, .046, .012); notch = np.abs((np.arctan2(v, u) / (np.pi / 6)) % 1 - .5); lip = np.hypot(r - .156, w - .046) - .015; bars = np.minimum.reduce([np.hypot(u - k, w - .020 + .10 * u * u) - .0135 for k in (-.105, -.035, .035, .105)] + [np.hypot(v - k, w - .012 + .10 * u * u) - .0125 for k in (.062, -.070)]); bars = np.maximum(bars, r - .165)
    bolts = np.min([np.maximum(np.maximum.reduce([np.abs((u - a) * np.cos(t) + (v - b) * np.sin(t)) for t in (0, np.pi / 3, 2 * np.pi / 3)]) - .0155, np.abs(w - .056) - .012) for a, b in BOLT], 0)
    hinge = np.min([np.maximum(np.hypot(u + .246, w - .034) - .026, np.abs(v - k) - .040) for k in (.088, -.088)], 0); latch = np.minimum(box(q, (.243, 0, .050), (.036, .030, .020), .008), np.maximum(np.hypot(u - .250, v + .055) - .014, np.abs(w - .050) - .010)); coal = slab(r - .172, w + .055 - .022 * bumps(p, 26) - .030 * np.sqrt(np.clip(1 - (r / .18)**2, 0, 1)), .020)
    def bed(k):
        a = p[k]; d_, i = grain(.052, 7).at(a); t = np.clip(1 - d_ / .015, 0, 1); hot = np.clip(.62 - r[k] / .30 + .30 * speck(a, 13), 0, 1); c = ramp(np.clip(.25 * hot + .85 * t * (.55 + hot), 0, 1), (96, 14, 6), (226, 62, 8), HOT, SUN, (255, 240, 180)); return c, np.clip(.45 + t, 0, 1)
    iron = lambda k: beaten(p[k], IRON, .045, .35); hot_iron = lambda k: lerp(beaten(p[k], IRON * .75, .045, .3), (190, 52, 16), .55 * np.clip(1 - np.abs(v[k]) / .16, 0, 1))
    return [Shape(d, lambda k: beaten(p[k], COPPER, .062, .35, .55), lambda k: np.maximum(dents(p[k], .062) * .40, 1 - step(.004, .013, seam[k])), MC), Shape(trim, lambda k: beaten(p[k], BRASS, .04, .25), lambda k: dents(p[k], .04) * .3, MC), Shape(rv, lambda k: beaten(p[k], BRASS * .9, .03), None, MC),
        Shape(ring, iron, lambda k: np.maximum(dents(p[k], .045) * .3, 0 * notch[k]), MI), Shape(lip, lambda k: beaten(p[k], BRASS, .03, .4), None, MC), Shape(bars, hot_iron, None, MI), Shape(bolts, lambda k: beaten(p[k], COPPER * .9, .03), None, MC), Shape(hinge, iron, lambda k: (np.abs((v[k] / .027) % 1 - .5) > .42) * .9, MI), Shape(latch, lambda k: beaten(p[k], BRASS, .03), None, MC), Shape(coal, bed, None, (0, .8))]
def place(ds, sdf, base): return onto(sdf, base)[0]
BRIV = onto(lambda q: plate_skin(q) - .058, [(x_, y_, .5) for x_, y_ in ((.10, 1.63), (.25, 1.645), (.40, 1.60), (.49, 1.47), (.49, 1.34), (.41, 1.20), (.29, 1.115), (.15, 1.06))])[0]

FLUE = [(.235, 1.52, -.44), (.265, 1.74, -.58), (.315, 1.98, -.66), (.335, 2.26, -.655)]
def boiler(p):
    """The iron back plate the two flues stand on, belted to the breastplate."""
    m = fold(p); x, y, z = m.T; s = plate_skin(m); o = poly(x, y, [(0, 1.72), (.20, 1.72), (.38, 1.64), (.47, 1.44), (.42, 1.24), (.26, 1.13), (0, 1.10)]); d = np.maximum(np.maximum(np.abs(s - .050) - .030, o), z); trim = np.maximum(np.maximum(np.abs(s - .054) - .038, np.abs(o + .017) - .017), z); seam = np.minimum(np.abs(x), np.abs(y - 1.41)); rv = np.min([np.linalg.norm(m - c, axis=1) for c in KRIV], 0) - .017
    belt = np.maximum(np.abs(s - .024) - .013, np.abs(y - 1.225 + .06 * z) - .046); belt = np.maximum(belt, np.abs(z) - .34); edge = np.abs(y - 1.225 + .06 * z)
    return [Shape(d, lambda k: beaten(p[k], IRON, .060, .45), lambda k: np.maximum(dents(p[k], .060) * .35, 1 - step(.004, .013, seam[k])), MI), Shape(trim, lambda k: beaten(p[k], COPPER, .04, .4, .5), lambda k: dents(p[k], .04) * .3, MC), Shape(rv, lambda k: beaten(p[k], BRASS * .9, .03), None, MC), Shape(belt, lambda k: LEATHER * (.86 + .20 * bumps(p[k], 12) + .14 * speck(p[k], 46))[:, None], lambda k: np.maximum((1 - step(.002, .006, np.abs(edge[k] - .036))) * .7, creases(p[k], .024) * .35), ML)]
KRIV = onto(lambda q: plate_skin(q) - .078, [(x_, y_, -.6) for x_, y_ in ((.06, 1.675), (.06, 1.45), (.06, 1.37), (.06, 1.155), (.22, 1.45), (.22, 1.37), (.37, 1.45), (.37, 1.37), (.41, 1.55), (.36, 1.25))])[0]
FC_ = curve(FLUE, 9)
def flue(p):
    d, t = chain(p, FC_, thick(len(FC_), .118, .100, .086, .082)); top = unit(np.subtract(FLUE[3], FLUE[2])); e = (p - FLUE[3]) @ top; ax = np.linalg.norm(p - FLUE[3] - e[:, None] * top, axis=1); wall = np.maximum(d, e); bore = np.maximum(ax - .066, -e - .17); wall = np.maximum(wall, -bore); lip = np.maximum(np.hypot(ax - .088, e + .016) - .024, 0) if False else np.hypot(ax - .086, e + .014) - .0235
    rings = np.min([np.maximum(d - .016, np.abs(t - c) - w) for c, w in ((.20, .030), (.47, .026), (.74, .026))], 0); rn = np.full(len(p), 9.); foot = np.maximum(d - .034, np.abs(t - .05) - .055)
    def sooty(k): a = np.clip((t[k] - .55) / .45, 0, 1); c = beaten(p[k], IRON, .045, .4); c = lerp(c, (26, 22, 24), a * .75); g = np.clip(-e[k] / .15, 0, 1) * (ax[k] < .070) * (e[k] > -.20); return lerp(c, HOT, g * .95), g * .95
    return [Shape(wall, sooty, lambda k: dents(p[k], .045) * .35, MI), Shape(lip, lambda k: lerp(beaten(p[k], IRON, .03, .3), (150, 44, 18), .35 + 0 * e[k]), None, MI), Shape(rings, lambda k: beaten(p[k], COPPER, .035, .45, .5), lambda k: dents(p[k], .035) * .3, MC), Shape(foot, lambda k: beaten(p[k], IRON * .9, .04, .5), None, MI)]

POLE = unit(np.array([.50, .86, .06]))
def pauldron(p):
    q = p - S0; r = np.linalg.norm(q, axis=1); u = unit(np.cross(POLE, [0, 0, 1.])); v = np.cross(POLE, u); h = q @ POLE; th = np.arccos(np.clip(h / np.maximum(r, 1e-6), -1, 1)); az = np.arctan2(q @ v, q @ u); out = []
    for i, (R, a, w) in enumerate(((.372, .78, 0), (.350, 1.16, .10), (.328, 1.52, .20))):
        lim = a + .06 * np.cos(az * 2 + .5) + .03 * np.sin(az * 9 + i) * 0; R_ = R + .014 * np.cos(th / a * 1.5); lame = np.maximum(np.abs(r - R_) - .014, (th - lim) * R); trim = np.hypot(r - R_ - .004, (th - lim) * R) - .0175; n = 12 + 2 * i; k0 = np.abs((az / (2 * np.pi) * n) % 1 - .5) / n * 2 * np.pi * R * np.sin(a); riv = np.sqrt(k0**2 + ((th - lim) * R + .050)**2 + (r - R_ - .012)**2) - .0135
        out += [Shape(lame, lambda k: beaten(p[k], COPPER, .058, .35, .55), lambda k, R=R, lim=lim: np.maximum(dents(p[k], .058) * .40, (1 - step(.004, .012, np.abs((th[k] - lim[k]) * R + .085)))), MC), Shape(trim, lambda k: beaten(p[k], IRON, .035, .3), lambda k: dents(p[k], .035) * .3, MI), Shape(riv, lambda k: beaten(p[k], BRASS, .03), None, MC)]
    boss = ellipsoid(q @ np.stack([u, v, POLE], 1), (0, 0, .378), (.105, .105, .050)); ring = np.hypot(np.hypot(q @ u, q @ v) - .112, h - .372) - .018
    return out + [Shape(boss, lambda k: beaten(p[k], IRON, .035, .25), lambda k: dents(p[k], .035) * .35, MI), Shape(ring, lambda k: beaten(p[k], BRASS, .03, .3), None, MC)]

def gauntlet(s):
    S, E, W = ARM[s]; into, M = frame(E, W - E, (1, 0, .0)); L = np.linalg.norm(W - E); ks = np.arange(8) * np.pi / 4 + np.pi / 8
    def shapes(p):
        q = into(p); x, y, z = q.T; t = z / L; R = np.interp(t, [-.05, .10, .45, .80, 1.0, 1.12], [.232, .240, .216, .208, .230, .250]); f = np.stack([x * np.cos(k) + y * np.sin(k) for k in ks]); o = np.logaddexp.reduce(f / .012, 0) * .012 - .010; side = f.argmax(0); along = np.abs(-x * np.sin(ks[side]) + y * np.cos(ks[side]))
        tube = lambda a, b, up: np.maximum(o - R - up, np.maximum(a * L - z, z - b * L)); d = tube(-.02, 1.08, 0); out = np.stack([x, y], 1) @ np.array([.92, .38]); vent = np.full(len(p), 9.); cx = -x * .38 + y * .92
        for c in (.36, .50, .64): vent = np.minimum(vent, np.maximum(np.abs(z - c * L + .28 * cx) - .017, np.abs(cx) - .062))
        vent = np.where(out > 0, vent, 9.); hollow = np.maximum(vent, -(out - R + .055)); d = np.maximum(d, -np.maximum(vent, .10 - out)); glow = np.maximum(np.abs(out - R + .050) - .012, np.maximum(np.abs(cx) - .075, np.abs(z - .5 * L) - .15)); lip = np.maximum(np.abs(vent - .007) - .007, np.abs(o - R - .003) - .010)
        bands = np.minimum(tube(-.05, .045, .024), tube(.99, 1.10, .026)); mid = tube(.20, .25, .010); mid = np.minimum(mid, tube(.76, .81, .010)); rv = np.full(len(p), 9.)
        for c in (-.0025, 1.045):
            Rc = np.interp(c, [-.05, .10, .45, .80, 1.0, 1.12], [.232, .240, .216, .208, .230, .250]) + .022; rv = np.minimum(rv, np.sqrt((z - c * L)**2 + (o - Rc)**2 + along**2) - .016)
        cup = E + M @ np.array([0, 0, -.01]); el = np.linalg.norm(p - cup, axis=1); dome = np.maximum(np.abs(el - .235) - .016, (p - cup) @ -unit(np.array([.35, .10, -1.]) - (W - E) * .5) + .10); seam = np.abs(along - .072)
        return [Shape(d, lambda k: beaten(p[k], IRON, .055, .4), lambda k: np.maximum(dents(p[k], .055) * .40, .8 * (1 - step(.004, .012, seam[k])) * (vent[k] > .03)), MI), Shape(glow, lambda k: (ramp(np.clip(.6 + .5 * speck(p[k], 22) - 4 * np.abs(cx[k]) * .8, 0, 1), (200, 40, 6), HOT, SUN), 1.), None, (0, .8)), Shape(lip, lambda k: lerp(beaten(p[k], COPPER, .02), HOT, .25 + 0 * x[k]), None, MC), Shape(bands, lambda k: beaten(p[k], COPPER, .045, .4, .5), lambda k: dents(p[k], .045) * .35, MC), Shape(mid, lambda k: beaten(p[k], COPPER * .9, .035, .4, .4), None, MC), Shape(rv, lambda k: beaten(p[k], BRASS, .03), None, MC)]
    return shapes
def fist(s):
    S, E, W = ARM[s]; G = np.array([W[0] - .01, 0, W[2] + .07]); H = G - W; B = np.linalg.norm(H); into, M = frame(W, H, (1, 0, 0))   # x out, y ahead, z down to the ground
    def shapes(p):
        q = into(p); q = np.c_[q[:, 0] / 1.36, q[:, 1] / 1.32, q[:, 2]]; x, y, z = q.T; out = []; sk = lambda k: hide(p[k], SKIN * .85, .034, 10); cr = lambda k: creases(p[k], .034, 10)
        palm = box(q, (.004, -.002, .165), (.126, .084, .165), .060); out.append(Shape(palm, sk, cr, (0, .75)))
        for i in range(4):
            a = -.108 + .073 * i; l = (.0, .018, .012, -.012)[i]; d, t = limb(q, [(a, .045, .190), (a * 1.06, .088 + l * .4, B - .150), (a * 1.07, .070 + l, B - .050), (a * 1.04, .010 + l, B - .044), (a, -.044 + l, B - .070), (a * .96, -.050, B - .130)], (.050, .049, .046, .043, .040, .033), 6); out.append(Shape(d, sk, lambda k, t=t: np.maximum(creases(p[k], .034, 10) * .8, (np.abs((t[k] * 5) % 1 - .02) < .05) * .8), (0, .75)))
        d, t = limb(q, [(-.095, -.01, .09), (-.142, .022, .180), (-.140, .062, .265), (-.098, .090, .325)], (.056, .052, .047, .038), 6); out.append(Shape(d, sk, cr, (0, .75))); nail = ellipsoid(q, (-.100, .121, .322), (.026, .014, .034)); out.append(Shape(nail, NAIL, None, (0, .3)))
        back = box(q, (.002, .078, .110), (.118, .030, .088), .022); out.append(Shape(back, lambda k: beaten(p[k], IRON, .045, .3), lambda k: np.maximum(dents(p[k], .045) * .4, 1 - step(.002, .006, np.abs(box2(x[k], z[k] - .110, .090, .060, .015)))), MI)); mark = np.maximum(poly(np.abs(x), .118 - z, [(0, .058), (.018, .026), (.034, -.006), (.030, -.034), (0, -.048)]), np.abs(y - .107) - .005); out.append(Shape(mark, lambda k: (ramp(np.clip((z[k] - .06) / .10, 0, 1), (226, 62, 8), HOT, SUN), .9), None, (0, .6)))
        for i in range(4):
            a = -.108 + .073 * i; l = (.0, .018, .012, -.012)[i]; b = q - [a * 1.05, .116 + l * .6, B - .148]; c, sn = np.cos(-.10), np.sin(-.10); b = np.c_[b[:, 0], b[:, 1] * c - b[:, 2] * sn, b[:, 1] * sn + b[:, 2] * c]; k_ = box(b, (0, .012, 0), (.0325, .030, .078), .014); out.append(Shape(k_, lambda k: beaten(p[k], IRON * 1.1, .035, .25), lambda k: dents(p[k], .035) * .4, MI)); r1 = np.min([sphere(b, (0, .042, h), .0115) for h in (-.052, .052)], 0); out.append(Shape(r1, lambda k: beaten(p[k], BRASS, .03), None, MC))
        strap = np.maximum(np.abs(box(q, (.004, .0, .06), (.136, .098, .3), .06)) - .010, np.abs(z - .045) - .030); out.append(Shape(strap, lambda k: LEATHER * (.86 + .2 * bumps(p[k], 12))[:, None], lambda k: creases(p[k], .02) * .4, ML))
        for h in out: h.d = np.maximum(h.d, -p[:, 1])
        return out
    return shapes

def foot(p):
    """An ape's foot: four toes ahead, the great one standing off like a thumb."""
    q = p - [ANK[0], 0, ANK[2]]; u, w = turn(q[:, 2], q[:, 0], .30); f = np.c_[w, q[:, 1], u]; sk = lambda k: hide(p[k], SKIN * .85, .036, 10); cr = lambda k: creases(p[k], .036, 10)
    d = ellipsoid(f, (0, .085, -.045), (.105, .095, .120)); d = melt(d, limb(f, [(0, .100, .0), (.012, .085, .13), (.018, .060, .24)], (.105, .098, .075))[0], .05); d = melt(d, ellipsoid(f, (.015, .050, .215), (.125, .055, .085)), .04); out = [Shape(np.maximum(d, -p[:, 1]), sk, cr, (0, .75))]
    for a, c, l, r in ((-.055, -.04, .175, .043), (.010, .02, .195, .042), (.070, .12, .180, .040), (.120, .24, .150, .036), (-.085, -.62, .215, .050)):
        o = np.array([np.sin(c), 0, np.cos(c)]); b = np.array([a, .062, .235 if c > -.5 else .100]); d, t = limb(f, [b, b + o * l * .45 + [0, .030, 0], b + o * l * .80 + [0, .004, 0], b + o * l + [0, -.022, 0]], (r * 1.05, r, r * .97, r * .86), 6); out.append(Shape(np.maximum(d, -p[:, 1]), sk, lambda k, t=t: np.maximum(creases(p[k], .036, 10) * .8, (np.abs((t[k] * 3) % 1 - .5) < .05) * .8), (0, .75))); e = b + o * (l + r * .25) + [0, r * .30, 0]; into, _ = frame(e, o); out.append(Shape(np.maximum(ellipsoid(into(p * 0 + f), (0, 0, 0), (r * .66, r * .42, r * .80)), -p[:, 1]), NAIL, None, (0, .3)))
    return out
def greave(p):
    """Iron over the knee, a copper cuff round the shin."""
    into, M = frame(KNEE, unit(ANK - KNEE)); q = into(p); a = unit(KNEE - ANK); fwd = unit(np.array([.25, .15, 1.])); r = np.linalg.norm((p - KNEE) * [1, .92, 1], axis=1); h = (p - KNEE) @ fwd; cap = np.maximum(np.abs(r - .190) - .015, .085 - h); rim = np.maximum(np.hypot(h - .088, r - .192) - .017, 0) if False else np.hypot(h - .085, r - .192) - .0165; stud = ellipsoid((p - KNEE - fwd * .200), (0, 0, 0), (.040, .040, .026))
    L = np.linalg.norm(ANK - KNEE); ax = unit(ANK - KNEE); t = (p - KNEE) @ ax; c = KNEE + t[:, None] * ax + np.array([.012, 0, -.03]) * np.sin(np.clip(t / L, 0, 1) * np.pi)[:, None]; rr = np.linalg.norm(p - c, axis=1); cuff = np.maximum(np.abs(rr - .160) - .017, np.abs(t - .77 * L) - .075); ed = np.min([np.hypot(rr - .166, t - k) - .017 for k in (.77 * L - .072, .77 * L + .072)], 0); az = np.arctan2(p[:, 0] - c[:, 0], p[:, 2] - c[:, 2]); rv = np.sqrt((np.abs((az / (2 * np.pi) * 9) % 1 - .5) / 9 * 2 * np.pi * .17)**2 + (t - .77 * L)**2 + (rr - .176)**2) - .015
    return [Shape(cap, lambda k: beaten(p[k], IRON, .05, .3), lambda k: dents(p[k], .05) * .4, MI), Shape(rim, lambda k: beaten(p[k], COPPER, .035, .3, .4), None, MC), Shape(stud, lambda k: beaten(p[k], BRASS, .03), None, MC), Shape(cuff, lambda k: beaten(p[k], COPPER, .05, .4, .55), lambda k: dents(p[k], .05) * .4, MC), Shape(ed, lambda k: beaten(p[k], IRON, .035, .3), None, MI), Shape(rv, lambda k: beaten(p[k], BRASS, .03), None, MC)]
def girdle(p):
    """The smith's belt and his scorched leather apron, in three tongues."""
    m = fold(p); x, y, z = p.T; s = core(m); tilt = y - .815 - .10 * z; belt = np.maximum(np.abs(s - .040) - .018, np.abs(tilt) - .055); edge = np.abs(tilt); fz = .5; out = [Shape(belt, lambda k: LEATHER * .72 * np.ones((len(np.atleast_1d(k)), 1)) * (1 + .25 * bumps(p[k], 12) + .15 * speck(p[k], 46))[:, None], lambda k: np.maximum((1 - step(.002, .006, np.abs(edge[k] - .044))) * .8, creases(p[k], .024) * .4), ML)]
    ZB = BZ; bk = np.c_[x, y - .82, z - ZB - .075]; b = np.maximum(np.abs(box2(x, y - .82, .098, .080, .02) + .018) - .018, np.abs(bk[:, 2]) - .022); out.append(Shape(b, lambda k: beaten(p[k], BRASS, .035, .3), lambda k: dents(p[k], .035) * .3, MC)); out.append(Shape(np.maximum(box2(x, y - .82, .070, .052, .01), np.abs(bk[:, 2] + .006) - .014), lambda k: beaten(p[k], IRON, .035, .3), None, MI)); flame = poly(np.abs(x), y - .82, [(0, .046), (.016, .018), (.026, -.006), (.022, -.028), (0, -.040)]); out.append(Shape(np.maximum(flame, np.abs(bk[:, 2] - .010) - .010), lambda k: (np.tile(HOT, (len(np.atleast_1d(k)), 1)), .9), None, (0, .6)))
    for c, w, y1, dz, sg in ((-.150, .105, .36, .012, 1), (.150, .105, .38, .010, -1), (0, .115, .30, .040, 1)):
        tt = np.clip((.80 - y) / .5, 0, 1); cx = c * (1 + .10 * tt); half = w * (1 - .10 * tt**2); y0 = y1 + .035 * ((x - cx) / w)**2 + .012 * np.sin(x * 60 + c * 9); f = np.maximum(np.abs(x - cx) - half, np.maximum(y - .80, y0 - y)); zz = z - ZB - .030 - dz - .10 * tt**1.5 * .4 + .30 * (x - cx)**2 + .012 * np.sin(tt * 7 + c * 20); d = slab(f, zz, .013, .006) * .85
        def leather(k, f=f, tt=tt): a = p[k]; b_ = LEATHER * (.95 + .22 * bumps(a, 9) + .18 * speck(a, 40) - .10 * speck(a, 12, 3))[:, None]; b_ = lerp(b_, LEATHER * .32, np.clip(tt[k] * 1.3 - .75 + .35 * speck(a, 14, 5), 0, 1)); return b_
        out.append(Shape(d, leather, lambda k, f=f: np.maximum((np.abs(f[k] + .020) < .0035) * (np.sin((y[k] + x[k]) * 230) > -.2) * 1., creases(p[k], .034, 14) * .35), ML)); rv = np.sqrt((np.abs(x - cx) - w * .62)**2 + (y - .735)**2 + (zz - .014)**2) - .014; out.append(Shape(rv, lambda k: beaten(p[k], BRASS, .03), None, MC))
    return out
def _bz():
    a, b = 0., 1.
    for _ in range(40): t = (a + b) / 2; a, b = (t, b) if core(np.array([[0, .80, t]]))[0] < .04 else (a, t)
    return a
BZ = _bz()

# ---- locks of hair that break the outline
R = np.random.default_rng(8)
def grown(name, pts, ways, lens, rad, cols, bone, box_, faces, ember=None, curl=.28, tilt=.0, seed=1, skin=None):
    P, U = onto(skin or flesh, pts); W = np.asarray(ways, float); W = np.tile(W, (len(P), 1)) if W.ndim == 1 else W; W = unit(W - (W * U).sum(1, keepdims=True) * U * (1 - tilt)); n = len(P); r = np.random.default_rng(seed); L = np.asarray(lens) * r.uniform(.75, 1.25, n); K = Locks(P, W, L, rad * r.uniform(.8, 1.2, n), curl, U, seed); return forge(name, lambda p: [K.shape(p, *cols, ember)], *box_, .010, faces, bone, detail=.8)
def mane():
    pts = []; ways = []
    for ring, (t, r0) in enumerate(((.02, .36), (.18, .34), (.34, .31), (.50, .30), (.66, .28), (.82, .27))):
        for a in np.arange(40) * 2 * np.pi / 40 + ring * .08 + R.uniform(-.05, .05, 40):
            if np.cos(a) < -.35 + .25 * ring: continue
            c = np.array([np.interp(t, [0, .5, 1], [NECK[i][k] for i in range(3)]) for k in range(3)]); d = np.array([np.sin(a), np.cos(a) * .8, -np.cos(a) * .6]); pts.append(c + d * r0); ways.append(d * .55 + [np.sin(a) * .35, -.35, -.75 if np.cos(a) > -.2 else .25])
    return grown('mane', pts, ways, .30, .026, (FURD, FUR, FURT), lambda p: dict(neck=step(1.60, 1.78, p[:, 1]) * .8), ((-.80, 1.10, -.60), (.80, 2.20, .85)), 14000, ember=HOT)
def sideburns():
    pts = []; ways = []
    for i, a in enumerate(np.linspace(-.25, 3.35, 40)):
        for j, z in enumerate((-.02, -.07, -.12)):
            for s in (1, -1): q = np.array([np.sin(a) * .20 * s, .045 + np.cos(a) * .22, z + .01 * np.sin(i * 3.1)]); 
            pts_ = q
            for s in (1, -1): q = np.array([np.sin(a) * .20 * s, .045 + np.cos(a) * .22, z + .012 * np.sin(i * 3.1 + j)]); pts.append(HC + HM @ (q * HS)); ways.append(HM @ np.array([np.sin(a) * s * .55, np.cos(a) * .35 - .25, -.75]))
    pts = np.array(pts); keep = np.abs((pts - HC) @ HM[:, 0]) > .02; keep &= ~(((pts - HC) @ HM[:, 1] > .13 * HS) & (np.abs((pts - HC) @ HM[:, 0]) < .10 * HS)); pts = pts[keep]; ways = np.array(ways)[keep]; f = lambda p: skull(LH(p)) * HS; P, U = onto(f, pts); W = unit(ways - (ways * U).sum(1, keepdims=True) * U * .7); r = np.random.default_rng(3); n = len(P); K = Locks(P, W, .19 * r.uniform(.7, 1.3, n), .0185 * r.uniform(.8, 1.2, n), .25, U, 3)
    return forge('ruff', lambda p: [K.shape(p, FURD, FUR, FURT)], (-.62, 1.40, -.20), (.62, 2.30, .80), .008, 12000, 'head', detail=.9)
def armhair(s):
    S, E, W = ARM[s]; pts = []; ways = []; A = unit(E - S)
    for t, n in ((.40, 24), (.54, 26), (.68, 26), (.82, 26)):
        for a in np.arange(n) * 2 * np.pi / n + t * 9: u = unit(np.cross(A, [0, 0, 1.])); v = np.cross(A, u); d = np.cos(a) * u + np.sin(a) * v; pts.append((S + (E - S) * t + d * .22) * [s, 1, 1]); ways.append((A + d * .22) * [s, 1, 1])
    lo, hi = (.62, .60, -.42), (1.52, 1.48, .52); b = (lo, hi) if s > 0 else ((-hi[0], *lo[1:]), (-lo[0], *hi[1:])); return grown(f'armhair{s}', pts, ways, .23, .024, (FURD, FUR, FURT), 'leg_fl' if s > 0 else 'leg_fr', b, 9000, seed=5 + s)
PLATE = [(0, 1.74), (.22, 1.74), (.41, 1.66), (.50, 1.44), (.45, 1.22), (.27, 1.10), (0, 1.07)]
def saddle(y0, y1, dx, dy, edge): return [q for q in ((x + R.uniform(-.4, .4) * dx, y + R.uniform(-.4, .4) * dy, -.78) for y in np.arange(y0, y1, dy) for x in np.arange(-.60, .61, dx)) if poly(np.array([abs(q[0])]), np.array([q[1]]), PLATE)[0] > edge and abs(q[0]) < np.interp(q[1], [.6, .9, 1.4, 1.75], [.40, .50, .56, .40])]
def backhair():
    pts = [q for q in saddle(.60, 1.50, .066, .060, .0) if (q[0] / .60)**2 * .9 + ((q[1] - 1.05) / .62)**2 * .8 < 1.0]; ways = [(q[0] * .5, -1, -.22) for q in pts]
    return grown('backhair', pts, ways, .20, .025, (ASHD, ASH, ASHT), lambda p: arms(p), ((-.80, .32, -.98), (.80, 1.60, -.02)), 11000, seed=9)
def caphair():
    pts = [q for q in saddle(1.02, 1.80, .070, .064, .0) if (q[0] / .60)**2 * .9 + ((q[1] - 1.05) / .62)**2 * .8 > .80]; ways = [(q[0] * .8, -1, -.22) for q in pts]
    return grown('caphair', pts, ways, .22, .026, (FURD, FUR, FURT), lambda p: arms(p), ((-.95, .80, -.95), (.95, 1.95, .10)), 8000, seed=19)
def arms(p): w = bend(p); return {n: w[n] for n in ('leg_fl', 'leg_fr')}
def sidehair():
    pts = [(s * .85, y + R.uniform(-.02, .02), z + R.uniform(-.03, .03)) for s in (1, -1) for y in np.arange(.92, 1.50, .072) for z in np.arange(-.46, .16, .066)]; return grown('sidehair', pts, (0, -1, -.2), .19, .024, (FURD, FUR, FURT), 'body', ((-.86, .50, -.66), (.86, 1.50, .46)), 8000, seed=12, skin=torso)
def leghair():
    pts = []; ways = []
    for s in (1, -1):
        for t, n in ((.30, 20), (.46, 20), (.62, 20), (.80, 19), (1.18, 18), (1.32, 18), (1.45, 17)):
            c = HIP + (KNEE - HIP) * t if t <= 1 else KNEE + (ANK - KNEE) * (t - 1); A = unit(KNEE - HIP) if t <= 1 else unit(ANK - KNEE); u = unit(np.cross(A, [1., 0, 0])); v = np.cross(A, u)
            for a in np.arange(n) * 2 * np.pi / n + t * 7:
                d = np.cos(a) * u + np.sin(a) * v
                if t > .8 and d[2] > .45 or d[0] < -.55 and t < 1: continue
                pts.append((c + d * .25) * [s, 1, 1]); ways.append((A * .8 + d * .2 + [0, -.4, 0]) * [s, 1, 1])
    return grown('leghair', pts, ways, .19, .0235, (FURD, FUR, FURT), 'body', ((-.98, .06, -.75), (.98, 1.05, .42)), 14000, seed=15)

def parts():
    a1 = lambda s: 'leg_fl' if s > 0 else 'leg_fr'; P = [forge('hide', body, (-1.45, .02, -.78), (1.45, 1.98, .72), .012, 26000, bend, detail=.75, wear=(0, 0)),
        forge('head', head, (-.40, 1.52, .10), (.40, 2.22, .86), .0062, 17000, 'head', soft=.004, detail=1.7, wear=(0, .15)), forge('jaw', jaw, (-.30, 1.46, .30), (.30, 1.88, .84), .0060, 7000, 'jaw', soft=.004, detail=1.6, wear=(0, .15)), forge('helm', helm, (-.32, 1.86, .02), (.32, 2.24, .78), .0062, 6000, 'head', detail=1.4, wear=(.35, .30)),
        forge('breast', breast, (-.66, .94, -.04), (.66, 1.76, .78), .0062, 24000, 'body', soft=.018, detail=1.35, wear=(.35, .30)), forge('boiler', boiler, (-.80, 1.04, -.76), (.80, 1.80, .40), .0072, 11000, 'body', soft=.016, detail=1.1, wear=(.35, .35))]
    f = forge('flue_l', flue, (.06, 1.36, -.82), (.50, 2.34, -.28), .0080, 4500, 'body', wear=(.35, .35)); P += [f, mirrored(f, 'flue_r', 'body')]
    q = forge('pauldron_l', pauldron, (.32, 1.18, -.42), (1.24, 1.98, .46), .0080, 9000, 'leg_fl', wear=(.40, .30)); P += [q, mirrored(q, 'pauldron_r', 'leg_fr')]
    for s in (1, -1):
        n = 'l' if s > 0 else 'r'; S, E, W = ARM[s]; lo = np.minimum(E, W) - .34; hi = np.maximum(E, W) + .34; g = forge(f'gauntlet_{n}', gauntlet(s), tuple(lo), tuple(hi), .0085, 9000, 'leg_fl', wear=(.40, .35)); h = forge(f'fist_{n}', fist(s), (W[0] - .32, -.02, W[2] - .28), (W[0] + .30, W[1] + .14, W[2] + .38), .0068, 9000, 'leg_fl', detail=1.15, wear=(.30, .25)); P += [g, h] if s > 0 else [mirrored(g, g.name, 'leg_fr'), mirrored(h, h.name, 'leg_fr')]
        P.append(armhair(s))
    ft = forge('foot_l', foot, (.16, -.02, -.44), (.92, .32, .44), .0085, 6000, 'body', wear=(0, .2)); gv = forge('greave_l', greave, (.24, .10, -.42), (.80, .80, .36), .0085, 4500, 'body', wear=(.40, .30)); P += [ft, mirrored(ft, 'foot_r', 'body'), gv, mirrored(gv, 'greave_r', 'body')]
    return P + [forge('girdle', girdle, (-.56, .22, -.76), (.56, .98, .52), .0085, 9000, 'body', wear=(.10, .25)), mane(), sideburns(), backhair(), caphair(), sidehair(), leghair()]
TOP = np.array(FLUE[3])
FLAMES = [('body', TOP + [0, -.05, 0], .46, .26), ('body', TOP * [-1, 1, 1] + [0, -.05, 0], .46, .26)]
if __name__ == '__main__': run(parts, BONES, FLAMES, 2.25)
