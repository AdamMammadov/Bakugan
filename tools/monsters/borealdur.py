"""
Borealdur, keeper of the northern light: a white bear that took over the lighthouse when the last keeper rowed away. It walks the
ice upright in his knitted cowl and his harness, the great lens of the lamp on its left arm for a shield, rings of green glass in
brass with the flame still burning behind them, and over its shoulder, on a chain, the anchor of the boat that never came back.
"""
from creature import *

FUR0, FUR1, FUR2 = np.array([212, 202, 184.]), np.array([250, 244, 228.]), np.array([255, 253, 246.]); BLACK, PADC = np.array([26, 26, 32.]), np.array([58, 52, 56.])
BRASS, IRON, LEATH, NAVY, WOOL, RED = np.array([206, 158, 82.]), np.array([74, 80, 92.]), np.array([122, 74, 44.]), np.array([34, 52, 100.]), np.array([240, 234, 218.]), np.array([196, 48, 44.])
GLASS, FLAME = np.array([150, 226, 204.]), np.array([255, 240, 184.])
FUR, METAL, SKIN = (0, .92), (.70, .36), (0, .62)
TRUNK = [(0, .86, -.10), (0, 1.22, -.06), (0, 1.66, -.02), (0, 2.04, .02), (0, 2.30, .12)]; TR = (.40, .52, .49, .43, .27)
HO = np.array([0, 2.58, .36])
LEG = {1: [(.24, .92, -.06), (.36, .52, .14), (.34, .12, .02)], -1: [(-.24, .92, -.06), (-.38, .54, .02), (-.37, .12, -.18)]}
ARML = [(.44, 1.96, .06), (.80, 1.56, .22), (.66, 1.44, .70)]; ARMR = [(-.44, 1.98, .04), (-.86, 1.62, .10), (-.62, 1.86, .54)]
def limbs(p):
    a = limb(p, ARML, (.245, .180, .150), 8)[0]; b = limb(p, ARMR, (.245, .180, .150), 8)[0]; l = [limb(p, LEG[s], (.33, .235, .175), 8)[0] for s in (1, -1)]; feet = []
    for s in (1, -1): f, n = paws(p, np.array(LEG[s][2]) * [1, 0, 1] + [0, 0, .06], .190, .120, .30, 5, .25, .038); feet.append((f, n))
    return a, b, l, feet
HAL, HAR = np.array(ARML[2]), np.array(ARMR[2]); LO = np.array([.70, 1.46, .96]); LN = unit(np.array([.30, .10, .95])); lin, LM = frame(LO, LN)
AX = unit(np.array([-.34, .78, -.50])); AO = np.array([-.60, 1.90, .56])                      # the anchor's shank, held before the right shoulder and lying back over it
def fingers(p):
    """Right paw closed round the shank; left through the lens's strap."""
    d = np.full(len(p), 9.); q = p - AO; h = q @ AX; ax2 = unit(np.cross(AX, [1., 0, .2])); ax3 = np.cross(AX, ax2); x, y = q @ ax2, q @ ax3
    for i in range(4): d = np.minimum(d, np.hypot(np.hypot(x, y) - .095, h - (i - 1.5) * .082) - .050)
    return d
def flesh(p):
    a, b, l, feet = limbs(p); d = limb(p, TRUNK, TR, 9)[0]; d = melt(d, ellipsoid(p, (0, 1.30, .14), (.44, .46, .42)), .10); d = melt(d, ellipsoid(fold(p), (.30, 2.02, .02), (.25, .22, .24)), .10)
    for x in (a, b): d = melt(d, x, .10)
    for x in l: d = melt(d, x, .10)
    for f, n in feet: d = melt(d, f, .05)
    d = melt(d, ellipsoid(p, HAL + [0, 0, .06], (.17, .15, .16)), .05); d = melt(d, ellipsoid(p, HAR + [0, .0, .0], (.17, .15, .16)), .05); d = melt(d, fingers(p), .03); return melt(d, ellipsoid(p, (0, .98, -.52), (.11, .11, .13)), .06)
