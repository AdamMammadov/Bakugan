"""
Arakhron, the spider in the stopped clock. The watchmaker's shop has been shut for a century, and in it something has been
winding itself: legs of blued steel with brass at every joint, wheels turning on its back, a row of loupes for eyes. It holds the
great watch it lives in up behind its head for all to see, at a quarter to midnight, and the weights and the pendulum hang below.
"""
from creature import *

STEEL, BLUED, BRASS, OLD = np.array([64, 64, 78.]), np.array([44, 50, 104.]), np.array([204, 156, 78.]), np.array([176, 172, 176.])
ENAM, INK, VELV, VIOL, GLOW, ROSE, BLUE = np.array([246, 238, 216.]), np.array([26, 22, 34.]), np.array([40, 28, 58.]), np.array([110, 62, 176.]), np.array([196, 130, 255.]), np.array([178, 54, 76.]), np.array([50, 48, 78.])
METAL, DARKM, ENAMEL, VELVET = (.75, .32), (.70, .36), (0, .12), (0, .92)
TO, CO = np.array([0, 1.06, .34]), np.array([0, 1.92, -.52]); into, CM = frame(CO, unit(np.array([0, .20, .98])), (1, 0, 0))
LEGS = [[(.22, 1.04, .62), (.66, 1.72, 1.08), (.94, .82, 1.50), (.98, .055, 1.72)], [(.30, 1.02, .46), (.98, 1.82, .72), (1.44, .84, .92), (1.60, .055, 1.02)], [(.30, 1.02, .22), (1.0, 1.74, .02), (1.46, .80, -.14), (1.64, .055, -.22)], [(.22, 1.04, .04), (.78, 1.80, -.58), (1.12, .84, -1.12), (1.24, .055, -1.42)]]
def rod(p, a, b, r0, r1, belly=0.):
    a, b = np.array(a, float), np.array(b, float); e = b - a; t = np.clip((p - a) @ e / (e @ e), 0, 1); return np.linalg.norm(p - a - t[:, None] * e, axis=1) - (r0 + (r1 - r0) * t) - belly * np.sin(np.pi * t)**2, t
def legs(p):
    m = fold(p); steel = np.full(len(p), 9.); brass = steel.copy(); T_ = np.zeros(len(p))
    for L in LEGS:
        P = np.array(L); 
        for i, (r0, r1, be) in enumerate(((.050, .044, .034), (.042, .034, .022), (.034, .022, .0))):
            d, t = rod(m, P[i], P[i + 1], r0, r1, be); steel = np.where(d < steel, d, steel); T_ = np.where(d <= steel, t, T_); o = P[i] + (P[i + 1] - P[i]) * .5; ax = unit(P[i + 1] - P[i]); h = (m - o) @ ax; r = np.linalg.norm(m - o - h[:, None] * ax, axis=1)
            if i < 2:
                for x in (-.030, 0, .030): brass = np.minimum(brass, np.hypot(r - (r0 + r1) / 2 - be, h - x) - .014)
        for i, r in ((1, .078), (2, .064)): q = m - P[i]; e = unit(np.cross(P[i] - P[i - 1], P[min(i + 1, 3)] - P[i])); h = q @ e; rr = np.linalg.norm(q - h[:, None] * e, axis=1); brass = np.minimum(brass, np.minimum(np.linalg.norm(q, axis=1) - r, np.maximum(rr - r * .62, np.abs(h) - r * 1.18) - .008))
        a = P[2] + (P[3] - P[2]) * .56; ax = unit(P[3] - P[2]); side = unit(np.cross(ax, np.cross([0, 1., 0.], ax) + [0, .01, 0])); q = m - a; h = q @ ax; x = q @ side; y = q @ np.cross(ax, side); ring = np.hypot(np.hypot(h, x) - .070, y) - .020; hole = np.maximum(np.hypot(h, x) - .050, np.abs(y) - .06); steel = np.maximum(steel, -hole); steel = np.minimum(steel, ring); f = m - P[3]; brass = np.minimum(brass, spun(np.hypot(f[:, 0], f[:, 2]), f[:, 1], [(0, -.055), (.058, -.055), (.066, -.040), (.050, -.018), (.030, .010), (.030, .060), (0, .070)]))
    return [Shape(steel, lambda k: beaten(p[k], BLUE, .05, .22, .5), lambda k: dents(p[k], .06) * .15, DARKM), Shape(brass, lambda k: beaten(p[k], BRASS, .02, .35, 1.), None, METAL)]
