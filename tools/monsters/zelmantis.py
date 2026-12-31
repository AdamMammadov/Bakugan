"""
Zelmantis, the wanderer of the bamboo wood: a mantis taller than a man, its limbs jointed like canes, that goes from village to
village with a straw hat over its eyes and a saffron scarf in the wind. Its two long arms end in blades of old jade, kept blunt,
for it has never needed the edge; on its back it opens a pair of paper fans with bamboo brushed on them in ink.
"""
from creature import *

JADE, CANE, CELA, MOSSY, STRAW, DRY = np.array([58, 142, 84.]), np.array([122, 176, 84.]), np.array([192, 220, 172.]), np.array([26, 72, 50.]), np.array([222, 190, 116.]), np.array([150, 108, 58.])
SAFF, EMBER, PAPER, INK, STONE = np.array([240, 158, 36.]), np.array([196, 84, 26.]), np.array([244, 236, 210.]), np.array([26, 56, 44.]), np.array([152, 214, 182.])
GLOSS, CLOTH, POLISH = (0, .36), (0, .82), (0, .12)
THOR = [(0, 1.02, -.34), (0, 1.22, -.16), (0, 1.60, .06), (0, 2.00, .24), (0, 2.20, .33)]; TR = (.150, .185, .135, .125, .085)
ABD = [(0, 1.14, -.24), (0, 1.08, -.62), (0, .94, -1.04), (0, .84, -1.44), (0, .90, -1.78)]; AR = (.150, .270, .285, .200, .075)
HO = np.array([0, 2.40, .47])
def long(L): L = np.array(L, float); return np.linalg.norm(np.diff(L, axis=0), axis=1).sum()
def cane(d, t, L, r, gap=.30, off=0.):
    """A limb of bamboo: a raised ring at every joint, the wood waisted between."""
    s = t * L / gap + off; e = np.abs((s + .5) % 1 - .5) * gap; return d - r * (.26 * np.exp(-(e / .016)**2) - .10 * np.exp(-((e - .034) / .018)**2)), s, e
def woody(p, s, e, lit=1.):
    def paint(k):
        g = rnd(np.floor(s[k] + .5), 3); c = ramp(np.clip(.30 + .35 * g + .22 * bumps(p[k], 4) + .22 * (s[k] % 1), 0, 1), MOSSY * 1.5, JADE, CANE, CANE * 1.2); c = lerp(c, CELA, .75 * np.exp(-((e[k] - .030) / .012)**2)); c = lerp(c, MOSSY * .8, .8 * np.exp(-((e[k] - .004) / .009)**2)); return c * lit
    return paint
# ---- the arms: hip, cane, and the long jade blade folded forward from its end
ARM = [(.12, 2.02, .26), (.40, 1.60, .52), (.60, 1.94, .98)]; EL = np.array(ARM[2]); BW = unit(np.array([-.12, -.82, .56])); BN = unit(np.cross(BW, [1., 0, .1])); BS = np.cross(BN, BW); BL = 1.06
WALK = [[(.10, 1.20, -.14), (.62, 1.56, .16), (.94, .74, .44), (1.02, .06, .66)], [(.10, 1.10, -.32), (.74, 1.48, -.62), (1.06, .70, -.98), (1.24, .06, -1.24)]]
def blade(m):
    q = m - EL; z = q @ BW; x = q @ BS; y = q @ BN; y = y - .16 * np.clip(z / BL, 0, 1.1)**2; t = np.clip(z / BL, 0, 1); w = (.050 + .070 * np.sin(np.pi * np.clip(t * .86 + .08, 0, 1))**.8) * 1.0; r = np.hypot(np.maximum(np.maximum(z - BL + .10, -z), 0) * .75, y); th = .034 * np.clip(1 - .55 * np.clip((y / w + .4), 0, 1), .3, 1); return np.maximum(np.maximum(r - w, np.abs(x) - th), -.02 - z) * .8 - .010, t, y / w