def skull(m):
    L = m - HO; d = melt(ellipsoid(m, HO + [0, .015, -.03], (.250, .232, .285)), ellipsoid(m, HO + [0, -.060, .30], (.120, .098, .205)), .10); d = melt(d, ellipsoid(m, HO + [.145, -.075, .10], (.115, .125, .140)), .06); d = melt(d, limb(m, [HO + [0, .13, .16], HO + [0, .0, .42]], (.060, .055), 4)[0], .05); d = melt(d, limb(m, [HO + [.045, .105, .255], HO + [.150, .125, .165]], (.030, .034), 3)[0], .035); return melt(d, ellipsoid(m, HO + [0, -.142, .255], (.074, .045, .150)), .04)
RIM = (.060, .050)
EC, ein, EM = seat(skull, HO + [.098, .055, .225], (.42, .12, .90), .010)
EA = HO + [.205, .165, -.085]
def head(p):
    m = fold(p); L = m - HO; d = skull(m); q = ein(m); le = np.linalg.norm(q, axis=1); d = -melt(-d, le - .047, .012); mo = np.abs(L[:, 1] + .118 - .10 * np.clip(L[:, 0] - .02, 0, 1) - .02 * np.cos(L[:, 0] * 14)) + 9 * (L[:, 2] < .24) + 9 * (L[:, 0] > .098); d = -melt(-d, mo - .005, .008); ph = np.maximum(L[:, 0], np.abs(L[:, 1] + .070) - .046) + 9 * (L[:, 2] < .3); d = d + .012 * step(.012, .002, ph)
    n1 = melt(ellipsoid(m, HO + [0, -.006, .500], (.050, .036, .036)), ellipsoid(m, HO + [.024, -.016, .492], (.034, .029, .034)), .02); n1 = -melt(-n1, np.linalg.norm(m - HO - [.028, -.014, .530], axis=1) - .013, .006); er = np.maximum(ellipsoid(m, EA, (.076, .082, .058)), -ellipsoid(m, EA + [.0, .010, .048], (.050, .054, .040))); inn = ellipsoid(m, EA + [.0, .010, .048], (.053, .057, .043)); f = np.stack([np.sign(p[:, 0]) * .5 * np.clip(L[:, 0] * 4, 0, 1), -.35 - .5 * np.clip(-L[:, 1] * 3, 0, 1), -.9 * np.ones(len(p))], 1); wild = step(.30, .05, L[:, 2]) * step(.055, .10, le)
    def paint(k): c = furry(p[k], f[k], FUR0, FUR1, FUR2); c = lerp(c, FUR1 * [.98, .93, .84], .45 * step(.28, .40, L[k, 2])); return lerp(c, BLACK, .92 * np.maximum(np.maximum(step(*RIM, le[k]), step(.008, .003, mo[k])), step(.006, .002, ph[k])))
    return [Shape(d - .005 * strands(p, f, 16, 4, 6) * wild, paint, lambda k: np.maximum(np.clip(.40 - .5 * hair(p[k], f[k]), 0, 1) * .8 * wild[k], step(.010, .003, mo[k])), FUR), Shape(n1, lambda k: BLACK * (1.1 + .3 * speck(p[k], 60))[:, None], None, (0, .22)), Shape(er, lambda k: lerp(furry(p[k], f[k], FUR0, FUR1, FUR2), np.array([196, 160, 150.]), .8 * step(.010, -.004, inn[k])), None, FUR), Shape(le - .043, iris(q, .043, ((190, 250, 255), (92, 196, 226), (30, 104, 150), (14, 34, 60)), (1., 1.), .44, (8, 10, 16), .75), None, (0, .04)), Shape(lids(q, .043, .016, .024, .42, .009, 4.), BLACK * 1.3, None, (0, .4))]
