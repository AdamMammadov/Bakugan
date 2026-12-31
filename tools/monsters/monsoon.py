"""
Monsoon Yelvorn, what the stag grows into: a long serpent of the upper air in a coat of leaves, celadon over deep green, a
white mane down its back. It has kept its forelegs, shod in bronze, and its trees, taller now and in flower. A bronze temple
bell hangs from the red cord on its neck; when it sounds, the rains come.
"""
from creature import *
Y = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'yelvorn.py'), 'yelvorn_'); RED, BRONZE, JADE, SILK, GILT, MINT, FUR, MB, SOOT = Y.RED, Y.BRONZE, Y.JADE, Y.SILK, Y.GILT, Y.MINT, Y.FUR, Y.MB, Y.SOOT
FD, FC, FT = np.array([158, 176, 152.]), np.array([240, 242, 222.]), np.array([255, 254, 246.])   # the mane
BACK, SIDE, PALE, BELLY = np.array([18, 66, 52.]), np.array([82, 154, 108.]), np.array([186, 214, 168.]), np.array([228, 218, 184.])
BLOOM, HEART, IVORY = np.array([250, 192, 178.]), np.array([246, 204, 96.]), np.array([238, 228, 200.])

# ---- the body: a coil on the ground, then up
PATH = [(-1.02, 1.30, -1.62), (-1.10, .86, -1.36), (-1.02, .44, -.88), (-.62, .28, -.12), (.12, .285, .32), (.80, .30, .02), (.90, .38, -.66), (.34, .60, -1.06), (-.26, 1.00, -.80), (-.24, 1.46, -.26), (0, 1.84, .12), (.05, 2.22, .24), (.01, 2.52, .40), (0, 2.64, .66)]
BR = (.045, .090, .150, .205, .245, .270, .285, .300, .305, .300, .285, .245, .205, .180)
UP = [(-.2, .3, -1), (-.3, .6, -.8), (-.3, 1, -.4), (0, 1, 0), (0, 1, .1), (.1, 1, 0), (.1, 1, 0), (0, 1, -.2), (0, 1, -.6), (0, .8, -.9), (0, .4, -1), (0, .2, -1), (0, .7, -.8), (0, 1, -.4)]
TB = Tube(PATH, BR, UP); N_ = 17
def flesh(p): return TB.at(p)[0]
def coat(TB, N_=N_, light=0.):
    """The skin of a long body: scales like leaves over its back, broad cream plates under it."""
    def shapes(p):
        d, t, a, v = TB.at(p); u = a * N_ / (2 * np.pi); w = v * N_ / (2 * np.pi) * .62; who, y, x, e = scales(u, w); b = np.abs(a); wob = .10 * np.sin(v * 2.2); under = step(2.28, 2.36, b + 0 * wob); q = v * 2.1 + .22 * np.cos((np.pi - b) * 1.6); band = np.abs(q % 1 - .5) * 2; edge = 1 - step(.0, .10, e); rib = 1 - step(.03, .12, np.abs(x)); vein = 1 - step(.05, .18, np.abs(((y * 8 - np.abs(x) * 1.6 + 8) % 1) - .5))
        s = np.interp(t, TB.u, TB.R) / .30; rise = np.where(under > .5, .016 * (1 - band**3), .020 * y * np.clip(e * 5, 0, 1)) * s
        def paint(k):
            c = ramp(np.clip(light + b[k] / 2.3 + .16 * (rnd(who[k]) - .5) + .10 * bumps(p[k], 4), 0, 1), BACK, BACK * 1.5, SIDE, PALE); c = c * (.80 + .42 * y[k])[:, None]; c = lerp(c, PALE * 1.08, .42 * rib[k] + .18 * vein[k]); c = lerp(c, GILT, .55 * (rnd(who[k], 4) > .93)); g = BELLY * (.80 + .22 * bumps(p[k], 6) * .5 + .16 * (1 - band[k]**2))[:, None]; return lerp(c, g, under[k])
        return [Shape(d - rise, paint, lambda k: np.where(under[k] > .5, step(.80, .98, band[k]), np.maximum(edge[k], .35 * rib[k])), (0, .50))]
    return shapes
body = coat(TB)
def bend(p):
    _, t, _, _ = TB.at(p); h = step(.92, .97, t); n = step(.68, .78, t); e = step(.24, .16, t); f = step(.13, .05, t); return dict(neck=n * (1 - h), head=h, tail=e * (1 - f), tail_tip=f)
