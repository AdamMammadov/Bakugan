"""
Cragmaul, the beast that carries its own hill: low, wide, four pillars for legs under a shell of bedded sandstone. Amber has
grown up through the shell along its spine and at its knees; a shield of the same stone stands behind its head, set about
with blunt horns; and its tail ends in a boulder, which is the maul it is named for.
"""
from creature import *

SAND, OCHRE, RUST, CREAM = np.array([200, 168, 122.]), np.array([178, 128, 76.]), np.array([140, 84, 52.]), np.array([224, 202, 162.])
HIDE, DARK, DUST, BONE = np.array([92, 68, 54.]), np.array([44, 33, 29.]), np.array([158, 130, 98.]), np.array([206, 190, 160.])
AMB, HONEY, RESIN = np.array([236, 132, 22.]), np.array([255, 206, 98.]), np.array([116, 48, 10.])

# ---- skins
CR, CHIP, LICH = grain(.190, 31), grain(.050, 4), grain(.120, 9)
def rock(d, p, k=1., bed=1., groove=None):
    """Weathered sandstone: laid down in beds, cracked, pitted, chipped at the edges, a few old rings of lichen."""
    h, i = CR.at(p / k); h = h * k; crack = (1 - step(.0015, .0075, h)) * step(-.20, .30, bumps(p, 3.6)); n, j = CHIP.near(p); pit = (1 - step(.006, .013, n)) * (rnd(j) > .62); y = p[:, 1] + .10 * p[:, 2] + .030 * bumps(p, 4.5); lay_ = np.sin(y * 62) * .5 + np.sin(y * 23 + 1.) * .5; l, w = LICH.near(p); r = .016 + .026 * rnd(w, 2); lic = (rnd(w, 5) > .86) * (1 - step(r * .8, r, l + .006 * bumps(p, 40)))
    d = d - .012 * step(0, .03, h) * rnd(i, 3) + .006 * crack - .0035 * lay_ * bed - .005 * bumps(p, 13)
    def paint(m):
        c = ramp(np.clip(.46 + .24 * lay_[m] * bed + .26 * bumps(p[m], 3.1) + .12 * speck(p[m], 30) + .10 * (rnd(i[m]) - .5), 0, 1), RUST, OCHRE, SAND, SAND * 1.06, CREAM); c = lerp(c, (112, 82, 58), .65 * crack[m]); c = lerp(c, (120, 88, 62), .55 * pit[m]); c = lerp(c, ramp(np.clip(l[m] / r[m], 0, 1), (150, 158, 122), (186, 190, 150)), .75 * lic[m]); return c if groove is None else c * (1 - .55 * groove[m])[:, None]
    return Shape(d, paint, lambda m: np.maximum(np.maximum(.85 * crack[m], .6 * pit[m]), np.maximum(.24 * step(0, .8, speck(p[m], 34)), 0 if groove is None else .8 * groove[m])), (0, .84))
def leather(d, p, size=.050):
    """Thick folded hide, grey-brown, with the dust of the road on it from the feet up."""
    w = wrinkle(p, size); return Shape(d + .006 * w, lambda m: lerp(ramp(np.clip(.55 + .28 * bumps(p[m], 4) + .15 * speck(p[m], 24) - .45 * w[m], 0, 1), DARK, HIDE, HIDE * 1.28), DUST, np.clip(.48 * step(.42, .0, p[m, 1]) + .22 * bumps(p[m], 2.3), 0, .6)), lambda m: np.maximum(.8 * w[m], .2 * step(0, .8, speck(p[m], 40))), (0, .70))
def bone(d, p, u, a=None):
    """Old horn: ribbed lengthwise, stained at the root, rubbed pale at the end."""
    s = speck(p * [1, 1, 1], 18); g = 0 * u if a is None else step(.55, .95, np.sin(a * 9 + 1.5 * s)) * step(.85, .5, u); return Shape(d + .003 * g, lambda m: ramp(np.clip(.15 + .80 * u[m] + .14 * s[m], 0, 1), (112, 84, 62), (156, 130, 98), BONE, (228, 218, 194)) * (1 - .12 * g[m])[:, None], lambda m: np.maximum(.30 * g[m], .18 * step(0, .8, speck(p[m], 40))), (0, .48))
