"""
Crucible Kilnar, what the forge ape becomes. He has got up off his knuckles: a silver-maned king on two legs, black iron
and gold on him, a crucible of molten metal set in his breast that runs in channels over his armour, a brazier burning on
each shoulder, four flues fanned on his back, and in his right hand a hammer with an anvil for a head.
"""
import os
from creature import *
HERE = os.path.dirname(os.path.abspath(__file__))
K = load(os.path.join(HERE, 'kilnar.py'), 'ape_king'); N = load(os.path.join(HERE, 'noxaris.py'), 'grip')   # (his face, hands and feet are still an ape's; the closed grip is the knight's)

RED, REDD, REDT = np.array([116, 22, 20.]), np.array([32, 7, 11.]), np.array([186, 62, 36.])
SIL, SILD, SILT = np.array([170, 164, 166.]), np.array([66, 58, 66.]), np.array([232, 228, 226.])
SKIN, BLACK, GOLD, LEATHER = np.array([78, 64, 68.]), np.array([66, 62, 70.]), np.array([232, 172, 78.]), np.array([84, 46, 30.])
HOT, SUN, WHITE = np.array([255, 116, 20.]), np.array([255, 206, 84.]), np.array([255, 246, 206.])
MK, MG, ML = (.42, .40), (.42, .30), (0, .74)
K.SLIT = .0165; K.FUR, K.FURD, K.FURT, K.SKIN, K.IRON, K.COPPER, K.BRASS = SIL, SILD, SILT, SKIN, BLACK, GOLD * [.96, .88, .8], GOLD

S0 = np.array([.76, 2.00, -.02]); ARM = {1: (S0, np.array([1.08, 1.50, -.02]), np.array([1.06, 1.00, .28])), -1: (S0, np.array([1.08, 1.50, -.04]), np.array([1.03, 1.10, .36]))}
HIP, KNEE, ANK = np.array([.31, .98, -.02]), np.array([.45, .56, .13]), np.array([.46, .17, -.10])
HC2, HS2 = np.array([0, 2.36, .30]), 1.30; HM2 = frame(HC2, (0, -.14, 1))[1]; HEAD = Move(K.HC, K.HM, HC2, HM2, HS2 / K.HS)
BONES = Bones(dict(neck=(None, (0, 2.10, .02), .45), head=('neck', (0, 2.27, .16), .5), jaw=('head', tuple(HC2 + HS2 * np.array([0, -.07, .02])), .55),
    leg_fl=(None, tuple(S0), .5), leg_fr=(None, tuple(S0 * [-1, 1, 1]), .5), leg_bl=(None, tuple(HIP), .3), leg_br=(None, tuple(HIP * [-1, 1, 1]), .3)))
def iron(p, s=.066): return beaten(p, BLACK, s, .45)
def gold(p, s=.04): return beaten(p, GOLD, s, .38)
def molten(p, t):
    """Molten metal, t from its bright middle (0) to its crust (1): colour and glow."""
    t = np.clip(t + .16 * speck(p, 24) + .10 * bumps(p, 13), 0, 1); return ramp(t, WHITE, SUN, HOT, (214, 52, 8), (84, 16, 8)), np.clip(1.05 - .75 * t, .15, 1)
def runnel(p, base, d, w):
    """A channel cut in a plate, metal running in it: d is the distance from its middle."""
    c, g = molten(p, .20 + np.clip(np.abs(d) / w, 0, 1) * .68); m = np.abs(d) < w; return np.where(m[:, None], c, base), g * m

# ---- the body
def core(m):
    d = ellipsoid(m, (0, 1.00, -.05), (.37, .27, .29)); d = melt(d, ellipsoid(m, (0, 1.28, .00), (.41, .34, .33)), .10); d = melt(d, ellipsoid(m, (0, 1.72, -.03), (.62, .42, .40)), .12); return melt(d, ellipsoid(m, (0, 2.04, -.10), (.44, .22, .28)), .10)
def torso(m): d = core(m); d = melt(d, ellipsoid(m, (.27, 1.78, .20), (.28, .21, .18)), .05); d = melt(d, ellipsoid(m, (.50, 1.56, -.10), (.18, .36, .26)), .07); return melt(d, ellipsoid(m, (.40, 2.03, -.05), (.26, .14, .20)), .08)
def armflesh(p, s):
    q = p * [s, 1, 1]; S, E, W = ARM[s]; d = ellipsoid(q, S, (.265, .265, .265)); d = melt(d, limb(q, [S, (S + E) / 2 + [.02, 0, 0], E], (.21, .200, .160))[0], .07); d = melt(d, limb(q, [S + [.0, -.14, .12], (S + E) / 2 + [0, .0, .10], E + [-.02, .10, .06]], (.07, .125, .06))[0], .05); return melt(d, limb(q, [E, (E + W) / 2, W], (.160, .165, .120))[0], .05)
def legflesh(m):
    d = limb(m, [HIP + [.02, .02, 0], (HIP + KNEE) / 2 + [.045, .02, .03], KNEE], (.245, .220, .150))[0]; d = melt(d, limb(m, [KNEE, (KNEE + ANK) / 2 + [.02, .02, -.06], ANK], (.145, .150, .100))[0], .05); return melt(d, ellipsoid(m, (.24, 1.00, -.20), (.24, .24, .20)), .08)
NECK = [(0, 2.02, -.03), (0, 2.18, .08), (0, 2.32, .26)]
def flesh(p): m = fold(p); d = melt(torso(m), limb(p, NECK, (.32, .27, .23))[0], .10); d = melt(d, legflesh(m), .06); return melt(d, np.where(p[:, 0] > 0, armflesh(p, 1), armflesh(p, -1)), .07)
def flow(p): x, y, z = p.T; s = np.sign(x); return unit(np.stack([s * (.18 + .25 * step(.6, 1., np.abs(x))), -np.ones(len(p)), -.20 * (z < .05)], 1))
def silvered(p): x, y, z = p.T; b = step(1.20, 1.50, y + .20 * speck(p, 6)) * step(.10, -.08, z); return np.clip(b * step(.80, .55, np.abs(x)) + step(1.86, 1.98, y), 0, 1)
def body(p):
    f = flow(p); d = flesh(p) - .010 * strands(p, f, 15, 4, 6)
    def paint(k): q = p[k]; h = hair(q, f[k]); a = silvered(q)[:, None]; return furry(q, f[k], REDD, RED, REDT, h) * (1 - a) + furry(q, f[k], SILD, SIL, SILT, h) * a
    return [Shape(d, paint, lambda k: np.clip(.5 - .55 * hair(p[k], f[k]), 0, 1), (0, .86))]