# ---- the body, black velvet in a brass frame; the wheels on it
def gear(q, R, n, th, spokes=5):
    r = np.hypot(q[:, 0], q[:, 1]); a = np.arctan2(q[:, 1], q[:, 0]); tooth = R + .020 * np.clip(2.2 * np.cos(a * n), -1, 1); d = np.maximum(r - tooth, np.abs(q[:, 2]) - th); s = (a + np.pi / spokes) % (2 * np.pi / spokes) - np.pi / spokes; win = np.maximum(np.maximum(r - R * .74, R * .30 - r), .022 - r * np.sin(np.pi / spokes - np.abs(s))); return np.minimum(np.maximum(d, -win), np.maximum(r - .036, np.abs(q[:, 2]) - th * 2.4) - .006)
def trunk(p):
    m = fold(p); th = ellipsoid(p, TO, (.36, .235, .47)); hd = ellipsoid(p, (0, 1.03, .82), (.245, .185, .205)); d = melt(th, hd, .09); w = limb(p, [(0, 1.10, -.05), (0, 1.16, -.30), (0, 1.30, -.52)], (.115, .085, .120), 6)[0]; d = melt(d, w, .06); 
    for L in LEGS: d = melt(d, np.linalg.norm(m - np.array(L[0]) - [.03, 0, 0], axis=1) - .088, .03)
    band = np.abs(p[:, 1] - 1.04) - .024; frame_ = np.maximum(np.abs(d - .006) - .016, np.minimum(band, np.where(p[:, 1] > 1.04, np.abs(p[:, 2] - .66) - .020, 9))); f = unit(np.stack([p[:, 0] * .2, np.zeros(len(p)), -np.ones(len(p))], 1))
    G = np.full(len(p), 9.); gi = np.zeros(len(p))
    for o, R, n, tilt in (((0, 1.315, .30), .215, 18, 0.), ((.205, 1.235, .545), .125, 11, .55), ((-.215, 1.250, .11), .135, 12, -.50), ((-.16, 1.275, .53), .085, 8, -.40)):
        gin, GM = frame(np.array(o), unit(np.array([tilt, 1., .10 + .25 * (o[2] - .3)])), (1, 0, .2)); q = gin(p); e = gear(q, R, n, .018); gi = np.where(e < G, R, gi); G = np.minimum(G, e)
    ru = np.minimum(np.linalg.norm(p - [0, 1.375, .30], axis=1) - .034, np.minimum(np.linalg.norm(p - [.215, 1.285, .55], axis=1) - .022, np.linalg.norm(p - [-.235, 1.300, .115], axis=1) - .024))
    return [Shape(d, lambda k: furry(p[k], f[k], VELV * .45, VELV, VELV * 1.9), lambda k: np.clip(.4 - .5 * hair(p[k], f[k]), 0, 1), VELVET), Shape(np.minimum(frame_, G), lambda k: beaten(p[k], BRASS, .022, .3, 1.), None, METAL), Shape(ru, lambda k: (ROSE * 1.15, np.full(len(k), .25)), None, (0, .06))]
