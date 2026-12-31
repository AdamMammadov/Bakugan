"""
Tidevane, the knight of the deep: a sea dragon on two webbed feet, its night-blue hide spotted in rows like a whale shark's,
a manta's wide fins folded behind it for a cloak. Its armour was never forged: breastplate, shoulders and knees are shell,
grown to its shape, pearl inside and slate-blue outside. In its right hand the trident, with cold light at its points.
"""
from creature import *

NAVY, DEEP, SEA, FOAM = np.array([31, 46, 88.]), np.array([15, 23, 48.]), np.array([40, 92, 140.]), np.array([206, 238, 246.])
PALE, AQUA, TIDE = np.array([156, 204, 208.]), np.array([92, 148, 170.]), np.array([110, 214, 252.])
SLATE, STEEL, PEARL, GOLD = np.array([70, 92, 128.]), np.array([128, 154, 190.]), np.array([204, 214, 226.]), np.array([224, 172, 74.])
MG, WET, NACRE = (.62, .32), (0, .42), (.18, .28)

# ---- skins
ROWS = grain(.092, 5); SMALL = grain(.050, 6)
def spots(p):
    """Pale spots as a whale shark has them: big ones in uneven rows, small ones strewn between, thin pale bars here and there."""
    d, i = ROWS.near(p * [1, 1.12, 1]); r = .0085 + .0125 * rnd(i, 2); a = (1 - step(r * .78, r * 1.05, d)) * (rnd(i, 4) > .20); d2, j = SMALL.near(p); b = (1 - step(.0032, .0058, d2)) * (rnd(j, 3) > .46); return np.maximum(a, .75 * b), i
def skin(d, p, pale=None, k=1.):
    """pale: where the hide turns light, 0..1."""
    s, i = spots(p / k); u = 0 * d if pale is None else pale
    def paint(m):
        c = ramp(np.clip(.52 + .30 * bumps(p[m], 2.6) + .10 * speck(p[m], 20), 0, 1), DEEP, NAVY, NAVY * 1.22, SEA * .86); c = lerp(c, ramp(np.clip(.6 + .3 * bumps(p[m], 6) + .15 * speck(p[m], 30), 0, 1), AQUA, PALE, FOAM), u[m]); w = s[m] * (1 - .85 * u[m]); return lerp(c, FOAM * (.86 + .14 * rnd(i[m]))[:, None], w), .34 * w * (rnd(i[m], 9) > .35)
    return Shape(d, paint, lambda m: .34 * creases(p[m], .034) + .07 * step(-.2, .5, speck(p[m], 40)), WET)
def shell(d, p, t, rib=None, n=8):
    """Shell: growth lines across `t` (0 at the hinge, 1 at the lip), slate outside with mother-of-pearl breaking through it."""
    g = np.abs(((t * n + .35 * bumps(p, 5)) % 1) - .5) * 2; s = step(.25, .75, .5 + .5 * bumps(p, 3.4) + .25 * speck(p, 16) + .25 * (t - .5))
    def paint(m):
        h = .5 + .5 * np.sin(p[m] @ [7., 13, 9] + 2.4 * bumps(p[m], 3.1) + t[m] * 5); mother = ramp(h, (176, 200, 226), (214, 206, 230), (236, 226, 222), (190, 224, 220)); c = lerp(ramp(np.clip(.35 + .5 * bumps(p[m], 4.4) + .2 * g[m], 0, 1), SLATE, STEEL * .92, STEEL * 1.12), mother, .72 * s[m]); c = c * (1 - .26 * (1 - step(0, .22, g[m])) + .05 * speck(p[m], 34))[:, None]
        if rib is not None: c = c * (.80 + .26 * rib[m])[:, None]
        return c
    return Shape(d, paint, lambda m: .55 * (1 - step(0, .26, g[m])), NACRE)
def gold(d, p, s=.024): return Shape(d, lambda m: beaten(p[m], GOLD, s, .16, .16), lambda m: dents(p[m], s) * .3, MG)
def stone(d, p, k=.9): return Shape(d, lambda m: (ramp(np.clip(.5 + .5 * bumps(p[m], 9), 0, 1), TIDE * .72, TIDE, FOAM), k), None, (0, .08))
def fan(p, o, n, x, A, L, rr=.014, cup=.0, scallop=.20, k=1.):
    """Webbing between spines: at o, spines at the angles A (from x, turning round n), as long as L; hollow by `cup`. Its skins."""
    into, M = frame(o, n, x); q = into(p); r = np.hypot(q[:, 0], q[:, 1]); t = np.arctan2(q[:, 1], q[:, 0]); A, L = np.asarray(A, float), np.asarray(L, float); z = q[:, 2] - cup * r * r; i = np.clip(np.searchsorted(A, t) - 1, 0, len(A) - 2); f = np.clip((t - A[i]) / (A[i + 1] - A[i]), 0, 1); R = (L[i] * (1 - f) + L[i + 1] * f) * (1 - scallop * np.sin(np.pi * f)**.8)
    web = np.maximum(np.maximum(r - R, np.maximum((A[0] - t), (t - A[-1])) * r), np.abs(z + .010 * np.sin(np.pi * f) * (r / R)) - np.interp(r / R, [0, 1], [.013, .006])) * .8; a = np.where(f < .5, A[i], A[i + 1]); l = np.where(f < .5, L[i], L[i + 1]); u = np.clip(r * np.cos(t - a) / l, 0, 1); c = u * l; spine = np.sqrt((r * np.cos(t - a) - c)**2 + (r * np.sin(t - a))**2 + z**2) - rr * (1.15 - .72 * u); e = r / R
    def paint(m):
        w = np.abs(((e[m] * 4.5 + .10 * np.sin(f[m] * 9 + i[m])) % 1) - .5) < .07; c = ramp(np.clip(e[m] + .10 * speck(p[m], 18), 0, 1), DEEP, NAVY * 1.1, SEA, SEA * 1.35, TIDE * .92); return lerp(c, TIDE, .8 * w * (e[m] > .25)), .45 * w * (e[m] > .25) + .20 * step(.82, 1., e[m])
    return [Shape(web, paint, lambda m: .3 * step(.1, .6, speck(p[m], 14)), (0, .34)), Shape(spine, lambda m: ramp(np.clip(u[m] + .1 * speck(p[m], 25), 0, 1), SLATE, STEEL, PEARL), lambda m: .5 * (1 - step(.05, .16, np.abs(((u[m] * 7) % 1) - .5))), NACRE)]