def crest():
    """The mane, from the nape down along the back, thinning out over the coil."""
    g = np.random.default_rng(6); n = 520; t = 1 - g.uniform(0, .80, n)**1.15; a = g.normal(0, .26, n) * np.interp(t, [.2, .7, .85, 1], [.45, .8, 1.35, 1.9]); q, w, T = TB.on(t, a, -.012); f = -T * 1.0 + w * .62 + g.normal(0, .12, q.shape) + np.array([0, .10, -.18]) * step(.7, .85, t)[:, None]; L = np.interp(t, [.2, .5, .75, .9, 1.], [.16, .27, .42, .48, .40]) * g.uniform(.7, 1.25, n); K = Locks(q, f, L, g.uniform(.026, .040, n) * np.interp(t, [.2, .6, 1], [.7, 1, 1.05]), .34, w, 6); return forge('crest', lambda p: [K.shape(p, FD, FC, FT)], (-1.3, .3, -1.6), (1.4, 3., .9), .0110, 26000, bend, detail=.75, wear=(0, .05))
def plume():
    """The end of the tail: a sheaf of long leaves."""
    g = np.random.default_rng(3); n = 46; t = g.uniform(0, .115, n)**1.1; a = g.uniform(-np.pi, np.pi, n); q, w, T = TB.on(t, a, -.012); K = leaves(q, -T * 1.0 + w * .42 + np.array([0, .16, -.30]), w, g.uniform(.34, .66, n), g.uniform(.052, .082, n), .24, .26, 3, .0070, 11); return forge('plume', lambda p: [leafy(K, p, ((20, 74, 54), (70, 142, 90), (140, 188, 110), (214, 224, 150)), (230, 238, 190), BLOOM * .92, .16)], (-1.9, .6, -2.7), (-.4, 2.3, -1.), .0088, 9000, lambda p: dict(tail_tip=np.ones(len(p))), detail=1., wear=(0, .05))

# ---- the forelegs
def fl(s): return [(s * .13, 1.86, .08), (s * .34, 1.62, .20), (s * .44, 1.44, .52), (s * .42, 1.66, .84), (s * .40, 1.36, 1.02), (s * .40, 1.25, 1.09)] if s > 0 else [(s * .13, 1.86, .08), (s * .35, 1.58, .16), (s * .48, 1.32, .40), (s * .47, 1.36, .78), (s * .46, 1.02, .88), (s * .46, .91, .95)]
def foreleg(s):
    P = fl(s); C = curve(P, 8); R = thick(len(C), .20, .165, .130, .088, .068, .080); a = C[int(3.05 * 8)]; b = C[int(4.05 * 8)]; T = unit(b - a); H = np.array(P[-1]); hz = unit(np.array(P[-1]) - np.array(P[-2])); hin, _ = frame(H, -hz, (1, 0, 0)); ln = np.linalg.norm(b - a); K = tuft_(C, s)
    def shapes(p):
        d, t = chain(p, C, R); f = np.tile(unit(C[-1] - C[0]), (len(p), 1)); q = hin(p); y = q[:, 2] + .07; fr = -q[:, 1]; k = np.hypot(q[:, 0], fr * .9); h = np.maximum(np.maximum(k - .134 + .26 * y, y - .17), -y) * .9; h = -melt(-h, np.maximum(np.abs(q[:, 0]) - .012, .02 - fr), .012); u = (p - a) @ T; on = np.maximum(np.abs(d - .008) - .014, np.maximum(ln * .16 - u, u - ln * .58)); tw = np.cos(2 * np.pi * (u * 34 + .15 * np.arctan2(p[:, 2] - a[2], p[:, 0] - a[0]))); near = np.linalg.norm(p - (a + b) / 2, axis=1) < ln * 1.1; on = np.where(near, on - .005 * tw, 9); br = np.where(near, np.minimum(np.maximum(np.abs(d - .014) - .018, np.abs(u - ln * .80) - .030), np.hypot(d - .030, np.abs(u - ln * .80) - .030) - .011), 9); low = step(.42, .60, t); wh, sy, sx, se = scales(np.arctan2(p[:, 0] - C[0][0] - s * .10, p[:, 1] - 1.7) * 3.4, t * 26); fr_ = step(.10, .26, t + .03 * bumps(p, 9))
        return [Shape(d - .012 * sy * np.clip(se * 5, 0, 1) * (1 - fr_), lambda k: lerp(lerp(ramp(.30 + .25 * (rnd(wh[k]) - .5) + .4 * sy[k], BACK * 1.4, SIDE, PALE), furry(p[k], f[k], FD, FC * .96, FT), fr_[k]), furry(p[k], f[k], SOOT * .6, SOOT * 1.3, SOOT * 2), low[k]), lambda k: np.where(fr_[k] < .5, 1 - step(0, .1, se[k]), np.clip(.4 - .5 * hair(p[k], f[k]), 0, 1)), (0, .7)), Shape(h, lambda k: beaten(p[k], BRONZE, .030, .5, 1.2), lambda k: dents(p[k], .03) * .4, MB), Shape(on, lambda k: RED * (.84 + .2 * tw[k] + .08 * speck(p[k], 50))[:, None], lambda k: np.clip(-tw[k], 0, 1), (0, .68)), Shape(br, lambda k: beaten(p[k], BRONZE * 1.08, .024, .4, .9), lambda k: dents(p[k], .024) * .4, MB), K.shape(p, SOOT, FC * .9, FT)]
    return forge('leg_l' if s > 0 else 'leg_r', shapes, (min(0, s * .75), .7, -.3), (max(0, s * .75), 2.2, 1.35), .0084, 13000, 'leg_fl' if s > 0 else 'leg_fr', detail=1., wear=(.05, .10))
