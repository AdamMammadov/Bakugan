"""
Embral, the ember dragon: crouched to spring on two bent legs, red pebbled hide over hard muscle, brass-yellow plates down
its front from chin to tail. Where the hide has burnt it has grown a crust of black lava, still glowing in its cracks: over
brow, chest, shoulders, wrists and shins. Fire stands up between its horns and runs down its nape; its tail ends in it.
"""
from creature import *

RED, WINE, EMBER = np.array([166, 38, 26.]), np.array([104, 22, 24.]), np.array([192, 62, 34.])
BRASS, STRAW, BLK, ASH = np.array([216, 150, 48.]), np.array([240, 196, 104.]), np.array([36, 32, 34.]), np.array([96, 88, 86.])
PLUM, HOT, SUN, BONE = np.array([104, 18, 56.]), np.array([255, 118, 24.]), np.array([255, 206, 84.]), np.array([196, 178, 150.])

# ---- skins
SCALE, FINE, LAVA = grain(.046, 5), grain(.031, 6), grain(.185, 7)
def hide_(d, p, g=SCALE, low=None, dull=None):
    """Pebbled scales, every one its own red, dark skin between; `low` (0..1) turns the red to wine."""
    h, i = g.at(p); e = step(0, g.size * .22, h); dome = np.clip(h / (g.size * .42), 0, 1)
    def paint(m):
        r = rnd(i[m]); c = ramp(np.clip(.24 + .30 * r + .26 * bumps(p[m], 3.3) + .20 * dome[m], 0, 1), WINE, RED * .92, RED * 1.08, EMBER); c = lerp(c, WINE * (.8 + .5 * r)[:, None], 0 * r if low is None else .8 * low[m]); c = lerp(c, BLK * 1.25, .60 * (rnd(i[m], 6) > .965)); return c * (.60 + .40 * e[m] + .08 * dome[m])[:, None]
    return Shape(d - .0036 * dome, paint, lambda m: .62 * (1 - e[m]), (0, .48))
def crust(d, p, k=1., heat=1.):
    """Black lava over the hide: broken slabs, each at its own height, fire in the cracks, ash on what stands out."""
    q = p / k; h, i = LAVA.at(q); h = h * k; e = step(.002, .024 * k, h); up = rnd(i, 2); d = d - .020 * k * e * (.35 + .65 * up) - .004 * bumps(p, 17) * e; w = .0034 + .0050 * np.clip(bumps(p, 3.7) + .2, 0, 1); hot = (1 - step(w * .5, w * 1.35, h)) * step(-.38, .16, bumps(p + 2.7, 3.1) + .25 * bumps(p, 9)) * heat
    def paint(m):
        c = ramp(np.clip(.30 + .30 * up[m] + .30 * bumps(p[m], 13) + .25 * speck(p[m], 36), 0, 1), BLK * .62, BLK, BLK * 1.35, ASH); c = lerp(c, (120, 40, 16), .55 * (1 - step(0, .020 * k, h[m])) * step(.1, .6, hot[m] + .3)); return lerp(c, ramp(1 - step(0, w[m] * .8, h[m]), (236, 84, 16), HOT, (255, 176, 58)), hot[m]), .95 * hot[m]
    return Shape(d, paint, lambda m: np.maximum(.45 * (1 - e[m]) * (1 - hot[m]), .28 * step(.0, .7, speck(p[m], 26))), (.05, .58))
def horny(d, p, u, v, dark=BLK, tip=BONE, n=1.7):
    """Horn: grown in rings, paler and smoother towards its end."""
    w = np.abs((v * n) % 1 - .5) * 2; g = (1 - step(0, .30, w)) * step(.72, .40, u); f = speck(p * [1, 1, 1], 24)
    return Shape(d - .006 * step(.1, .7, w) * step(.72, .40, u), lambda m: ramp(np.clip(u[m] * 1.05 - .12 + .10 * f[m] + .06 * bumps(p[m], 12), 0, 1), dark * .9, dark * 1.3, (104, 82, 66), tip) * (1 - .45 * g[m])[:, None], lambda m: np.maximum(.75 * g[m], .22 * step(0, .8, f[m])), (0, .40))
def talon(d, p): return Shape(d, lambda m: ramp(np.clip(.45 + .35 * bumps(p[m], 14) + .2 * speck(p[m], 40), 0, 1), (120, 100, 82), BONE, (222, 208, 184)), lambda m: .25 * step(0, .8, speck(p[m], 40)), (0, .34))
def fire(L, p):
    """Tongues of flame, standing: pale at the root, orange, red at the end."""
    d, t, i = L.at(p); f = np.clip(t + .22 * (rnd(i) - .5) + .10 * bumps(p, 15), 0, 1); return Shape(d, lambda m: (ramp(f[m], (255, 236, 168), SUN, (255, 160, 44), HOT, (226, 58, 18), (150, 24, 14)), np.interp(f[m], [0, .5, .8, 1], [.95, .92, .75, .45])), lambda m: .3 * step(.1, .8, speck(p[m] * [1, .4, 1], 20)), (0, .55))