def lie(p): x, y, z = p.T; f = np.stack([x * .25, -np.ones(len(p)), -.30 * np.ones(len(p))], 1); return f
def pelt(p):
    f = lie(p); d = flesh(p); feet = limbs(p)[3]; nl = np.minimum(feet[0][1], feet[1][1]); return [Shape(d - .0060 * strands(p, f, 12, 4, 6), lambda k: furry(p[k], f[k], FUR0, FUR1, FUR2) * (.88 + .12 * step(.1, .9, p[k, 1]))[:, None], lambda k: np.clip(.42 - .5 * hair(p[k], f[k]), 0, 1), FUR), Shape(nl, PADC, None, (0, .35))]
def shag(name, keep, L, seed, box, room, faces, bone, rads=(.024, .036), gap=.048, n=9000): return tufts(name, flesh, keep, lambda q, o: unit(lie(q) + .25 * o), lambda q: L + 0 * q[:, 0], rads, n, seed, box, gap, room, faces, bone, (FUR0 * 1.08, FUR1, FUR2), .0100)
# ---- the cowl, in the northern way
STARP = ["....#....", "#...#...#", ".#..#..#.", "..#.#.#..", "...###...", "#########", "...###...", "..#.#.#..", ".#..#..#.", "#...#...#", "....#...."]; STARP = np.array([[c == '#' for c in r] for r in STARP])
def cowl(p):
    q = p - [0, 2.22, .13]; up = unit(np.array([0, .92, .30])); h = q @ up; f = q @ unit(np.array([0, -.30, .92])); x = q[:, 0]; a = np.arctan2(x, f); base = .315 - .34 * h + .035 * np.cos(a) + .018 * np.sin(a * 5 + h * 9) * step(.05, -.15, h); r = np.hypot(x, f); d = np.maximum(np.abs(r - base) - .034, np.abs(h - .0) - .205); roll = np.hypot(r - (.315 - .34 * .19 + .035 * np.cos(a)), h - .195) - .062; d = melt(d, roll, .02); d = np.minimum(d, np.hypot(r - (.315 + .34 * .20 + .035 * np.cos(a) + .018 * np.sin(a * 5 - 1.8)), h + .200) - .044)
    N = 126; rows = .0165; s = a * N / (2 * np.pi); v = h / rows; col = np.floor(s); cen = s - col - .5; vv = v + np.abs(cen) * 1.1; row = np.floor(vv); sh = np.sqrt(np.clip(1 - (2 * np.abs(cen) - .5)**2 * 3.2, 0, 1)) * (.55 + .45 * np.sin(np.pi * (vv - row))); rib = (h > .155) | (h < -.165); rb = np.abs(np.cos(s * np.pi / 2)); d = d - np.where(rib, .010 * rb, .006 * sh)
    def paint(k):
        i, j = col[k].astype(int), row[k].astype(int); u = i % 14; w = j + 5; star = np.zeros(len(k), bool); ok = (u < 9) & (w >= 0) & (w < 11); star[ok] = STARP[w[ok], u[ok]]; dot = (u >= 9) & ((u - 11)**2 + (w - 5)**2 <= 1); c = np.where((star | dot)[:, None], WOOL, NAVY); b1 = np.isin(w, (-3, 13)); c = np.where(b1[:, None], np.where((i % 4 < 2)[:, None], RED, WOOL), c); c = np.where((np.isin(w, (-2, 12)))[:, None], RED * .95, c); c = np.where(rib[k][:, None], np.where((np.abs(h[k]) > .185)[:, None], NAVY * 1.15, RED), c); return c * (.72 + .36 * np.where(rib[k], rb[k], sh[k]) + .05 * speck(p[k], 40))[:, None]
    return [Shape(d, paint, lambda k: .7 * (1 - np.where(rib[k], rb[k], sh[k])), (0, .95))]