def amber(p, L, spin=3):
    """Six-sided crystals, each a (foot, way, half width, height): clear at the point, full of old resin at the foot."""
    best = np.full(len(p), 9.); side = np.zeros(len(p), int); up = np.zeros(len(p)); who = np.zeros(len(p), int)
    for n, (c, ax, r, h) in enumerate(L):
        q = frame(c, ax, (np.cos(n * spin), .1, np.sin(n * spin)))[0](p); x, y, z = q.T; t = np.arange(6) * np.pi / 3; j = 1 + .16 * np.sin(n * 7 + np.arange(6) * 2.4); S = np.stack([(x * np.cos(k) + y * np.sin(k)) - r * w * (1 - .10 * np.clip(z / h, 0, 1)) for k, w in zip(t, j)]); e = .60 + .10 * np.sin(n * 3); T = np.stack([(x * np.cos(k) + y * np.sin(k)) * np.cos(e) * 1.0 + (z - h + .22 * r * np.sin(n * 5 + o * 1.9)) * np.sin(e) for o, k in enumerate(t)]) * .96; A = np.vstack([S, T]); d = np.maximum(A.max(0), -z - .06); f = d < best; best = np.where(f, d, best); side = np.where(f, A.argmax(0), side); up = np.where(f, np.clip(z / h, 0, 1), up); who = np.where(f, n, who)
    tone = np.array([.74, 1.0, 1.20, .86, 1.10, .80, .96, 1.22, 1.34, 1.04, 1.26, .92])[side]
    def paint(m):
        u = up[m]; flaw = step(.25, .9, bumps(p[m] * [1, .5, 1], 13) + .5 * speck(p[m], 12)); c = ramp(np.clip(u * 1.02 + .14 * bumps(p[m], 7) + .20 * (tone[m] - 1), 0, 1), RESIN, (182, 84, 14), AMB, (250, 168, 52), HONEY) * tone[m][:, None]; c = lerp(c, HONEY, .32 * flaw * step(.1, .5, u)); return np.clip(c, 0, 255), .16 + .30 * u * step(.7, 1.2, tone[m])
    return Shape(best, paint, lambda m: .12 * step(.3, .9, speck(p[m] * [1, .25, 1], 22)), (.02, .10))

# ---- the body
def trunk(p):
    m = fold(p); d = melt(ellipsoid(p, (0, .720, -.200), (.500, .390, .800)), ellipsoid(p, (0, .720, .420), (.400, .340, .360)), .14); d = melt(d, ellipsoid(p, (0, .760, .740), (.280, .270, .330)), .12); return melt(d, ellipsoid(m, (.350, .700, .400), (.200, .290, .240)), .08)
LEGS = dict(fl=[(.420, .760, .420), (.500, .430, .450), (.500, .130, .500)], bl=[(.400, .760, -.660), (.500, .450, -.600), (.500, .130, -.640)]); RAD = dict(fl=(.235, .172, .186), bl=(.250, .182, .192))
def leg(p, k):
    P, R = np.asarray(LEGS[k], float), RAD[k]; d = limb(p, P, R, 6)[0]; q = p - P[2]; r = np.hypot(q[:, 0], q[:, 2]); return np.maximum(melt(d, np.maximum(r - .205, np.abs(q[:, 1] + .075) - .050), .06), .0 - p[:, 1])