def bend(p):
    x, y, z = p.T; o = {}
    for s, n in ((1, 'leg_fl'), (-1, 'leg_fr')): S, E, W = ARM[s]; o[n] = step(-.12, .16, (p * [s, 1, 1] - S) @ unit(E - S + [.35, .10, 0])) * step(.44, .58, x * s) * step(.03, -.03, armflesh(p, s) - np.minimum(legflesh(fold(p)), torso(fold(p)) + .03))
    for s, n in ((1, 'leg_bl'), (-1, 'leg_br')): o[n] = step(.98, .72, y) * step(.02, .09, x * s) * (1 - o['leg_fl'] - o['leg_fr'])
    t = (p - NECK[0]) @ unit(np.subtract(NECK[2], NECK[0])); near = step(.44, .28, np.linalg.norm(np.cross(p - NECK[0], unit(np.subtract(NECK[2], NECK[0]))), axis=1)); o['neck'] = step(.04, .30, t) * near * (1 - o['leg_fl'] - o['leg_fr']); return o

# ---- breastplate and crucible
def skin2(m): return melt(core(m), ellipsoid(m, (.25, 1.77, .18), (.30, .23, .19)), .14)
def ahead(y, out=.055):
    a, b = 0., 1.2
    for _ in range(40): t = (a + b) / 2; a, b = (t, b) if skin2(np.array([[0, y, t]]))[0] < out else (a, t)
    return np.array([0, y, a])
CY = 1.70; CN = unit(np.cross([1., 0, 0], ahead(CY + .12) - ahead(CY - .12))); CN = CN if CN[2] > 0 else -CN; cin, CM = frame(ahead(CY), CN); CR = .205
OUT = [(-.3, 2.03), (0, 2.03), (.15, 2.09), (.36, 2.12), (.53, 2.00), (.58, 1.80), (.53, 1.60), (.40, 1.46), (.22, 1.375), (.10, 1.33), (0, 1.32), (-.3, 1.32)]
def breast(p):
    m = fold(p); x, y, z = m.T; s = skin2(m); o = poly(x, y, OUT); q = cin(p); u, v, w = q.T; r = np.hypot(u, v); a = np.arctan2(np.abs(u), v); d = np.maximum.reduce([np.abs(s - .042) - .020, o, -z, .19 - r]); trim = np.maximum(np.maximum(np.abs(s - .048) - .028, np.abs(o + .015) - .015), -z) - .003
    # channels: up to both shoulders, and down from the lip to the belt
    side = np.abs((y - 1.70) - .72 * (x - .16) + .055 * np.sin((x - .2) * 13)) * .81; side = np.where((x > .2) & (x < .50), side, 9); low = np.where(y < 1.52, np.abs(x), 9.); rib = np.where((x > .16) & (x < .46), np.abs(y - 1.56 + .30 * (x - .2)) * .95, 9); run = np.minimum.reduce([side, low, rib]); wd = .017
    seam = np.minimum(np.abs(o + .058), 9)
    lip = np.maximum(np.abs(np.hypot(r - CR, (w - .035) * .9) - .034) - .014, w - .075); bowl = np.maximum(np.abs(np.sqrt(r**2 + ((w - .06) * 1.25)**2) - CR) - .020, w - .05); pour = np.maximum(np.maximum(np.abs(u) - .044 - .10 * np.maximum(v + CR + .045, 0), np.abs(w - .045) - .036), np.maximum(-v - CR - .055, v + CR - .05))
    lug = np.abs((np.arctan2(u, v) / (2 * np.pi) * 10 + .5) % 1 - .5) / 10 * 2 * np.pi * CR; lugs = np.maximum(np.maximum(lug - .022, np.abs(r - CR - .040) - .026), np.abs(w - .032) - .034); lugs = np.where((np.abs(u) < .07) & (v < 0), 9., lugs)
    pool = np.maximum(r - CR + .012, np.abs(w - .012 - .012 * np.cos(r * 34 + 2 * bumps(p, 9))) - .018); spill = np.maximum(np.maximum(np.abs(u) - .030, np.abs(w - .052 + .30 * np.maximum(-v - CR, 0)) - .020), np.maximum(v + CR - .02, -v - CR - .085))
    sw = np.hypot(u - .03, v + .02); swirl = np.abs(np.sin(3 * np.arctan2(v + .02, u - .03) + sw * 34 + 2.2 * bumps(p, 8)))
    rv = np.min([np.linalg.norm(m - c, axis=1) for c in STUDS], 0) - .0165
    return [Shape(d, lambda k: runnel(p[k], iron(p[k]), run[k], wd), lambda k: np.maximum.reduce([dents(p[k], .066) * .40 * (run[k] > wd), 1 - step(.004, .013, seam[k]), (1 - step(wd, wd + .010, run[k])) * .9]), MK), Shape(trim, lambda k: gold(p[k]), lambda k: dents(p[k], .04) * .3, MG), Shape(lip, lambda k: gold(p[k], .03), lambda k: dents(p[k], .03) * .3, MG), Shape(bowl, lambda k: iron(p[k], .04), None, MK), Shape(pour, lambda k: gold(p[k], .03), None, MG), Shape(lugs, lambda k: iron(p[k], .04) * 1.15, None, MK),
        Shape(pool, lambda k: molten(p[k], np.clip(.10 + .62 * swirl[k] * np.clip(r[k] / CR * 1.3, .3, 1) + .35 * step(.7, 1, r[k] / CR), 0, 1)), None, (0, .35)), Shape(spill, lambda k: molten(p[k], np.abs(u[k]) / .030 * .7), None, (0, .35)), Shape(rv, lambda k: gold(p[k], .03), None, MG)]