# ---- the harness
def harness(p):
    s = limb(p, TRUNK, TR, 9)[0]; s = melt(s, ellipsoid(p, (0, 1.30, .14), (.44, .46, .42)), .10); s = melt(s, ellipsoid(fold(p), (.30, 2.02, .02), (.25, .22, .24)), .10); x, y, z = p.T
    n1 = unit(np.array([.62, .78, .05])); u1 = p @ n1 - np.array([0, 1.58, 0]) @ n1; belt = y - 1.02 - .05 * np.cos(np.arctan2(x, z)); st = np.minimum(np.abs(u1) - .066, np.abs(belt) - .080); d = np.maximum(np.abs(s - .030) - .016, st) - .006; ed = np.where(np.abs(belt) < .09, .080 - np.abs(belt), .066 - np.abs(u1)); br = np.full(len(p), 9.); a = np.arctan2(x, z)
    q = p - np.array([0, 1.075, .585]); bk = np.maximum(np.maximum(np.maximum(np.abs(q[:, 0]) - .125, np.abs(q[:, 1]) - .110), -np.maximum(np.abs(q[:, 0]) - .080, np.abs(q[:, 1]) - .065)), np.abs(q[:, 2] - .02) - .024) - .008; bk = np.minimum(bk, limb(p, [(-.09, 1.075, .615), (.09, 1.075, .622)], (.016, .013), 3)[0])
    k_ = np.round(a / .30) * .30; sp = np.sqrt((np.sin(a - k_) * np.hypot(x, z))**2 + belt**2 + (s - .046)**2) - .026; studs = np.where(np.abs(a) > .35, sp, 9.)
    return [Shape(d, lambda k: lerp(LEATH * (.95 + .22 * bumps(p[k], 6) + .10 * speck(p[k], 26))[:, None], LEATH * 1.7, .8 * step(.006, .002, np.abs(ed[k] - .016)) * (np.sin((a[k] * 40 + y[k] * 60)) > -.2)), lambda k: .5 * step(.006, .001, np.abs(ed[k] - .016)), (0, .5)), Shape(np.minimum(bk, studs), lambda k: beaten(p[k], BRASS, .02, .35, 1.), None, METAL)]
# ---- the lens: a bull's eye in rings of prisms, brass between, held by its strap
def lens(p):
    q = lin(p); x, y, z = q.T; r = np.hypot(x, y); a = np.arctan2(y, x); E = np.array([0, .150, .245, .340, .430, .515, .595]); i = np.clip(np.searchsorted(E, r) - 1, 0, 5); f = np.clip((r - E[i]) / (E[i + 1] - E[i]), 0, 1); face = np.where(i == 0, .085 + .075 * np.sqrt(np.clip(1 - (r / .165)**2, 0, 1)), .045 + .095 * f * (1 - .06 * i)); g = np.maximum(np.maximum(z - face, -.015 - z), r - .598) * .72; pan = np.maximum(np.hypot(r / 1., (z + .015) * 1.9) - .60, z + .010); ringd = np.min([np.hypot(r - e, z - (.095 if e < .2 else .085)) - .016 for e in E[1:-1]], 0); rim = np.maximum(np.abs(r - .630) - .038, np.abs(z - .02) - .085) - .010; sp = (a + np.pi / 6) % (np.pi / 3) - np.pi / 6; bars = np.maximum(np.hypot(np.abs(r * np.sin(sp)), z - .125 - .02 * np.cos(r * 5)) - .016, np.maximum(.16 - r, r - .63)); bolts = np.hypot(np.hypot((r - .63), r * np.sin((a + np.pi / 12) % (np.pi / 6) - np.pi / 12)), z - .110) - .022; metal = np.minimum(np.minimum(np.minimum(rim, ringd), np.minimum(bars, bolts)), np.minimum(pan, np.hypot(r - .165, z - .10) - .018)); strap = np.maximum(np.hypot(np.hypot(x, (z + .30) * 1.0) - .175, 0) - .018, np.abs(y) - .055) - .004; strap = np.maximum(strap, z + .24)
    def glass(k): t = r[k] / .6; core = step(.17, .03, r[k]); c = ramp(np.clip(t * 1.05, 0, 1), FLAME * 1.0, (236, 255, 214), GLASS * 1.02, (90, 196, 190), (44, 140, 160)); c = lerp(c, np.array([20, 84, 100.]), .55 * step(.22, .0, f[k]) * (i[k] > 0)); c = lerp(c, (240, 255, 246), .7 * step(.80, .97, f[k]) * (i[k] > 0)); return c, np.clip(1.05 - 1.1 * t + .25 * f[k], .10, 1.1)
    return [Shape(g, glass, lambda k: .5 * step(.08, .0, f[k]), (0, .06)), Shape(metal, lambda k: lerp(beaten(p[k], BRASS, .022, .35, 1.), np.array([92, 150, 124.]), .35 * step(.25, .75, bumps(p[k], 5) + .4 * speck(p[k], 14))), lambda k: dents(p[k], .025) * .25, METAL), Shape(strap, LEATH, None, (0, .55))]