def arms(p):
    m = fold(p); a, u = limb(m, ARM, (.072, .062, .074), 8); a, s, e = cane(a, u, long(ARM), .066, .24, .3); b, t, v = blade(m); cuff = np.maximum(np.abs(np.linalg.norm(m - EL - BW * .05, axis=1) - .0) - .088, -9); wrap = np.maximum(b - .014, np.abs(t * BL - .17) - .085); tie = np.abs(((t * BL) / .021) % 1 - .5) * 2
    def jade(k): c = ramp(np.clip(.55 + .40 * bumps(p[k], 3.2) + .12 * speck(p[k], 9), 0, 1), JADE * .9, STONE * .82, STONE, np.array([226, 244, 224.])); c = lerp(c, np.array([236, 250, 232.]), .7 * step(.35, .8, v[k])); vein = np.abs(bumps(p[k], 5.5)); return lerp(c, JADE * .7, .55 * step(.09, .02, vein)), .10 + .10 * step(.4, .9, v[k])
    return [Shape(np.minimum(a, cuff), woody(p, s, e), lambda k: .7 * np.exp(-(e[k] / .006)**2), GLOSS), Shape(b, jade, lambda k: .4 * np.exp(-((v[k] - .30) / .05)**2), POLISH), Shape(wrap, lambda k: lerp(SAFF * .95, EMBER, step(.55, .15, tie[k])), lambda k: .8 * step(.4, .1, tie[k]), CLOTH)]
def legs(p):
    m = fold(p); best = np.full(len(p), 9.); S, E = np.zeros(len(p)), np.zeros(len(p))
    for L in WALK: d, u = limb(m, L, (.078, .062, .046, .030), 9); d, s, e = cane(d, u, long(L), .050, .27, .15); f = ellipsoid(m, np.array(L[3]) + [.02, -.012, .03], (.060, .048, .085)); d = np.minimum(d, f); w = d < best; best, S, E = np.where(w, d, best), np.where(w, s, S), np.where(w, e, E)
    return [Shape(best, woody(p, S, E), lambda k: .7 * np.exp(-(E[k] / .006)**2), GLOSS)]
# ---- trunk and tail
TA = Tube(ABD, AR, [(0, 1, 0)] * 5, 10)
def trunk(p):
    d, u = limb(p, THOR, TR, 9); d, s, e = cane(d, u, long(THOR), .13, .27, .2); da, t, a, v = TA.at(p); sg = t * 8; f = sg % 1; da = da - .030 * (1 - f)**1.4 * np.clip(t * 9, 0, 1) + .004; low = step(1.9, 2.3, np.abs(a)); n = np.floor(sg)
    def tail_(k): c = ramp(np.clip(1 - f[k] + .18 * bumps(p[k], 6), 0, 1), MOSSY * 1.3, JADE * .95, CANE * 1.05, CELA); st = np.abs(np.sin(a[k] * 9)); c = lerp(c, MOSSY * 1.2, .35 * step(.25, .05, st) * step(.1, .5, f[k])); c = lerp(c, CELA * 1.03, low[k] * .85); return lerp(c, MOSSY * .6, step(.93, .99, f[k]) * .8)
    return [Shape(d, woody(p, s, e), lambda k: .7 * np.exp(-(e[k] / .007)**2), GLOSS), Shape(da, tail_, lambda k: np.maximum(step(.92, .99, f[k]), .35 * step(.2, .05, np.abs(np.sin(a[k] * 9)))), GLOSS)]