def tuft_(C, s):
    g = np.random.default_rng(8 + s); n = 60; i = int(4.12 * 8); T = unit(C[-1] - C[i]); a = g.uniform(0, 2 * np.pi, n); X = unit(np.cross(T, [0, 0, 1.])); Z = np.cross(T, X); w = X * np.cos(a)[:, None] + Z * np.sin(a)[:, None]; m = 60; j = g.integers(int(1.1 * 8), int(2.7 * 8), m); Tj = unit(np.gradient(C, axis=0))[j]; wj = unit(np.cross(Tj, unit(g.normal(0, 1, (m, 3))))); bk = wj[:, 1] < .5; j, Tj, wj = j[bk], Tj[bk], wj[bk]; m = len(j); return Locks(np.r_[C[i] + w * .062, C[j] + wj * .115], np.r_[T + w * .45, Tj * .5 + wj * .3 + [0, -.4, -.7]], np.r_[g.uniform(.09, .14, n), g.uniform(.20, .32, m)], np.r_[g.uniform(.015, .022, n), g.uniform(.022, .032, m)], .3, np.r_[w, wj], 8)

# ---- the head, drawn at the origin, looking along z
HO = np.array([0, 2.70, .74]); _c, _s = np.cos(.16), np.sin(.16); HM = np.array([[1, 0, 0], [0, _c, _s], [0, -_s, _c]]).T   # tipped down a little
def hin(p): return (p - HO) @ HM
def hout(q): return HO + np.asarray(q, float) @ HM.T
def skull(m):
    d = melt(ellipsoid(m, (0, .05, .0), (.215, .190, .26)), limb(m, [(0, .045, .14), (0, .010, .42), (0, .020, .66)], (.165, .128, .118), 5)[0], .08); d = melt(d, ellipsoid(m, (.062, .062, .715), (.058, .050, .062)), .035); d = melt(d, limb(m, [(.060, .105, .40), (.135, .165, .22), (.205, .245, .02)], (.030, .052, .040), 5)[0], .022); d = melt(d, limb(m, [(.135, -.035, .30), (.190, -.030, .10), (.185, .0, -.10)], (.036, .070, .060), 4)[0], .04)
    lip = -.070 - .022 * np.sin(np.clip(m[:, 2] - .1, 0, .7) * 9) + .10 * np.clip(.16 - m[:, 2], 0, 1); return np.maximum(d, np.where(m[:, 2] > -.02, lip - m[:, 1], -9)) * .95