# ---- the body
SH, HIP = np.array([.43, 1.86, .00]), np.array([.235, 1.10, .0])
AL, AR = [SH, (.70, 1.50, -.06), (.74, 1.17, .22)], [SH * [-1, 1, 1], (-.72, 1.55, .02), (-.79, 1.44, .44)]
LEG = [HIP, (.335, .70, .235), (.350, .335, -.045), (.365, .115, .075)]
def torso(p):
    m = fold(p); d = melt(ellipsoid(p, (0, 1.70, -.01), (.40, .36, .275)), ellipsoid(p, (0, 1.32, .02), (.265, .34, .225)), .16); d = melt(d, ellipsoid(p, (0, 1.09, -.03), (.285, .215, .235)), .12); d = melt(d, ellipsoid(m, (.17, 1.74, .15), (.21, .16, .13)), .07); d = melt(d, limb(m, [(.10, 1.96, -.06), (.30, 1.95, -.05), SH], (.13, .13, .14), 4)[0], .08); return melt(d, limb(p, [(0, 1.90, .02), (0, 2.10, .10), (0, 2.26, .20)], (.205, .165, .150), 5)[0], .08)
def arm(p, J): return melt(limb(p, J, (.150, .112, .088), 7)[0], ellipsoid(p, (np.array(J[0]) * .72 + np.array(J[1]) * .28), (.150, .165, .145)), .05)
def leg(p):
    d = limb(p, LEG[:3], (.175, .132, .090), 7)[0]; d = melt(d, limb(p, LEG[2:], (.090, .095), 3)[0], .05); d = melt(d, ellipsoid(p, (.268, .93, .06), (.160, .25, .172)), .08); return melt(d, ellipsoid(p, (.345, .50, -.02), (.112, .165, .115)), .06)
TAIL = Tube([(0, 1.14, -.12), (0, .90, -.42), (.02, .55, -.72), (.08, .28, -1.08), (.26, .18, -1.45), (.52, .24, -1.68), (.74, .44, -1.72)], (.235, .205, .165, .125, .092, .064, .044), [(0, .5, 1), (0, .8, .6), (0, .9, .5), (0, 1, .2), (0, 1, 0), (0, 1, 0), (0, .9, .4)])
def flesh(p):
    m = fold(p); return melt(melt(torso(p), leg(m), .07), TAIL.at(p)[0], .10)
def arms(p): return np.where(p[:, 0] > 0, arm(p, AL), arm(p, AR))
def body(p):
    m = fold(p); x, y, z = p.T; d = melt(flesh(p), arms(p), .05); w = np.interp(y, [.86, 1.05, 1.35, 1.62, 1.95, 2.2], [.06, .15, .185, .20, .13, .11]) ; on = (z > -.02) & (y > .84) & (y < 2.24); e = (w - m[:, 0]) * on; b = step(-.004, .022, e) * on; v = (y + .22 * m[:, 0]**2 * 4 - .84) / .088; f = v % 1; band = np.where(b > .5, step(0, .30, f) * step(1.0, .93, f), 1.); tl, u, a, vv = TAIL.at(p); under = step(1.9, 2.5, np.abs(a)) * (tl < .03) * step(.02, .10, u) * (z < -.05); bt = np.abs((vv * 1.6) % 1 - .5) * 2
    S = skin(d - .012 * b * (1 - .8 * (1 - band)), p, np.maximum(b, .8 * under)); was, rel = S.col, S.ln
    def paint(k):
        c, g = was(k); q = (1 - band[k]) * b[k]; c = c * (1 - .50 * q - .30 * (1 - step(0, .18, bt[k])) * under[k])[:, None]; return c, g
    S.col = paint; S.ln = lambda k: np.maximum(np.maximum(.9 * (1 - band[k]) * b[k], .5 * (1 - step(0, .16, bt[k])) * under[k]), rel(k) * (1 - .6 * b[k]))
    # gills on the neck
    G = np.min([np.abs((m - [.150, 2.03 + .0 * k, .12 - .045 * k]) @ unit(np.array([0, .25, 1.]))) for k in range(4)], 0); gill = (1 - step(.004, .010, G)) * (y > 1.985) * (y < 2.13) * (m[:, 0] > .10); old = S.ln; S.ln = lambda k: np.maximum(old(k), gill[k]); return [S]