# ---- the head under its hat
def skull(m): d = melt(ellipsoid(m, HO + [0, .02, -.02], (.185, .115, .130)), ellipsoid(m, HO + [0, -.15, .070], (.070, .130, .075)), .10); return melt(d, ellipsoid(m, HO + [.150, .050, .030], (.095, .100, .095)), .05)
EC, ein, EM = seat(skull, HO + [.215, .055, .075], (.74, .10, .66), .055)
def head(p):
    m = fold(p); d = skull(m); q = ein(m); le = np.linalg.norm(q, axis=1); d = -melt(-d, le - .112, .010); L = m - HO; jaw = limb(m, [HO + [.050, -.215, .120], HO + [.075, -.300, .150], HO + [.030, -.345, .175]], (.026, .022, .014), 4)[0]; pal = limb(m, [HO + [.024, -.255, .125], HO + [.030, -.350, .120]], (.014, .012), 3)[0]; an = limb(m, [HO + [.055, .060, .115], HO + [.16, .105, .42], HO + [.42, .02, .80], HO + [.80, -.16, .96]], (.017, .013, .011, .012), 10); feel = np.minimum(an[0], np.linalg.norm(m - HO - [.80, -.16, .96], axis=1) - .026); eg, ei = grain(.019, 5).at(p); f3 = np.linalg.norm(L - [0, .085, .115], axis=1) - .020; crease = np.abs(L[:, 0] - .055 + .22 * (L[:, 1] + .1)) + 9 * (L[:, 1] > .02)
    def paint(k): c = ramp(np.clip(.55 + .3 * bumps(p[k], 6) + 1.1 * L[k, 1], 0, 1), CELA * .95, CANE, JADE * 1.05, JADE * .85); c = lerp(c, MOSSY, .85 * step(.135, .116, le[k])); return lerp(c, CELA * 1.05, .7 * step(.016, .006, crease[k]) * (le[k] > .13))
    def eye(k): n = q[k] / np.maximum(le[k], 1e-6)[:, None]; w = np.arccos(np.clip(n[:, 2], -1, 1)); c = ramp(np.clip(w / 1.5, 0, 1), (255, 236, 150), (250, 196, 74), (214, 132, 40), (120, 74, 34)); c = c * (.86 + .14 * step(.0, .004, eg[k]))[:, None]; pu = np.hypot((n[:, 0] + .27) / .30, (n[:, 1] + .04) / .42); c = lerp(c, (16, 22, 16), step(1.08, .86, pu)); gl = np.hypot(n[:, 0] + .37, n[:, 1] - .18) < .085; return np.where(gl[:, None], (255, 255, 246), c), np.where(pu < 1, .0, .42)
    return [Shape(d, paint, lambda k: .5 * step(.010, .002, crease[k]), GLOSS), Shape(le - .108, eye, None, (0, .08)), Shape(lids(q, .108, .040, .085, .30, .012, 1.5), lambda k: ramp(np.clip(.5 + .4 * bumps(p[k], 9), 0, 1), MOSSY, JADE * .8, JADE), None, GLOSS), Shape(np.minimum(jaw, pal), CANE * 1.05, None, GLOSS), Shape(feel, lambda k: ramp(an[1][k], JADE, DRY, EMBER), None, GLOSS), Shape(f3, (255, 226, 130), None, (0, .1))]
# ---- hat, scarf
HU = unit(np.array([.05, .95, -.16])); HP = HO + [.0, .120, -.05]; hin, HM = frame(HP, HU)
def hat(p):
    q = hin(p); x, y, h = q.T; r = np.hypot(x, y); a = np.arctan2(y, x); R = .74 + .012 * np.sin(a * 5 + 1) + .008 * np.sin(a * 13); prof = .37 * (1 - np.clip(r / .74, 0, 1.2)**.92) - .035 * np.clip(r / .74, 0, 1.2)**4; nick = np.maximum(np.abs(((a - 1.05 + np.pi) % (2 * np.pi)) - np.pi) * r - .050 * step(.52, .74, r), .52 - r); d = np.maximum(np.maximum(np.abs(h - prof) * .88 - .017, r - R), -nick); rib = np.abs(((a * 26 / (2 * np.pi)) % 1) - .5) * 2; ring = np.abs(((r / .062) % 1) - .5) * 2; n1, n2 = np.floor(a * 26 / (2 * np.pi)), np.floor(r / .062); over = ((n1 + n2) % 2 > 0); hump = np.where(over, np.sqrt(np.clip(1 - rib**2, 0, 1)), np.sqrt(np.clip(1 - ring**2, 0, 1))); d = d - .006 * hump; hem = np.hypot(r - R + .010, h - (.37 * (1 - (R / .74)**.92) - .035 * (R / .74)**4)) - .024; hem = np.maximum(hem, -nick); knob = np.minimum(spun(r, h, [(0, .33), (.060, .335), (.050, .375), (.022, .392), (.030, .415), (0, .430)]), 9)
    cord = np.full(len(p), 9.); m = fold(p); cord = limb(m, [HO + [.245, .165, -.02], HO + [.235, -.05, -.03], HO + [.120, -.26, .02], HO + [0, -.335, .05]], (.014, .014, .014, .014), 8)[0]; cord = np.minimum(cord, np.minimum(np.linalg.norm(p - HO - [0, -.345, .065], axis=1) - .028, limb(p, [HO + [0, -.345, .065], HO + [.03, -.43, .10], HO + [.02, -.52, .09]], (.013, .013, .022), 5)[0]))
    def straw(k): u = rnd(n1[k] * 7 + n2[k] * 3, 1); c = ramp(np.clip(.25 + .5 * u + .25 * bumps(p[k], 4), 0, 1), DRY * 1.05, STRAW * .85, STRAW, STRAW * 1.12); c = lerp(c, DRY * .6, .55 * step(.45, .0, hump[k])); return lerp(c, DRY * .55, .6 * (h[k] < prof[k] - .008))
    return [Shape(d, straw, lambda k: .7 * step(.4, .0, hump[k]), (0, .75)), Shape(np.minimum(hem, knob), lambda k: lerp(DRY * .9, STRAW * .8, step(-.3, .3, np.sin(a[k] * 60 + h[k] * 90))), lambda k: .6 * step(.3, .7, np.sin(a[k] * 60 + h[k] * 90)), (0, .8)), Shape(cord, EMBER * 1.05, None, CLOTH)]
