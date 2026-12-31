"""
Vitrok, the scorpion that crawled out of the glassmaker's furnace: hot glass drawn over black iron. The plates of its back are
ruby glass, still glowing where each one ends, set with slices of coloured cane; its tail is five blown beads with threads of
white and amber twisted round them, and at the end of it, over its head, hangs a lamp of clear glass with the fire it was born in.
"""
from creature import *

NIGHT, RUBY, FLAME, AMBER, MILK = np.array([48, 8, 10.]), np.array([164, 18, 16.]), np.array([240, 78, 18.]), np.array([255, 172, 58.]), np.array([252, 236, 210.])
IRON, SOOT, TEAL = np.array([74, 66, 66.]), np.array([26, 20, 22.]), np.array([30, 150, 150.])
GLASS, MI = (0, .07), (.55, .46); FX = np.array([-1., 1, 1])
def hot(t): return ramp(t, NIGHT, RUBY * .85, RUBY * 1.15, FLAME, AMBER, (255, 226, 150))
def iron(p, k, s=.030): return beaten(p[k], IRON, s, .35)
def cane(u, w): return 1 - step(w * .6, w, np.abs((u % 1) - .5))
def murrine(p, k, size=.125, seed=5):
    """Slices of cane pressed into the glass: rings within rings, each slice its own. Colour, and how sure it is a slice."""
    d, i = grain(size, seed).near(p[k]); r = d / (size * .50) + .10 * bumps(p[k], 60); a, b = rnd(i, 1), rnd(i, 2); C = np.array([MILK, AMBER, TEAL, (236, 60, 40), (30, 40, 90)], float); ring = lambda q: C[(np.floor(rnd(i, q) * 4.99)).astype(int)]; c = np.where((r < .30)[:, None], ring(4), np.where((r < .52)[:, None], ring(5) * .9, np.where((r < .74)[:, None], MILK, ring(6) * .55))); return c * (.86 + .2 * a)[:, None], step(1.0, .90, r) * (b > .12)

# ---- the trunk
SY = .60; AB = Tube([(0, .74 / SY, .24), (0, .79 / SY, -.20), (0, .79 / SY, -.62), (0, .80 / SY, -1.02), (0, .84 / SY, -1.30)], (.40, .47, .44, .32, .17), [(0, 1, 0)] * 5, 12); ROWS = 6.
def abdomen(p):
    d, t, a, v = AB.at(p * [1, 1 / SY, 1]); d = d * .72; k = (t * ROWS) % 1; row = np.floor(t * ROWS); top = step(1.95, 1.72, np.abs(a)); h = (.012 + .062 * k**1.2) * step(1.0, .93, k) * step(.0, .05, k); return d, t, a, k, row, top, h
def carap(m):
    x, y, z = m.T; d = melt(ellipsoid(m, (0, .74, .50), (.42, .235, .42)), ellipsoid(m, (0, .74, .80), (.30, .190, .26)), .10); d = melt(d, limb(m, [(.055, .930, 1.000), (.19, .985, .950), (.32, .945, .800)], (.024, .034, .024), 5)[0], .035); g = np.maximum(.010 - np.abs(x), 0) * 1.2 + .018 * np.exp(-((z - .52) / .10)**2 - (x / .12)**2); return d + g * (y > .8)