def legs(p): m = fold(p); return np.minimum(leg(m, 'fl'), leg(m, 'bl'))
TAIL = Tube([(0, .740, -.820), (0, .660, -1.120), (0, .560, -1.420), (.035, .520, -1.700), (.080, .560, -1.930)], (.290, .225, .165, .128, .110), [(0, 1, 0)] * 5, 12)
def hide_(p): d = melt(trunk(p), legs(p), .07); return [leather(melt(d, TAIL.at(p)[0], .10), p)]
def bend(p):
    x, y, z = p.T; m = fold(p); f, b, t = leg(m, 'fl'), leg(m, 'bl'), trunk(p); lo = step(.68, .46, y); side = step(.10, .2, np.abs(x)); F, B = lo * side * (f < b), lo * side * (b <= f); tl, u, _, _ = TAIL.at(p); w = step(-.88, -1.06, z) * (1 - np.maximum(F, B)); tip = step(.50, .72, u) * w; nk = step(.56, .74, z) * (1 - np.maximum(F, B)); return dict(leg_fl=F * (x > 0), leg_fr=F * (x < 0), leg_bl=B * (x > 0), leg_br=B * (x < 0), tail=w - tip, tail_tip=tip, neck=nk)

# ---- the shell: five bands lying over each other like tiles, each broken into plates
def dome(p): return ellipsoid(p, (0, .700, -.215), (.660, .600, .850))
def shell(p):
    m = fold(p); x, y, z = m.T; e = dome(p); a = np.arctan2(x / .66, np.maximum(y - .62, -.05) / .62); s = (z + .215) / .85; v = (np.arcsin(np.clip(s, -1, 1)) + 1.25) / .47 + .10 * bumps(p, 3.2); f = v % 1; k = np.floor(v); w = a * 1.62 + .5 * (k % 2) + .10 * bumps(p, 4.1); g = np.abs((w % 1) - .5); cut1 = 1 - step(.015, .060, (.5 - g) * .45); cut2 = 1 - step(.02, .11, f); gr = np.maximum(cut1, cut2); over = .055 * (1 - f)**1. * step(0, .06, f)
    d = np.maximum(np.maximum(e - over + .028 * gr - .012, -e - .055), .640 + .05 * np.sin(z * 9) * .5 - .16 * np.abs(s)**3 * -1 - y) * .82; d = np.maximum(d, z - .60 + .5 * (y - 1.0) * 0); skirt = np.hypot(np.maximum(np.abs(e + .02) - .03, 0), .640 + .025 * np.sin(z * 9) + .16 * np.abs(s)**3 - y) - .038; return [rock(d, p, 1., 1., .8 * gr), leather(np.maximum(skirt, z - .58), p, .030)]
def capped(c, ax, R, H, p, k=.8):
    """A domed plate of stone over a joint, its rim uneven."""
    q = frame(c, ax, (0, .2, 1.))[0](p); r = np.hypot(q[:, 0], q[:, 1]); a = np.arctan2(q[:, 1], q[:, 0]); RR = R * (1 + .05 * np.sin(a * 5 + 1) + .03 * np.sin(a * 9)); top = H * np.sqrt(np.clip(1.02 - (r / RR)**2, 0, 1)); return np.maximum(np.abs(q[:, 2] - top + .028) - .034, r - RR) * k
SHO, HIP_ = np.array([.545, .800, .430]), np.array([.560, .800, -.620])
def spike(P, R, B=(0, 1, 0), n=8): return Tube(P, R, [B] * len(P), n)
def many(T, p):
    R = [t.at(p) for t in T]; d = np.array([r[0] for r in R]); i = d.argmin(0); k = np.arange(len(p)); return d.min(0), np.array([r[1] for r in R])[i, k], np.array([r[2] for r in R])[i, k]
SPUR = [spike([SHO + [.07, .10, .02], SHO + [.19, .21, .06], SHO + [.24, .36, .13]], (.092, .068, .036))]
def armour(p):
    """Plates on shoulders and hips; a stout horn on each shoulder."""
    m = fold(p); H = melt(trunk(p), legs(p), .07); q1, q2 = m - [.60, .840, .430], m - [.60, .845, -.640]; r1, r2 = np.linalg.norm(q1 * [1, 1.05, 1.0], axis=1), np.linalg.norm(q2 * [1, 1.0, .95], axis=1); r = np.minimum(r1, r2); bev = .030 * step(.29, .10, r); d = np.maximum(np.maximum(H - .040 - bev, -H - .03), r - .285 + .022 * bumps(p, 9)) * .88; s, u, a = many(SPUR, m); return [rock(d, p, .75, .7), bone(s, p, u, a)]