def scarves():
    g = np.random.default_rng(4); C, S, H = [], [], []; t = np.linspace(0, 1, 70)
    for L, w in (([(-.10, 2.16, .10), (-.42, 2.22, -.18), (-.86, 2.08, -.42), (-1.30, 2.24, -.60), (-1.74, 2.12, -.92)], .150), ([(-.08, 2.10, .10), (-.30, 1.98, -.26), (-.66, 1.78, -.52), (-1.02, 1.80, -.86), (-1.36, 1.60, -1.10)], .125)):
        c = curve(L, 14); u = np.linspace(0, 1, len(c)); c = np.stack([np.interp(t, u, c[:, k]) for k in range(3)], 1); T = unit(np.gradient(c, axis=0)); up = unit(np.array([.10, 1., .15]) - (T @ [.10, 1., .15])[:, None] * T); Q = np.cross(T, up); ph = g.uniform(0, 6); tw = .55 * np.sin(t * 9 + ph) * t; C.append(c + Q * (.075 * np.sin(t * 15 + ph) * t)[:, None]); S.append(up * np.cos(tw)[:, None] + Q * np.sin(tw)[:, None]); H.append(w * (.42 + .58 * step(0, .22, t)))
    return Strips(np.array(C), np.array(S), np.array(H), .011)
SCARF = scarves(); NO = np.array([0, 2.13, .29]); nin, NM = frame(NO, unit(np.array([0, .93, .36])))
def scarf(p):
    q = nin(p); r = np.hypot(q[:, 0], q[:, 1]); a = np.arctan2(q[:, 1], q[:, 0]); h = q[:, 2] + .020 * np.sin(a * 2 + 1); folds = np.sin(h * 95 + 1.6 * np.sin(a * 2) + a); d = np.hypot((r - .118 - .022 * np.sin(a + 1.2)), h * .72) - .078 - .010 * folds; kn = np.linalg.norm((p - np.array([-.12, 2.14, .16])) * [1, .85, 1], axis=1) - .072; e, t, v, i = SCARF.at(p, 9); wh = np.minimum(d, e); on = e < d
    def paint(k):
        c = ramp(np.clip(.5 + .35 * bumps(p[k], 4) + .3 * folds[k] * ~on[k], 0, 1), EMBER * 1.05, SAFF * .92, SAFF, SAFF * 1.08); L = np.where(i[k] == 0, 2.0, 1.6); X, Y = t[k] * L / .16, v[k] * .9; c1 = np.hypot((X % 1 - .5) * .16 / .115, (Y - .32 * np.where(np.floor(X) % 2 > 0, 1, -1))); ring = np.minimum(np.abs(c1 - .34), np.abs(c1 - .16)); c = lerp(c, PAPER, .92 * step(.075, .045, ring) * on[k] * (t[k] > .12)); c = lerp(c, EMBER * .9, on[k] * np.maximum(step(.86, .92, np.abs(v[k])), step(.955, .965, t[k]))); return c
    return [Shape(np.minimum(melt(wh, kn, .02), 9), paint, lambda k: np.where(on[k], 0, .5 * step(.2, -.8, folds[k])), CLOTH)]