# ---- the body, hung on one long line from the nape to the tail
SPINE = [(0, 2.36, .500), (0, 2.17, .350), (0, 1.93, .270), (0, 1.62, .100), (0, 1.30, -.030), (0, 1.05, -.270), (.00, .76, -.720), (.10, .47, -1.120), (.40, .26, -1.430), (.84, .20, -1.460), (1.18, .29, -1.200), (1.30, .46, -.860)]
BACK = [(0, .45, -1), (0, .3, -1), (0, .5, -1), (0, .3, -1), (0, .3, -1), (0, .8, -.8), (0, 1, -.6), (0, 1, -.4), (0, 1, 0), (0, 1, 0), (0, 1, 0), (0, 1, -.4)]
SP = Tube(SPINE, (.135, .150, .190, .285, .235, .220, .178, .140, .108, .082, .062, .044), BACK, 12); TU = 5.4 / 11   # (the tail leaves the body here)
SH, HIP = np.array([.395, 1.665, .130]), np.array([.225, 1.060, -.140])
AL, AR = [SH, (.690, 1.330, -.050), (.690, 1.120, .340)], [SH * [-1, 1, 1], (-.760, 1.440, -.020), (-.800, 1.520, .400)]
LEG = [HIP, (.400, .755, .240), (.430, .345, -.155), (.440, .110, .060)]
def torso(p): m = fold(p); d = melt(SP.at(p)[0], ellipsoid(p, (0, 1.61, .12), (.365, .325, .315)), .12); d = melt(d, ellipsoid(m, (.165, 1.68, .270), (.190, .165, .135)), .06); d = melt(d, ellipsoid(p, (0, 1.05, -.17), (.275, .225, .285)), .12); return melt(d, limb(m, [(.12, 1.84, .06), (.28, 1.78, .06), SH], (.12, .135, .150), 4)[0], .08)
def arm(p, J): J = [np.asarray(j, float) for j in J]; d = limb(p, J, (.155, .108, .082), 7)[0]; d = melt(d, ellipsoid(p, J[0] * .62 + J[1] * .38 + [0, .02, .03], (.135, .165, .140)), .05); return melt(d, ellipsoid(p, J[1] * .70 + J[2] * .30, (.115, .115, .125)), .05)
def leg(p):
    d = chain(p, curve(LEG[:3], 7), thick(15, .195, .150, .078))[0]; d = melt(d, ellipsoid(p, (.300, .945, .030), (.165, .215, .215)), .08); d = melt(d, ellipsoid(p, (.420, .610, .080), (.110, .160, .125)), .06); return melt(d, limb(p, LEG[2:], (.080, .084), 3)[0], .04)
def arms(p): return np.where(p[:, 0] > 0, arm(p, AL), arm(p, AR))
def flesh(p): return melt(melt(torso(p), leg(fold(p)), .07), arms(p), .05)
def body(p):
    m = fold(p); d = flesh(p); tl, u, a, v = SP.at(p); away = np.pi - np.abs(a); wide = np.interp(u, [0, .2, .30, .42, .60, 1.], [.95, .80, .72, .80, .95, 1.0]); near = step(.09, .03, d - tl + .05) * (d < .1); q = (v * 2.15) % 1; b = step(wide + .10, wide - .10, away + .05 * np.cos(q * 2 * np.pi)) * (d > tl - .10) * (leg(m) > .05) * step(.985, .94, u); lipd = step(0, .12, q); hidev = hide_(d - .020 * b * (1 - .75 * q) * lipd, p, SCALE, step(.5, 1.4, -bumps(p, 1.9) + .0 * u)); was, rel = hidev.col, hidev.ln
    def paint(k): c = was(k); r = rnd(np.floor(v[k] * 2.15), 3); s = ramp(np.clip(.25 + .4 * r + .35 * (1 - q[k]) + .18 * bumps(p[k], 7) + .08 * speck(p[k], 30), 0, 1), BRASS * .72, BRASS, STRAW * .94, STRAW); s = s * (1 - .55 * (1 - step(0, .13, q[k])))[:, None]; return lerp(c, s, step(.35, .60, b[k]))
    return [Shape(hidev.d, paint, lambda k: np.where(b[k] > .47, np.maximum(.9 * (1 - step(0, .12, q[k])), .10 * step(.2, .9, speck(p[k], 34))), rel(k)), (0, .46))]