def knees(p):
    """Crystals in a collar of stone below each knee."""
    m = fold(p); d = np.full(len(p), 9.); L = []
    for k, n in (('fl', (.62, .10, .78)), ('bl', (.88, .10, .46))): P = np.asarray(LEGS[k], float); n = unit(np.array(n)); c = P[1] * .78 + P[2] * .22; r = RAD[k][1]; o = c + n * (r - .035); q = frame(o, n, (0, 1., 0))[0](m); rr = np.hypot(q[:, 0], q[:, 1]); d = np.minimum(d, np.hypot(rr - .112 - .010 * bumps(p, 14), (q[:, 2] - .012) * .8) - .040); L += [(o, n + [0, .30, 0], .062, .170), (o + [0, -.045, .03], n + [0, -.30, .25], .044, .120), (o + [0, .030, -.05], n + [0, .15, -.55], .040, .110)]
    return [amber(m, L), rock(d, p, .5, 0.)]
def nails(p):
    m = fold(p); d = np.full(len(p), 9.); u = np.zeros(len(p))
    for k in ('fl', 'bl'):
        c = np.asarray(LEGS[k][2], float)
        for a in (-.62, .10, .80): n = np.array([np.sin(a), 0, np.cos(a)]); q = frame(c + n * .185 + [0, -.072, 0], n, (0, 1., 0))[0](m); e = ellipsoid(np.c_[q[:, 0] + .25 * q[:, 2], q[:, 1], q[:, 2]], (0, 0, 0), (.066, .064, .060)); u = np.where(e < d, .32 + 5 * q[:, 2], u); d = np.minimum(d, e)
    return [bone(np.maximum(d, .002 - p[:, 1]), p, np.clip(u, 0, 1))]

# ---- amber on its back
def ground(xz): q = np.array([[x, 1.3, z] for x, z in xz]); return onto(lambda p: dome(p) - .012, q, 12)
SEED = [(0, -.330, .125, .500, (0, 0)), (.015, -.060, .108, .400, (.04, .10)), (-.150, -.200, .080, .300, (-.30, .02)), (.165, -.240, .076, .280, (.34, -.04)), (-.010, -.610, .098, .350, (0, -.22)), (.140, -.500, .070, .235, (.30, -.18)), (-.150, -.470, .066, .240, (-.32, -.12)), (.110, .110, .060, .210, (.20, .22)), (-.095, .120, .054, .180, (-.16, .28)), (.010, -.830, .072, .230, (.0, -.42)), (-.110, -.780, .050, .150, (-.30, -.30)), (.300, -.120, .050, .150, (.4, .1)), (-.310, -.390, .052, .160, (-.4, 0)), (.290, -.440, .046, .140, (.4, -.1))]
_g, _n = ground([s[:2] for s in SEED]); CRY = [(g - n * .05, n * [.6, 1, .6] + [s[4][0], .35, s[4][1]], s[2], s[3]) for g, n, s in zip(_g, _n, SEED)]
def ridge(p): return [amber(p, CRY)]