# ---- the fans, and the narrow leaf cases that cover the tail
FO, FW = np.array([.09, 1.72, .0]), unit(np.array([.80, .36, -.62])); FN = unit(np.cross(np.cross(FW, [-.30, .55, .80]), FW)); FS = np.cross(FN, FW); SPAN, NR = .84, 11
def strokes(x, y, A):
    d = np.full(len(x), 9.)
    for a, b, w, l, k in A:
        c, s = np.cos(w), np.sin(w); u, v = (x - a) * c + (y - b) * s, -(x - a) * s + (y - b) * c; t = np.clip(u / l, 0, 1); d = np.minimum(d, np.hypot(np.maximum(np.maximum(-u, u - l), 0), v - .10 * l * t * t) - k * np.sin(np.pi * np.clip(t * .9 + .08, 0, 1))**.8)
    return d
def ink(seed):
    g = np.random.default_rng(seed); A = []
    for a, b, w in ((-.62, .62, 1.0), (.10, .55, 1.35), (.42, .78, 1.9)):
        A += [(a, b, w, .52, .010)]; 
        for i in range(6): t = g.uniform(.25, 1.); x, y = a + np.cos(w) * .52 * t, b + np.sin(w) * .52 * t; A.append((x, y, w + g.choice([-1, 1]) * g.uniform(.5, 1.25), g.uniform(.15, .27), g.uniform(.017, .026)))
    return A
INKS = {1: ink(3), -1: ink(8)}
def fans(p):
    m = fold(p); q = m - FO; x, y, z = q @ FS, q @ FN, q @ FW; r = np.hypot(x, z); a = np.arctan2(x, z); f = (a / SPAN + 1) / 2 * (NR - 1); near = np.clip(np.round(f), 0, NR - 1); an = (near / (NR - 1) * 2 - 1) * SPAN; tri = np.abs(f - near) * 2; y = y + .10 * (r / 1.4)**2; pl = .040 * (r / 1.3) * (tri - .5); R = 1.42 - .05 * np.abs(a); d = np.maximum(np.maximum(np.abs(y - pl) * .8 - .0085, (np.abs(a) - SPAN) * r), np.maximum(r - R, .60 - r)); lat = r * np.sin(a - an); rib = np.maximum(np.hypot(np.maximum(np.abs(lat) - .012 - .010 * step(.7, .1, r), 0), np.maximum(np.abs(y + .020 * (r / 1.3)) - .008, 0)) - .006, np.maximum(r - .985 * R, -z)); ends = np.hypot(np.maximum(np.abs(r * np.sin(np.abs(a) - SPAN)) - .020, 0), np.maximum(np.abs(y) - .014, 0)) - .012; ends = np.maximum(ends, np.maximum(r - R - .012, -z)); pin = np.linalg.norm(q, axis=1) - .062; s = p[:, 0] > 0
    def paint(k):
        c = PAPER * (.98 + .03 * bumps(p[k], 5) - .07 * tri[k])[:, None]; X, Y = x[k], z[k]; t = r[k] / R[k]; c = lerp(c, np.array([176, 212, 178.]), .85 * step(.70, .44, t)); c = lerp(c, np.array([250, 206, 122.]), .35 * step(.62, .90, t)); e = np.where(s[k], strokes(X, Y, INKS[1]), strokes(X, Y, INKS[-1])); c = lerp(c, INK * (1.2 + .8 * rnd(np.floor(X * 9) + np.floor(Y * 7), 1))[:, None], .95 * step(.004, -.003, e)); sun = np.hypot(X - .30, Y - .98) < .135; c = np.where((sun & (e > 0) & s[k])[:, None], np.array([214, 82, 40.]), c); return lerp(c, SAFF * .95, step(.945, .955, t))
    return [Shape(d, paint, lambda k: .5 * (step(.12, .02, tri[k]) + step(.90, .98, tri[k])), (0, .72)), Shape(np.minimum(rib, ends), lambda k: ramp(np.clip(.5 + .5 * bumps(p[k] * [3, 3, 3], 3), 0, 1), DRY * .8, DRY * 1.1, STRAW * .85), None, (0, .4)), Shape(pin, lambda k: beaten(p[k], (196, 150, 74), .02, .3, 1.), None, (.5, .35))]