# ---- the head: loupes for eyes, a pair of blunt fangs, feelers
HO = np.array([0, 1.03, .82])
EYES = [((.088, 1.080, 1.0), (.16, .10, 1.), .078, .10), ((.200, 1.110, .930), (.75, .22, .62), .050, .07), ((.062, 1.185, .930), (.18, .85, .60), .038, .05), ((.165, 1.195, .820), (.70, .80, .20), .032, .045)]
def head(p):
    m = fold(p); tube = np.full(len(p), 9.); lens_ = tube.copy(); R_ = np.zeros(len(p)); rr = np.zeros(len(p))
    for o, w, r, l in EYES:
        gin, M = frame(np.array(o), unit(np.array(w)), (0, 1, 0)); q = gin(m); a = np.hypot(q[:, 0], q[:, 1]); h = q[:, 2]; t = np.minimum(np.maximum(np.maximum(a - r, r * .80 - a), np.maximum(h - l, -.10 - h)) - .004, np.hypot(a - r * 1.0, h - l * .2) - .010); t = np.minimum(t, np.hypot(a - r * .96, h - l) - .013); tube = np.minimum(tube, t); e = ellipsoid(q, (0, 0, l * .35), (r * .86, r * .86, r * .55)); near = e < lens_; lens_ = np.where(near, e, lens_); rr = np.where(near, a / r, rr); R_ = np.where(near, r, R_)
    fang = limb(m, [(.080, .955, .945), (.092, .845, 1.035), (.078, .735, 1.045)], (.060, .064, .046), 5)[0]; tip = limb(m, [(.078, .735, 1.045), (.055, .650, 1.020)], (.036, .026), 3)[0]; cap = np.hypot(np.hypot(m[:, 0] - .078, m[:, 2] - 1.046) - .046, m[:, 1] - .748) - .014; palp = limb(m, [(.165, .96, .92), (.30, 1.02, 1.12), (.33, .86, 1.24), (.27, .76, 1.26)], (.036, .032, .028, .036), 8)[0]
    return [Shape(tube, lambda k: beaten(p[k], BRASS, .015, .3, 1.), None, METAL), Shape(lens_, lambda k: (ramp(np.clip(rr[k] / .86, 0, 1), (255, 240, 255), GLOW, VIOL, INK * 1.4), 1.05 * step(.95, .1, rr[k])), None, (0, .04)), Shape(np.minimum(fang, palp), lambda k: beaten(p[k], BLUE * .9, .03, .3, .6), None, DARKM), Shape(np.minimum(tip, cap), lambda k: beaten(p[k], BRASS, .015, .3, 1.), None, METAL)]
# ---- the watch
R = .80
ROM = {1: 'I', 2: 'II', 3: 'III', 4: 'IIII', 5: 'V', 6: 'VI', 7: 'VII', 8: 'VIII', 9: 'IX', 10: 'X', 11: 'XI', 12: 'XII'}
def numerals(x, y):
    """Roman hours round the dial, feet to the middle."""
    d = np.full(len(x), 9.); r = np.hypot(x, y); a = np.arctan2(x, y); H = .070
    def seg(u, v, A, B, w): A, B = np.array(A), np.array(B); e = B - A; q = np.stack([u, v], 1) - A; t = np.clip(q @ e / (e @ e), 0, 1); return np.linalg.norm(q - t[:, None] * e, axis=1) - w
    for h, s in ROM.items():
        b = (a - h * np.pi / 6 + np.pi) % (2 * np.pi) - np.pi; k = np.abs(b) < .30
        if not k.any(): continue
        u, v = r[k] * np.sin(b[k]), r[k] * np.cos(b[k]) - .555; W = [dict(I=.036, V=.076, X=.076)[c] for c in s]; o = -sum(W) / 2; e = np.full(k.sum(), 9.)
        for c, w in zip(s, W):
            m = o + w / 2
            if c == 'I': e = np.minimum(e, seg(u, v, (m, -H), (m, H), .0085))
            if c == 'V': e = np.minimum(e, np.minimum(seg(u, v, (m - .026, H), (m, -H), .0095), seg(u, v, (m + .026, H), (m, -H), .0045)))
            if c == 'X': e = np.minimum(e, np.minimum(seg(u, v, (m - .027, H), (m + .027, -H), .0095), seg(u, v, (m + .027, H), (m - .027, -H), .0045)))
            o += w
        tot = sum(W) / 2 - .004; e = np.minimum(e, np.maximum(np.abs(u) - tot, np.abs(np.abs(v) - H) - .0045)); d[k] = np.minimum(d[k], e)
    return d
