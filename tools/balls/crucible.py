"""
Crucible Kilnar's ball, the game's own design. Closed: the claws of his crown shut over a dome of molten metal, the king's
face under it with his beard laid down in two braids, a gauntlet standing guard on either side of it, a brazier in each
flank and the anvil hammer slung on his back. Open: he stands up out of it, crucible bared, flues fanned, hammer in hand.
Carried over from the monster (tools/monsters/crucible.py) where the two are the same; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters'))
from creature import *
C = load(os.path.join(HERE, '..', 'monsters', 'crucible.py'), 'king'); B = load(os.path.join(HERE, 'kilnar.py'), 'apeball'); K = C.K
import beast
from beast import shard
carry, piece, other, thin, polar, at, border, rivets, off = (getattr(B, k) for k in 'carry piece other thin polar at border rivets off'.split())
iron, gold, molten, runnel, MK, MG, ML = C.iron, C.gold, C.molten, C.runnel, C.MK, C.MG, C.ML
RIM = .985
# his hair: crimson below, silver over the head and down the back
B.FUR, B.FURD, B.FURT, B.ASH, B.ASHD, B.ASHT = C.RED, C.REDD, C.REDT, C.SIL, C.SILD, C.SILT
B.ashy = lambda p: np.clip(step(.02, .20, p[:, 1] + .10 * speck(p, 7)) + step(-.30, -.50, p[:, 2]) * step(-.62, -.40, p[:, 1] + .10 * speck(p, 7)), 0, 1)
B.bore = lambda p: np.full(len(p), 9.)
A = {}
def mon(name):
    if not A: A.update({q.name: q for q in C.parts()})
    return A[name]
ones = lambda k: np.ones(len(np.atleast_1d(k)))

# ---- closed: the crown over its crucible
TOP = unit(np.array([0, 1., -.17])); BAND = .92
def lid(p):
    r = np.linalg.norm(p, axis=1); n = p / np.maximum(r, 1e-6)[:, None]; th = np.arccos(np.clip(n @ TOP, -1, 1)); fw = unit(np.array([0, .17, 1.])); az = np.arctan2(n[:, 0], n @ fw); w = (th - BAND) * .9
    band = np.maximum(np.abs(r - .893) - .040, np.abs(w) - .060); edge = np.minimum(np.hypot(r - .930, w - .060), np.hypot(r - .930, w + .060)) - .0150; m = 11; k = (az / (2 * np.pi) * m + .5) % 1 - .5; side = np.abs(k) / m * 2 * np.pi * np.sin(np.maximum(th, .05)) * .92; u = np.clip((BAND - th) / .52, 0, 1.2)
    claw = np.maximum(np.maximum(side - np.interp(u, [0, .25, .8, 1.], [.062, .044, .030, .020]), np.abs(r - .923 - .010 * np.sin(u * np.pi)) - .024), np.maximum(w - .03, u - 1.0) * .47); claw = claw * .9; rv = np.sqrt((np.abs((az / (2 * np.pi) * m) % 1 - .5) / m * 2 * np.pi * np.sin(BAND) * .92)**2 + w**2 + (r - .934)**2) - .0190
    sw = np.abs(np.sin(2 * az + th * 16 + 2.4 * bumps(p, 7))); dome = np.maximum(np.maximum(r - .873 - .012 * sw, .78 - r), th - BAND)
    return [Shape(band, lambda k: iron(p[k], .05), lambda k: dents(p[k], .05) * .35, MK), Shape(edge, lambda k: gold(p[k], .03), None, MG), Shape(claw, lambda k: runnel(p[k], gold(p[k], .035), np.where(u[k] > .86, .010, 9.), .018), lambda k: dents(p[k], .035) * .35, MG), Shape(rv, lambda k: (lambda a: molten(p[k], .55 * a))(ones(k)), None, (0, .3)),
        Shape(dome, lambda k: molten(p[k], np.clip(.08 + .62 * sw[k] + .30 * step(.55, .9, th[k]), 0, 1)), None, (0, .35))]
FL = -.03; FF, FU = at(0, FL), np.array([0, np.cos(FL), -np.sin(FL)]); FACE = Move(K.HC, K.HM, FF * .650, np.stack([[1., 0, 0], FU, FF], 1), np.array([1.86, 1.86, 1.22]) / K.HS)
CHEST = [(-.4, -.44), (0, -.44), (.34, -.44), (.42, -.60), (.37, -.82), (.20, -.98), (0, -1.02), (-.4, -1.02)]
def bib(p):
    """The breastplate, seen under the beard."""
    r, lon, lat, n = polar(p); u = lon * np.cos(lat * .8); o = np.where(lon < 1.5, poly(u, lat, CHEST), 9.) * .88; run = np.where(lat < -.4, np.abs(u - .28 - .10 * np.sin(lat * 9)), 9.); return [Shape(np.maximum(np.abs(r - .885) - .026, o), lambda k: runnel(p[k], iron(p[k]), run[k], .014), lambda k: np.maximum(dents(p[k], .066) * .35 * (run[k] > .015), .9 * (1 - step(.014, .024, run[k]))), MK), Shape(border(o, r, .885, .014), lambda k: gold(p[k], .035), lambda k: dents(p[k], .035) * .3, MG)]
BRAID = curve([at(.09, -.40, .935), at(.125, -.54, .960), at(.125, -.72, .955), at(.085, -.92, .930)], 7)
def beard():
    pts = []; g = np.random.default_rng(3)
    for i, lat in enumerate((-.20, -.27, -.34, -.42, -.50)):
        for lon in np.linspace(-.36 + .045 * i, .36 - .045 * i, 13 - i): pts.append(at(lon + g.normal(0, .012), lat + g.normal(0, .012)))
    P = np.array(pts); n = len(P); dn = np.array([0, -1., 0]) - P * (P @ [0, -1., 0])[:, None] + np.stack([-P[:, 0] * .35, 0 * P[:, 0], 0 * P[:, 0]], 1); lk = Locks(P * .885, dn, .30 * g.uniform(.75, 1.25, n), g.uniform(.030, .042, n), .20, P, 3)
    def shapes(p):
        m = fold(p); d, t = chain(m, BRAID, thick(len(BRAID), .050, .058, .050, .026)); tw = np.sin(t * 25 + 2.2 * np.sign(m[:, 0] - np.interp(t, np.linspace(0, 1, len(BRAID)), BRAID[:, 0]))); d = d - .012 * np.abs(tw) + .007; ring = np.maximum(d - .013, np.abs(t - .74) - .055)
        return [lk.shape(p, C.SILD, C.SIL, C.SILT), Shape(d, lambda k: furry(p[k], (0, -1., .1), C.SILD, C.SIL, C.SILT) * (.62 + .45 * np.abs(tw[k]))[:, None], lambda k: 1 - step(.0, .5, np.abs(tw[k])), (0, .86)), Shape(ring, lambda k: gold(p[k], .025), None, MG)]
    return piece('beard', shapes, (-.5, -1., .3), (.5, .0, 1.05), .0078, 8000, 'all', detail=1.1)
SA = unit(np.array([.97, -.02, -.27]))
def hearth(p):
    """The brazier in his flank: a gold rim with its claws turned in over live coals."""
    r = np.linalg.norm(p, axis=1); n = p / np.maximum(r, 1e-6)[:, None]; th = np.arccos(np.clip(n @ SA, -1, 1)); u, v = unit(np.cross([0, 1., 0], SA)), None; v = np.cross(SA, u); az = np.arctan2(n @ v, n @ u); a0 = .44; w = (th - a0) * .92; rim = np.maximum(np.abs(w) - .034, np.abs(r - .925) - .036); plate = np.maximum(np.abs(w - .100) - .078, np.abs(r - .888) - .030); lip = np.hypot(w - .175, r - .905) - .0165; m = 8; k0 = np.abs((az / (2 * np.pi) * m) % 1 - .5) / m * 2 * np.pi; claw = np.maximum(np.maximum(k0 * np.sin(np.maximum(th, .05)) * .92 - .032 + .06 * np.maximum(-w, 0), np.abs(r - .940) - .021), np.maximum(-w - .165, w - .02)) * .9; bolt = np.sqrt((np.abs(((az / (2 * np.pi) * m) + .5) % 1 - .5) / m * 2 * np.pi * np.sin(a0 + .11) * .92)**2 + (w - .100)**2 + (r - .920)**2) - .0165
    e, _ = grain(.085, 7).at(p); coal = np.maximum(np.maximum(r - .885 - .020 * bumps(p, 20), .80 - r), w)
    return [Shape(plate, lambda k: iron(p[k], .05), lambda k: dents(p[k], .05) * .4, MK), Shape(rim, lambda k: gold(p[k]), lambda k: np.maximum(dents(p[k], .04) * .3, 1 - step(.004, .011, np.abs(w[k]))), MG), Shape(lip, lambda k: gold(p[k], .03), None, MG), Shape(claw, lambda k: gold(p[k], .035), lambda k: dents(p[k], .035) * .3, MG), Shape(bolt, lambda k: gold(p[k], .03), None, MG), Shape(coal, lambda k: molten(p[k], .06 + .90 * np.clip(e[k] / .026, 0, 1)), None, (0, .8))]
S_, E_, W_ = C.ARM[1]; LON = .70; WR = at(LON + .02, .03, .775); EL = at(LON - .16, -.70, .775); GU = unit(WR - EL)
SLEEVE = Move(E_, frame(E_, W_ - E_, (1, 0, 0))[1], EL, frame(EL, GU, unit(WR + EL))[1], np.array([.86, .86, np.linalg.norm(WR - EL) / np.linalg.norm(W_ - E_)]))
KW = K.ARM[1][2]; OUT = unit(at(LON + .02, .26)); UPW = unit(np.array([.10, 1., 0]) - OUT * (OUT @ [.10, 1., 0])); FIST = Move(KW, np.stack([[1., 0, 0], [0, 0, 1.], [0, -1., 0]], 1), WR + GU * .01, np.stack([np.cross(OUT, UPW), OUT, UPW], 1), np.array([.80, .80, .78]))
BACK = [(-.4, .60), (0, .60), (.40, .58), (.72, .36), (.80, .0), (.66, -.36), (.38, -.62), (0, -.70), (-.4, -.70)]
def rear(p):
    r, lon, lat, n = polar(p * [1, 1, -1]); u = lon * np.cos(lat * .8); o = np.where(lon < 1.5, poly(u, lat, BACK), 9.) * .88; run = np.minimum(np.where((lat > -.34) & (lat < .42), np.abs(u - .36 - .07 * np.sin(lat * 8)), 9.), np.where((u > .43) & (u < .66), np.abs(lat - .10 - .5 * (u - .43)), 9.)); st = rivets(p, [(.55, .42), (.68, .16), (.68, -.12), (.52, -.38), (.30, -.55), (.20, .50)], .916, .0165, -1)
    return [Shape(np.maximum(np.abs(r - .885) - .028, o), lambda k: runnel(p[k], iron(p[k]), run[k], .015), lambda k: np.maximum.reduce([dents(p[k], .066) * .38 * (run[k] > .016), .9 * (1 - step(.015, .026, run[k])), 1 - step(.004, .012, np.abs(o[k] + .058))]), MK), Shape(border(o, r, .885, .016), lambda k: gold(p[k]), lambda k: dents(p[k], .04) * .3, MG), Shape(np.where(p[:, 2] < 0, st, 9.), lambda k: gold(p[k], .03), None, MG)]
HAFT = curve([at(np.pi, a, k) for a, k in ((-.34, .86), (-.10, .915), (.18, .925), (.44, .915), (.56, .895))], 7); HH = Move(C.LOW, C.HX, at(np.pi, -.36, .805), np.stack([[-1., 0, 0], np.cross(np.array([0, np.cos(.36), -np.sin(.36)]), [-1., 0, 0]), [0, np.cos(.36), -np.sin(.36)]], 1), .70)
def haft(p):
    d, t = chain(p, HAFT, np.full(len(HAFT), .046)); rg = np.min([np.maximum(d - .016, np.abs(t - c) - .028) for c in (.42, .70, .96)], 0); wrap = np.abs(t - .56) < .12; clasp = np.minimum(*[np.maximum(np.maximum(np.abs(np.abs(p[:, 0]) - .075) - .022, np.abs(p[:, 1] - y) - .040), np.abs(np.linalg.norm(p, axis=1) - .915) - .030) for y in (.12, .40)]); clasp = np.where(p[:, 2] < 0, clasp, 9.)
    return [Shape(d, lambda k: np.where(wrap[k][:, None], C.LEATHER * (.8 + .2 * bumps(p[k], 14))[:, None], iron(p[k], .045)), lambda k: np.where(wrap[k], (np.abs((t[k] * 34) % 1 - .5) < .10) * .9, 0), (.2, .55)), Shape(rg, lambda k: gold(p[k], .03), None, MG), Shape(clasp, lambda k: iron(p[k], .04) * 1.1, None, MK)]
def away(P):
    """How far from the line of his folded forearm."""
    a, b = EL * .905 / .775, (WR + GU * .22) * .905 / .775; q = np.abs(P * [1, 0, 0]) + P * [0, 1, 1]; q = q * (.905 / np.maximum(np.linalg.norm(q, axis=1), 1e-6))[:, None]; t = np.clip((q - a) @ (b - a) / ((b - a) @ (b - a)), 0, 1); return np.linalg.norm(q - a - t[:, None] * (b - a), axis=1)
def bare(lon, lat, P):
    b = polar(P * [1, 1, -1])[1] * np.cos(lat * .8); return ~((P[:, 2] > 0) & (poly(lon * np.cos(lat * .8), lat, CHEST) < -.02)) & ~((P[:, 2] < 0) & (poly(b, lat, BACK) < -.03)) & (off(np.abs(P * [1, 0, 0]) + P * [0, 1, 1], SA) > .60) & (off(P, TOP) > BAND - .03) & (off(P, FF) > .30) & (lat > -1.32) & (away(P) > .165)
def closed_parts():
    n = 'all'; P = [piece('pelt', lambda p: [Shape(np.maximum(s.d, .80 - np.linalg.norm(p, axis=1)), s.col, s.ln, s.surf) for s in B.pelt(p)], (-.95, -.95, -.95), (.95, .95, .95), .012, 5000, n, detail=.35, wear=(0, 0)), piece('lid', lid, (-.85, .3, -1.0), (.85, 1.0, .85), .0068, 12000, n, detail=1.2, wear=(.3, .25)), piece('bib', bib, (-.6, -.95, .3), (.6, -.1, 1.0), .0072, 4000, n, wear=(.35, .3)), beard(), piece('rear', rear, (-.8, -.7, -1.0), (.8, .65, -.2), .0072, 7000, n, soft=.012, wear=(.35, .3)), piece('haft', haft, (-.15, -.45, -1.02), (.15, .65, -.6), .0064, 2200, n, wear=(.3, .3)), B.tufts('tufts', bare, n, 9000)]
    for k, f, d in (('head', 9000, 1.5), ('jaw', 4500, 1.4)): P.append(carry(K_part(k), FACE, n, faces=f, clip=1.035, detail=d))
    P.append(carry(mon('hammer'), HH, n, faces=5500, clip=.962, cut=lambda p: (p - HH.b) @ HH.B[:, 2] - .225, detail=1.2)); h = piece('hearth', hearth, (.4, -.7, -.9), (1., .6, .4), .0064, 6500, n, wear=(.3, .3)); P += [h, other(h, n)]
    for k, m, f in (('gauntlet_l', SLEEVE, 5500), ('fist', FIST, 6000)): q = carry(mon(k) if k != 'fist' else K_part('fist_l'), m, n, faces=f, clip=RIM); P += [q, other(q, n)]
    return thin(P, 66000)
KP = {}
def K_part(name):
    if not KP: KP.update({q.name: q for q in K.parts()})
    return KP[name]

# ---- open
UP, KS = 1.42, .935; OX, OZ = .27, .04
LEFT, RIGHT, LEGS = (Move((0, 0, 0), np.eye(3), (x, -UP, z), np.eye(3), KS) for x, z in ((OX, OZ), (-OX, OZ), (.05, .02))); FAN = Move((0, 0, 0), np.eye(3), (0, -UP + .02, -.33), np.diag([1., 1, 1]), np.array([1.12, .96, KS]))
HO = np.array([0, 1.05, .34]); HEAD = Move(C.HC2, C.HM2, HO, C.HM2, 1.10); B.HO = HO; B.NK = [(0, .62, -.02), (0, .84, .10), HO + [0, .0, -.08]]
CB, DK = -.02, 1.42; cin_, CM_ = frame(at(0, CB, .885), at(0, CB))
WAIST = [(-.4, .56), (0, .56), (.22, .62), (.50, .56), (.72, .30), (.76, -.02), (.62, -.32), (.36, -.50), (0, -.56), (-.4, -.56)]
def breast(p):
    r, lon, lat, n = polar(p); u = lon * np.cos(lat * .8); o0 = np.where(lon < 1.5, poly(u, lat, WAIST), 9.) * .88; q = cin_(p) / DK; w = np.hypot(q[:, 0], q[:, 1]); o = np.maximum(o0, np.where(p[:, 2] > 0, .19 - w, -9) * DK)
    run = np.minimum(np.where((u > .32) & (u < .62), np.abs(lat - .16 - .62 * (u - .32) + .05 * np.sin(u * 14)), 9.), np.where((u > .30) & (u < .60), np.abs(lat + .20 + .40 * (u - .30)), 9.)); st = rivets(p, [(.14, .50), (.40, .52), (.60, .36), (.68, .10), (.64, -.16), (.48, -.36), (.24, -.47)], .914)
    D = C.breast(C.ahead(C.CY) + q @ C.CM.T)[2:8]
    for s in D: s.d = np.where(p[:, 2] > 0, s.d * DK, 9.)
    return [Shape(np.maximum(np.abs(r - .885) - .026, o), lambda k: runnel(p[k], iron(p[k]), run[k], .015), lambda k: np.maximum.reduce([dents(p[k], .066) * .38 * (run[k] > .016), .9 * (1 - step(.015, .026, run[k])), 1 - step(.004, .012, np.abs(o0[k] + .058))]), MK), Shape(border(o0, r, .885), lambda k: gold(p[k]), lambda k: dents(p[k], .04) * .3, MG), Shape(np.where(p[:, 2] > 0, st, 9.), lambda k: gold(p[k], .03), None, MG)] + D
def hollow(p): q = cin_(p); return np.maximum(np.hypot(q[:, 0], q[:, 1]) - .185 * DK, -q[:, 2] - .20)
BELT = Move((0, 1.035, C.BZ), np.eye(3), (0, -.600, .655), frame((0, 0, 0), (0, -.12, 1))[1], 1.12); HIPS = Move((0, 1.03, 0), np.eye(3), (0, -.50, .0), np.eye(3), np.array([1.52, 1.06, 1.52]))
def skirt(p):
    a = C.belt(BELT.back(p))[1:6]; b = C.belt(HIPS.back(p))[6:]
    for s in a: s.d = s.d * 1.12
    for s in b: s.d = s.d * 1.06
    return a + b
def open_hair(lon, lat, P): b = polar(P * [1, 1, -1])[1] * np.cos(lat * .8); return ~((P[:, 2] > 0) & (poly(lon * np.cos(lat * .8), lat, WAIST) < -.02)) & ~((P[:, 2] < 0) & (poly(b, lat, BACK) < -.03)) & (off(P, (0, 1., .1)) > .34)
def fleshy(f, m, sgn=1):
    def shapes(p):
        q = m.back(p); d = f(q) * KS; w = unit(np.array([.25 * sgn, -1., .05])); return [Shape(d - .008 * strands(p, w, 13, 4, 6), lambda k: furry(p[k], w, C.REDD, C.RED, C.REDT), lambda k: np.clip(.5 - .55 * hair(p[k], w), 0, 1), (0, .86))]
    return shapes
def silver(q):
    """The same part of the ape, in the king's silver."""
    paint = q.paint
    def col(p):
        keep = B.FUR, B.FURD, B.FURT; B.FUR, B.FURD, B.FURT = C.SIL, C.SILD, C.SILT
        try: return paint(p)
        finally: B.FUR, B.FURD, B.FURT = keep
    q.paint = col; return q