# ---- the shield behind its head
FO, FN = np.array([0, .930, .800]), unit(np.array([0, .40, .92])); fin_, FM = frame(FO, FN, (1., 0, 0)); FA = np.radians([2, 30, 58, 90, 122, 150, 178]); FL_ = (.15, .19, .22, .25, .22, .19, .15)
def rimr(t): return .485 + .030 * np.abs(np.cos((t - np.pi / 2) * 180 / 28 / 2 * np.pi / np.pi)) + .02 * np.sin(t)
def dish(r): return -.42 * r**2 + .03
FH = [spike([FO + FM @ np.array([np.cos(a) * R, np.sin(a) * R, dish(.47) + z]) for R, z in ((.455, .0), (.485 + l * .5, .015), (.485 + l, .065))], (.070, .055, .031), (0, 0, 1)) for a, l in zip(FA, FL_)]
def frill(p):
    q = fin_(p); a, b, h = q.T; r = np.hypot(a, b); t = np.arctan2(b, a); R = rimr(t); z = h - dish(r); rib = np.exp(-((((t - np.pi / 2) / np.radians(29)) % 1 - .5) / .13)**2) * step(.12, .3, r); d = np.maximum(np.maximum(np.abs(z - .010 - .014 * (1 - rib)) - .036, r - R), -.26 - b) * .85; roll = np.maximum(np.hypot(r - R, z - .0) - .036, -.27 - b); s, u, an = many(FH, p); gx = np.hypot(a, b - .20); sock = np.hypot(gx - .066, z - .05) - .024
    return [rock(d, p, .85, .6, .45 * rib), leather(roll, p, .026), bone(s, p, u, an), rock(sock, p, .4, 0.), amber(p, [(FO + FM @ np.array([0, .20, dish(.2) + .02]), FN, .054, .115)])]

# ---- the head, carried low
HO = np.array([0, .715, 1.130]); EC = np.array([.198, .034, .178]); ein, EM = frame(EC, unit(np.array([.80, .10, .59])), (0, -.10, 1.))
def slab_(m, c, h, r): e = np.abs(m - np.asarray(c)) - (np.asarray(h) - r); return np.linalg.norm(np.maximum(e, 0), axis=1) + np.minimum(e.max(1), 0) - r
def skull(m):
    z = m[:, 2]; k = np.interp(z, [0, .2, .5], [1., .92, .66]); d = melt(ellipsoid(m, (0, .015, -.02), (.240, .205, .245)), slab_(m / np.c_[k, 0 * k + 1, 0 * k + 1], (0, -.010, .270), (.185, .120, .230), .075) * .8, .09); d = melt(d, ellipsoid(m, (.175, -.075, .04), (.090, .115, .150)), .06); return melt(d, limb(m, [(.080, .130, .310), (.175, .125, .200), (.225, .110, .040)], (.040, .054, .046), 5)[0], .03)
HN = [spike([HO + q for q in P], R, B) for P, R, B in (([(0, .085, .365), (0, .235, .455), (0, .400, .470), (0, .500, .440)], (.098, .080, .056, .034), (0, 0, 1)), ([(.140, .150, .080), (.225, .290, .110), (.262, .420, .205), (.262, .490, .290)], (.074, .062, .046, .029), (1, 0, 0)), ([(.215, -.105, -.010), (.345, -.135, .050), (.435, -.110, .150)], (.066, .050, .028), (0, 1, 0)))]
def head(p):
    q0 = p - HO; m = fold(q0); x, y, z = m.T; sk = skull(m); lip = -.082 - .030 * step(.36, .50, z) + .012 * np.cos(z * 14); d = np.maximum(sk, np.where(z > -.02, lip - y, -9) * .9); d = -melt(-d, ellipsoid(m, (0, -.105, .22), (.125, .045, .24)), .012); q = ein(m); a, b, c = q.T; le = np.sqrt((a / .058)**2 + (b / .034)**2 + (c / .036)**2); eye = (le - 1) * .034; d = -melt(-d, (le - 1.16) * .034, .010); nos = np.linalg.norm((m - [.072, .020, .478]) * [1.1, 1.3, .8], axis=1) - .022; d = -melt(-d, nos, .010); S = leather(d, p, .034); slit = np.abs(a) < .009 * np.sqrt(np.clip(1 - (b / .032)**2, 0, 1))
    iris = Shape(eye, lambda k: (np.where(slit[k][:, None], (22, 12, 6), ramp(np.clip(np.hypot(a[k] / .058, b[k] / .034) + .08 * speck(p[k], 60), 0, 1), (255, 244, 190), HONEY, AMB, RESIN)), np.where(slit[k], 0, .9)), None, (0, .06))
    # the cap: one slab over the brow, three down the nose
    rag = .016 * bumps(p, 12); s = (z - .245 + .10 * x) / .115; f = s % 1; step_ = np.where(z > .245, .018 * f, .010); gr = (1 - step(.0, .10, np.minimum(f, 1 - f))) * (z > .20); cap = np.maximum(np.maximum(sk - .030 - step_ + .016 * gr, -sk - .03), .052 + .10 * np.clip(.18 - z, 0, .4) * 0 + .045 * step(.15, .22, z) * step(.32, .24, z) * step(.12, .18, x) - y + rag); cap = np.maximum(cap, np.maximum(-.13 - z, z - .492)) * .9; cheek = capped(HO + [.222, -.095, -.010], (.92, -.10, .22), .118, .060, fold(p)); hd, u, an = many(HN, fold(p))
    throat = np.maximum(ellipsoid(m, (0, -.120, .02), (.150, .090, .130)), z - .11); th = np.min([limb(m, [(hx, -.070, hz), (hx, -.080 - L, hz)], (r, r * .75), 3)[0] for hx, hz, L, r in ((.115, .385, .030, .022), (.128, .320, .024, .020), (.140, .255, .022, .019))], 0)
    return [S, iris, rock(cap, p, .55, .5, .6 * gr), rock(cheek, p, .5, 0.), bone(hd, p, u, an), Shape(throat, np.array([66, 34, 30.]), None, (0, .5)), bone(th, p, 0 * u + .7)]