def bend(p):
    x, y, z = p.T; m = fold(p); a = step(.02, -.05, arms(p) - np.minimum(torso(p), leg(m))) * step(.30, .44, np.abs(x)); lo = step(1.06, .84, y) * step(.03, .13, np.abs(x)) * (leg(m) < SP.at(p)[0]) * (1 - a); u = SP.at(p)[1]; t = step(TU - .01, TU + .09, u) * (1 - a) * (1 - lo); tip = step(.68, .82, u) * t; nk = step(.235, .13, u) * (1 - a) * (y > 1.6); return dict(leg_fl=a * (x > 0), leg_fr=a * (x < 0), leg_bl=lo * (x > 0), leg_br=lo * (x < 0), tail=t - tip, tail_tip=tip, neck=nk)

# ---- lava crust
def breast(p):
    """Over the chest and down between the shoulders behind, its edge broken where slabs have fallen off."""
    m = fold(p); x, y, z = m.T; t = torso(p); rag = .045 * bumps(p, 6.5) + .02 * bumps(p, 15); g = LAVA.at(p)[1]; rag = rag + .030 * (rnd(g, 8) - .5); low = 1.455 - .10 * np.clip(1 - x / .16, 0, 1) + .10 * x - y + rag; back = 1.50 + .25 * x - y + rag; cut = np.where(z > .10, low, back); cut = np.maximum(cut, y - np.interp(x, [0, .12, .22, .5], [1.80, 1.82, 1.90, 1.96]) - rag * .5); return [crust(np.maximum(np.maximum(t - .032, -t - .02), cut * .8), p)]
def prongs(p, c, ax, up, R, n, L, lean=.35, spread=1.2, r=.032):
    """Blunt broken slabs standing round a cuff."""
    ax, up = unit(np.asarray(ax, float)), np.asarray(up, float); up = unit(up - (up @ ax) * ax); sd = np.cross(ax, up); d = 9.
    for i, a in enumerate(np.linspace(-spread, spread, n)): o = up * np.cos(a) + sd * np.sin(a); l = L * (1 - .30 * abs(a) / max(spread, 1e-3)); d = np.minimum(d, limb(p, [c + o * R * .85, c + o * (R + l * .45) + ax * l * lean * .5, c + o * (R + l * .80) + ax * l * (lean + .55)], (r * 1.35, r * 1.1, r * .55), 5)[0])
    return d
def pads(p):
    """Shoulders: one big slab over another."""
    c = SH + [.075, .040, .0]; n = unit(np.array([.80, .60, .05])); q = p - c; h = q @ n; d = np.maximum(np.abs(ellipsoid(p, c - n * .02, (.205, .190, .215))) - .020, -.010 - h + .035 * bumps(p, 7)); d2 = np.maximum(np.abs(ellipsoid(p, c + n * .030 + [-.02, .03, 0], (.150, .140, .160))) - .018, .055 - h + .03 * bumps(p, 9)); s = prongs(p, c + n * .10, unit(np.array([.35, .65, -.65])), (.6, .8, 0), .10, 3, .15, .4, .8, .036); return [crust(np.minimum(np.minimum(d, d2), s), p, .85)]
def cuff(J, s=(.34, .92), R=(.128, .112), up=(0, 0, -1), n=3, L=.15, r=.030):
    A, B = (np.asarray(j, float) for j in J); ax = unit(B - A); ln = np.linalg.norm(B - A)
    def f(p): t = (p - A) @ ax / ln; w = np.linalg.norm(p - A - (t * ln)[:, None] * ax, axis=1); mid = (s[0] + s[1]) / 2; d = np.maximum(np.abs(w - np.interp(t, s, R)) - .024, np.abs(t - mid) * ln - (s[1] - s[0]) * ln / 2 + .018 * bumps(p, 10)); return [crust(np.minimum(d, prongs(p, A + (B - A) * (s[0] + .10), -ax, up, np.mean(R), n, L, .55, 1.0, r)), p, .75)]
    return f
def greaves(p):
    m = fold(p); K, H = np.asarray(LEG[1], float), np.asarray(LEG[2], float); ax = unit(H - K); t = (m - K) @ ax; f = leg(m); fr = (m - K) @ unit(np.array([.12, .45, .9]) - ax * (ax @ np.array([.12, .45, .9]))); d = np.maximum(np.abs(f - .022) - .024, np.maximum(np.abs(t - .150) - .215, .012 - fr) + .02 * bumps(p, 9)); d = np.minimum(d, prongs(m, K + ax * .03, (0, 1, .15), (.15, .1, 1), .125, 3, .16, .9, .85, .034)); a = np.asarray(LEG[2]) * .45 + np.asarray(LEG[3]) * .55; w = np.linalg.norm((m - a) * [1, 0, 1], axis=1); ring = np.maximum(np.abs(w - .106) - .022, np.abs(m[:, 1] - a[1]) - .062 + .016 * bumps(p, 12)); return [crust(np.minimum(d, ring), p, .75)]