# ---- the anchor and its chain
def anchor(p):
    q = p - AO; h = q @ AX; s1 = unit(np.cross(AX, unit(np.array([.10, .55, .83])))); s2 = np.cross(AX, s1); x, y = q @ s2, q @ s1; X = np.stack([x, y, h], 1); sh = limb(X, [(0, 0, -.62), (0, 0, .2), (0, 0, 1.15)], (.046, .054, .066), 5)[0]; ring = np.hypot(np.hypot(y, h + .745) - .100, x) - .028; stock = limb(X, [(0, -.36, -.52), (0, 0, -.52), (0, .36, -.52)], (.036, .050, .036), 5)[0]; knobs = np.linalg.norm(np.stack([x, np.abs(y) - .37, h + .52], 1), axis=1) - .058; m = np.stack([x, np.abs(y), h], 1); arm = limb(m, [(0, 0, 1.16), (0, .26, 1.10), (0, .42, .90), (0, .49, .66)], (.082, .070, .056, .044), 8)[0]; fl = m - [0, .45, .74]; fd = unit(np.array([0, .34, -.94])); fn = np.array([0, .94, .34]); u, w = fl @ fd, fl @ fn; pl = np.maximum(np.hypot(np.maximum(np.abs(x) - .070 * np.clip(1 - .3 * u / .15, .4, 1.2), 0), np.maximum(np.abs(u) - .080, 0)) - .042, np.abs(w + .035) - .022) - .006
    d = np.minimum(np.minimum(melt(sh, arm, .05), melt(ring, stock, .02)), np.minimum(knobs, pl)); rust = step(.05, .55, bumps(p, 4.5) + .5 * speck(p, 11))
    return [Shape(d - .004 * bumps(p, 12), lambda k: lerp(beaten(p[k], IRON, .045, .5), np.array([150, 78, 44.]) * (.9 + .3 * speck(p[k], 24))[:, None], .85 * rust[k]), lambda k: dents(p[k], .04) * .4, (.45, .55))]
CH = curve([AO - AX * .84, AO - AX * .98 + [.05, -.06, .02], (-.42, 1.02, .78), (-.12, .92, .74), (.06, 1.0, .66)], 14)
def chainmail(p):
    d = np.full(len(p), 9.); c = CH; s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))]; n = int(s[-1] / .098); T_ = unit(np.gradient(c, axis=0))
    for i in range(n + 1):
        u = i * s[-1] / n; o = np.array([np.interp(u, s, c[:, k]) for k in range(3)]); t = unit(np.array([np.interp(u, s, T_[:, k]) for k in range(3)])); w = np.linalg.norm(p - o, axis=1) < .16
        if not w.any(): continue
        b = unit(np.cross(t, [.3, .2, 1.])); e = np.cross(t, b) if i % 2 else b; q = p[w] - o; a, x = q @ t, q @ e; y = q @ np.cross(t, e); d[w] = np.minimum(d[w], np.hypot(np.hypot(np.maximum(np.abs(a) - .032, 0), x) - .034, y) - .0145)
    return [Shape(d, lambda k: lerp(beaten(p[k], IRON * 1.1, .02, .4), np.array([150, 78, 44.]), .6 * step(.1, .6, bumps(p[k], 6))), None, (.5, .5))]