EY = onto(skull, [[.24, .118, .215]])[0][0]; en = unit(np.array([.84, .12, .52])); EC = EY - en * .026; ein, EM = frame(EC, en)
def lies(k, v): return np.tile(np.asarray(v, float), (len(k), 1))
def head(p):
    q0 = hin(p); m = fold(q0); x, y, z = q0.T; d = skull(m); q = ein(m); le = np.linalg.norm(q * [.84, 1.14, 1], axis=1); eye = le - .058; d = -melt(-d, le - .064, .012); a, b = q[:, 0], q[:, 1]; lid = np.maximum(np.abs(le - .067) - .012, -np.maximum(b - .010 + .62 * a, -.030 - b + .10 * np.abs(a))); lid = np.maximum(lid, -q[:, 2] - .012); nos = np.linalg.norm((m - [.075, .080, .775]) * [1.2, .85, .8], axis=1) - .026; d = -melt(-d, nos, .010)
    ear = frame((.185, .150, -.10), (.55, .16, .82), (.80, .24, -.55)); e = ear[0](m); ew = .080 * np.sin(np.pi * np.clip(e[:, 0] / .38, .04, 1)**.8); ed = np.maximum(np.hypot(np.maximum(np.abs(e[:, 1]) - ew, 0), np.maximum(-e[:, 0], np.maximum(e[:, 0] - .35, 0))) + np.minimum(np.abs(e[:, 1]) - ew, 0), np.abs(e[:, 2] + 3 * e[:, 1]**2) - .015) * .8
    pal = np.maximum(ellipsoid(m, (0, -.040, .36), (.098, .050, .33)), y + .035); tz = np.array([.20, .28, .355, .43, .505, .58, .655]); tooth = np.min([chain(m, [(hx, -.05, zz), (hx * 1.02, -.05 - ln, zz + .008)], np.array([.024, .015]) * (1.45 if ln > .08 else 1.))[0] for zz, hx, ln in zip(tz, (.118, .112, .106, .102, .100, .098, .072), (.052, .056, .056, .060, .062, .105, .070))], 0); u, w = np.arctan2(m[:, 0], y - .0) * 3.4 + 20, (.75 - z) * 13; who, sy, sx, se = scales(u, w); hairy = step(.02, -.12, z); snout = step(.60, .70, z - .3 * (y - .02)) * step(-.03, .02, y); f = unit(np.stack([.4 * np.sign(x), .1 + 0 * y, -1 + 0 * z], 1)) @ HM.T; mid = step(.085, .040, np.abs(x) - .03 * np.sin(z * 14)) * step(.0, .05, y); ring = np.clip(1 - np.abs(le - .094) / .030, 0, 1)
    def paint(k):
        c = ramp(np.clip(1.05 - 2.6 * y[k] + .16 * (rnd(who[k]) - .5), 0, 1), BACK * 1.25, SIDE, PALE, BELLY); c = c * (.84 + .30 * sy[k])[:, None]; c = lerp(c, BACK * 1.1, .75 * mid[k]); c = lerp(c, SOOT * .8, step(.120, .080, le[k]) * .85); c = lerp(c, PALE * 1.1, .55 * ring[k]); c = lerp(c, hide(p[k], np.array([44, 54, 48.]), .02), np.maximum(snout[k] * .85, 1 - step(0, .012, nos[k]))); return lerp(c, furry(p[k], f[k], FD, FC, FT), hairy[k])
    def iris(k): r = np.hypot(q[k, 0] * .8, q[k, 1]) / .056; pu = np.hypot(q[k, 0] * 1.5, q[k, 1] * .45) / .056 < .26; return np.where(pu[:, None], (10, 26, 20), ramp(np.clip(r * 1.25, 0, 1), (214, 255, 176), (150, 246, 150), (74, 206, 134), (16, 70, 50))), np.where(pu, 0, 1.25 * (1 - step(.60, 1.02, r)))
    return [Shape(d - .008 * sy * np.clip(se * 5, 0, 1) * (1 - hairy) * (1 - snout) * step(.07, .12, le), paint, lambda k: np.maximum((1 - step(0, .10, se[k])) * (1 - hairy[k]) * (1 - snout[k]) * .8, np.clip(.4 - .5 * hair(p[k], f[k]), 0, 1) * hairy[k]), (0, .50)), Shape(eye, iris, None, (0, .08)), Shape(lid, lambda k: BACK * .9 * (.9 + .3 * speck(p[k], 40))[:, None], None, (0, .5)), Shape(ed, lambda k: lerp(furry(p[k], lies(k, HM @ ear[1][:, 0]), FD, FC, FT), np.array([206, 158, 140.]), (e[k, 2] > -.004 - 3 * e[k, 1]**2) * step(.0, .5, 1 - np.abs(e[k, 1]) / np.maximum(ew[k], .01)) * .8), lambda k: .4 * np.clip(-hair(p[k], f[k]), 0, 1), FUR), Shape(pal, lambda k: np.array([150, 58, 62.]) * (.8 + .2 * np.sin(z[k] * 90))[:, None], None, (0, .35)), Shape(tooth, lambda k: ramp(np.clip((-.05 - y[k]) * 14, 0, 1), IVORY * .72, IVORY), None, (0, .28))]