EC, ein, EM = seat(carap, (.175, .875, 1.02), (.46, .14, .88), .026)
EYES2 = [onto(carap, [e])[0][0] for e in ((.300, .860, .900), (.345, .845, .815), (.375, .835, .725))]
def trunk(p):
    m = fold(p); x, y, z = p.T; dc = carap(m); q = ein(m); le = np.linalg.norm(q, axis=1); dc = -melt(-dc, le - .070, .008); d, t, a, k, row, top, h = abdomen(p); under = y < .70 - .05 * (z > .3); r = np.hypot(m[:, 0] * 1.0, (z - .48)); an = np.arctan2(m[:, 0], z - .48); sw = an * 2.6 + r * 7.5; edge = step(.030, .0, np.abs(y - .735 + .10 * step(.9, 1.1, z))) * (dc < .02)
    small = np.min([np.linalg.norm(m - e, axis=1) for e in EYES2], 0) - .026; bead = np.full(len(p), 9.)
    def shell(i):
        g = .10 + .10 * bumps(p[i], 3) + .34 * step(.30, .47, r[i]) ; c = hot(g); w = cane(sw[i], .075) * step(.10, .18, r[i]); w2 = cane(sw[i] + .30, .045) * step(.14, .24, r[i]); c = lerp(c, AMBER, .85 * w2); c = lerp(c, MILK, .92 * w); c = lerp(c, SOOT * 1.6, under[i] * 1.); return c, np.where(under[i], 0, np.clip(g - .22, 0, 1) * (1 - w)) 
    def plate(i):
        kk, tt = k[i], top[i]; g = .06 + .55 * step(.42, .98, kk) * tt + .05 * bumps(p[i], 5); c = hot(g); mc, on = murrine(p, i); band = step(.12, .18, kk) * step(.68, .62, kk) * step(1.25, 1.12, np.abs(a[i])) * tt; c = lerp(c, mc, on * band); th = (1 - step(.012, .022, np.abs(kk - .74 - .035 * np.sin(a[i] * 16)))) * tt; c = lerp(c, MILK, .95 * th); c = lerp(c, SOOT * 1.7, 1 - tt); return c, np.clip(g - .24, 0, 1) * 1.35 * tt * (1 - th)
    seam = Shape(d - .004, lambda i: (hot(.62 + .25 * bumps(p[i], 9)) * top[i][:, None] + SOOT * 1.5 * (1 - top[i])[:, None], .95 * top[i]), None, (0, .5))
    ir = iris(q, .066, ((255, 236, 130), (255, 196, 60), (246, 110, 20), (96, 14, 8)), (.34, 1.6), .44, (30, 6, 4), 1.1)
    return [Shape(dc, shell, lambda i: np.where(under[i], creases(p[i], .05), 0), GLASS), Shape(d - h, plate, None, GLASS), seam, Shape(le - .066, ir, None, (0, .06)), Shape(lids(q, .066, .030, .036, .50, .007), SOOT * 1.3, None, (.3, .4)), Shape(small, lambda i: (np.tile(AMBER, (len(i), 1)), .8), None, (0, .06))]

# ---- the mouth's little pincers
def fangs(p):
    m = fold(p); a, ta = limb(m, [(.105, .700, .96), (.125, .660, 1.09), (.105, .600, 1.19)], (.056, .052, .028), 5); b, tb = limb(m, [(.060, .660, 1.06), (.050, .610, 1.13), (.062, .570, 1.18)], (.032, .028, .018), 4); return [Shape(a, lambda i: (hot(.06 + .60 * ta[i]**3), .5 * ta[i]**4), None, GLASS), Shape(b, lambda i: iron(p, i, .02), None, MI)]