def watch(p):
    q = into(p); x, y, z = q.T; r = np.hypot(x, y); a = np.arctan2(y, x); case = spun(r, z, [(0, -.30), (.34, -.285), (.60, -.215), (.76, -.11), (.80, -.02), (.80, .06), (.765, .095), (.70, .070), (0, .070)]) - .006; bez = np.minimum(np.hypot(r - .775, z - .085) - .040, np.hypot(r - .800, z + .035) - .020); coin = np.hypot(r - .812, z - .025) - .030 - .008 * np.sign(np.sin(a * 60)) * .8; dial = np.maximum(r - .725, np.abs(z - .070) - .020)
    cr = spun(np.hypot(x, z - .0), y, [(0, .78), (.085, .78), (.090, .84), (.060, .86), (.060, .90), (.110, .91), (.115, 1.00), (.080, 1.03), (0, 1.04)]); cr = np.where(y > .8, cr - .006 * np.cos(np.arctan2(x, z) * 16) * (y > .905), cr); bow = np.hypot(np.hypot(x, (y - 1.10) * .92) - .165, z) - .030; bow = np.maximum(bow, -(y - .955)); nu = numerals(x, y); mt = np.minimum(np.abs(r - .660), np.abs(r - .690)) - .0035; mi = np.maximum(np.abs(((a * 60 / (2 * np.pi)) + .5) % 1 - .5) * r * 2 * np.pi / 60 - .004, np.abs(r - .675) - .016); mx, my = x, y + .285; mo = np.hypot(mx, my); win = np.maximum(np.maximum(mo - .165, -.060 - my), -(np.minimum(np.hypot(mx - .110, my + .060), np.hypot(mx + .110, my + .060)) - .058)); moon = np.hypot(mx - .012, my - .070) - .056; st = np.min([np.hypot(mx - u, my - v) for u, v in ((-.085, .055), (-.055, .110), (.090, .045), (.080, .105), (-.110, .015), (.030, .145))], 0) - .0075
    def face(k):
        c = ENAM * (.985 + .02 * bumps(p[k], 3))[:, None]; c = lerp(c, np.array([206, 180, 140.]), .5 * step(.50, .725, r[k])**3 + .25 * step(.2, .8, bumps(p[k], 3.3))); hair_ = np.abs(y[k] - .30 - .9 * (x[k] - .2) - .05 * np.sin(x[k] * 22)) + 9 * (x[k] < .12) ; c = lerp(c, np.array([150, 124, 96.]), .6 * step(.0045, .0015, hair_)); ink = np.minimum(np.minimum(nu, mt), mi)[k]; c = lerp(c, INK, step(.0035, -.0015, ink)); w = win[k] < 0; night = lerp(INK * 1.4, VIOL * .8, np.clip((my[k] + .06) / .2, 0, 1)); night = lerp(night, (255, 232, 170), step(.004, -.003, np.minimum(moon, st)[k])); c = np.where(w[:, None], night, c); c = lerp(c, BRASS, step(.012, .006, np.abs(win[k]))); return c, .55 * w * (np.minimum(moon, st)[k] < 0)
    def hand(ang, l, ring, w): s, c = np.sin(ang), np.cos(ang); u, v = x * c - y * s, x * s + y * c; b = np.maximum(np.abs(u) - w * (1 - .55 * np.clip(v / l, 0, 1)), np.maximum(-.12 - v, v - l)); o = np.hypot(u, v - ring); b = np.minimum(b, np.abs(o - .036) - .012); b = np.where(o < .026, np.maximum(b, .026 - o), b); return b
    h1, h2 = hand(np.radians(-7.5), .40, .30, .020), hand(np.radians(-90), .60, .47, .016); hub = np.maximum(r - .042, np.abs(z - .13) - .030) - .004; hands = np.minimum(np.minimum(np.maximum(h1, np.abs(z - .118) - .010), np.maximum(h2, np.abs(z - .142) - .010)) - .003, hub)
    def metal(k): g = np.sin(r[k] * 90 + 3 * np.cos(a[k] * 12)); c = beaten(p[k], OLD * .92, .05, .3, .8); bk = (z[k] < -.05); fl = np.cos(a[k] * 8) * .16 + .40; vine = np.abs(r[k] - fl) - .016; c = np.where((bk & (vine < 0))[:, None], BRASS * 1.05, c); return c * (1 - .16 * bk * (g > .2))[:, None]
    return [Shape(case, metal, lambda k: (z[k] < -.05) * (.35 * step(.1, .5, np.sin(r[k] * 90 + 3 * np.cos(a[k] * 12))) + .5 * step(.006, .001, np.abs(np.abs(r[k] - np.cos(a[k] * 8) * .16 - .40) - .016))), METAL), Shape(np.minimum(np.minimum(bez, coin), np.minimum(cr, bow)), lambda k: beaten(p[k], BRASS, .022, .3, 1.), None, METAL), Shape(dial, face, None, ENAMEL), Shape(hands, lambda k: beaten(p[k], BLUED * 1.1, .02, .2, .6), None, (.5, .22))]
