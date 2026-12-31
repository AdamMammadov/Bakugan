"""
Maelstrom Thalgrim's ball, the game's own design. Closed: a wreck rolled into a ball, planked and copper-bottomed, held shut
by six arms that climb over it from below; the captain glares out of the hole torn in its bow, white coral over it, and the
stern windows burn at the back. Open: the wreck stands up on its six arms, the head rises out of the broken hull, the stern
castle lifts behind it with the mast and its torn sail, and two arms bring out the great guns.
What is the same on the monster (tools/monsters/maelstrom.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters'))
from creature import *
M = load(os.path.join(HERE, '..', 'monsters', 'maelstrom.py'), 'wreck'); B = load(os.path.join(HERE, 'thalgrim.py'), 'captain_ball')
T = B.T; T.skin = M.night
import beast
BRASS, FIRE, BONE, WET, MG = T.BRASS, M.FIRE, M.BONE, T.WET, T.MG
carry, piece, other, thin, at, clip, lay, polar, RIM, BOX = B.carry, B.piece, B.other, B.thin, B.at, B.clip, B.lay, B.polar, B.RIM, B.BOX
A = {}
def mon(name):
    if not A: P = M.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]

# ---- the planked hull
ROWS = 19; R0 = .902
def row(lat): return np.floor((lat / np.pi + .5) * ROWS)
def bow(lon, lat):
    """The hole torn in the front: below zero inside it, its edge different from plank to plank."""
    r = row(lat); mid = ((r + .5) / ROWS - .5) * np.pi; s = np.sign(lon); w = .68 * np.sqrt(np.clip(1 - ((mid - .09) / .47)**2, 0, 1)) + .16 * (rnd(r * 5 + 17 * (s > 0)) - .45); return np.where(np.abs(mid - .09) < .47, np.abs(lon) - w, .3) * np.cos(lat)
PORT = [(1.33, -.08), (2.05, -.08)]
def ports(p): m = fold(p); return [lay(m, at(a, b), (0, 1., 0), R0)[0] for a, b in PORT]
def timber(p, lon, lat, r):
    top = lat > 1.02; al, up = np.where(top, p[:, 2], lon * .9), np.where(top, p[:, 0] * .55 + .5, lat / np.pi + .5); c, l = M.planks(p, al, up, ROWS, .62); c = M.weedy(p, c, .05 - .55 * lat); d, g = grain(.105, 5).near(p); cop = lat < -.62; u = beaten(p, M.VERD * (.65 + .5 * rnd(g)[:, None]), .05, .5) * (.55 + .45 * step(0, .012, d))[:, None]; return np.where(cop[:, None], u, c), np.where(cop, 1 - step(.002, .010, d), l)
def bead(p, k): return beaten(p[k], BRASS, .035, .5, .7)
def hull(p, hole=bow, upper=9.):
    r, lon, lat, n = polar(p); h = hole(lon, lat); P = ports(p); q = np.min([box2(v[:, 0], v[:, 1], .078, .072, .012) for v in P], 0); d = np.maximum.reduce([r - R0, R0 - .075 - r, -h * .9, -q, lat - upper]) * .95; f = np.min([np.maximum(np.abs(box2(v[:, 0], v[:, 1], .078, .072, .012) - .014) - .020, np.abs(v[:, 2] - .012) - .030) for v in P], 0)
    band = np.min([np.maximum(np.abs(r - R0 - .012) - .026, np.abs(lat - c) * .9 - w) for c, w in ((-.62, .030), (.42, .028))], 0); band = np.maximum(np.maximum(band, .02 - h * .9), lat - upper + .02); gold = np.maximum(np.maximum(np.abs(r - R0 - .014) - .034, np.abs(lat - 1.02) * .9 - .034), .02 - h * .9); gold = np.where(upper > 2, gold, 9.)
    nn = 26; a = (lon / (2 * np.pi) * nn + .5) % 1 - .5; bolt = np.min([np.sqrt((a / nn * 2 * np.pi * np.cos(c) * R0)**2 + ((lat - c) * .9)**2 + (r - R0 - .036)**2) - .016 for c in (-.62, .42)], 0); bolt = np.maximum(np.maximum(bolt, .03 - h * .9), lat - upper + .02)
    gq = np.stack([p[:, 0], p[:, 2]], 1); hatch = np.maximum(np.maximum(box2(gq[:, 0], gq[:, 1], .235, .20, .02), np.abs(r - R0 - .006) - .030), -np.maximum(np.maximum(np.abs(((gq[:, 0] / .094) % 1) - .5) * .094 - .028, np.abs(((gq[:, 1] / .094) % 1) - .5) * .094 - .028), -9)); frame_ = np.maximum(np.abs(box2(gq[:, 0], gq[:, 1], .25, .215, .02)) - .024, np.abs(r - R0 - .010) - .032); lit = np.maximum(box2(gq[:, 0], gq[:, 1], .24, .205, .02), np.abs(r - R0 + .012) - .012); on = (p[:, 1] > 0) & (upper > 2)
    S = [Shape(d, lambda k: timber(p[k], lon[k], lat[k], r[k])[0], lambda k: timber(p[k], lon[k], lat[k], r[k])[1], (0, .8)), Shape(np.minimum(np.minimum(f, gold), np.where(on, frame_, 9.)), lambda k: bead(p, k), lambda k: dents(p[k], .035) * .3, MG), Shape(band, lambda k: T.rusty(p[k]), lambda k: dents(p[k], .05) * .35, T.MI), Shape(bolt, lambda k: bead(p, k), None, MG)]
    return S + [Shape(np.where(on, hatch, 9.), lambda k: M.WOOD * (.6 + .25 * bumps(p[k], 20))[:, None], None, (0, .8)), Shape(np.where(on, lit, 9.), lambda k: (np.tile(FIRE, (len(np.atleast_1d(k)), 1)), .75 + .15 * bumps(p[k], 9)), None, (0, .2))]
def guns(p):
    S = []; d = np.full(len(p), 9.); ins = np.zeros(len(p))
    for v in ports(p): r = np.hypot(v[:, 0], v[:, 1]); h = v[:, 2]; R = np.interp(h, [-.10, .02, .045, .060], [.046, .048, .060, .052]); e = np.maximum(np.maximum(r - R, np.abs(h + .02) - .082), -np.maximum(r - .030, -.05 - h)); ins = np.where(e < d, (r < .034) * 1., ins); d = np.minimum(d, e)
    return [Shape(d, lambda k: (lerp(beaten(p[k], T.BRONZE, .035, .5, .9), FIRE, ins[k]), ins[k] * .9), None, T.MB)]
def stern(p):
    """The stern gallery: two rows of lit windows in carved gold."""
    q, a = lay(p, at(np.pi, .06), (0, 1., 0), R0); x, y, h = q.T; far = a > 1.; win = np.full(len(p), 9.); fr = np.full(len(p), 9.); bars = np.full(len(p), 9.)
    for y0, hh, n, sp in ((.165, .098, 3, .190), (-.115, .112, 4, .190)):
        for i in range(n): c = (i - (n - 1) / 2) * sp; u, v = x - c, y - y0; w = np.where(v > hh - .07, np.hypot(u, np.maximum(v - hh + .07, 0)) - .07, box2(u, v, .070, hh, .012)); win = np.minimum(win, np.maximum(w, np.abs(h) - .014)); fr = np.minimum(fr, np.maximum(np.abs(w - .012) - .015, np.abs(h - .008) - .034)); bars = np.minimum(bars, np.maximum(np.maximum(np.minimum(np.abs(u), np.minimum(np.abs(v + .02), np.abs(v - .045))) - .0075, w), np.abs(h - .005) - .022))
    o = box2(x, y - .02, .440, .292, .05); rail = np.maximum(np.abs(o) - .024, np.abs(h - .010) - .042); mid = np.maximum.reduce([np.abs(y - .035) - .020, o, np.abs(h - .010) - .034]); shell_ = np.hypot(x, (y - .345) * 1.1); fan = np.maximum(np.maximum(shell_ - .125 - .010 * np.abs(np.cos(np.arctan2(x, y - .345) * 6)), .30 - y), np.abs(h - .012) - .040)
    S = [Shape(win, lambda k: (np.tile(FIRE, (len(np.atleast_1d(k)), 1)) * (.9 + .2 * bumps(p[k], 9))[:, None], .72 + .16 * bumps(p[k], 8)), None, (0, .12)), Shape(np.minimum.reduce([fr, bars, rail, mid]), lambda k: bead(p, k), lambda k: dents(p[k], .035) * .3, MG), Shape(fan, lambda k: bead(p, k), lambda k: 1 - step(.004, .016, np.abs(np.sin(np.arctan2(x[k], y[k] - .345) * 6)) * shell_[k] / 6), MG)]
    for s in S: s.d = np.where(far, 9., s.d)
    return S

# ---- the arms that hold it shut
class Climb(T.Arm):
    """An arm up the side of the ball, its suckers against it and showing a little on one side."""
    def __init__(s, L, r, rad, side=1, roll=.75): super().__init__([at(a, b, k) for (a, b), k in zip(L, np.broadcast_to(r, len(L)))], rad, (0, -1., 0), 7); N = unit(s.C); Q = np.cross(s.T, N) * side; D = -N * np.cos(roll) + Q * np.sin(roll); s.D = unit(D - (D * s.T).sum(1, keepdims=True) * s.T); s.S = np.cross(s.T, s.D)
QA = Climb([(.50, -1.40), (.74, -1.05), (.86, -.70), (.80, -.34), (.88, .02), (.93, .36), (.80, .66), (.52, .80), (.26, .76), (.24, .64), (.40, .60)], [.845, .855, .862, .866, .868, .872, .882, .892, .912, .925, .925], (.118, .116, .110, .102, .092, .080, .066, .050, .036, .026, .015), 1)
QB = Climb([(1.72, -1.40), (1.66, -1.05), (1.72, -.70), (1.68, -.34), (1.70, .02), (1.64, .38), (1.70, .74), (1.98, 1.00), (2.40, .98), (2.40, .84), (2.12, .82)], [.845, .855, .862, .866, .868, .872, .882, .892, .912, .925, .925], (.118, .116, .110, .102, .092, .080, .066, .050, .036, .026, .015), -1)
QC = Climb([(2.80, -1.40), (2.52, -1.05), (2.38, -.72), (2.42, -.36), (2.36, .0), (2.40, .34), (2.56, .60), (2.86, .70), (3.02, .60), (2.92, .50)], [.845, .855, .862, .866, .868, .876, .892, .912, .925, .925], (.112, .110, .104, .096, .086, .072, .054, .038, .026, .015), 1)
def reef():
    """White coral grown round the top of the hole, its tips alight."""
    g = np.random.default_rng(17); L = []
    def grow(lon, lat, a, l, r, n):
        b = (lon + np.sin(a) * l / np.cos(lat), lat + np.cos(a) * l); L.append(([at(lon, lat, .925), at((lon + b[0]) / 2 + g.normal(0, .012), (lat + b[1]) / 2, .932), at(*b, .930)], (r, r * .88, r * (.80 if n else .60)), n))
        if n:
            for s in (1, -1): grow(*b, a + s * g.uniform(.38, .75), l * g.uniform(.66, .85), r * .77, n - 1)
    grow(.17, .57, .0, .135, .034, 2); grow(.45, .47, .55, .140, .036, 2); grow(.64, .26, 1.15, .115, .030, 1)
    base = [at(a, b, .905) for a, b in ((0, .575), (.17, .555), (.33, .50), (.47, .41), (.58, .28), (.64, .12))]
    def shapes(p):
        m = fold(p); d = np.full(len(p), 9.); t = np.zeros(len(p))
        for c, r, n in L: e, k = limb(m, c, r, 3); f = e < d; t = np.where(f, (2 - n) + k, t); d = melt(d, e, .010) if d.min() < 9 else e
        crust = limb(m, base, (.040, .046, .044, .046, .040, .026), 4)[0] + .016 * bumps(p, 22) + .008 * bumps(p, 47); tip = step(1.9, 2.9, t) * (d < crust); d = melt(d, crust, .016); pb = lambda k: T.pebbles(p[k], .030)[0]; return [Shape(d, lambda k: (lerp(BONE * (.80 + .18 * pb(k) + .10 * bumps(p[k], 12))[:, None], FIRE, tip[k] * .9), tip[k] * .7), lambda k: .55 * (1 - pb(k)), (0, .65))]
    return clip(shapes, .982)
FACE = Move(M.HEAD.on(B.FO), frame(M.HO, (0, .02, 1))[1], (0, .02, .33), np.eye(3), np.array([1.34, 1.46, 1.14]) / 1.10)
def gloom(p): return [Shape(np.maximum(np.linalg.norm(p, axis=1) - .835 + .12 * step(.25, .5, p[:, 2]) * step(-.14, .05, p[:, 1]) - 1.25 * B.muzzle(p), .62 - np.linalg.norm(p, axis=1)), lambda k: T.skin(p[k], np.zeros(len(np.atleast_1d(k))), B.SKR) [0] * .6, lambda k: T.pores(p[k]), WET)]
_beard = B.beard()
def spill(p):
    """The beard, hanging out of the hole and down over the planks."""
    S = _beard(p / 1.022); out = np.linalg.norm(p, axis=1) - .978
    for s in S: s.d = np.maximum(s.d * 1.022, out)
    return S
def closed_parts():
    n = 'all'; inside = lambda p: np.maximum.reduce([-p[:, 2] + .1, -.40 - p[:, 1], np.linalg.norm(p, axis=1) - .925 + .075 * step(.46, .56, p[:, 1]), np.where(p[:, 1] < .06, np.abs(p[:, 0]) - .50, -9)]); P = [piece('gloom', gloom, *BOX, .012, 3000, n, detail=.35, wear=(0, 0)), piece('hull', hull, *BOX, .0076, 20000, n, soft=.010, detail=1.2, wear=(.05, .35)), piece('guns', guns, *BOX, .0068, 3000, n, wear=(.3, .3)), piece('stern', clip(stern), *BOX, .0068, 8000, n, detail=1.3, wear=(.3, .3)), piece('reef', reef(), *BOX, .0068, 7000, n, detail=1.2, wear=(0, .15)), carry(mon('head'), FACE, n, faces=9000, cut=inside, detail=1.3), piece('beard', spill, *BOX, .0072, 8500, n, detail=1.1, wear=(0, .15))]
    for k, a, s in (('arm_a', QA, 3), ('arm_b', QB, 5), ('arm_c', QC, 7)): q = piece(k, B.coiled(a, s), (-.1, -1.02, -1.02), (1.02, 1.02, 1.02), .0078, 4600, n, detail=1.0, wear=(0, .12)); P += [q, other(q, n)]
    return thin(P, 74000)

# ---- open
UP = B.UP
def brim(lon, lat): r = np.floor((lon / (2 * np.pi) + .5) * 40); return .52 + .13 * (rnd(r * 3) - .5) + .10 * np.cos(lon) * -1 - lat
def cup(p):
    """What is left of the hull, its top torn off plank by plank."""
    r, lon, lat, n = polar(p); return hull(p, lambda a, b: brim(a, b), 1.45)
NRG = T.Rings([(at(a, b, .82), r) for a, b, r in ((.75, .62, .085), (-.70, .70, .07), (1.35, .66, .075), (-1.30, .60, .085), (2.0, .72, .07), (-1.95, .74, .075), (.35, .80, .06), (-.30, .58, .06), (1.05, .92, .06), (-1.05, .95, .06), (0, .62, .055))])
def inner(p): return [Shape(melt(np.linalg.norm(p, axis=1) - .80, ellipsoid(p, (0, .50, .10), (.55, .36, .52)), .10), lambda k: T.skin(p[k], np.zeros(len(np.atleast_1d(k))), NRG), lambda k: T.pores(p[k]), WET)]
HEAD = Move(M.HO, np.eye(3), (0, .90, .32), np.eye(3), 1.12)
MAST = Move((0, 1.35, -.52), np.eye(3), (0, .62, -.74), np.eye(3), .80); CAST = Move((0, 1.38, -.92), np.eye(3), (0, .30, -.36), np.eye(3), .76); SR, SL = np.array([-.60, .22, .34]), np.array([.60, .22, .34]); GR, GL_ = Move((-.22, 1.10, .34), np.eye(3), SR, np.eye(3), .98), Move((.22, 1.10, .34), np.eye(3), SL, np.eye(3), .98)
ANCH = Move(T.AL + T.AM @ np.array([0, 0, .9]), T.AM, (0, -.20, .905), frame((0, 0, 0), (0, -1., -.12), (1., 0, 0))[1], .50)   # the anchor, catted up under its beard
def spar(p): q = MAST.back(p); return .8 * np.minimum(np.minimum(limb(q, M.MM, (.082, .076, .070), 5)[0], limb(q, M.YA, (.045, .062, .045), 5)[0]), np.linalg.norm(q - M.NEST, axis=1) - .26)   # the main mast with its yard and top, without the ropes
def open_parts():
    P = [piece('inner', inner, (-.9, -.9, -.9), (.9, 1., .9), .012, 5000, 'body', detail=.6, wear=(0, .1)), piece('cup', cup, *BOX, .0078, 17000, 'body', soft=.010, detail=1.1, wear=(.05, .35)), piece('guns', guns, *BOX, .0068, 3000, 'body', wear=(.3, .3))]
    P.append(carry(B.mon('anchor'), ANCH, 'body', faces=4500, detail=1.))
    P += [carry(mon(k), HEAD, 'head', faces=f, detail=d) for k, f, d in (('head', 13000, 1.2), ('beard', 9000, 1.1), ('crown', 11000, 1.))] + [carry(mon(k), CAST, 'stern', faces=f, detail=d) for k, f, d in (('castle', 13000, 1.1), ('lanterns', 4500, 1.1))] + [carry(mon(k), MAST, 'mast', faces=f, detail=d, cut=spar if k == 'masts' else None) for k, f, d in (('masts', 5500, .9), ('mainsail', 7500, 1.), ('pennant', 1500, 1.))]
    P += [carry(mon(k + s), m, 'arm_' + s, faces=f, detail=d) for s, m in (('r', GR), ('l', GL_)) for k, f, d in (('arm_', 8000, .95), ('gun_', 5500, 1.2))]
    for k, a, s, f in (('leg_a', B.L1, 3, 5800), ('leg_b', B.L2, 5, 5800), ('leg_c', B.L3, 7, 5800)): q = piece(k, B.coiled(a, s, cl=None), (.0, -1.3, -1.8), (2., .2, 1.6), .0088, f, k + 'l', detail=.9, wear=(0, .12)); P += [q, other(q, k + 'r')]
    return thin(P, 128000)
F = B.F; MOVES = {k: dict(v) for k, v in B.MOVES.items() if k.startswith('leg')} | dict(head=dict(at=(0, .60, .20), fold=(0, -.25, .0)), arm_r=dict(at=SR, fold=(-.05, -.10, -.25), turn=(1, -.7)), arm_l=dict(at=SL, fold=(.05, -.10, -.25), turn=(1, .7)), stern=dict(at=(0, .30, -.36), fold=(0, -.36, -.02)), mast=dict(at=(0, .62, -.74), fold=(0, -.60, -.10)))
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.1, rough=.55)