STUDS = onto(lambda q: skin2(q) - .062, [(x_, y_, .5) for x_, y_ in ((.12, 2.02), (.32, 2.045), (.46, 1.95), (.51, 1.80), (.475, 1.64), (.36, 1.51), (.22, 1.435))])[0]
def bands(p):
    """Three lames over the belly, one under the next."""
    m = fold(p); x, y, z = m.T; s = core(m); out = []
    for i, c in enumerate((1.335, 1.235, 1.135)):
        yy = y - c - .10 * x * x; o = np.maximum(np.abs(yy) - .062, np.abs(x) - .40 + .02 * i); o = np.maximum(o, .0 - z - .10); up = .020 + .006 * (2 - i) + .10 * np.maximum(-yy, 0) * .5; run = np.where(np.abs(x) < .05, np.abs(x), 9.); out += [Shape(np.maximum(np.abs(s - up) - .013, o), lambda k: runnel(p[k], iron(p[k], .05), run[k], .014), lambda k: dents(p[k], .05) * .35 * (run[k] > .014), MK), Shape(np.maximum(np.abs(s - up - .003) - .019, np.maximum(np.abs(yy + .052) - .011, o - .002)), lambda k: gold(p[k], .03), None, MG)]
    return out
BZ = max(t for t in np.linspace(0, .6, 601) if core(np.array([[0, 1.02, t]]))[0] < .045)
def belt(p):
    """A broad belt, a buckle with the fire on it, plates over the hips and a scorched apron between them."""
    m = fold(p); x, y, z = p.T; ax = m[:, 0]; s = core(m); t = y - 1.035; e = np.abs(t); band = np.maximum(np.abs(s - .042) - .020, e - .055); out = [Shape(band, lambda k: LEATHER * (.80 + .22 * bumps(p[k], 12) + .15 * speck(p[k], 46))[:, None], lambda k: np.maximum((1 - step(.002, .006, np.abs(e[k] - .044))) * .8, creases(p[k], .024) * .4), ML)]
    w = z - BZ - .030; r = np.hypot(x, t); out += [Shape(np.maximum(r - .118, np.abs(w) - .024), lambda k: gold(p[k], .035), lambda k: np.maximum(dents(p[k], .035) * .3, 1 - step(.002, .006, np.abs(r[k] - .092))), MG)]; fl = poly(ax, t, [(0, .082), (.030, .028), (.020, .022), (.048, -.020), (.034, -.056), (0, -.070)]); out.append(Shape(np.maximum(fl, np.abs(w - .020) - .012), lambda k: molten(p[k], np.clip(.75 + fl[k] * 14, 0, .8)), None, (0, .4)))
    # the apron
    for c, wd, y1, dz, i in ((-.135, .100, .47, .008, 1), (.135, .100, .50, .006, 2), (0, .110, .40, .034, 3)):
        tt = np.clip((1.0 - y) / .6, 0, 1); cx = c * (1 + .12 * tt); y0 = y1 + .035 * ((x - cx) / wd)**2 + .012 * np.sin(x * 60 + c * 9); f = np.maximum(np.abs(x - cx) - wd * (1 - .10 * tt**2), np.maximum(y - 1.0, y0 - y)); zz = z - BZ + .012 - dz - .07 * tt**1.4 + .30 * (x - cx)**2 + .012 * np.sin(tt * 7 + c * 20)
        out.append(Shape(slab(f, zz, .013, .006) * .85, lambda k, tt=tt: lerp(LEATHER * (.95 + .22 * bumps(p[k], 9) + .18 * speck(p[k], 40))[:, None], LEATHER * .30, np.clip(tt[k] * 1.3 - .75 + .35 * speck(p[k], 14, 5), 0, 1)), lambda k, f=f: np.maximum((np.abs(f[k] + .020) < .0035) * (np.sin((y[k] + x[k]) * 230) > -.2) * 1., creases(p[k], .034, 14) * .35), ML))
    # hip plates, three to a side, hung from the belt
    for i, a in enumerate((.72, 1.32, 1.95)):
        c = np.array([np.sin(a), 0, np.cos(a)]); u = m @ np.array([np.cos(a), 0, -np.sin(a)]) - (0, .02, .0)[i]; n = m @ c; base = np.array([.36, .37, .31])[i]; y0 = (.60, .56, .62)[i]; tt = np.clip((1.02 - y) / .45, 0, 1); f = np.maximum(np.abs(u) - .118 - .030 * tt, np.maximum(y - 1.03, y0 + 3.0 * u * u - y)); d2 = n - base - .055 - .11 * tt + .8 * u * u; f = np.where(n > 0, f, 9.); run = np.minimum(np.abs(u), 9) + np.maximum(.72 - y, 0) * 2 + np.maximum(y - .93, 0) * 2
        out += [Shape(slab(f, d2, .013, .005) * .85, lambda k, run=run: runnel(p[k], iron(p[k], .055), run[k], .012), lambda k, f=f, run=run: np.maximum.reduce([dents(p[k], .055) * .35 * (run[k] > .013), 1 - step(.003, .009, np.abs(f[k] + .036))]), MK), Shape(np.maximum(np.abs(f + .010) - .010, np.abs(d2) - .021) * .85 - .002, lambda k: gold(p[k], .03), None, MG)]
    return out