# ---- weights and pendulum
WT = {1: (np.array([.20, 1.32, -.60]), .62), -1: (np.array([-.20, 1.32, -.60]), .40)}; PO = np.array([0, 1.47, -.70])
def swing(p):
    dk = np.full(len(p), 9.); br = dk.copy(); con = dk.copy(); W = np.zeros(len(p))
    for s, (o, yb) in WT.items():
        e = np.array([o[0], yb + .20, o[2]]); br = np.minimum(br, links(p, np.linspace(o, e, 12), .060, .017, .021, .0105)); q = p - [o[0], yb, o[2]]; r = np.hypot(q[:, 0], q[:, 2]); h = q[:, 1]; t = np.clip((h + .22) / .40, 0, 1); a = np.arctan2(q[:, 2], q[:, 0]); who, yy, xx, ee = scales(a / (2 * np.pi) * 9, t * 6.5, .7); c = (r - .118 * np.sin(np.pi * np.clip(t * .86 + .10, 0, 1))**.75) * .8 - .016 * yy; c = np.maximum(c, np.abs(h + .02) - .205); w = c < con; con = np.where(w, c, con); W = np.where(w, yy, W); br = np.minimum(br, np.hypot(np.hypot(q[:, 0], h - .205) - .022, q[:, 2]) - .010)
    b = PO + [0, -1.0, -.06]; rd = rod(p, PO, b, .014, .014)[0]; q = p - b; r = np.hypot(q[:, 0], q[:, 1]); disc = np.maximum(r - .130, np.abs(q[:, 2]) - .018 - .024 * np.clip(1 - (r / .13)**2, 0, 1)) - .008; br = np.minimum(br, np.minimum(rd, np.minimum(disc, np.linalg.norm(q + [0, .165, 0], axis=1) - .026)))
    return [Shape(con, lambda k: beaten(p[k], np.array([92, 74, 66.]) * (.7 + .6 * W[k])[:, None], .03, .4), None, (.55, .5)), Shape(br, lambda k: lerp(beaten(p[k], BRASS, .02, .3, 1.), ROSE, .9 * step(.052, .046, r[k]) * (np.abs(q[k, 2]) < .06)), None, METAL)]
BONES = Bones(dict(neck=(None, (0, 1.05, .60), .10), head=('neck', (0, 1.04, .68), .12), jaw=('head', (.0, .95, .94), .06), leg_fl=(None, (.27, 1.03, .54), .30), leg_fr=(None, (-.27, 1.03, .54), .30), leg_bl=(None, (.27, 1.03, .13), .30), leg_br=(None, (-.27, 1.03, .13), .30), tail=(None, (0, 1.16, -.68), .16), tail_tip=('tail', (0, .80, -.72), .10)))
def legbend(p):
    m = fold(p); D = np.array([limb(m, L, (.05, .05, .04, .03), 8)[0] for L in LEGS]); f = D[:2].min(0) < D[2:].min(0); s = p[:, 0] > 0; return dict(leg_fl=f & s, leg_fr=f & ~s, leg_bl=~f & s, leg_br=~f & ~s)
def parts():
    return [forge('trunk', trunk, (-.55, .7, -.75), (.55, 1.55, 1.12), .0078, 24000, 'body', soft=.004, detail=1.2, wear=(.1, .1)), forge('head', head, (-.45, .55, .65), (.45, 1.4, 1.4), .0066, 15000, 'head', soft=.004, detail=1.4, wear=(.1, .1)), forge('legs', legs, (-1.8, -.02, -1.6), (1.8, 2., 1.9), .0096, 46000, legbend, soft=.004, detail=.95, wear=(.15, .15)), forge('watch', watch, (-.95, 1.0, -1.1), (.95, 3.4, .1), .0084, 36000, 'body', soft=.003, detail=1.5, wear=(.1, .12)), forge('swing', swing, (-.4, .0, -1.), (.4, 1.6, -.4), .0068, 15000, lambda p: dict(tail=step(1.32, 1.22, p[:, 1]) * step(.70, .86, p[:, 1]), tail_tip=step(.86, .70, p[:, 1])), soft=.003, detail=.9, wear=(.15, .15))]
if __name__ == '__main__': run(parts, BONES, (), 2.9, faces=170000)