# ---- the tail: blown beads on an iron rod
TL = [(0, .84, -1.24), (0, .93, -1.60), (0, 1.27, -1.93), (0, 1.77, -2.02), (0, 2.27, -1.83), (0, 2.60, -1.42)]
TB = Tube(TL, (.10,), [(0, 1, 0), (0, .8, -.6), (0, .4, -1), (0, 0, -1), (0, .5, -1), (0, 1, -.5)], 12)
def tail(p):
    d, t, a, v = TB.at(p); n = 5; k = (t * n) % 1; row = np.clip(np.floor(t * n), 0, 4); R = np.interp(row, [0, 4], [.215, .185]); b = d + .10 - R * np.sqrt(np.clip(1 - (2 * np.clip(k, .001, .999) - 1)**2 * .985, 0, 1))**.75; b = b * .72; rod = d + .10 - .085; u = a / (2 * np.pi) * 5 + (k - .5) * 1.5 * np.where(row % 2 == 0, 1, -1); cap = np.maximum(d + .10 - .135, np.minimum(np.abs(k), np.abs(1 - k)) * .40 - .024)
    def bead(i): g = .14 + .16 * np.clip(np.cos(a[i]), -1, 1) * 0 + .30 * step(.5, 0., np.abs(k[i] - .5)) * 0 + .24 * step(.25, .5, np.abs(k[i] - .5)) + .05 * bumps(p[i], 6); c = hot(g); w = cane(u[i], .085); w2 = cane(u[i] + .5, .11); w3 = cane(u[i] + .24, .03); c = lerp(c, AMBER, .9 * w2); c = lerp(c, MILK, np.maximum(w, .9 * w3)); return c, .30 * w2 + .2 * g
    return [Shape(b, bead, None, GLASS), Shape(np.minimum(cap, rod), lambda i: iron(p, i), lambda i: dents(p[i], .03) * .4, MI)]
LO = np.array([0, 2.53, -.98]); LD = unit(np.array([0, -.42, .90])); lin, LM = frame(LO, LD)   # the lamp: z out along the tail
def lamp(p):
    q = lin(p); r = np.hypot(q[:, 0], q[:, 1]); z = q[:, 2]; a = np.arctan2(q[:, 0], q[:, 1]); neck = spun(r, z, [(0, -.46), (.10, -.46), (.135, -.40), (.135, -.36), (.100, -.34), (.105, -.27), (.165, -.235), (.165, -.205), (0, -.205)]); bulb = spun(r, z, [(0, -.24), (.110, -.24), (.215, -.16), (.275, -.02), (.255, .13), (.165, .26), (.095, .35), (.072, .43), (.050, .475), (0, .485)]) - .006; rib = np.abs(((a / (2 * np.pi) * 10 + z * 1.2) % 1) - .5); bulb = bulb * .9 - .006 * np.cos(2 * np.pi * (a / (2 * np.pi) * 10 + z * 1.2)) * step(.40, .30, z)
    cage = np.maximum(np.minimum(np.hypot(r - .283, z + .02) - .016, np.hypot(r - np.interp(z, [-.24, -.16, -.02, .13, .26, .35], [.122, .226, .286, .266, .176, .106]), (((a / (np.pi / 2)) % 1) - .5) * r * np.pi / 2) - .013), np.maximum(z - .345, -.235 - z))
    ring = np.hypot(r - .100, z - .345) - .020; up = q @ (LM.T @ np.array([0, 1., 0]))   # which way is up inside the lamp
    side = q @ (LM.T @ np.array([1., 0, 0])); fl = np.hypot(side / (.150 * np.interp(up, [-.22, -.08, .05, .22], [.35, 1, .72, .12])), 1.0 * 0 * side)
    def clear(i): f = step(1.15, .25, np.abs(fl[i]) + .22 * bumps(p[i], 13)) * step(.24, .05, up[i]); g = .58 + .40 * f; c = hot(g) * (1 - .22 * step(.38, .5, rib[i]) * (1 - f))[:, None]; return c, .62 + .45 * f
    return [Shape(bulb, clear, None, GLASS), Shape(np.minimum(np.minimum(neck, cage), ring), lambda i: iron(p, i, .026), lambda i: dents(p[i], .026) * .4, MI)]