# ---- the back: a plate and four flues in a fan
FL = [(curve([(.135, 1.78, -.40), (.150, 2.10, -.56), (.175, 2.50, -.62), (.20, 2.98, -.60)], 8), .085), (curve([(.34, 1.72, -.36), (.42, 1.98, -.52), (.52, 2.28, -.58), (.60, 2.62, -.56)], 8), .072)]
def backplate(p):
    m = fold(p); x, y, z = m.T; s = skin2(m); o = poly(x, y, [(0, 2.02), (.22, 2.02), (.42, 1.92), (.50, 1.72), (.46, 1.50), (.30, 1.34), (0, 1.28)]); d = np.maximum(np.maximum(np.abs(s - .045) - .026, o), z); trim = np.maximum(np.maximum(np.abs(s - .050) - .034, np.abs(o + .016) - .016), z) - .002; v = np.where(y < 1.72, np.abs(x - .0 - .22 * np.maximum(1.62 - y, 0)), 9); v2 = np.where((x > .05) & (x < .42), np.abs(y - 1.60 - .22 * x), 9); run = np.minimum(v, v2)
    return [Shape(d, lambda k: runnel(p[k], iron(p[k]), run[k], .015), lambda k: np.maximum.reduce([dents(p[k], .066) * .38 * (run[k] > .015), 1 - step(.004, .012, np.abs(o[k] + .058)), .9 * (1 - step(.015, .026, run[k]))]), MK), Shape(trim, lambda k: gold(p[k]), lambda k: dents(p[k], .04) * .3, MG)]
def flues(p):
    m = fold(p); out = []
    for C, r0 in FL:
        d, t = chain(m, C, thick(len(C), r0 * 1.25, r0, r0 * .92, r0)); T = unit(C[-1] - C[-2]); e = (m - C[-1]) @ T; ax = np.linalg.norm(m - C[-1] - e[:, None] * T, axis=1); wall = np.maximum(np.maximum(d, e), -np.maximum(ax - r0 * .72, -e - .18)); lip = np.hypot(ax - r0 * 1.02, e + .016) - .024; rg = np.min([np.maximum(d - .015, np.abs(t - c) - w) for c, w in ((.18, .020), (.42, .016), (.66, .016), (.84, .012))], 0)
        def sooty(k, e=e, ax=ax, t=t, r0=r0): a = np.clip((t[k] - .5) / .5, 0, 1); c = lerp(iron(p[k], .05), (22, 18, 20), a * .7); g = np.clip(-e[k] / .15, 0, 1) * (ax[k] < r0 * .78) * (e[k] > -.22); return lerp(c, HOT, g * .95), g * .95
        out += [Shape(wall, sooty, lambda k: dents(p[k], .05) * .35, MK), Shape(lip, lambda k: gold(p[k], .03), None, MG), Shape(rg, lambda k: gold(p[k], .03), lambda k: dents(p[k], .03) * .3, MG)]
    return out

# ---- a brazier on each shoulder
POLE = unit(np.array([.34, .94, .02])); BC = S0 + np.array([.085, .200, .0]); BR = .270
def brazier(p):
    q = p - BC; h = q @ POLE; r = np.linalg.norm(q, axis=1); ax = np.sqrt(np.maximum(r**2 - h**2, 0)); u = unit(np.cross(POLE, [0, 0, 1.])); v = np.cross(POLE, u); az = np.arctan2(q @ v, q @ u); flute = .012 * np.abs(np.sin(az * 6)); bowl = np.maximum(np.abs(r - BR - flute) - .020, h - .03); coal = np.maximum(r - BR + .010, np.abs(h - .010 - .045 * (1 - (ax / BR)**2) - .022 * bumps(p, 30)) - .035)
    rim = np.maximum(np.abs(ax - BR - .006) - .034, np.abs(h - .040) - .024); n = 9; k0 = np.abs((az / (2 * np.pi) * n) % 1 - .5) / n * 2 * np.pi * BR; prong = np.maximum(np.maximum(k0 - .034 + .22 * np.maximum(h - .06, 0), np.abs(ax - BR - .008 - .30 * np.maximum(h - .06, 0)) - .017), np.maximum(h - .165, .05 - h)); out = []
    qs = p - S0; rs = np.linalg.norm(qs, axis=1); D = unit(np.array([.72, -.66, .0])); th = np.arccos(np.clip(qs @ D / np.maximum(rs, 1e-6), -1, 1)); hs = qs @ POLE
    for i, (R_, lo, hi) in enumerate(((.335, -.05, .20), (.315, -.20, -.01), (.295, -.34, -.16))):   # lames down the arm
        o = np.maximum(np.maximum(lo - .10 * np.maximum(qs[:, 0], 0) * 0 - hs, hs - hi), -.02 - (qs @ unit(np.array([1., -.1, 0])))); run = np.abs(np.sin(np.arctan2(qs[:, 2], qs[:, 0]) * 2.5)) * .10; out += [Shape(np.maximum(np.abs(rs - R_) - .014, o), lambda k: iron(p[k], .055), lambda k: dents(p[k], .055) * .4, MK), Shape(np.maximum(np.abs(rs - R_ - .004) - .020, np.maximum(np.abs(hs - lo - .012) - .012, o)) - .002, lambda k: gold(p[k], .03), None, MG)]
    def bed(k): e, _ = grain(.062, 7).at(p[k]); t = np.clip(e / .020, 0, 1); return molten(p[k], .10 + .85 * t)
    fl = np.abs(np.sin(az * 6)); return out + [Shape(bowl, lambda k: runnel(p[k], iron(p[k], .055), np.where(h[k] > -.14, fl[k] * .06, 9.), .0085), lambda k: dents(p[k], .055) * .35, MK), Shape(coal, bed, None, (0, .8)), Shape(rim, lambda k: gold(p[k]), lambda k: np.maximum(dents(p[k], .04) * .3, 1 - step(.002, .006, np.abs(h[k] - .040))), MG), Shape(prong, lambda k: gold(p[k], .035), lambda k: dents(p[k], .035) * .3, MG)]