# ---- hands and feet
def claw(p, P, r, tip):
    """One finger: flesh along P, a blunt talon over its end."""
    d = limb(p, P, r, 6)[0]; e = unit(np.asarray(P[-1], float) - P[-2]); q = np.asarray(P[-1], float); n = limb(p, [q - e * .012, q + e * tip * .55 + np.array([0, -.10 * tip, 0]), q + e * tip * .95 + np.array([0, -.38 * tip, 0])], (r[-1] * 1.02, r[-1] * .88, r[-1] * .62), 5)[0]; return d, n
def hand(c, ax, up, wide, s):
    c, up = np.asarray(c, float), np.asarray(up, float); into, M = frame(c, ax, np.cross(up, np.asarray(ax, float)))
    def f(p):
        q = into(p) * [s, 1, 1]; d = ellipsoid(q, (0, 0, .045), (.098, .058, .100)); n = 9.
        for x, L, k in ((-.072, .150, -1), (0, .172, 0), (.072, .150, 1)): a, b = claw(q, [(x, .008, .095), (x * wide, .040, .095 + L * .5), (x * wide * 1.15, .012, .095 + L)], (.044, .042, .035), .098); d = melt(d, a, .014); n = np.minimum(n, b)
        a, b = claw(q, [(.080, -.010, .010), (.140, -.035, .060), (.148, -.062, .122)], (.044, .040, .033), .080); d = melt(d, a, .016); n = np.minimum(n, b); return [hide_(d, p, FINE), talon(n, p)]
    return f
def feet(p):
    m = fold(p); q = m - LEG[3]; u, w = turn(q[:, 2], q[:, 0], .24); f = np.c_[w, q[:, 1], u]; d = ellipsoid(f, (0, -.020, .060), (.118, .088, .150)); n = 9.
    for x, z in ((-.128, .215), (0, .275), (.128, .215)): a, b = claw(f, [(x * .45, -.010, .115), (x * .85, -.002, z * .82), (x, -.050, z)], (.060, .054, .045), .115); d = melt(d, a, .018); n = np.minimum(n, b)
    a, b = claw(f, [(0, -.020, -.02), (0, -.028, -.110), (0, -.052, -.155)], (.055, .046, .038), .075); d = melt(d, a, .02); n = np.minimum(n, b); return [hide_(np.maximum(d, .001 - p[:, 1]), p, FINE), talon(np.maximum(n, .001 - p[:, 1]), p)]

# ---- the ridge down its back
RT = np.linspace(.085, .885, 21); RC, RN, RA = SP.on(RT, 0 * RT, -.012); RH = np.interp(RT, [.08, .20, .36, .55, .75, .89], [.085, .120, .150, .125, .090, .060])
def ridge(p):
    d = np.full(len(p), 9.); g = np.full(len(p), 9.)
    for c, n, a, h in zip(RC, RN, RA, RH):
        s = np.cross(n, a); q = p - c; x, y, z = q @ s, q @ n, q @ a; y1 = y - h * .30; e = np.sqrt((x / (h * .24))**2 + ((z - y * .55) / (h * .62))**2 + (y1 / (h * .95))**2); e = (e - 1) * h * .24; g = np.where(e < d, y / h, g); d = np.minimum(d, e)
    k = step(.16, .0, g); return [Shape(d, lambda m: (lerp(ramp(np.clip(.3 + .4 * bumps(p[m], 12) + .3 * speck(p[m], 30), 0, 1), BLK * .7, BLK * 1.1, ASH * .9), HOT, .45 * k[m]), .35 * k[m]), lambda m: .35 * step(0, .7, speck(p[m] * [1, .4, 1], 24)), (0, .48))]