KO, KW = np.array([.085, 1.50, -.12]), unit(np.array([.17, -.30, -.94])); KN = unit(np.cross(np.cross(KW, [.42, .9, 0]), KW)); KS = np.cross(KN, KW)
def cases(p):
    m = fold(p); q = m - KO; x, y, z = q @ KS, q @ KN, q @ KW; t = np.clip(z / 1.72, 0, 1); w = .035 + .205 * np.sin(np.pi * np.clip(t * .93 + .02, 0, 1)**.75)**.8; y = y - .10 * np.sin(np.pi * t) + 1.1 * x * x - .012 * t; d = np.maximum(np.maximum(np.abs(x) - w, np.abs(y) - .014) * .85, np.maximum(-z - .02, z - 1.72)); rib = np.abs(x + .10 * w); ve = np.abs(((z * 9 - np.abs(x + .1 * w) * 7) % 1) - .5) * 2; d = d - .010 * np.exp(-(rib / .012)**2)
    def paint(k): c = ramp(np.clip(.45 + .30 * bumps(p[k], 4) + .5 * (np.abs(x[k]) / w[k] - .5), 0, 1), MOSSY * 1.6, JADE, JADE * 1.15, CANE * 1.1); c = lerp(c, CELA, .55 * step(.14, .04, ve[k])); c = lerp(c, CELA * 1.05, .85 * step(.014, .006, rib[k])); return lerp(c, STRAW, .7 * step(.90, .98, np.abs(x[k]) / w[k]))
    return [Shape(d, paint, lambda k: .45 * step(.12, .02, ve[k]), (0, .42))]
BONES = Bones(dict(neck=(None, (0, 2.12, .29), .20), head=('neck', (0, 2.28, .38), .22), jaw=('head', (0, 2.2, .5), .0), leg_fl=(None, ARM[0], .20), leg_fr=(None, np.array(ARM[0]) * [-1, 1, 1], .20), leg_bl=(None, (.10, 1.16, -.22), .25), leg_br=(None, (-.10, 1.16, -.22), .25), wing_l=(None, FO, .2), wing_r=(None, FO * [-1, 1, 1], .2), tail=(None, (0, 1.10, -.50), .25), tail_tip=('tail', (0, .92, -1.10), .25)))
def side(a, b): return lambda p: {a: (p[:, 0] > 0) * 1., b: (p[:, 0] <= 0) * 1.}
def trunkbend(p): h = step(2.08, 2.22, p[:, 1]); t = step(-.36, -.62, p[:, 2]); e = step(-.95, -1.3, p[:, 2]); return dict(neck=h, tail=t * (1 - e), tail_tip=t * e)
def parts():
    return [forge('trunk', trunk, (-.4, .5, -2.), (.4, 2.4, .6), .0100, 17000, trunkbend, soft=.005, detail=1.1, wear=(0, .08)), forge('arms', arms, (-.85, .8, .05), (.85, 2.3, 1.9), .0088, 17000, side('leg_fl', 'leg_fr'), soft=.004, detail=1.1, wear=(0, .06)), forge('legs', legs, (-1.45, 0, -1.6), (1.45, 1.8, 1.), .0094, 16000, side('leg_bl', 'leg_br'), soft=.005, detail=.9, wear=(0, .08)), forge('head', head, (-1., 1.9, .1), (1., 2.8, 1.6), .0072, 18000, 'head', soft=.004, detail=1.5, wear=(0, .06)), forge('hat', hat, (-.9, 1.75, -.5), (.9, 3.1, 1.3), .0080, 22000, 'head', soft=.003, detail=1.2, wear=(0, .10)), forge('scarf', scarf, (-2., 1.3, -1.4), (.4, 2.6, .6), .0086, 13000, 'neck', detail=1.2, wear=(0, .05)),
        forge('fans', fans, (-1.75, 1., -1.6), (1.75, 3.2, .7), .0092, 34000, side('wing_l', 'wing_r'), soft=.003, detail=1.3, wear=(0, .06)), forge('cases', cases, (-.7, .5, -2.), (.7, 1.8, .2), .0088, 9000, 'body', detail=1., wear=(0, .06))]
if __name__ == '__main__': run(parts, BONES, (), 3.2, faces=170000)