# ---- arms
def gauntlet(s):
    S, E, W = ARM[s]; into, M = frame(E, W - E, (1, 0, .0)); L = np.linalg.norm(W - E); ks = np.arange(6) * np.pi / 3
    def shapes(p):
        q = into(p); x, y, z = q.T; t = z / L; R_ = np.interp(t, [-.30, -.12, .10, .55, .92, 1.05], [.262, .240, .212, .186, .176, .192]); f = np.stack([x * np.cos(k) + y * np.sin(k) for k in ks]); o = np.logaddexp.reduce(f / .016, 0) * .016 - .016; side = f.argmax(0); along = -x * np.sin(ks[side]) + y * np.cos(ks[side]); az = np.arctan2(y, x); top = -.24 + .10 * np.cos(az * 3)   # the cuff's edge rises and falls
        d = np.maximum(np.maximum(o - R_, (top - t) * L), (t - 1.04) * L); d = np.maximum(d, -np.maximum(o - R_ + .034, (t - .02) * L)); rims = np.minimum(np.hypot(o - R_ - .002, (t - top) * L) - .018, np.maximum(np.abs(o - R_ - .006) - .018, np.abs(t - 1.0) * L - .024)); mid = np.maximum(np.abs(o - R_ - .004) - .014, np.abs(t - .30) * L - .015)
        run = np.where((t > .36) & (t < .92), np.abs(along + .030 * np.sin(t * 9 + side)), 9.); run = np.where(side % 2 == 0, run, 9.); rv = np.sqrt((np.abs(along) - .0)**2 + ((t - .985) * L)**2 + (o - R_ - .022)**2) - .0155; plate = np.maximum(np.abs(o - R_ - .012) - .014, np.maximum(np.abs(along) - .060, np.abs(t - .64) * L - .115)); plate = np.where(side % 2 == 1, plate, 9.)
        return [Shape(d, lambda k: runnel(p[k], iron(p[k], .055), run[k], .014), lambda k: np.maximum(dents(p[k], .055) * .38 * (run[k] > .015), .9 * (1 - step(.014, .024, run[k]))), MK), Shape(rims, lambda k: gold(p[k], .035), lambda k: dents(p[k], .035) * .3, MG), Shape(mid, lambda k: gold(p[k], .03), None, MG), Shape(rv, lambda k: gold(p[k], .03), None, MG), Shape(plate, lambda k: iron(p[k], .045) * 1.12, lambda k: np.maximum(dents(p[k], .045) * .4, 1 - step(.002, .007, np.abs(np.maximum(np.abs(along[k]) - .060, np.abs(t[k] - .64) * L - .115) + .020))), MK)]
    return shapes
KW = K.ARM[1][2]; f1 = unit(ARM[1][2] - ARM[1][1]); FIST = Move(KW, np.stack([[1., 0, 0], [0, 0, 1.], [0, -1., 0]], 1), ARM[1][2] + f1 * .03, frame((0, 0, 0), f1, (1, 0, 0))[1], 1.02)
# the right hand, closed on the hammer
N.ARM = {1: ARM[1], -1: (S0, ARM[-1][1], ARM[-1][2])}; GX = unit(np.array([.05, 1., -.14])); G2 = 2.75
RW = ARM[-1][2] * [-1, 1, 1]; rf = unit(ARM[-1][2] - ARM[-1][1]) * [-1, 1, 1]
def grip():
    """The knight's closed gauntlet, made for an ape: 2.75 times as big, the bar through it is the haft."""
    N.black = lambda q: hide(q * G2, SKIN * .85, .040, 10); N.silver = lambda q: beaten(q * G2, BLACK * 1.15, .04, .3); N.MK, N.MS = (0, .72), MK
    N.ARM = {-1: (np.array([.0, .5, -.4]), np.array([.0, .0, -.30]), np.array([.0, .0, .0])), 1: None}; g = forge('hand', N.fist(-1, (0, 1., 0)), (-.12, -.1, -.08), (.12, .1, .16), .0030, 9000, 'leg_fr', detail=1.15, wear=(0, .2))
    A = np.stack([[1., 0, 0], [0, 1., 0], [0, 0, 1.]], 1); z = unit(rf - (rf @ GX) * GX); B = np.stack([np.cross(GX, z), GX, z], 1); return carry(g, Move((0, 0, 0), A, RW - z * .035, B, G2), 'leg_fr', 'hand_r'), RW - z * .035 + z * .070 * G2
HAND, HG = grip()   # HG: where the haft passes through the fist