def bend(p):
    x, y, z = p.T; m = fold(p); a = step(.02, -.05, arms(p) - np.minimum(torso(p), leg(m))) * step(.30, .46, np.abs(x)); lo = step(1.10, .86, y) * step(.02, .12, np.abs(x)) * (z > -.32) * (1 - a); tl, u, _, _ = TAIL.at(p); t = step(.05, .22, u) * (leg(m) > tl) * (1 - a); tip = step(.45, .75, u) * t; nk = step(1.98, 2.18, y) * (1 - a); lo = lo * (1 - t); return dict(leg_fl=a * (x > 0), leg_fr=a * (x < 0), leg_bl=lo * (x > 0), leg_br=lo * (x < 0), tail=t - tip, tail_tip=tip, neck=nk)

# ---- shell armour
def ribs(a, n): return .5 + .5 * np.cos(a * n)
def breast(p):
    """Two valves of one great shell, closed over its chest: ribs run out from the hinge at the collar bone."""
    m = fold(p); x, y, z = p.T; t = torso(p); hx, hy = .030, 2.02; a = np.arctan2(m[:, 0] - hx * 0, hy - y); r = np.hypot(m[:, 0], hy - y); rib = ribs(a, 13); R = .50 + .016 * rib - .055 * np.exp(-(a / .18)**2); q = r / R; lip = .010 * step(.80, 1., q); o = .034 + .014 * rib * step(.05, .4, q) + lip; d = np.maximum(np.maximum(np.abs(t - o * .5) - o * .5 - .006, r - R), np.maximum(.06 - z, np.abs(a) - 1.36)) * .85; seam = np.abs(x)
    S = shell(np.maximum(d, .004 - seam), p, np.clip(q, 0, 1), rib); L = S.ln; S.ln = lambda k: np.maximum(L(k), .5 * (1 - rib[k])); e = np.maximum(np.hypot(r - R, np.maximum(np.abs(t - o - .004) - .004, 0)) - .017, np.maximum(.05 - z, np.abs(a) - 1.38)); c0, w0 = JEWEL; v = p - c0; h = v @ w0; rr = np.linalg.norm(v - h[:, None] * w0, axis=1); set_ = np.minimum(np.maximum(rr - .088, np.abs(h - .010) - .030), np.hypot(rr - .078, h - .040) - .015); petals = np.maximum(rr - .118 - .018 * np.cos(8 * np.arctan2(v @ np.cross(w0, [1, 0, 0]), v[:, 0])), np.abs(h) - .022); gem = np.sqrt((rr / .066)**2 + ((h - .035) / .038)**2); gem = (gem - 1) * .038
    return [S, gold(np.minimum(np.minimum(e, set_), petals), p), stone(gem, p)]
def back(p):
    """A single valve between the fins, lip down."""
    x, y, z = p.T; t = torso(p); a = np.arctan2(x, 2.02 - y); r = np.hypot(x, 2.02 - y); rib = ribs(a, 13); R = .46 + .014 * rib; q = r / R; o = .034 + .014 * rib * step(.05, .4, q); d = np.maximum(np.maximum(np.abs(t - o * .5) - o * .5 - .006, r - R), np.maximum(z + .06, np.abs(a) - 1.15)) * .85; S = shell(d, p, np.clip(q, 0, 1), rib); L = S.ln; S.ln = lambda k: np.maximum(L(k), .5 * (1 - rib[k])); return [S, gold(np.maximum(np.hypot(r - R, np.maximum(np.abs(t - o - .004) - .004, 0)) - .016, np.maximum(z + .05, np.abs(a) - 1.17)), p)]
JEWEL = tuple(k[0] for k in onto(torso, [[0, 1.90, .40]])); JEWEL = (JEWEL[0] + JEWEL[1] * .050, JEWEL[1])
def pauldron(p, s=1):
    """A scallop on the shoulder, hinge up by the neck, lip out over the arm."""
    o = SH + [.095, .000, -.010]; ax = unit(np.array([.74, .66, .06])); into, M = frame(o, ax, unit(np.array([.62, -.78, .0]))); q = into(p); u, v, w = q.T; r = np.hypot(u + .02, v); a = np.arctan2(v, u + .02); rib = ribs(a, 11); R = .345 * np.interp(np.abs(a), [0, .8, 1.5, 2.2, 3.15], [1., .97, .80, .50, .34]) + .014 * rib; e = np.clip(r / R, 0, 1.2); top = .185 * np.sqrt(np.clip(1.02 - e * e, 0, 1)) + .016 * rib * step(.1, .5, e) - .055 - .10 * e * e; d = np.maximum(np.abs(w - top + .016) - .019, r - R) * .62
    S = shell(d, p, np.clip(e, 0, 1), rib); L = S.ln; S.ln = lambda k: np.maximum(L(k), .55 * (1 - rib[k])); rim = np.hypot(r - R, w - (.185 * np.sqrt(.02) + .016 * rib - .055 - .10 - .006)) * .8 - .0165; rim = np.maximum(rim, (np.abs(a) - 1.9) * r); knob = ellipsoid(q, (-.075, 0, .125), (.055, .070, .045)); return [S, gold(np.minimum(rim, knob), p)]
def cuff(J, s0, s1, r0, r1, fin=True):
    """A shell bracer with gold round both ends and a small fin behind."""
    A, B = np.array(J[1], float), np.array(J[2], float); ax = unit(B - A); L = np.linalg.norm(B - A)
    def f(p):
        t = (p - A) @ ax / L; q = p - A - (t * L)[:, None] * ax; r = np.linalg.norm(q, axis=1); u = np.clip((t - s0) / (s1 - s0), 0, 1); R = r0 + (r1 - r0) * u + .012 * np.cos(u * np.pi * 2); sd = unit(np.cross(ax, [0, 0, 1.])); up = np.cross(ax, sd); a = np.arctan2(q @ up, q @ sd); rib = ribs(a, 9); S = shell(np.maximum(np.abs(r - R - .004 * rib) - .018, np.abs(t - (s0 + s1) / 2) * L - (s1 - s0) * L / 2) * .9, p, u, rib, 4); ring = np.min([np.hypot(r - R0 - .004, (t - s) * L) - .021 for s, R0 in ((s0, r0 + .012), (s1, r1 + .012))], 0); return [S, gold(ring, p)] + (fan(p, A + ax * L * (s0 + s1) / 2 + OUT(J) * (r0 + .0), np.cross(ax, OUT(J)), OUT(J), (-.85, -.30, .25, .80), (.13, .21, .22, .15), .011) if fin else [])
    return f