JO = np.array([0, -.060, -.02]); _a = .34; JM = np.array([[1, 0, 0], [0, np.cos(_a), np.sin(_a)], [0, -np.sin(_a), np.cos(_a)]]).T
def jaw(p):
    q0 = (hin(p) - JO) @ JM; m = fold(q0); x, y, z = q0.T; d = melt(limb(m, [(.150, -.005, -.02), (.112, -.050, .30), (.060, -.040, .585)], (.062, .060, .056), 5)[0], ellipsoid(m, (0, -.060, .34), (.105, .046, .30)), .04); d = np.maximum(d, y - .012 - .02 * np.sin(z * 9)); mouth = ellipsoid(m, (0, .010, .33), (.088, .034, .27)); d = -melt(-d, mouth, .02); inn = np.maximum(ellipsoid(m, (0, -.028, .33), (.098, .030, .27)), -9); tongue = np.maximum(limb(q0, [(0, -.03, .02), (0, .012, .24), (0, .004, .46), (0, .030, .56)], (.055, .060, .050, .026), 5)[0], np.abs(y - .010 + .25 * np.abs(x)) - .030)
    tooth = np.min([chain(m, [(hx, -.01, zz), (hx, .0 + ln, zz + .006)], np.array([.022, .014]) * (1.35 if ln > .07 else 1.))[0] for zz, hx, ln in zip((.22, .30, .38, .46, .54, .605), (.105, .100, .092, .084, .074, .040), (.050, .052, .052, .054, .092, .058))], 0); who, sy, sx, se = scales(np.arctan2(m[:, 0], -y + .02) * 3 + 20, (.7 - z) * 12); lipd = step(-.012, .004, y)
    return [Shape(d - .006 * sy * np.clip(se * 5, 0, 1), lambda k: lerp(ramp(np.clip(-y[k] * 7 + .2 * (rnd(who[k]) - .5), 0, 1), SIDE, PALE, BELLY) * (.84 + .3 * sy[k])[:, None], np.array([54, 66, 58.]), lipd[k] * .8), lambda k: (1 - step(0, .10, se[k])) * .7, (0, .50)), Shape(inn, np.array([132, 48, 54.]), None, (0, .35)), Shape(tongue, lambda k: np.array([206, 96, 98.]) * (1 + .12 * speck(p[k], 60) - .22 * step(.012, .0, np.abs(x[k])))[:, None], None, (0, .4)), Shape(tooth, lambda k: ramp(np.clip(y[k] * 16, 0, 1), IVORY * .72, IVORY), None, (0, .28))]
def beard():
    """The long hair of its cheeks and chin."""
    g = np.random.default_rng(12); q, w = onto(lambda v: skull(fold(v)), g.uniform((-.3, -.12, -.24), (.3, .22, .16), (1500, 3))); ok = (np.abs(q[:, 0]) > .150) & (q[:, 2] < .06) & (np.abs(skull(fold(q))) < .01); q, w = q[ok], w[ok]; ok = Y.spaced(q, .040); q, w = q[ok], w[ok]; f = np.stack([.75 * np.sign(q[:, 0]), -.35 + 1.2 * (q[:, 1] - .02), -1 + 0 * q[:, 0]], 1) + g.normal(0, .13, q.shape); L = .40 * g.uniform(.7, 1.25, len(q)); K = Locks(hout(q - w * .012), f @ HM.T, L, g.uniform(.028, .042, len(q)), .32, w @ HM.T, 12)
    n = 34; t = g.uniform(.12, .62, n); c = np.stack([g.uniform(-.055, .055, n), -.095 - .0 * t, t], 1); r = hout(JO + c @ JM.T); J = Locks(r, np.array([0, -1., -.55]) + g.normal(0, .15, (n, 3)), np.interp(t, [.1, .6], [.20, .34]) * g.uniform(.8, 1.2, n), g.uniform(.020, .030, n), .3, np.tile([0, -1., 0], (n, 1)), 13)
    return [forge('cheeks', lambda p: [K.shape(p, FD, FC, FT)], (-.9, 2., -.2), (.9, 3.2, 1.2), .0092, 9500, 'head', detail=.85, wear=(0, .05)), forge('beard', lambda p: [J.shape(p, FD, FC, FT)], (-.3, 1.9, .5), (.3, 2.8, 1.6), .0084, 3500, 'jaw', detail=.9, wear=(0, .05))]