# ---- the hammer
AN = 1.34   # how big the anvil is
LOW = HG - GX * (HG[1] - .315) / GX[1]; TOPH = HG + GX * .50; hx, HX = frame(LOW, GX, (0, 0, 1))   # its own axes: x ahead, y across, z up the haft
def hammer(p):
    q = hx(p); x, y, z = q.T; L = np.linalg.norm(TOPH - LOW); r = np.hypot(x, y); az = np.arctan2(y, x); grp = np.abs(z - (HG - LOW) @ GX) - .22; rod = np.maximum(r - .056 - .004 * (grp < 0), np.maximum(-z, z - L)); out = [Shape(rod, lambda k: np.where((grp[k] < 0)[:, None], LEATHER * (.8 + .2 * bumps(p[k], 14))[:, None], iron(p[k], .045)), lambda k: np.where(grp[k] < 0, (np.abs(((z[k] * 13 + az[k] / (2 * np.pi)) % 1) - .5) < .09) * .9, dents(p[k], .045) * .35), (.2, .55))]
    for c, w in ((.24, .030), ((HG - LOW) @ GX - .24, .020), ((HG - LOW) @ GX + .24, .020), (L - .035, .040)): out.append(Shape(np.maximum(r - .074, np.abs(z - c) - w), lambda k: gold(p[k], .03), lambda k: dents(p[k], .03) * .3, MG))
    out.append(Shape(ellipsoid(q, (0, 0, L + .03), (.070, .070, .060)), lambda k: gold(p[k], .035), None, MG))
    # an anvil: a waisted block, a broad square face behind, a blunt horn ahead
    x, y, z = q.T / AN; n0 = len(out); q = q / AN
    w = .150 - .035 * np.exp(-((z + .02) / .055)**2); body_ = np.maximum(np.maximum(np.abs(y) - w, np.abs(x + .04) - .215 + .030 * np.exp(-((z + .02) / .055)**2)), np.abs(z) - .165); body_ = np.maximum(body_, (np.abs(y) + np.abs(z) - .275) * .707); horn, ht = limb(q, [(.12, 0, .055), (.27, 0, .050), (.40, 0, .075)], (.125, .100, .048), 6); face = np.maximum(box2(y, z, .172, .185, .03), np.abs(x + .285) - .050); hot = np.maximum(box2(y, z, .140, .150, .03), np.abs(x + .333) - .012)
    bnd = np.maximum(np.maximum(np.abs(y) - .165, np.abs(z) - .178), np.minimum(np.abs(x + .195), np.abs(x - .115)) - .022); bnd = np.maximum(bnd, (np.abs(y) + np.abs(z) - .292) * .707); mark = poly(np.abs(x + .04), z + .010, [(0, .115), (.036, .046), (.024, .040), (.062, -.020), (.046, -.074), (0, -.092)]); e, _ = grain(.17, 31).at(p); cr = np.where(np.abs(x + .04) < .20, np.maximum(e, 0), 9.)
    out += [Shape(body_, lambda k: (lambda A, B: (np.where((mark[k] < 0)[:, None], B[0], A[0]), np.where(mark[k] < 0, B[1], A[1])))(runnel(p[k], iron(p[k], .06), cr[k] + .012 * (bumps(p[k], 7) > .1), .0085), molten(p[k], np.clip(.75 + mark[k] * 12, 0, .8))), lambda k: np.maximum(dents(p[k], .06) * .4 * (mark[k] > 0), 1 - step(.003, .010, np.abs(mark[k]))), MK), Shape(horn, lambda k: iron(p[k], .055), lambda k: dents(p[k], .055) * .4, MK), Shape(np.maximum(np.abs(ht - .42) - .055, np.hypot(y, z - .055) - .118), lambda k: gold(p[k], .03), None, MG), Shape(face, lambda k: iron(p[k], .05) * 1.1, lambda k: dents(p[k], .05) * .4, MK), Shape(hot, lambda k: molten(p[k], np.clip(.15 + np.maximum(np.abs(y[k]), np.abs(z[k])) / .19 * .85, 0, 1)), None, (0, .6)), Shape(bnd, lambda k: gold(p[k], .035), lambda k: dents(p[k], .035) * .3, MG)]
    for h in out[n0:]: h.d = h.d * AN
    for h in out: h.d = np.maximum(h.d, -p[:, 1])
    return out

# ---- legs
def greave(p):
    A_, B_ = KNEE, ANK; ax = unit(B_ - A_); L = np.linalg.norm(B_ - A_); t = (p - A_) @ ax; c = A_ + t[:, None] * ax + np.array([.016, .01, -.035]) * np.sin(np.clip(t / L, 0, 1) * np.pi)[:, None]; r = np.linalg.norm(p - c, axis=1); fw = unit(np.array([.18, .1, 1.])); a = (p - c) @ fw / np.maximum(r, 1e-6); R_ = np.interp(t / L, [0, .4, 1.], [.172, .172, .140]); o = np.maximum(np.maximum(.10 * L - t, t - .93 * L), (.05 - a) * .16); run = np.where((t > .28 * L) & (t < .80 * L), np.abs((p - c) @ np.cross(fw, ax)) + 0, 9.)
    kr = np.linalg.norm(p - A_, axis=1); h = (p - A_) @ fw; cop = np.maximum(np.abs(kr - .188) - .016, .070 - h); wing = np.maximum(np.abs(kr - .205) - .013, np.maximum(np.abs((p - A_) @ np.cross(fw, [1., 0, 0])) - .042, .0 - h)); boss = ellipsoid(p - A_ - fw * .205, (0, 0, 0), (.046, .046, .030))
    return [Shape(np.maximum(np.abs(r - R_) - .015, o), lambda k: runnel(p[k], iron(p[k], .055), run[k], .012), lambda k: np.maximum(dents(p[k], .055) * .38 * (run[k] > .013), .9 * (1 - step(.012, .021, run[k]))), MK), Shape(np.maximum(np.abs(r - R_ - .003) - .021, np.abs(o + .012) - .012) - .002, lambda k: gold(p[k], .03), None, MG), Shape(cop, lambda k: iron(p[k], .05), lambda k: dents(p[k], .05) * .4, MK), Shape(np.hypot(h - .074, kr - .190) - .017, lambda k: gold(p[k], .03), None, MG), Shape(wing, lambda k: gold(p[k], .03), None, MG), Shape(boss, lambda k: molten(p[k], np.full(len(np.atleast_1d(k)), .62)), None, (0, .4))]
FOOT = Move((K.ANK[0], 0, K.ANK[2]), np.eye(3), (ANK[0], 0, ANK[2]), np.eye(3), 1.06)

# ---- the crown and the beard
hq = lambda p: ((p - HC2) @ HM2) / HS2
def crown(p):
    """A gold band whose prongs stand up like the claws that hold a crucible, a live coal over the brow."""
    q = hq(p); m = fold(q); x, y, z = m.T; c = K.crown(m); lev = .128 - .20 * np.maximum(-z, 0) + .05 * np.maximum(z - .08, 0); band = np.maximum(np.abs(c - .012) - .015, np.abs(y - lev) - .030); edge = np.minimum(np.hypot(c - .024, y - lev - .028), np.hypot(c - .024, y - lev + .028)) - .0085; a = np.arctan2(x, z + .045); prongs = np.full(len(p), 9.); pt = np.zeros(len(p))
    for k, (b, h) in enumerate(((0, .20), (.62, .150), (1.22, .135), (1.85, .125), (2.50, .115))):
        o = on_(b); d, t = limb(m, [o + [0, -.01, 0], o + np.array([np.sin(b), 0, np.cos(b)]) * .040 + [0, h * .5, 0], o + np.array([np.sin(b), 0, np.cos(b)]) * .012 + [0, h, 0]], (.026, .022, .012), 6); pt = np.where(d < prongs, t, pt); prongs = np.minimum(prongs, d)
    gem = ellipsoid(m, on_(0) + [0, .0, .016], (.030, .034, .020)); set_ = np.maximum(np.hypot(x, y - on_(0)[1]) - .044, np.abs(z - on_(0)[2] - .004) - .013)
    return [Shape(band * HS2, lambda k: iron(p[k], .04), lambda k: dents(p[k], .04) * .3, MK), Shape(edge * HS2, lambda k: gold(p[k], .03), None, MG), Shape(prongs * HS2, lambda k: runnel(p[k], gold(p[k], .03), np.where(pt[k] > .84, .0055, 9.), .01), lambda k: dents(p[k], .03) * .3, MG), Shape(set_ * HS2, lambda k: gold(p[k], .03), None, MG), Shape(gem * HS2, lambda k: molten(p[k], np.full(len(np.atleast_1d(k)), .58)), None, (0, .2))]