# ---- the head
HO = np.array([0, 2.395, .640]); _h = .16; HM = np.array([[1, 0, 0], [0, np.cos(_h), -np.sin(_h)], [0, np.sin(_h), np.cos(_h)]])   # nose a little down
def into_head(p): return (p - HO) @ HM
def out_head(q): return HO + np.asarray(q, float) @ HM.T
EC = np.array([.118, .058, .128]); ein, EM = frame(EC, unit(np.array([.78, .14, .60])), (0, -.18, 1.))
def slab_(m, c, h, r): e = np.abs(m - np.asarray(c)) - (np.asarray(h) - r); return np.linalg.norm(np.maximum(e, 0), axis=1) + np.minimum(e.max(1), 0) - r
def skull(m):
    z = m[:, 2]; k = np.interp(z, [.0, .15, .45], [1.0, .92, .74]); s = m / np.c_[k, .5 + .5 * k, 0 * k + 1]; d = melt(ellipsoid(m, (0, .025, -.055), (.165, .165, .205)), slab_(s, (0, .000, .250), (.112, .070, .215), .055) * .85, .09); d = melt(d, ellipsoid(m, (0, .032, .425), (.070, .058, .075)), .04); d = melt(d, ellipsoid(m, (.112, -.045, .015), (.070, .105, .135)), .05); d = melt(d, limb(m, [(.058, .098, .275), (.118, .132, .165), (.165, .150, .030), (.195, .165, -.10)], (.026, .042, .046, .030), 6)[0], .030); d = melt(d, limb(m, [(.045, .066, .405), (.062, .066, .32), (.070, .060, .24)], (.026, .024, .018), 5)[0], .02); return melt(d, ellipsoid(m, (0, -.050, .445), (.045, .045, .035)), .03)
def head(p):
    q0 = into_head(p); m = fold(q0); x, y, z = q0.T; sk = skull(m); lip = -.066 + .024 * np.cos(np.clip(z - .06, 0, .4) * 13) * step(.02, .12, z) - .018 * step(.38, .44, z); d = np.maximum(sk, np.where(z > -.02, lip - y, -9) * .9); d = -melt(-d, ellipsoid(m, (0, -.090, .19), (.078, .046, .20)), .012); q = ein(m); a, b, c = q.T; le = np.sqrt((a / .056)**2 + (b / .031)**2 + (c / .036)**2); eye = (le - 1) * .031; d = -melt(-d, (le - 1.16) * .031, .008); nos = np.linalg.norm((m - [.048, .058, .452]) * [1.2, 1.3, .75], axis=1) - .016; d = -melt(-d, nos, .008); S = hide_(d, p, FINE, step(.0, .12, .02 - y) * .5); was = S.col
    def paint(k): c_ = was(k); return lerp(c_, WINE * .35, np.maximum(1 - step(0, .010, nos[k]), 1 - step(1.1, 1.4, le[k])))
    S.col = paint; slit = np.abs(a + .002) < .0075 * np.sqrt(np.clip(1 - (b / .029)**2, 0, 1)); iris = Shape(eye, lambda k: (np.where(slit[k][:, None], (24, 8, 6), ramp(np.clip(np.hypot(a[k] / .056, b[k] / .031) + .08 * speck(p[k], 60), 0, 1), (255, 240, 176), SUN, HOT, (190, 40, 12))), np.where(slit[k], 0, .95)), None, (0, .06))
    th = np.min([chain(m, [(hx, -.048, hz), (hx, -.054 - L, hz + .006)], np.array([r, r * .50]))[0] for hx, hz, L, r in ((.026, .440, .030, .013), (.056, .400, .058, .018), (.070, .345, .028, .013), (.078, .290, .040, .015), (.086, .232, .030, .013), (.092, .176, .026, .012))], 0); throat = np.maximum(ellipsoid(m, (0, -.100, .0), (.100, .080, .110)), z - .09)
    rag = .020 * bumps(p, 13); top = np.maximum(np.maximum(sk - .020, -sk - .02), np.maximum(.094 + .10 * np.clip(z, 0, .3) - y, np.maximum(z - .235, -.205 - z)) + rag); nose_ = np.maximum(np.maximum(sk - .014, -sk - .02), np.maximum(np.abs(z - .355) - .060, .060 - y + .2 * m[:, 0]) + rag * .7)
    return [S, iris, talon(th, p), Shape(throat, np.array([70, 14, 18.]), None, (0, .5)), crust(np.minimum(top, nose_), p, .55)]