JO = np.array([0, -.110, .010]); _a = .17; JM = np.array([[1, 0, 0], [0, np.cos(_a), np.sin(_a)], [0, -np.sin(_a), np.cos(_a)]]).T
TK = [spike([(.118, -.030, .330), (.150, .055, .372), (.146, .130, .368)], (.044, .036, .022), (1, 0, 0))]
def jaw(p):
    q0 = (p - HO - JO) @ JM; m = fold(q0); x, y, z = m.T; k = np.interp(z, [0, .2, .5], [1., .92, .74]); d = melt(slab_(m / np.c_[k, 0 * k + 1, 0 * k + 1], (0, -.062, .235), (.182, .058, .255), .050) * .85, limb(m, [(.185, .015, -.02), (.150, -.040, .12)], (.066, .058), 4)[0], .06); d = np.maximum(d, y + .004 - .12 * np.clip(.1 - z, 0, 1)); d = -melt(-d, ellipsoid(m, (0, -.002, .23), (.110, .030, .200)), .012); chin = np.maximum(np.maximum(d - .024, -d - .03), np.maximum(.330 - z, y + .030) + .014 * bumps(p, 13)) * .9; tg = np.maximum(limb(q0, [(0, -.02, .04), (0, .000, .20), (0, .008, .36)], (.060, .072, .048), 5)[0], np.abs(y - .002) - .022); t, u, a = many(TK, m)
    return [leather(d, p, .034), rock(chin, p, .5, 0.), Shape(tg, lambda i: ramp(np.clip(.5 + .5 * bumps(p[i], 12), 0, 1), (112, 56, 52), (160, 92, 80)), None, (0, .3)), bone(t, p, u, a)]

# ---- the maul
MC = np.array([.085, .600, -2.040]); MD = unit(np.random.default_rng(6).normal(size=(260, 3))); MD = MD[spaced(MD, .84)]; MD = MD[(MD @ unit(np.array([0, .1, 1.]))) < .55]
def boulder(p): q = p - MC; return ellipsoid(p, MC, (.270, .245, .265)) + .018 * bumps(p, 6.5)
def maul(p):
    """A boulder grown round the end of its tail, amber breaking out of it all round."""
    L = [(MC + n * .185, n, .062 + .022 * rnd(i), .155 + .075 * rnd(i, 2)) for i, n in enumerate(MD)]; return [rock(boulder(p), p, .8, .7), amber(p, L)]