# ---- legs of iron with glass at the joints
LEGS = [((.34, .70, .62), (.80, 1.03, .92), (1.02, .52, 1.12), (1.10, .035, 1.22)), ((.38, .69, .36), (.94, 1.08, .42), (1.22, .52, .50), (1.34, .035, .55)), ((.38, .69, .12), (.96, 1.10, -.10), (1.26, .54, -.28), (1.40, .035, -.36)), ((.34, .70, -.12), (.84, 1.12, -.58), (1.12, .56, -.96), (1.24, .035, -1.14))]
def limbs(p, L, R=(.066, .060, .050, .046)):
    q = p; J = np.array(L); d = np.full(len(q), 9.); u = np.zeros(len(q)); g = np.full(len(q), 9.)
    for j in range(3): b, t = chain(q, np.array([J[j], J[j] + (J[j + 1] - J[j]) * .5, J[j + 1]]), np.array([R[j] * .72, R[j] * 1.02, R[j] * .62])); f = b < d; d = np.where(f, b, d); u = np.where(f, j + t, u)
    for j, r in ((1, .098), (2, .080)): g = np.minimum(g, np.linalg.norm(q - J[j], axis=1) - r)
    o = q - J[3]; foot = np.maximum(ellipsoid(o, (0, .030, .015), (.062, .060, .092)), -o[:, 1] - .034); return d, u, g, foot
def walk(ids, s):
    def shapes(p):
        m = p * [s, 1, 1]; B = [limbs(m, LEGS[i]) for i in ids]; d, u, g, f = (np.stack([b[k] for b in B]) for k in range(4)); w = d.argmin(0); r = np.arange(len(p)); g, f, u = g.min(0), f.min(0), u[w, r]; d = d.min(0)
        return [Shape(d, lambda i: iron(p, i, .026), lambda i: np.maximum(dents(p[i], .026) * .4, 1 - step(.0, .03, np.abs((u[i] * 3) % 1 - .5))), MI), Shape(g, lambda i: (lerp(hot(.30 + .22 * bumps(p[i], 8)), MILK, cane(p[i] @ [5.5, 7, 4.], .10)), .45), None, GLASS), Shape(f, lambda i: (hot(.10 + .55 * step(.08, .0, p[i, 1])), .5 * step(.07, .0, p[i, 1])), None, GLASS)]
    return shapes

# ---- the great pincers
ARM = [(.30, .74, .84), (.74, .90, 1.02), (1.02, 1.06, 1.28)]; HAND = np.array([1.04, 1.24, 1.56]); hn = unit(np.array([-.26, .34, .90])); hin, HM = frame(HAND, hn, (1., .1, .3))
def claw(p):
    d, t = chain(p, np.array([ARM[0], (.52, .80, .90), ARM[1]]), np.array([.075, .115, .070])); e, te = chain(p, np.array([ARM[1], (.90, .98, 1.16), ARM[2]]), np.array([.072, .125, .075])); jo = np.minimum(np.linalg.norm(p - ARM[1], axis=1) - .115, np.linalg.norm(p - ARM[2], axis=1) - .105); q = hin(p); palm = melt(ellipsoid(q, (0, 0, .02), (.215, .185, .30)), ellipsoid(q, (.06, 0, .20), (.130, .130, .20)), .08)
    out, to = limb(q, [(.090, 0, .20), (.150, .0, .42), (.115, .0, .66), (.010, .0, .83)], (.110, .094, .072, .040), 7); inn, ti = limb(q, [(-.100, .0, .18), (-.160, .0, .38), (-.140, .0, .58), (-.055, .0, .74)], (.090, .080, .062, .036), 7); st = np.full(len(p), 9.)
    for j in range(6): z = .36 + .058 * j; st = np.minimum(st, np.minimum(np.linalg.norm(q - [.150 - .085 - .9 * max(z - .50, 0)**1.35 * 1.0, 0, z], axis=1) - .026, np.linalg.norm(q - [-.160 + .078 + .6 * max(z - .46, 0)**1.3, 0, z - .03], axis=1) - .024))
    d1 = melt(palm, out, .05); an = np.arctan2(q[:, 1], q[:, 0]); sw = an / (2 * np.pi) * 5 + q[:, 2] * 2.2; T = np.where(out < palm, .35 + .65 * to, 0); ridge = np.abs(np.abs(q[:, 1]) - .0)
    def glassy(i): g = .10 + .74 * step(.40, 1.0, T[i]) + .05 * bumps(p[i], 5) + .12 * step(-.1, -.26, q[i, 2]); c = hot(g); on = step(.30, .42, q[i, 2]) ; w = cane(sw[i], .075) * (1 - on); w2 = cane(sw[i] + .42, .05) * (1 - on); c = lerp(c, AMBER, .9 * w2); c = lerp(c, MILK, .95 * w); return c, np.clip(g - .25, 0, 1) * 1.1
    armc = lambda tt: (lambda i: (hot(.10 + .32 * np.sin(np.pi * tt[i])**2 * 0 + .22 * step(.6, 1., tt[i])), .15 * step(.6, 1., tt[i])))
    return [Shape(np.minimum(d, e), lambda i: (lambda tt: (lerp(hot(.12 + .30 * step(.55, 1., tt)), MILK, cane(tt * 3.2 + .06 * np.sin(p[i] @ [30., 22, 0]), .055)), .25 * step(.6, 1., tt)))(np.where(d[i] < e[i], t[i], te[i])), None, GLASS), Shape(jo, lambda i: iron(p, i, .026), lambda i: dents(p[i], .026) * .4, MI), Shape(d1, glassy, None, GLASS), Shape(inn, lambda i: (hot(.14 + .72 * step(.30, 1., ti[i])), np.clip(.9 * step(.35, 1., ti[i]), 0, 1)), None, GLASS), Shape(st, lambda i: (np.tile(MILK, (len(i), 1)), .12), None, GLASS)]