JO = np.array([0, -.085, -.005]); _a = .30; JM = np.array([[1, 0, 0], [0, np.cos(_a), np.sin(_a)], [0, -np.sin(_a), np.cos(_a)]]).T
def jaw(p):
    q0 = (into_head(p) - JO) @ JM; m = fold(q0); x, y, z = q0.T; k = np.interp(z, [.0, .15, .45], [1.0, .92, .72]); d = melt(slab_(m / np.c_[k, 0 * k + 1, 0 * k + 1], (0, -.034, .235), (.094, .036, .205), .034) * .85, limb(m, [(.118, .020, -.02), (.090, -.022, .13)], (.046, .040), 4)[0], .05); d = melt(d, limb(m, [(.0, -.060, .40), (0, -.092, .425)], (.034, .020), 3)[0], .03); d = np.maximum(d, y + .004 - .12 * np.clip(.1 - z, 0, 1)); d = -melt(-d, ellipsoid(m, (0, -.002, .22), (.060, .022, .175)), .010); S = hide_(d, p, FINE); was = S.col; und = step(-.030, -.050, y); S.col = lambda i: lerp(was(i), ramp(np.clip(.5 + .3 * bumps(p[i], 8), 0, 1), BRASS * .8, BRASS, STRAW), .85 * und[i])
    tg = np.maximum(limb(q0, [(0, -.02, .04), (0, .004, .18), (0, .012, .32), (0, .030, .39)], (.034, .040, .028, .014), 6)[0], np.abs(y - .002 - .06 * np.clip(z - .25, 0, 1)) - .016); th = np.min([chain(m, [(hx, -.012, hz), (hx, -.006 + L, hz + .004)], np.array([r, r * .5]))[0] for hx, hz, L, r in ((.022, .415, .032, .013), (.052, .378, .044, .015), (.062, .315, .028, .012), (.070, .255, .032, .013), (.078, .195, .026, .012))], 0); return [S, Shape(tg, lambda i: ramp(np.clip(.5 + .5 * bumps(p[i], 12), 0, 1), (150, 36, 40), (204, 78, 66)), None, (0, .24)), talon(th, p)]
def tubes(L): return [(Tube([out_head(q) for q in pts], r, [(0, 1, .2)] * len(pts), 10)) for pts, r in L]
HORNS = tubes([([(.105, .135, -.050), (.190, .235, -.190), (.262, .270, -.400), (.285, .245, -.620), (.262, .285, -.810)], (.066, .062, .050, .037, .026)), ([(.150, .020, -.090), (.240, .010, -.230), (.300, .035, -.400), (.310, .080, -.530)], (.044, .040, .030, .020)), ([(.118, -.110, .000), (.180, -.170, -.090), (.215, -.180, -.200)], (.036, .030, .019))])
def horns(p):
    m = fold(p); R = [t.at(m) for t in HORNS]; d = np.array([r[0] for r in R]); i = d.argmin(0); k = np.arange(len(p)); return [horny(d.min(0), p, np.array([r[1] for r in R])[i, k], np.array([r[3] for r in R])[i, k])]
def crownfire():
    r = np.random.default_rng(3); n = 58; x = r.uniform(-1, 1, n) * .085; z = r.uniform(-.17, .10, n); y = .155 - 1.6 * x * x - .10 * np.abs(z); R = out_head(np.c_[x, y - .02, z]); W = np.c_[x * 3.2, .95 + 0 * x, -.62 - .9 * (z < -.05) * .5] @ HM.T; L = r.uniform(.22, .42, n) * (1 + .45 * (np.abs(x) < .04)); T = r.uniform(.02, .20, 40); a = r.uniform(-.38, .38, 40); C, N_, A = SP.on(T, a, -.03); R = np.concatenate([R, C]); W = np.concatenate([W, N_ * .75 + A * .65 + [0, .55, 0]]); L = np.concatenate([L, r.uniform(.17, .32, 40) * np.interp(T, [0, .2], [1.15, .65])]); return Locks(R, W, L, L * r.uniform(.080, .110, len(L)), .55, None, 6)
def tailfire():
    r = np.random.default_rng(8); n = 84; T = r.uniform(.885, 1.0, n); a = r.uniform(-np.pi, np.pi, n); C, N_, A = SP.on(T, a, -.03); L = r.uniform(.24, .50, n) * np.interp(T, [.88, 1.], [.62, 1.12]); W = N_ * .55 + A * .75 + np.array([0, .75, 0]); return Locks(C, W, L, L * r.uniform(.085, .120, n), .55, None, 9)
CF, TF = crownfire(), tailfire()

# ---- wings: an arm and four long fingers, drawn flat and then bent
ROOT = np.array([.150, 1.765, -.130]); WR = (.72, 1.00); TIPS = [(1.86, 1.12), (1.90, .36), (1.52, -.20), (.98, -.44)]
def arc(a, b, k, n=9): a, b = np.asarray(a, float), np.asarray(b, float); t = np.linspace(0, 1, n)[:, None]; e = b - a; return a + e * t + np.array([-e[1], e[0]]) * k * np.sin(np.pi * t)
FING = [arc(WR, TIPS[0], .10), arc(WR, TIPS[1], .10), arc(WR, TIPS[2], .06), arc(WR, TIPS[3], .02)]; ARM = curve([(0, 0), (.24, .20), (.40, .50), (.56, .80), WR], 5)
EDGE = np.vstack([ARM, FING[0][1:], arc(TIPS[0], TIPS[1], -.17)[1:], arc(TIPS[1], TIPS[2], -.16)[1:], arc(TIPS[2], TIPS[3], -.16)[1:], arc(TIPS[3], (.02, -.50), -.17)[1:]]); EDGE = [tuple(q) for q in EDGE]; VEIN = grain(.30, 21)
def lay(p):
    q = p - ROOT; x, y, z = q.T; return x, y, z + .10 + .44 * np.clip(x, 0, 2.2)**1.25 - .20 * np.sin(np.clip(x, 0, 2.2) * 1.55) + .10 * np.clip(y, -1, 2) - .05