def whiskers(p):
    """Two long feelers from the nose, for the taste of the weather."""
    d = np.full(len(p), 9.); t = np.zeros(len(p))
    for s, P in ((1, [(.115, .00, .64), (.24, .02, .74), (.40, -.10, .74), (.56, -.20, .56), (.70, -.12, .32), (.82, .04, .10), (.98, .10, -.14), (1.10, .02, -.40), (1.22, .06, -.64)]), (-1, [(-.115, .00, .64), (-.23, -.02, .75), (-.38, -.16, .72), (-.54, -.22, .50), (-.66, -.08, .28), (-.80, .06, .08), (-.94, .02, -.18), (-1.08, -.08, -.40), (-1.20, -.02, -.66)])): c = curve(hout(P), 8); a, u = chain(p, c, thick(len(c), .030, .022, .0175, .0150, .0130, .0115, .0100)); f = a < d; d = np.where(f, a, d); t = np.where(f, u, t)
    return [Shape(d, lambda k: ramp(t[k], SIDE * .7, SIDE, PALE, FT, FT), lambda k: .5 * (1 - step(.05, .25, np.abs(((t[k] * 60) % 1) - .5))) * step(.5, .2, t[k]), (0, .42))]

# ---- the trees in flower, the cord, the great bell, the streamers
TS = 1.18; TM = Move((0, 2.27, .86), np.eye(3), hout((0, .205, -.02)), HM, (1.12, TS, TS))
def blossom(O, F, R):
    """Five-petalled flowers at these spots, turned these ways, this big."""
    from scipy.spatial import cKDTree
    T = cKDTree(O)
    def shapes(p):
        _, j = T.query(p, k=2); d = np.full(len(p), 9.); hd = d.copy(); w = np.zeros(len(p), int); rr = np.zeros(len(p))
        for c in range(2): i = j[:, c]; q = np.einsum('ij,ijk->ik', p - O[i], F[i]); r = np.hypot(q[:, 0], q[:, 1]); a = np.arctan2(q[:, 1], q[:, 0]); lim = R[i] * (.70 + .34 * np.abs(np.cos(a * 2.5))**.7); e = np.maximum(r - lim, np.abs(q[:, 2] - 4.2 * r * r) - .0075) * .75; h = np.linalg.norm(q - [0, 0, .008], axis=1) - .0155; f = np.minimum(e, h) < np.minimum(d, hd); d = np.where(f, e, d); hd = np.where(f, h, hd); w = np.where(f, i, w); rr = np.where(f, r / lim, rr)
        return [Shape(d, lambda k: ramp(np.clip(rr[k] + .2 * (rnd(w[k]) - .5), 0, 1), (208, 92, 104), BLOOM, (255, 232, 220)), None, (0, .55)), Shape(hd, lambda k: HEART * (.9 + .2 * speck(p[k], 90))[:, None], None, (0, .6))]
    return shapes
def flowers(s):
    g = np.random.default_rng(17 + (s > 0)); O, N = [], []
    for o, r in Y.pads(s): n = int(66 * r) + 1; u = unit(g.normal(0, 1, (n, 3)) * [1, .6, 1] + [0, .45, .25]); O.append(o + u * [r * .98, r * .62, r * 1.30]); N.append(u + [0, .3, .3])
    O = TM.on(np.concatenate(O)); N = unit(np.concatenate(N)) @ HM.T; ok = Y.spaced(O, .085); O, N = O[ok], N[ok]; F = [frame(o, n, unit(g.normal(0, 1, 3)))[1] for o, n in zip(O, N)]; F = np.array(F); R = g.uniform(.046, .064, len(O))
    shapes = blossom(O, F, R)
    m = O.min(0) - .1, O.max(0) + .1; return forge('bloom_l' if s > 0 else 'bloom_r', shapes, tuple(m[0]), tuple(m[1]), .0078, 7500, 'head', detail=.8, wear=(0, 0))