def on_(a):
    lev = np.array([0, .128, -.045]); d = np.array([np.sin(a), 0, np.cos(a)]); lo, hi = 0., .5
    for _ in range(30): t = (lo + hi) / 2; e = lev + d * t; e[1] = .128 - .20 * max(-e[2], 0) + .05 * max(e[2] - .08, 0); lo, hi = (t, hi) if K.crown(np.abs(e[None]) * [1, 0, 0] + e[None] * [0, 1, 1])[0] < .018 else (lo, t)
    return e
R = np.random.default_rng(21)
def beard():
    """A silver beard drawn into two braids, each with a gold ring."""
    J = lambda v: HC2 + HM2 @ (np.asarray(v, float) * HS2); pts = []; ways = []; own = []
    for a in np.linspace(-1.25, 1.25, 17):
        for i, yy in enumerate((-.155, -.185, -.205)): v = np.array([np.sin(a) * (.112 - .02 * i), yy, .10 + np.cos(a) * (.118 - .03 * i)]); pts.append(J(v)); own.append(HM2 @ np.array([np.sin(a), -.4, np.cos(a)])); ways.append(HM2 @ np.array([np.sin(a) * .15 - .35 * np.sign(np.sin(a)) * abs(np.sin(a)), -1., .12]))
    n = len(pts); lk = Locks(np.array(pts), np.array(ways), .19 * R.uniform(.75, 1.25, n), R.uniform(.020, .028, n), .20, np.array(own), 21); B = curve([J((.045, -.195, .185)), J((.062, -.30, .205)), J((.070, -.42, .180)), J((.066, -.50, .165))], 7)
    def shapes(p):
        m = fold(p); s, l, t0 = None, None, None; d, t = chain(m, B, thick(len(B), .046, .050, .044, .022)); w = np.abs(np.sin(t * 24 + np.arctan2(m[:, 0] - .08, 1) * 0)); tw = np.sin(t * 24 + 2.2 * np.sign(m[:, 0] - np.interp(t, np.linspace(0, 1, len(B)), B[:, 0]))); d = d - .010 * np.abs(tw) + .006; ring = np.maximum(d - .014, np.abs(t - .76) - .055)
        return [lk.shape(p, SILD, SIL, SILT), Shape(d, lambda k: furry(p[k], (0, -1., .1), SILD, SIL, SILT) * (.62 + .45 * np.abs(tw[k]))[:, None], lambda k: 1 - step(.0, .5, np.abs(tw[k])), (0, .86)), Shape(ring, lambda k: gold(p[k], .025), None, MG)]
    return forge('beard', shapes, (-.35, 1.55, .3), (.35, 2.3, .85), .0075, 9000, 'jaw', detail=1.1)
def grown(*a, **k): k.setdefault('skin', flesh); return K.grown(*a, **k)
def mane():
    pts = []; ways = []
    for ring, (t, r0) in enumerate(((-.10, .42), (.08, .40), (.24, .37), (.40, .34), (.56, .32), (.72, .30), (.88, .28))):
        for a in np.arange(44) * 2 * np.pi / 44 + ring * .08 + R.uniform(-.05, .05, 44):
            if np.cos(a) < -.30 + .18 * ring: continue
            c = np.array([np.interp(t, [0, .5, 1], [NECK[i][k] for i in range(3)]) for k in range(3)]) + (np.subtract(NECK[2], NECK[0]) * min(t, 0)); d = np.array([np.sin(a), np.cos(a) * .85, -np.cos(a) * .55]); pts.append(c + d * r0); ways.append(d * .55 + [np.sin(a) * .35, -.55, -.75 if np.cos(a) > -.2 else .25])
    return grown('mane', pts, ways, .36, .030, (SILD, SIL, SILT), lambda p: dict(neck=step(2.02, 2.24, p[:, 1]) * .8), ((-.95, 1.40, -.75), (.95, 2.75, .85)), 17000, ember=HOT)
def backhair():
    PL = [(0, 2.02), (.22, 2.02), (.42, 1.92), (.50, 1.72), (.46, 1.50), (.30, 1.34), (0, 1.28)]
    pts = [(x + R.uniform(-.025, .025), y + R.uniform(-.025, .025), -.8) for y in np.arange(.94, 1.98, .056) for x in np.arange(-.66, .67, .060) if poly(np.array([abs(x)]), np.array([y]), PL)[0] > -.03 and abs(x) < np.interp(y, [.9, 1.3, 1.7, 2.0], [.36, .44, .64, .60])]; return grown('backhair', pts, [(q[0] * .5, -1, -.22) for q in pts], .20, .025, (SILD, SIL, SILT), bend_arms, ((-.95, .6, -.95), (.95, 2.1, -.0)), 12000, seed=9)
def bend_arms(p): w = bend(p); return {n: w[n] for n in ('leg_fl', 'leg_fr')}
def collar():
    """Silver hair over the shoulders, between breastplate and braziers."""
    pts = [(s * (x + R.uniform(-.02, .02)), y + R.uniform(-.02, .02), .8) for s in (1, -1) for y in np.arange(1.72, 2.14, .056) for x in np.arange(.40, .80, .056) if y < 2.22 - .25 * (x - .4)]; q = grown('collar', pts, [(np.sign(q[0]) * .45, -1, .1) for q in pts], .20, .025, (SILD, SIL, SILT), bend_arms, ((-1.0, 1.4, -.1), (1.0, 2.3, .75)), 7000, seed=17); d = q.sdf; q.sdf = lambda p: np.maximum(d(p), np.where(p[:, 2] > -.02, -poly(np.abs(p[:, 0]), p[:, 1], OUT) * .9, -9)); return q