BONES = Bones(dict(head=(None, (0, .72, .92), .12), jaw=('head', (0, .70, .96), .2), leg_fl=(None, (.34, .76, .86), .5), leg_fr=(None, (-.34, .76, .86), .5), leg_bl=(None, (.36, .70, .0), .30), leg_br=(None, (-.36, .70, .0), .30), tail=(None, TL[0], .35), tail_tip=('tail', TL[3], .35)))
def wag(p): u = TB.at(p)[1]; e = step(.50, .72, u); return dict(tail=1 - e, tail_tip=e)
def parts():
    P = [forge('trunk', trunk, (-.6, .4, -1.45), (.6, 1.15, 1.15), .0086, 34000, 'body', soft=.006, detail=1.25, wear=(0, .15)), forge('fangs', fangs, (-.25, .5, .85), (.25, .85, 1.25), .0068, 4500, 'jaw', detail=1.), forge('tail', tail, (-.3, .6, -2.4), (.3, 2.9, -1.1), .0082, 17000, wag, soft=.005, detail=1.15, wear=(0, .15)), forge('lamp', lamp, (-.35, 1.9, -1.6), (.35, 2.95, -.3), .0074, 11000, 'tail_tip', soft=.005, detail=1.2, wear=(.1, .2))]
    for s, e in ((1, 'l'), (-1, 'r')): P += [forge(f'legs_f{e}', walk((0, 1), s), (min(s * .25, s * 1.5), 0, .2), (max(s * .25, s * 1.5), 1.3, 1.4), .0084, 9000, 'body', soft=.005, detail=1., wear=(.25, .3)), forge(f'legs_b{e}', walk((2, 3), s), (min(s * .25, s * 1.6), 0, -1.4), (max(s * .25, s * 1.6), 1.3, .3), .0084, 9000, 'leg_b' + e, soft=.005, detail=1., wear=(.25, .3))]
    c = forge('claw_l', claw, (.2, .6, .7), (1.4, 1.9, 2.5), .0080, 14000, 'leg_fl', soft=.006, detail=1.15, wear=(0, .15)); return P + [c, mirrored(c, 'claw_r', 'leg_fr')]
if __name__ == '__main__': run(parts, BONES, (), 2.8, faces=150000)