BONES = Bones(dict(neck=(None, (0, 2.10, .06), .20), head=('neck', (0, 2.36, .18), .20), jaw=('head', (0, 2.4, .4), .0), leg_fl=(None, ARML[0], .28), leg_fr=(None, ARMR[0], .28), leg_bl=(None, LEG[1][0], .34), leg_br=(None, LEG[-1][0], .34), tail=(None, (0, .98, -.46), .1), tail_tip=('tail', (0, .98, -.55), .08)))
def bend(p):
    a, b, l, feet = limbs(p); s = p[:, 0] > 0; T_ = limb(p, TRUNK, TR, 9)[0]; ar = np.minimum(a, b); ka = step(.0, .14, T_ - ar) * (p[:, 1] > 1.15); kl = step(.98, .72, p[:, 1]); n = step(2.20, 2.40, p[:, 1]) * (1 - ka); return dict(leg_fl=ka * s, leg_fr=ka * ~s, leg_bl=kl * s * (1 - ka), leg_br=kl * ~s * (1 - ka), neck=n)
def parts():
    ru = lambda q: (q[:, 1] < 1.0) & (q[:, 1] > .30); arm = lambda q: (np.abs(q[:, 0]) > .56) & (q[:, 1] > 1.35) & (q[:, 2] < .45); back = lambda q: (q[:, 2] < -.12) & (q[:, 1] > .8) & (np.abs(q[:, 0]) < .5)
    return [forge('pelt', pelt, (-1.2, 0, -.9), (1.2, 2.6, 1.2), .0120, 40000, bend, detail=.9, wear=(0, .05)), forge('head', head, (-.45, 2.15, -.1), (.45, 3.1, .95), .0072, 17000, 'head', detail=1.45, wear=(0, .06)), shag('thighs', ru, .17, 3, ((-.8, .25, -.7), (.8, 1.05, .6)), ((-1., .0, -1.), (1., 1.3, .9)), 13000, bend), shag('sleeves', arm, .16, 5, ((-1.2, 1.3, -.3), (1.2, 2.2, .5)), ((-1.35, 1.05, -.5), (1.35, 2.4, .8)), 11000, bend), shag('back', back, .18, 7, ((-.6, .7, -.8), (.6, 2.2, 0)), ((-.8, .4, -1.1), (.8, 2.5, .2)), 12000, bend),
        forge('cowl', cowl, (-.55, 1.85, -.4), (.55, 2.65, .65), .0068, 20000, 'neck', soft=.002, detail=1.9, wear=(0, .10)), forge('harness', harness, (-.75, .75, -.75), (.75, 2.35, .75), .0082, 12000, 'body', soft=.004, detail=1., wear=(0, .15)), forge('lens', lens, (-.1, .7, .45), (1.5, 2.25, 1.45), .0074, 24000, 'leg_fl', soft=.003, detail=1.25, wear=(.15, .15)), forge('anchor', anchor, (-1.9, .9, -1.1), (.3, 3.3, 1.5), .0098, 11000, 'leg_fr', soft=.006, detail=1., wear=(.25, .3)), forge('chain', chainmail, (-1., .75, .3), (.3, 1.75, 1.45), .0070, 9000, 'leg_fr', detail=.9, wear=(.2, .25))]
if __name__ == '__main__': run(parts, BONES, (), 3.2, faces=175000)