def sidehair():
    pts = [(s * .85, y + R.uniform(-.02, .02), z + R.uniform(-.03, .03)) for s in (1, -1) for y in np.arange(1.16, 1.76, .072) for z in np.arange(-.36, .20, .066)]; return grown('sidehair', pts, (0, -1, -.15), .21, .025, (REDD, RED, REDT), 'body', ((-.9, .8, -.7), (.9, 1.8, .5)), 7000, seed=12, skin=lambda p: torso(fold(p)))
def armhair(s):
    S, E, W = ARM[s]; pts = []; ways = []; A = unit(E - S); u = unit(np.cross(A, [0, 0, 1.])); v = np.cross(A, u)
    for t, n in ((.36, 26), (.50, 26), (.64, 26), (.78, 25)):
        for a in np.arange(n) * 2 * np.pi / n + t * 9: d = np.cos(a) * u + np.sin(a) * v; pts.append((S + (E - S) * t + d * .22) * [s, 1, 1]); ways.append((A + d * .22) * [s, 1, 1])
    return grown(f'armhair{"l" if s > 0 else "r"}', pts, ways, .23, .025, (REDD, RED, REDT), 'leg_fl' if s > 0 else 'leg_fr', ((.55, 1.1, -.5), (1.5, 2.1, .5)) if s > 0 else ((-1.5, 1.1, -.5), (-.55, 2.1, .5)), 7000, seed=5 + s)
def leghair():
    pts = []; ways = []
    for s in (1, -1):
        for a0, a1, T in ((HIP, KNEE, ((.24, 21), (.44, 21), (.64, 20), (.82, 19))), (KNEE, ANK, ((.16, 18), (.34, 18), (.52, 17), (.70, 16)))):
            A = unit(a1 - a0); u = unit(np.cross(A, [1., 0, 0])); v = np.cross(A, u)
            for t, n in T:
                for a in np.arange(n) * 2 * np.pi / n + t * 7:
                    d = np.cos(a) * u + np.sin(a) * v
                    if (a0 is KNEE and d[2] > .30) or (d[0] < -.6 and a0 is HIP): continue
                    pts.append((a0 + (a1 - a0) * t + d * .25) * [s, 1, 1]); ways.append((A * .8 + d * .2 + [0, -.4, 0]) * [s, 1, 1])
    return grown('leghair', pts, ways, .20, .024, (REDD, RED, REDT), bend, ((-.98, .06, -.6), (.98, 1.2, .5)), 12000, seed=15)

def parts():
    old = {q.name: q for q in K.parts()}
    P = [forge('hide', body, (-1.45, .02, -.70), (1.45, 2.45, .62), .012, 20000, bend, detail=.72, wear=(0, 0)), forge('breast', breast, (-.70, 1.25, -.05), (.70, 2.2, .80), .0064, 18000, 'body', soft=.012, detail=1.4, wear=(.35, .30)), forge('bands', bands, (-.5, 1.0, -.2), (.5, 1.45, .55), .0068, 5000, 'body', wear=(.35, .30)), forge('belt', belt, (-.75, .35, -.6), (.75, 1.2, .75), .0078, 12000, 'body', detail=1.1, wear=(.25, .28)),
        forge('backplate', backplate, (-.6, 1.2, -.75), (.6, 2.15, .05), .0075, 6000, 'body', soft=.012, wear=(.35, .35)), forge('flues', flues, (-.75, 1.6, -.8), (.75, 3.1, -.2), .0072, 9000, 'body', wear=(.35, .35))]
    P += [carry(old[k], HEAD, b, faces=f) for k, b, f in (('head', 'head', 14000), ('jaw', 'jaw', 6000), ('ruff', 'head', 9000))] + [forge('crown', crown, (-.38, 2.35, -.1), (.38, 2.95, .75), .0058, 8000, 'head', soft=.006, detail=1.5, wear=(.3, .25)), beard(), mane(), collar(), backhair(), sidehair(), leghair(), armhair(1), armhair(-1)]
    q = forge('brazier_l', brazier, (.35, 1.55, -.45), (1.35, 2.5, .45), .0078, 11000, 'leg_fl', detail=1.15, wear=(.35, .30)); P += [q, mirrored(q, 'brazier_r', 'leg_fr')]
    g = forge('gauntlet_l', gauntlet(1), (.75, .85, -.35), (1.4, 1.75, .55), .0076, 9500, 'leg_fl', wear=(.35, .30)); h = forge('gauntlet_m', gauntlet(-1), (.70, .9, -.4), (1.4, 1.75, .65), .0076, 9500, 'leg_fl', wear=(.35, .30)); P += [g, mirrored(h, 'gauntlet_r', 'leg_fr'), carry(old['fist_l'], FIST, 'leg_fl', faces=8000), HAND, forge('hammer', hammer, tuple(np.minimum(LOW, TOPH) - .60), tuple(np.maximum(LOW, TOPH) + .60), .0072, 11000, 'leg_fr', detail=1.2, wear=(.40, .30))]
    f = carry(old['foot_l'], FOOT, 'leg_bl', faces=5000); v = forge('greave_l', greave, (.2, .05, -.4), (.75, .85, .45), .0074, 5500, 'leg_bl', wear=(.35, .30)); return P + [f, mirrored(f, 'foot_r', 'leg_br'), v, mirrored(v, 'greave_r', 'leg_br')]
TIP = FL[0][0][-1]; BT = BC + POLE * .03
FLAMES = [('body', TIP + [0, -.05, 0], .46, .25), ('body', TIP * [-1, 1, 1] + [0, -.05, 0], .46, .25), ('leg_fl', BT, .50, .42), ('leg_fr', BT * [-1, 1, 1], .50, .42)]
if __name__ == '__main__': run(parts, BONES, FLAMES, 2.9, faces=128000)