RG = [(.36, .032), (.52, .030), (.68, .028), (.80, .030)]
def rings(p):
    """Bands of stone round the tail, shingled towards the boulder."""
    d, u, a, v = TAIL.at(p); o = np.full(len(p), 9.); L = 1.25
    for k, w in RG: s = (u - k) * L; o = np.minimum(o, np.maximum(np.abs(d - .022 - .16 * np.clip(s + .06, 0, .13)) - .026, np.abs(s) - .066 + .006 * bumps(p, 11)))
    k = np.array([.44, .60]); C, N_, A = TAIL.on(np.repeat(k, 2), np.tile([-1.25, 1.25], 2), .0); B = [spike([c - n * .02, c + n * .09, c + n * .165 - a_ * .03], (.050, .040, .024)) for c, n, a_ in zip(C, N_, A)]; t, uu, an = many(B, p); return [rock(o, p, .6, .4), bone(t, p, uu, an)]

BONES = Bones(dict(neck=(None, (0, .760, .560), .40), head=('neck', (0, .740, .900), .5), jaw=('head', tuple(HO + JO), .55), leg_fl=(None, (.420, .740, .420), .6), leg_fr=(None, (-.420, .740, .420), .6), leg_bl=(None, (.400, .740, -.640), .45), leg_br=(None, (-.400, .740, -.640), .45), tail=(None, (0, .720, -.900), .45), tail_tip=('tail', (0, .560, -1.420), .5)))
def parts():
    B = lambda p: dict(leg_fl=((p[:, 0] > 0) & (p[:, 2] > -.1)) * 1., leg_fr=((p[:, 0] < 0) & (p[:, 2] > -.1)) * 1., leg_bl=((p[:, 0] > 0) & (p[:, 2] <= -.1)) * 1., leg_br=((p[:, 0] < 0) & (p[:, 2] <= -.1)) * 1.); half = lambda p: {k: v * .35 for k, v in B(p).items()}
    return [forge('hide', hide_, (-.8, 0, -2.1), (.8, 1.2, 1.1), .0125, 26000, bend, detail=.85, wear=(0, .08)), forge('shell', shell, (-.8, .5, -1.2), (.8, 1.45, .7), .0098, 26000, 'body', detail=1.2, wear=(0, .12)), forge('armour', armour, (-.95, .5, -.95), (.95, 1.3, .8), .0092, 11000, half, detail=1.05, wear=(0, .12)), forge('ridge', ridge, (-.5, 1., -1.2), (.5, 1.9, .4), .0082, 12000, 'body', soft=.002, detail=1.1, wear=(0, 0)),
        forge('knees', knees, (-.85, .1, -.95), (.85, .65, .85), .0076, 9000, B, soft=.002, detail=1., wear=(0, .05)), forge('nails', nails, (-.8, 0, -.95), (.8, .2, .8), .0084, 6000, B, detail=.9, wear=(0, .12)), forge('frill', frill, (-.8, .6, .4), (.8, 1.75, 1.1), .0088, 18000, 'head', soft=.005, detail=1.2, wear=(0, .12)), forge('head', head, (-.55, .45, .8), (.55, 1.35, 1.75), .0078, 22000, 'head', soft=.005, detail=1.4, wear=(0, .12)), forge('jaw', jaw, (-.3, .4, 1.), (.3, .9, 1.7), .0076, 8000, 'jaw', soft=.005, detail=1.2, wear=(0, .10)),
        forge('rings', rings, (-.45, .2, -1.95), (.45, 1., -1.1), .0086, 8000, lambda p: (lambda t: dict(tail=1 - t, tail_tip=t))(step(.50, .72, TAIL.at(p)[1])), detail=1., wear=(0, .12)), forge('maul', maul, (-.45, .1, -2.6), (.6, 1.15, -1.6), .0088, 15000, 'tail_tip', soft=.004, detail=1.1, wear=(0, .10))]
if __name__ == '__main__': run(parts, BONES, (), 1.9, faces=155000)