def wing(p):
    x, y, w = lay(p); xy = np.c_[x, y, 0 * x]; n = len(p); d2 = poly(x, y, EDGE); rib = np.full(n, 9.); rt = np.zeros(n); who = np.zeros(n, int)
    for j, F in enumerate(FING + [arc(TIPS[3], (.02, -.50), -.17) * 0 + arc((0, 0), (.02, -.50), 0)]): a, u = chain(xy, np.c_[F, 0 * F[:, 0]], np.zeros(len(F))); f = a < rib; rib = np.where(f, a, rib); rt = np.where(f, u, rt); who = np.where(f, j, who)
    w = w + .16 * np.minimum(rib, .30) - .20 * np.minimum(rib, .30)**2 ; edge = np.clip(-d2, 0, .3); r = np.hypot(x - WR[0], y - WR[1]); t = np.arctan2(y - WR[1], x - WR[0]); half = np.interp(edge, [0, .04, .2], [.007, .010, .014]) + .010 * (1 - step(.0, .06, rib)); mem = np.maximum(d2, np.abs(w) - half) * .72
    h = np.min([np.abs(t - a - .045 * np.sin(r * 8 + 5 * a) - .030 * np.sin(r * 21 + 9 * a + s) - s * .125 * step(b, 1.15, r)) * r for a in (-.20, -.74, -1.19, -1.70) for s, b in ((-1, .30), (1, .42), (.35, .62))], 0); vw = np.interp(r, [.1, .5, 1.2], [.0072, .0050, .0022]); hot = (1 - step(vw * .5, vw * 1.4, h)) * step(1.12, .55, r + .12 * bumps(p, 5)) * step(.015, .06, edge) * (r > .10); fold_ = np.abs(((t * 11 + .5 * bumps(p, 3)) % 1) - .5) * 2
    def paint(m): c = ramp(np.clip(.30 + .30 * bumps(p[m], 3.1) + .28 * (1 - step(0, .16, edge[m])) + .10 * speck(p[m], 22) + .14 * fold_[m], 0, 1), PLUM * .50, PLUM * .85, PLUM * 1.12, (158, 30, 52)); c = lerp(c, HOT, .22 * (1 - step(0, .035, h[m])) * step(.1, .8, hot[m] + .25)); return lerp(c, (255, 164, 52), .92 * hot[m]), .8 * hot[m]
    out = [Shape(mem, paint, lambda m: .32 * (1 - step(0, .30, fold_[m])) + .15 * step(0, .8, speck(p[m], 18)), (0, .52))]
    fin = 9.; tl = 9.
    for F in FING: L3 = np.c_[F, 0 * F[:, 0]]; a, u = chain(np.c_[x, y, w - .16 * np.minimum(rib, .3)], L3, np.interp(np.linspace(0, 1, len(F)), [0, .08, .34, .40, .46, .72, .78, .84, 1], [.052, .046, .034, .043, .032, .026, .033, .024, .015])); fin = np.minimum(fin, a); tl = np.minimum(tl, np.linalg.norm((np.c_[x, y, w] - L3[-1]) * [1, 1, 1], axis=1) - .026)
    return out + [hide_(fin, p, FINE), talon(tl, p)]
def wingarm(p):
    """The arm of the wing under its crust, a blunt thumb on the wrist."""
    x, y, w = lay(p); q = np.c_[x, y, w]; A = np.c_[ARM, 0 * ARM[:, 0]]; d, t = chain(q, A, np.interp(np.linspace(0, 1, len(A)), [0, .25, .50, .75, 1], [.110, .092, .078, .070, .066])); d = melt(d, sphere(q, A[-1], .076), .03); th, n = claw(q, [(WR[0], WR[1], 0), (WR[0] - .035, WR[1] + .10, .055), (WR[0] - .015, WR[1] + .165, .115)], (.056, .046, .036), .10); bare = step(.05, -.02, y - .30 + .05 * bumps(p, 6)); return [crust(np.maximum(d - .004, -(y - .26 + .06 * bumps(p, 7))), p, .8), hide_(np.minimum(np.maximum(d, y - .40), th), p, FINE), talon(n, p)]