RT = .815; ra = np.linspace(0, 2 * np.pi, 41); RP = TB.on(np.full(41, RT) - .020 * np.cos(ra), ra, .050)[0]; RP[-1] = RP[0]
FRONT = RP[20]; HANG = FRONT + [0, -.02, .05]; BC = HANG + [0, -.17, .035]; bin_, BM = frame(BC, (0, 1., .06), (1, 0, 0))
GONG = [(0, .02), (.055, .018), (.098, -.010), (.120, -.060), (.128, -.16), (.140, -.27), (.166, -.335), (.166, -.362), (.138, -.362), (.112, -.27), (.10, -.10), (0, -.04)]
def cord(p):
    d, t = chain(p, RP, np.full(41, .052)); i = np.clip((t * 40).astype(int), 0, 39); T = unit(RP[i + 1] - RP[i]); w = p - RP[i]; w = w - (w * T).sum(1, keepdims=True) * T; U = unit(np.cross(T, [.1, .3, 1.])); a = np.arctan2((w * np.cross(T, U)).sum(1), (w * U).sum(1)); tw = np.sin(3 * a + t * 126); d = d - .010 * tw; k2 = [chain(p, curve([FRONT + [sx * .06, .02, .02], FRONT + [sx * .10, -.09, .09], HANG + [sx * .035, -.135, .03]], 6), np.full(13, .020))[0] for sx in (1, -1)]; kn = ellipsoid(p, FRONT + [0, -.01, .045], (.085, .062, .055)); d2 = np.minimum(np.minimum(*k2), kn + .006 * np.sin(p[:, 0] * 90 + p[:, 1] * 60)); tas = np.full(len(p), 9.); th = np.zeros(len(p)); aa = np.zeros(len(p))
    for sx in (-1, 1):
        A = FRONT + [sx * .07, -.02, .05]; B = A + [sx * .10, -.40, .00]; e = B - A; tt = np.clip(((p - A) @ e) / (e @ e), 0, 1); q2 = p - A - tt[:, None] * e; e2 = (np.linalg.norm(q2, axis=1) - np.interp(tt, [0, .30, .36, .44, .50, .8, 1], [.016, .016, .034, .020, .032, .044, .040])) * .9; f = e2 < tas; tas = np.where(f, e2, tas); th = np.where(f, tt, th); aa = np.where(f, np.arctan2(q2[:, 0], q2[:, 2]), aa)
    return [Shape(np.minimum(d, d2), lambda k: RED * (.86 + .22 * np.clip(tw[k], -1, 1) + .08 * speck(p[k], 60))[:, None], lambda k: np.clip(-.9 * tw[k], 0, 1), (0, .66)), Shape(tas, lambda k: lerp(RED * (.9 + .22 * np.sin(aa[k] * 11) * (th[k] > .45))[:, None], BRONZE * 1.1, step(.30, .33, th[k]) * step(.47, .44, th[k])), lambda k: np.clip(-np.sin(aa[k] * 11), 0, 1) * (th[k] > .46), (0, .7))]
def gong(p):
    q = bin_(p); r = np.hypot(q[:, 0], q[:, 1]); y = q[:, 2]; a = np.arctan2(q[:, 0], -q[:, 1]) ; G = [(x * 1.18, h * 1.18) for x, h in GONG]; d = poly(r, y, G) * .92; loop = np.hypot(np.hypot(q[:, 0], y - .045) - .040, q[:, 1]) - .016; b = np.min([np.abs(y + h) for h in (.085, .205, .325)], 0); R = np.interp(-y, [.0, .07, .19, .32, .40], [.09, .142, .151, .165, .196]); band = np.hypot(np.maximum(b - .008, 0), r - R - .004) - .009; n = 12; aa = ((a / (2 * np.pi) * n) % 1 - .5) / n * 2 * np.pi * R; stud = np.min([np.sqrt(aa**2 + (y + h)**2 + (r - R - .004)**2) for h in (.120, .165)], 0) - .017; swirl = 1 - step(.16, .30, np.abs(((np.arctan2(y + .265, ((a / (2 * np.pi) * 6) % 1 - .5) / 6 * 2 * np.pi * R) / (2 * np.pi) + np.hypot(y + .265, ((a / (2 * np.pi) * 6) % 1 - .5) / 6 * 2 * np.pi * R) / .030) % 1) - .5) * 2) * 1.; swirl = swirl * (np.abs(y + .265) < .042)
    clap = np.minimum(np.linalg.norm(q - [0, 0, -.43], axis=1) - .040, np.maximum(r - .016, np.abs(y + .30) - .13)); sk = np.maximum(np.maximum(np.abs(q[:, 0]) - .055, np.abs(q[:, 1] + .03 * np.sin(y * 16)) - .0085), np.abs(y + .60) - .150)
    return [Shape(np.minimum(np.minimum(d, loop), np.minimum(band, stud)), lambda k: beaten(p[k], BRONZE * 1.10, .034, .35, 1.6), lambda k: np.maximum(dents(p[k], .034) * .3, .9 * swirl[k]), MB), Shape(clap, BRONZE * .8, None, MB), Shape(sk, lambda k: lerp(SILK * (.96 + .06 * speck(p[k], 60))[:, None], (22, 84, 66), np.maximum(step(.040, .046, np.abs(q[k, 0])), (np.abs(np.abs(y[k] + .60) - .125) < .008))), None, (0, .6))]