def open_parts():
    P = [piece('pelt', lambda p: [Shape(np.maximum(s.d, -hollow(p)), s.col, s.ln, s.surf) for s in B.pelt(p)], (-.95, -.95, -.95), (.95, .95, .95), .012, 6000, 'body', detail=.45, wear=(0, 0)), piece('breast', breast, (-.8, -.6, .2), (.8, .7, 1.1), .0068, 14000, 'body', soft=.012, detail=1.3, wear=(.35, .3)), piece('rear', rear, (-.8, -.7, -1.0), (.8, .65, -.2), .0072, 6000, 'body', soft=.012, wear=(.35, .3)), B.tufts('tufts', open_hair, 'body', 11000), piece('skirt', skirt, (-1., -1.2, -.9), (1., -.35, 1.), .0085, 9000, 'skirt', wear=(.25, .28)), carry(mon('flues'), FAN, 'flues', faces=8000)]
    P += [carry(mon(k), HEAD, 'head', faces=f, detail=d) for k, f, d in (('head', 9500, 1.4), ('jaw', 4500, 1.3), ('ruff', 6000, .9), ('crown', 6000, 1.3), ('beard', 6500, 1.))] + [silver(piece('nape', B.nape, (-.5, .2, -.5), (.5, 1.4, .7), .012, 1800, 'head', wear=(0, 0))), silver(B.mane())]
    a = lambda s: (lambda q: np.maximum(C.armflesh(q, s), (q * [s, 1, 1] - C.ARM[s][1]) @ unit(C.ARM[s][2] - C.ARM[s][1]) - .08))
    P += [piece('arm_l', fleshy(a(1), LEFT), (.5, -.3, -.4), (1.6, .8, .5), .012, 1800, 'arm_l', wear=(0, 0)), piece('arm_r', fleshy(a(-1), RIGHT, -1), (-1.6, -.3, -.4), (-.5, .8, .5), .012, 1800, 'arm_r', wear=(0, 0))]
    P += [carry(mon(k), m, n, faces=f) for k, m, n, f in (('armhairl', LEFT, 'arm_l', 3500), ('brazier_l', LEFT, 'arm_l', 7000), ('gauntlet_l', LEFT, 'arm_l', 5000), ('fist_l', LEFT, 'arm_l', 6000), ('armhairr', RIGHT, 'arm_r', 3500), ('brazier_r', RIGHT, 'arm_r', 7000), ('gauntlet_r', RIGHT, 'arm_r', 5000), ('hand_r', RIGHT, 'arm_r', 5000), ('hammer', RIGHT, 'arm_r', 7500))]
    leg = [piece('leg', fleshy(lambda q: np.maximum(C.legflesh(q), .03 - q[:, 0]), LEGS), (.0, -1.4, -.7), (.95, .0, .4), .012, 2200, 'leg_l', wear=(0, 0))] + [carry(mon(k), LEGS, 'leg_l', faces=f, cut=c) for k, f, c in (('greave_l', 3500, None), ('foot_l', 3500, None), ('leghair', 4500, lambda p: .06 - p[:, 0]))]
    return thin(P + leg + [other(q, 'leg_r') for q in leg], 108000)
F = np.array([-1, 1, 1.]); SH = LEFT.on(C.S0); HI = LEGS.on(C.HIP); FO = np.array([0, .30, -.62])
MOVES = dict(head=dict(at=HO, fold=HO - [0, .55, .20]), skirt=dict(at=(0, -.60, 0), fold=(0, -.14, 0)), flues=dict(at=FO, fold=FO - [0, .85, -.30]), arm_l=dict(at=SH, fold=SH * [.42, .45, 1], turn=(2, -.55)), arm_r=dict(at=SH * F, fold=SH * F * [.42, .45, 1], turn=(2, .55)), leg_l=dict(at=HI, fold=(.16, .02, -.02)), leg_r=dict(at=HI * F, fold=(-.16, .02, -.02)))
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.1, rough=.6)