def OUT(J): A, B, C = (np.array(k, float) for k in J); ax = unit(C - B); o = (B - (A + C) / 2); return unit(o - (o @ ax) * ax)
def knee(p):
    """A limpet on the knee, gold under its lip; a smaller one on the shin."""
    p = fold(p); o = []; g = []; R_ = []
    for c, n, R, H in ((np.array([.340, .725, .345]), (.10, .16, .98), .150, .085), (np.array([.348, .515, .165]), (.05, .42, .9), .098, .055)):
        q = frame(c, n, (0, 1., 0))[0](p); r = np.hypot(q[:, 0] * .86, q[:, 1]); a = np.arctan2(q[:, 1], q[:, 0]); rib = ribs(a, 15); RR = R + .008 * rib; e = r / RR; top = H * (1 - np.clip(e, 0, 1.1)**1.25) + .006 * rib - .010; o.append(np.maximum(np.abs(q[:, 2] - top + .022) - .026, r - RR) * .7); g.append(np.hypot(r - RR, q[:, 2] + .028) - .015); R_.append((e, rib))
    k = np.argmin(o, 0); e = np.choose(k, [R_[0][0], R_[1][0]]); rib = np.choose(k, [R_[0][1], R_[1][1]]); S = shell(np.min(o, 0), p, np.clip(e, 0, 1), rib, 4); L = S.ln; S.ln = lambda m: np.maximum(L(m), .5 * (1 - rib[m])); return [S, gold(np.min(g, 0), p)]
def belt(p):
    """A band of gold links low on the hips, a clasp of shell, three lappets of scales in front."""
    x, y, z = p.T; t = torso(p); m = fold(p); h = y - 1.12 - .10 * m[:, 0]**1. + .05 * (z < 0); a = np.arctan2(x, z); n = 22; k = np.abs(((a / (2 * np.pi) * n) % 1) - .5); link = np.maximum(np.abs(t - .012) - .020, np.abs(h) - .030 - .010 * np.cos(k * 2 * np.pi)); q = p - [0, 1.115, .262]; r = np.hypot(q[:, 0], q[:, 1]); clasp = np.maximum(r - .078 - .008 * np.cos(np.arctan2(q[:, 1], q[:, 0]) * 9), np.abs(q[:, 2]) - .030); ring = np.hypot(r - .060, q[:, 2] - .030) - .013; g = ellipsoid(q, (0, 0, .026), (.048, .048, .030))
    return [gold(np.minimum(np.minimum(link, clasp), ring), p, .02), stone(g, p, .7)]

# ---- hands and feet: webbed, blunt nails of gold
def paw(p, c, ax, up, curl=0., nails=True):
    """A hand at c, fingers towards ax, back of the hand towards up."""
    q = frame(c, ax, np.cross(up, ax))[0](p); d = ellipsoid(q, (0, 0, .02), (.092, .058, .105)); n = np.full(len(p), 9.); w = np.full(len(p), 9.); F = []
    for i, (x, L) in enumerate(((-.066, .155), (.0, .180), (.066, .155))):
        P = [(x, .0, .08), (x * 1.25, .012, .08 + L * .5), (x * 1.32, -.028 - curl * .10, .08 + L * .93)]; d = melt(d, limb(q, P, (.038, .034, .028), 5)[0], .014); n = np.minimum(n, ellipsoid(q, np.array(P[2]) + [0, .010, .014], (.021, .019, .031))); F.append(P)
    d = melt(d, limb(q, [(.075, -.010, .01), (.125, -.045, .07), (.118, -.075, .125)], (.038, .034, .027), 5)[0], .014); n = np.minimum(n, ellipsoid(q, (.117, -.074, .140), (.019, .018, .028))); return d, n
def hands(p):
    d, n = paw(p, np.array([.745, 1.115, .270]), unit(np.array([.02, -.86, .50])), unit(np.array([.35, .45, .80])), .6); return [skin(d, p), gold(n, p, .016)]
GRIP = np.array([-.82, 1.46, .60])
def fist(p):
    """Fingers round the shaft."""
    q = p - GRIP; d = melt(ellipsoid(q, (.035, .0, -.055), (.080, .110, .085)), limb(p, [AR[2], GRIP + [.02, 0, -.06]], (.086, .080), 4)[0], .04); n = np.full(len(p), 9.)
    for i, y in enumerate((-.072, .0, .072)):
        t = np.linspace(-2.2, 1.25, 7); P = np.c_[np.sin(t) * -.066, y + 0 * t, np.cos(t) * .066]; d = melt(d, limb(q, P, (.036, .040, .037, .030), 4)[0], .008); n = np.minimum(n, ellipsoid(q, P[-1] + [.0, 0, -.004], (.023, .022, .023)))
    d = melt(d, limb(q, [(.06, .085, -.05), (.075, .115, .01), (.030, .118, .062)], (.040, .037, .028), 5)[0], .010); return [skin(d, p), gold(np.minimum(n, ellipsoid(q, (.022, .118, .072), (.026, .020, .018))), p, .016)]