FLY = [((.215, 2.24, .16), (.48, 2.44, -.14), (.52, 2.36, -.52), (.62, 2.60, -.90), (.56, 2.54, -1.32), (.72, 2.78, -1.70), (.66, 2.74, -2.08)), ((.235, 2.16, .20), (.55, 2.12, -.08), (.62, 1.94, -.46), (.78, 2.04, -.84), (.76, 1.84, -1.24), (.94, 1.92, -1.62)), ((.225, 2.06, .26), (.55, 1.86, .06), (.72, 1.62, -.22), (.90, 1.62, -.54), (.96, 1.38, -.86), (1.14, 1.38, -1.18))]
def streamers(s):
    was = Y.FLY; Y.FLY = [[np.array(q) for q in P] for P in FLY]
    try: q = Y.streamers(s)
    finally: Y.FLY = was
    q.lo, q.hi = (((.05, 1.1, -2.4), (1.4, 3.1, .5)) if s > 0 else ((-1.4, 1.1, -2.4), (-.05, 3.1, .5))); q.bone = lambda p: {'wing_l' if s > 0 else 'wing_r': step(.22, .50, np.abs(p[:, 0]))}; q.faces = 12500; q.cell = .0080; return q

BONES = Bones(dict(neck=(None, TB.on(np.array([.72]), np.array([0.]), 0)[0][0] * [1, 1, 1], .40), head=('neck', tuple(hout((0, -.02, -.12))), .5), jaw=('head', tuple(hout(JO)), .55), leg_fl=('neck', (.20, 1.82, .10), .55), leg_fr=('neck', (-.20, 1.82, .10), .55), tail=(None, PATH[2], .5), tail_tip=('tail', PATH[1], .6), wing_l=('neck', (.20, 2.16, .20), .20), wing_r=('neck', (-.20, 2.16, .20), .20)))
def parts():
    P = [forge('hide', body, (-1.6, 0, -2.), (1.4, 3., 1.), .0110, 40000, bend, detail=.95, wear=(0, .08)), crest(), plume(), foreleg(1), foreleg(-1), forge('head', head, (-.75, 2.3, .3), (.75, 3.2, 1.7), .0078, 18000, 'head', detail=1.35, wear=(0, .10)), forge('jaw', jaw, (-.3, 2.1, .5), (.3, 2.9, 1.5), .0072, 6500, 'jaw', detail=1.2, wear=(0, .10)), *beard(), forge('whiskers', whiskers, (-1.4, 2.2, .0), (1.4, 3.1, 1.8), .0066, 4200, 'head', detail=1., wear=(0, .1)), forge('cord', cord, (-.5, 1.4, -.3), (.5, 2.6, .8), .0078, 8500, 'neck', detail=1.1, wear=(.05, .1)), forge('gong', gong, (-.4, .7, .2), (.4, 2.3, 1.), .0078, 8000, 'neck', detail=1.4, wear=(.35, .3)), streamers(1), streamers(-1)]
    Q = [Y.wood(1), Y.wood(-1), Y.green(1), Y.green(-1), Y.bells()]; fitted(Q); return P + [carry(q, TM, 'head') for q in Q] + [flowers(1), flowers(-1)]
if __name__ == '__main__': run(parts, BONES, (), 4., faces=205000)