BONES = Bones(dict(neck=(None, (0, 1.90, .26), .40), head=('neck', tuple(HO + [0, -.06, -.12]), .5), jaw=('head', tuple(out_head(JO)), .6), leg_fl=(None, tuple(SH), .5), leg_fr=(None, tuple(SH * [-1, 1, 1]), .5), leg_bl=(None, tuple(HIP), .3), leg_br=(None, tuple(HIP * [-1, 1, 1]), .3), wing_l=(None, tuple(ROOT), .75), wing_r=(None, tuple(ROOT * [-1, 1, 1]), .75), tail=(None, tuple(SP.on(np.array(TU), np.array(0.), -.1)[0]), .3), tail_tip=('tail', SPINE[8], .4)))
def ridged(p): u = SP.at(p)[1]; t = step(TU - .01, TU + .09, u); tip = step(.68, .82, u) * t; return dict(tail=t - tip, tail_tip=tip, neck=step(.235, .13, u))
def parts():
    B = lambda p: dict(leg_bl=(p[:, 0] > 0) * 1., leg_br=(p[:, 0] < 0) * 1.)
    P = [forge('body', body, (-1.1, 0, -1.7), (1.5, 2.6, .8), .0100, 40000, bend, detail=1.1, wear=(0, .08)), forge('breast', breast, (-.6, 1.3, -.4), (.6, 2.0, .6), .0082, 13000, 'body', detail=1.15, wear=(0, .10)), forge('cuff_l', cuff(AL[1:]), (.4, 1., -.35), (1.05, 1.6, .5), .0080, 6000, 'leg_fl', detail=1.05, wear=(0, .1)), forge('cuff_r', cuff(AR[1:], up=(0, -1, -.3)), (-1.15, 1.1, -.35), (-.45, 1.75, .6), .0080, 6000, 'leg_fr', detail=1.05, wear=(0, .1)), forge('greaves', greaves, (-.7, 0, -.4), (.7, 1.1, .7), .0086, 12000, B, detail=1., wear=(0, .1)),
        forge('hand_l', hand((.690, 1.085, .400), (.02, -.45, .89), (.10, .88, .45), 1.35, 1), (.4, .7, .2), (1., 1.35, .9), .0074, 6000, 'leg_fl', detail=1., wear=(0, .15)), forge('hand_r', hand((-.808, 1.545, .465), (-.05, .62, .78), (-.10, .78, -.62), 1.55, -1), (-1.2, 1.3, .2), (-.5, 2.1, .95), .0074, 6000, 'leg_fr', detail=1., wear=(0, .15)), forge('feet', feet, (-.8, 0, -.3), (.8, .3, .6), .0080, 11000, B, detail=1., wear=(0, .15)), forge('ridge', ridge, (-.2, .1, -1.7), (1.5, 2.5, .5), .0084, 7000, ridged, detail=.9, wear=(0, .12)),
        forge('head', head, (-.35, 2., .3), (.35, 2.8, 1.25), .0064, 20000, 'head', soft=.005, detail=1.45, wear=(0, .12)), forge('jaw', jaw, (-.2, 2., .5), (.2, 2.45, 1.2), .0064, 6000, 'jaw', soft=.004, detail=1.2, wear=(0, .10)), forge('horns', horns, (-.45, 2.1, -.3), (.45, 2.9, .75), .0074, 8000, 'head', detail=1.1, wear=(0, .15)), forge('crown', lambda p: [fire(CF, p)], (-.4, 1.9, -.2), (.4, 3.2, .8), .0082, 13000, lambda p: (lambda h: dict(head=h, neck=1 - h))(step(2.36, 2.46, p[:, 1])), soft=.002, detail=.85, wear=(0, 0)), forge('tailfire', lambda p: [fire(TF, p)], (.8, .1, -1.4), (1.8, 1.3, -.2), .0090, 13000, 'tail_tip', soft=.002, detail=.8, wear=(0, 0))]
    a, b, s = forge('wing_l', wing, (0, 1.1, -1.5), (2.3, 3.1, .1), .0098, 19000, 'wing_l', soft=.004, detail=1.1, wear=(0, .08)), forge('wingarm_l', wingarm, (0, 1.6, -.7), (1.1, 3.1, .1), .0084, 8000, 'wing_l', detail=1.05, wear=(0, .1)), forge('pad_l', pads, (.2, 1.4, -.3), (.9, 2.15, .5), .0080, 8000, lambda p: dict(leg_fl=np.full(len(p), .5)), detail=1.1, wear=(0, .1)); return P + [a, mirrored(a, 'wing_r', 'wing_r'), b, mirrored(b, 'wingarm_r', 'wing_r'), s, mirrored(s, 'pad_r', lambda p: dict(leg_fr=np.full(len(p), .5)))]
if __name__ == '__main__': run(parts, BONES, (), 2.6, faces=175000)