def foot(p):
    q = p - LEG[3]; u, w = turn(q[:, 2], q[:, 0], .20); f = np.c_[w, q[:, 1], u]; d = ellipsoid(f, (0, -.030, .05), (.110, .085, .165)); n = np.full(len(p), 9.); web = np.full(len(p), 9.); T = []
    for x, z in ((-.150, .235), (-.045, .315), (.065, .305), (.160, .215)): d = melt(d, limb(f, [(x * .35, -.035, .10), (x * .75, -.030, z * .72), (x, -.072, z)], (.050, .044, .036), 5)[0], .020); n = np.minimum(n, ellipsoid(f, (x * 1.04, -.076, z + .030), (.029, .030, .040))); T.append((x, z))
    r = np.hypot(f[:, 0], f[:, 2] + .02); a = np.arctan2(f[:, 0], f[:, 2] + .02); web = np.maximum(np.maximum(np.abs(f[:, 1] + .070 + .02 * np.cos(a * 9)) - .013, r - .275 + .035 * np.cos(a * 9.) * 0), np.abs(a) - .62) * .8; heel = ellipsoid(f, (0, -.055, -.11), (.055, .055, .075)); d = melt(d, heel, .04); return np.maximum(d, -p[:, 1]), np.maximum(n, .003 - p[:, 1]), np.maximum(web, .004 - p[:, 1])
def feet(p):
    m = fold(p); d, n, w = foot(m); return [skin(d, p), gold(n, p, .018), Shape(w, lambda k: ramp(np.clip(.4 + .5 * bumps(p[k], 9), 0, 1), NAVY, SEA, SEA * 1.3), None, WET)]

# ---- the fins it wears as a cloak
ROOT = np.array([.15, 1.86, -.215]); LEAD = curve([(-.02, .02), (.40, .20), (.86, .24), (1.26, .06), (1.54, -.34), (1.60, -.66)], 8); TRAIL = curve([(1.60, -.66), (1.30, -.62), (1.06, -.78), (.80, -1.02), (.52, -1.06), (.26, -.86), (.05, -.50), (-.04, -.16)], 8); RIM = [tuple(t) for t in np.vstack([LEAD, TRAIL[1:]])]
RAYS = [np.array([(0, 0), (a * .45, b * .30 + .06), (a, b)]) for a, b in ((1.34, -.60), (1.04, -.79), (.78, -1.02), (.52, -1.05), (.27, -.86))]
def lay(p):
    """Into the fin: x out along it, y up, w off its bowed face."""
    q = p - ROOT; x, y, z = q.T; w = z + .10 + .34 * np.clip(x, 0, 2)**1.35 * .62 - .10 * np.cos(np.clip(x, 0, 2) * 1.9) + .16 * np.clip(-y, 0, 1.2)**1.4; return x, y, w
def fin(p):
    x, y, w = lay(p); d = poly(x, y, RIM); n = len(p); xy0 = np.c_[x, y, 0 * x]; l3 = np.c_[LEAD, 0 * LEAD[:, 0]]; e, t = chain(np.c_[x, y, w], l3, thick(len(LEAD), .062, .056, .048, .038, .026, .012)); tr, _ = chain(xy0, np.c_[TRAIL, 0 * TRAIL[:, 0]], np.zeros(len(TRAIL))); half = np.interp(tr, [0, .10, .5], [.006, .012, .030]) + .012 * np.exp(-np.maximum(e, 0) / .10); rib = np.full(n, 9.); rt = np.zeros(n)
    for P in RAYS: c = curve(np.c_[P, 0 * P[:, 0]], 7); a, u = chain(xy0, c, np.zeros(len(c))); a = a + .012 * u; f = a < rib; rib = np.where(f, a, rib); rt = np.where(f, u, rt)
    half = half + .016 * (1 - step(.004, .030, rib)); D = np.maximum(d, np.abs(w + .010 * np.sin(x * 5 + y * 4)) - half) * .72; front = w + .010 * np.sin(x * 5 + y * 4) > 0; s, i = spots(p * [1, 1, .4]); line = np.min([np.abs(tr - k - .020 * np.sin(x * 11 + k * 30) - .012 * bumps(p, 7)) for k in (.070, .175, .300, .445)], 0); lit = (1 - step(.0045, .0105, line)) * (e > .03)
    def paint(m):
        c = ramp(np.clip(.62 - tr[m] * 1.0 + .22 * bumps(p[m], 3) + .08 * speck(p[m], 20), 0, 1), DEEP, NAVY, NAVY * 1.25, SEA); under = ramp(np.clip(.95 - tr[m] * 1.5 + .12 * bumps(p[m], 4) - .22 * (1 - step(.0, .035, rib[m])), 0, 1), NAVY * 1.15, (38, 76, 122), (60, 116, 150), AQUA, PALE); c = lerp(c, under, np.maximum(front[m] * 1., 1 - step(.014, .030, tr[m]))); q = s[m] * (~front[m]) * (tr[m] > .05); c = lerp(c, FOAM * .95, q); c = lerp(c, TIDE, lit[m] * np.where(front[m], .55, .95)); return c, np.maximum(.30 * q * (rnd(i[m], 9) > .35), .62 * lit[m] * np.where(front[m], .5, 1)) + .16 * (1 - step(.01, .05, tr[m]))
    E = Shape(e, lambda m: ramp(np.clip(.35 + .5 * bumps(p[m], 5) + .25 * t[m], 0, 1), SLATE, STEEL, PEARL), lambda m: .7 * (1 - step(.0, .10, np.abs(((t[m] * 13) % 1) - .5))), NACRE); return [Shape(D, paint, lambda m: .5 * lit[m] + .25 * step(.1, .6, speck(p[m] * [1, .35, 1], 16)), (0, .36)), E]
def hinge(p):
    """Where a fin grows out: a gold socket."""
    q = p - ROOT - [.02, .0, .045]; r = np.linalg.norm(q * [1, .85, 1.1], axis=1); return [gold(np.maximum(np.abs(r - .115) - .022, -(p - ROOT) @ unit(np.array([-.3, 0, .9])) - .06), p), skin(melt(ellipsoid(p, ROOT + [0, -.02, .02], (.105, .16, .12)), ellipsoid(p, ROOT + [.10, .02, -.05], (.12, .11, .09)), .06), p)]

# ---- the head
HO = np.array([0, 2.43, .33]); EC = np.array([.128, .062, .168]); ein, EM = frame(EC, unit(np.array([.72, .20, .66])), (.0, -.25, 1.))
def skull(m):
    d = melt(ellipsoid(m, (0, .035, -.04), (.178, .165, .225)), slab_(m, (0, -.020, .230), (.105, .064, .185), .060), .10); d = melt(d, ellipsoid(m, (0, .005, .395), (.088, .060, .072)), .05); d = melt(d, ellipsoid(m, (.115, -.055, .040), (.075, .080, .130)), .05); d = melt(d, limb(m, [(.085, .125, .245), (.145, .135, .150), (.170, .120, .00)], (.030, .044, .040), 5)[0], .035); return melt(d, limb(m, [(0, .150, .06), (0, .095, .22), (0, .055, .38)], (.045, .036, .026), 5)[0], .04)
def slab_(m, c, h, r): e = np.abs(m - np.asarray(c)) - (np.asarray(h) - r); return np.linalg.norm(np.maximum(e, 0), axis=1) + np.minimum(e.max(1), 0) - r
def head(p):
    q0 = p - HO; m = fold(q0); x, y, z = q0.T; d = skull(m); lip = -.062 + .020 * np.cos(np.clip(z - .10, 0, .4) * 11) * step(.05, .15, z); d = np.maximum(d, np.where(z > .0, lip - y, -9) * .9); cave = ellipsoid(m, (0, -.085, .20), (.085, .042, .20)); d = -melt(-d, cave, .012); q = ein(m); a, b, c = q.T; le = np.sqrt((a / .068)**2 + (b / .036)**2 + (c / .040)**2); eye = (le - 1) * .036; d = -melt(-d, (le - 1.14) * .036, .010); nos = np.linalg.norm((m - [.046, .030, .452]) * [1.1, 1.4, .8], axis=1) - .015; d = -melt(-d, nos, .008)
    pale = step(-.030, -.075, y + .10 * (z < .1) * (.1 - z)) * step(-.2, .0, z); S = skin(d, p, pale); was = S.col
    def paint(k): c_, g = was(k); c_ = lerp(c_, DEEP * .55, np.maximum(1 - step(0, .008, nos[k]), 1 - step(1.1, 1.32, le[k]))); return c_, g * step(1.2, 1.5, le[k])
    S.col = paint; slit = np.maximum(np.abs(a + .004) - .0085, 0) < 1e-9
    iris = Shape(eye, lambda k: (np.where((slit[k] & (np.abs(b[k]) < .030))[:, None], DEEP * .4, ramp(np.clip(np.hypot(a[k] / .068, b[k] / .036), 0, 1), FOAM, (170, 236, 255), TIDE, SEA)), np.where(slit[k], 0, .95)), None, (0, .06))
    th = np.min([chain(m, [(hx, -.050, hz), (hx, -.050 - L, hz + .006)], np.array([r, r * .55]))[0] for hx, hz, L, r in ((.028, .415, .030, .012), (.060, .390, .052, .016), (.080, .330, .032, .013), (.090, .270, .036, .013), (.094, .210, .028, .012))], 0)
    # the crown: shell over the brow and back, ribs from a hinge above the nose
    v = m - [0, .085, .215]; an = np.arctan2(m[:, 0], .46 - z + .35 * (y - .10)); rib = ribs(an, 17); e = np.clip(np.hypot(m[:, 0], z - .46) / .72, 0, 1); sk = skull(m); cut = .084 + .10 * np.clip(z, 0, .4) - y; over = np.maximum(np.abs(sk - .016) - .016 - .006 * rib, cut); over = np.maximum(over, -.27 - z); C = shell(over * .85, p, e, rib); L = C.ln; C.ln = lambda k: np.maximum(L(k), .5 * (1 - rib[k])); edge = np.maximum(np.hypot(cut + .004, sk - .020) - .0135, -.25 - z); g0 = np.array([0, .150, .185]); w0 = unit(np.array([0, .62, .78])); h = (q0 - g0) @ w0; rr = np.linalg.norm(q0 - g0 - h[:, None] * w0, axis=1); set_ = np.minimum(np.hypot(rr - .044, h - .012) - .0125, np.maximum(rr - .048, np.abs(h) - .014)); gem = (np.sqrt((rr / .038)**2 + ((h - .012) / .028)**2) - 1) * .028
    throat = np.maximum(ellipsoid(m, (0, -.105, .02), (.112, .085, .115)), z - .10); return [S, iris, Shape(throat, np.array([26, 30, 58.]), None, (0, .5)), Shape(th, lambda k: PEARL * (1.04 + .05 * speck(p[k], 30))[:, None], None, (0, .2)), C, gold(np.minimum(edge, set_), p, .016), stone(gem, p)]
JO = np.array([0, -.075, .02]); _a = .20; JM = np.array([[1, 0, 0], [0, np.cos(_a), np.sin(_a)], [0, -np.sin(_a), np.cos(_a)]]).T
def jaw(p):
    q0 = (p - HO - JO) @ JM; m = fold(q0); x, y, z = q0.T; d = melt(slab_(m, (0, -.030, .215), (.088, .034, .180), .032), limb(m, [(.120, .010, -.02), (.086, -.022, .13)], (.040, .036), 4)[0], .05); d = np.maximum(d, y + .006 - .10 * np.clip(.1 - z, 0, 1)); pit = ellipsoid(m, (0, -.002, .20), (.062, .022, .155)); d = -melt(-d, pit, .010); tg = np.maximum(limb(q0, [(0, -.02, .05), (0, .002, .18), (0, .006, .31)], (.034, .038, .024), 5)[0], np.abs(y - .002) - .016); th = np.min([chain(m, [(hx, -.012, hz), (hx, -.012 + L, hz + .004)], np.array([r, r * .55]))[0] for hx, hz, L, r in ((.024, .372, .030, .012), (.056, .345, .034, .013), (.070, .285, .028, .012), (.077, .225, .028, .012))], 0)
    return [skin(d, p, step(.02, -.02, y)), Shape(tg, lambda k: ramp(np.clip(.5 + .5 * bumps(p[k], 12), 0, 1), (54, 74, 130), (96, 116, 176)), None, (0, .2)), Shape(th, lambda k: PEARL * np.ones((len(k), 1)), None, (0, .2))]
def crest(p): q = p - HO; return fan(p, HO + [0, .060, -.020], (-1., 0, 0), (0, .55, .84), (.42, .80, 1.18, 1.56, 1.94, 2.32), (.22, .33, .42, .46, .43, .33), .0145, 0, .17)
def ears(p): m = fold(p); return fan(m, HO + [.140, .020, -.075], (.35, .10, .92), (1, .15, -.36), (-.50, -.10, .30, .70, 1.08), (.24, .36, .42, .40, .28), .0135, .16, .17)
def dorsal(p): return fan(p, TAIL.on(np.array(.93), np.array(0.), -.03)[0], unit(np.array([-.35, .1, .9])), (.80, .55, .05), (-1.25, -.75, -.25, .30, .80, 1.30), (.34, .43, .38, .38, .45, .36), .016, .10, .22)

# ---- the trident
TOP = 2.72; TX = GRIP[[0, 2]]
def trident(p):
    x, y, z = p[:, 0] - TX[0], p[:, 1], p[:, 2] - TX[1]; r = np.hypot(x, z); a = np.arctan2(x, z); tw = np.cos(a * 4 + y * 9); shaft = np.maximum(r - .0275 - .0022 * tw * ((y < 1.18) | (y > 1.76)), np.maximum(.10 - y, y - TOP)); rings = np.min([np.maximum(r - R, np.abs(y - h) - H) for h, R, H in ((1.19, .042, .020), (1.75, .042, .020), (2.44, .046, .024), (.26, .046, .028))], 0) - .006; foot_ = limb(np.c_[x, y, z], [(0, .22, 0), (0, .12, 0), (0, .035, 0)], (.030, .052, .022), 5)[0]; q = np.c_[np.abs(x), y - TOP, z]; hub = np.maximum(ellipsoid(q, (0, -.02, 0), (.092, .105, .058)), -9)
    wrap = np.maximum(r - .034 - .004 * np.abs(np.sin(y * 105 + a)), np.abs(y - 1.47) - .255); side, s = limb(q, [(.02, -.02, 0), (.150, .000, 0), (.225, .110, 0), (.205, .270, 0), (.178, .430, 0)], (.034, .040, .038, .033, .015), 7); mid, t = limb(q, [(0, .02, 0), (0, .25, 0), (0, .44, 0), (0, .60, 0)], (.036, .042, .038, .014), 6); side = np.maximum(side, np.abs(z) - .030); mid = np.maximum(mid, np.abs(z) - .032); barb = limb(q, [(.03, .40, 0), (.075, .335, 0)], (.022, .012), 3)[0]; e = np.where(mid < side, t, s); ice = step(.52, .80, e + .06 * bumps(p, 14)); prongs = np.minimum(np.minimum(mid, side), barb)
    def tip(m): c = beaten(p[m], GOLD, .024, .16, .16); return lerp(c, ramp(np.clip(e[m] * 1.4 - .5 + .2 * bumps(p[m], 16), 0, 1), TIDE, FOAM, (246, 253, 255)), ice[m]), .85 * ice[m]
    g = ellipsoid(np.c_[x, y - TOP, np.abs(z)], (0, -.01, .050), (.040, .046, .024))
    return [gold(np.minimum(np.minimum(shaft, rings), np.minimum(foot_, hub)), p, .028), Shape(prongs, tip, lambda m: dents(p[m], .024) * .3 * (1 - ice[m]), (.45, .28)), Shape(wrap, lambda m: ramp(np.clip(.5 + .4 * np.sin(y[m] * 105 + a[m]) + .2 * speck(p[m], 40), 0, 1), (30, 34, 62), (74, 88, 128), (120, 138, 170)), lambda m: .6 * (np.sin(y[m] * 105 + a[m]) < -.5), (0, .8)), stone(g, p)]
def frost(p):
    """The cold light at the points: tongues of it, standing still like ice."""
    q = np.c_[p[:, 0] - TX[0], p[:, 1] - TOP, p[:, 2] - TX[1]]; m = np.c_[np.abs(q[:, 0]), q[:, 1:]]; d = np.min([limb(q, P, R, 5)[0] for P, R in (([(0, .54, 0), (.012, .68, .01), (-.016, .80, 0), (.006, .92, 0)], (.036, .046, .030, .012)), ([(.01, .56, .01), (.050, .66, .015), (.044, .76, .0)], (.026, .026, .011)), ([(-.01, .56, -.01), (-.050, .64, -.015), (-.052, .73, .0)], (.026, .025, .011)))], 0); d = np.minimum(d, limb(m, [(.186, .38, 0), (.176, .48, .006), (.190, .56, 0)], (.022, .024, .010), 5)[0]); t = np.clip((q[:, 1] - .45) / .45, 0, 1); return [Shape(d, lambda k: (ramp(np.clip(t[k] + .25 * bumps(p[k], 13), 0, 1), TIDE, (178, 236, 255), (240, 252, 255)), .95), None, (0, .12))]

BONES = Bones(dict(neck=(None, (0, 2.02, .06), .40), head=('neck', (0, 2.26, .20), .5), jaw=('head', tuple(HO + JO), .5), leg_fl=(None, tuple(SH), .5), leg_fr=(None, tuple(SH * [-1, 1, 1]), .22), leg_bl=(None, tuple(HIP), .3), leg_br=(None, tuple(HIP * [-1, 1, 1]), .3), wing_l=(None, tuple(ROOT), .30), wing_r=(None, tuple(ROOT * [-1, 1, 1]), .30), tail=(None, (0, .98, -.34), .30), tail_tip=('tail', (.08, .28, -1.08), .4)))
def parts():
    L = lambda p: dict(leg_bl=(p[:, 0] > 0) * 1., leg_br=(p[:, 0] < 0) * 1.); P = [forge('body', body, (-1., 0, -2.), (1.05, 2.35, .6), .0105, 34000, bend, detail=1., wear=(0, .10)), forge('breast', breast, (-.5, 1.4, 0), (.5, 2.1, .55), .0074, 9000, 'body', detail=1.3, wear=(.2, .2)), forge('back', back, (-.5, 1.45, -.5), (.5, 2.1, 0), .0080, 5000, 'body', detail=1.1, wear=(.2, .2)), forge('belt', belt, (-.42, .95, -.4), (.42, 1.25, .4), .0074, 5000, 'body', detail=1.1, wear=(.2, .2)),
        forge('cuff_l', cuff(AL, .30, .86, .128, .106), (.4, 1., -.4), (1.1, 1.7, .5), .0076, 6000, 'leg_fl', detail=1.1, wear=(.2, .2)), forge('cuff_r', cuff(AR, .30, .86, .128, .106), (-1.2, 1.2, -.4), (-.4, 1.8, .7), .0076, 6000, 'leg_fr', detail=1.1, wear=(.2, .2)), forge('hand', hands, (.5, .75, .1), (1., 1.3, .6), .0070, 4500, 'leg_fl', detail=1.1, wear=(0, .15)), forge('fist', fist, tuple(GRIP - .3), tuple(GRIP + .25), .0070, 5000, 'leg_fr', detail=1.1, wear=(0, .15)),
        forge('knees', knee, (-.55, .35, .0), (.55, .95, .55), .0074, 6000, L, detail=1.1, wear=(.2, .2)), forge('feet', feet, (-.7, 0, -.2), (.7, .3, .5), .0078, 9000, L, detail=1., wear=(0, .15)), forge('head', head, (-.35, 2.1, -.1), (.35, 2.8, .9), .0066, 17000, 'head', soft=.005, detail=1.45, wear=(.1, .12)), forge('jaw', jaw, (-.2, 2.2, .2), (.2, 2.45, .8), .0064, 5000, 'jaw', soft=.004, detail=1.2, wear=(0, .10)), forge('crest', crest, (-.05, 2.4, -.3), (.05, 3.1, .7), .0074, 5500, 'head', detail=1.1), forge('ears', ears, (-.8, 2.2, -.3), (.8, 3., .6), .0074, 8000, 'head', detail=1.1),
        forge('fluke', dorsal, (.3, 0, -2.3), (1.3, 1.2, -1.2), .0080, 6500, 'tail_tip', detail=1.05), forge('trident', trident, (TX[0] - .35, 0, TX[1] - .2), (TX[0] + .35, 3.4, TX[1] + .2), .0072, 13000, 'leg_fr', detail=1.2, wear=(.3, .3)), forge('frost', frost, (TX[0] - .3, 3., TX[1] - .15), (TX[0] + .3, 3.75, TX[1] + .15), .0072, 2500, 'leg_fr', detail=.8)]
    f = forge('fin_l', fin, (0, .5, -1.6), (2., 2.3, 0), .0098, 13000, 'wing_l', soft=.006, detail=1.15); h = forge('hinge_l', hinge, (0, 1.6, -.5), (.4, 2.1, 0), .0080, 2500, 'body', detail=1.); s = forge('pauldron_l', pauldron, (.2, 1.5, -.5), (1.1, 2.3, .5), .0074, 7000, lambda p: dict(leg_fl=np.full(len(p), .5)), detail=1.25, wear=(.2, .2)); return P + [f, mirrored(f, 'fin_r', 'wing_r'), h, mirrored(h, 'hinge_r', 'body'), s, mirrored(s, 'pauldron_r', lambda p: dict(leg_fr=np.full(len(p), .5)))]
if __name__ == '__main__': run(parts, BONES, (), 2.6, faces=165000)
