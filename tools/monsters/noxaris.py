"""
Noxaris drawn in code, after the owner's own design: the centaur knight of the eclipse. A black horse in violet lacquered
plate with silver edges, the knight in mail and plate above it, a ring of dark spikes behind his horned helm, a crescent
blade on his staff and a round shield on his arm.
"""
from creature import *

VIO, PLUM, NIGHT = np.array([94, 34, 146.]), np.array([158, 48, 164.]), np.array([34, 28, 44.])
SIL, STEEL, MAG, PINK = np.array([200, 202, 216.]), np.array([84, 82, 98.]), np.array([255, 58, 214.]), np.array([255, 170, 246.])
HD, HC_, HT = np.array([14, 11, 21.]), np.array([43, 34, 60.]), np.array([108, 90, 146.])   # the horse's coat
MS, MV, MK = (.40, .30), (.22, .34), (.15, .46)   # surfaces: silver, violet lacquer, blackened steel
T0 = np.array([0, 1.12, .23])   # where the knight grows out of the horse
F = {1: (np.array([.165, .98, .24]), np.array([.185, .70, .24]), np.array([.185, .43, .36]), np.array([.185, .16, .31]), np.array([.185, .055, .37])),
     -1: (np.array([.165, .98, .24]), np.array([.185, .70, .17]), np.array([.180, .43, .21]), np.array([.180, .16, .14]), np.array([.180, .055, .18]))}
H = {1: (np.array([.15, 1.0, -.52]), np.array([.195, .73, -.40]), np.array([.19, .45, -.70]), np.array([.19, .16, -.66]), np.array([.19, .055, -.61])),
     -1: (np.array([.15, 1.0, -.52]), np.array([.195, .73, -.36]), np.array([.19, .45, -.62]), np.array([.19, .16, -.52]), np.array([.19, .055, -.46]))}
TAIL = [(0, 1.10, -.74), (0, 1.12, -.86), (0, 1.00, -.98), (0, .80, -1.05)]
HEAD = np.array([0, 1.885, .27]); S0 = {s: np.array([s * .275, 1.575, .19]) for s in (1, -1)}
ARM = {-1: (S0[-1], np.array([-.43, 1.31, .10]), np.array([-.50, 1.27, .40])), 1: (S0[1], np.array([.45, 1.33, .07]), np.array([.36, 1.24, .37]))}
STAFF = (np.array([-.415, .12, .43]), np.array([-.575, 1.98, .375]))
BONES = Bones(dict(neck=(None, (0, 1.62, .19), .35), head=('neck', (0, 1.76, .21), .45), leg_fl=(None, tuple(F[1][0] + [0, -.04, 0]), .45), leg_fr=(None, tuple(F[-1][0] * [-1, 1, 1] + [0, -.04, 0]), .45),
    leg_bl=(None, tuple(H[1][0]), .3), leg_br=(None, tuple(H[-1][0] * [-1, 1, 1]), .3), tail=(None, TAIL[0], .35), tail_tip=('tail', TAIL[2], .4)))
def tint(p, c, f=11, a=.16): return np.asarray(c, float) * (1 + a * bumps(p, f) + a * .5 * speck(p, 40))[:, None]
def lacquer(p, c=VIO):
    """Violet lacquer over steel: deep, a little clouded, thin at places."""
    b = bumps(p, 6); s = speck(p, 26, 2); return lerp(np.asarray(c, float) * (.90 + .26 * b + .08 * s)[:, None], np.asarray(c, float) * .36, np.clip(-b * .9 - .20, 0, .85))
def silver(p): return beaten(p, SIL * [.98, .97, 1.], .034, .45) * (1 + .05 * strands(p, (0., 1., 0), 60, 6))[:, None]
def black(p): return STEEL * .62 * (.92 + .16 * bumps(p, 9) + .10 * speck(p, 34))[:, None]
def shell(s, off, th, *cuts): return np.maximum.reduce([np.abs(s - off) - th, *cuts])
def mail(p, col=(70, 66, 84)):
    """Riveted rings, row by row: how deep, and the colour."""
    k = 34.; x, y, z = p.T; a = np.arctan2(x, z) * .16 + .6 * x; r = y * k; row = np.floor(r); u = (a * k * 1.15 + .5 * (row % 2)) % 1 - .5; v = r - row - .5; d = np.abs(np.hypot(u, v * .9) - .33); return np.clip(d * 5.5 - .35, 0, 1)

# ---- the horse
def trunk(m):
    d = ellipsoid(m, (0, .95, -.17), (.225, .235, .43)); d = melt(d, ellipsoid(m, (0, .98, .22), (.225, .25, .20)), .10); d = melt(d, ellipsoid(m, (.085, 1.0, -.53), (.165, .22, .25)), .09); d = melt(d, ellipsoid(m, (.10, .90, .33), (.105, .13, .10)), .05); return melt(d, ellipsoid(m, (0, 1.10, .20), (.175, .16, .15)), .10)
def leg(q, J, back):
    A, B, C, D, E = J
    if back: d = limb(q, [A, (A + B) / 2 + [.02, 0, .06], B], (.165, .155, .115))[0]; d = melt(d, limb(q, [B, (B * .45 + C * .55) + [0, 0, .02], C], (.112, .074, .060))[0], .05); d = melt(d, limb(q, [C + [0, .02, -.05], C, C + [0, -.10, .015]], (.022, .036, .034))[0], .03)
    else: d = limb(q, [A, (A + B) / 2 + [.025, 0, .02], B], (.125, .118, .088))[0]; d = melt(d, limb(q, [B, (B + C) / 2 + [.01, .03, 0], C], (.086, .070, .056))[0], .04); d = melt(d, ellipsoid(q, C + [0, 0, .008], (.052, .060, .052)), .02)
    d = melt(d, limb(q, [C, (C + D) / 2, D], (.048, .036, .042))[0], .025); d = melt(d, limb(q, [(C + D) / 2 + [0, .05, -.028], D + [0, .02, -.034]], (.015, .019), 4)[0], .02); d = melt(d, sphere(q, D, .047), .02); return melt(d, limb(q, [D, E + [0, .03, -.01]], (.042, .044), 4)[0], .02)
def legs(p):
    r = p[:, 0] > 0; q = p * np.where(r, 1, -1)[:, None] ** np.array([1, 0, 0]); d = np.full(len(p), 9.)
    for s, w in ((1, r), (-1, ~r)):
        if w.any(): d[w] = np.minimum(leg(q[w], F[s], 0), leg(q[w], H[s], 1))
    return d
def horse(p): return melt(melt(trunk(fold(p)), legs(p), .055), limb(p, TAIL[:3], (.075, .062, .045))[0], .05)
def coat(p):
    x, y, z = p.T; k = step(.80, .55, y)[:, None]; return unit(np.stack([x * .6, -.35 + 0 * y, -np.ones(len(p))], 1) * (1 - k) + np.stack([0 * x, -np.ones(len(p)), -.15 + 0 * x], 1) * k)
def body(p):
    f = coat(p)
    return [Shape(horse(p), lambda k: furry(p[k], f[k], HD, HC_, HT) * (1 + .20 * bumps(p[k], 4))[:, None], lambda k: np.clip(.42 - .42 * hair(p[k], f[k]), 0, 1), (.04, .58))]
def bend(p):
    x, y, z = p.T; low = step(.95, .72, y) * step(.02, .07, np.abs(x)); o = {}
    for n, s, f in (('leg_fl', 1, 1), ('leg_fr', -1, 1), ('leg_bl', 1, 0), ('leg_br', -1, 0)): o[n] = low * (x * s > 0) * ((z > -.10) if f else (z <= -.10))
    t = step(-.72, -.84, z) * step(.80, .95, y); e = step(-.93, -1.02, z); o['tail'] = t * (1 - e); o['tail_tip'] = t * e; return o
R = np.random.default_rng(5)
def tail():
    n = 95; C = curve(TAIL, 8); t = R.beta(1.2, 1.6, n) * .92; i = np.clip((t * (len(C) - 1)).astype(int), 0, len(C) - 2); a = R.uniform(0, 2 * np.pi, n); w = unit(C[i + 1] - C[i]); u = np.stack([np.cos(a), np.sin(a) * .5, np.sin(a) * .6 - .1], 1); K = Locks(C[i] + u * .045, unit(w * .7 + u * .17 + [0, -1.05, -.10]), R.uniform(.40, .70, n) * (1.05 - .25 * t), R.uniform(.024, .038, n), .42, unit(u + [0, .2, -.6]), 6)
    return forge('tail', lambda p: [K.shape(p, HD, np.array([56, 26, 96.]), PLUM, MAG)], (-.4, .1, -1.6), (.4, 1.3, -.7), .009, 15000, lambda p: (lambda e: dict(tail=1 - e, tail_tip=e))(step(.98, .70, p[:, 1])), detail=.9)
def feather():
    """Long hair over the hooves, as heavy horses have."""
    pts = []; ways = []; own = []
    for s in (1, -1):
        for J in (F[s], H[s]):
            for h, m in ((.05, 13), (.015, 14), (-.02, 14)):
                for a in np.arange(m) * 2 * np.pi / m + h * 40: d = np.array([np.sin(a), 0, np.cos(a)]); pts.append((J[3] + [0, h, 0] + d * .045) * [s, 1, 1]); ways.append((d * .55 + [0, -1, 0]) * [s, 1, 1]); own.append(d * [s, 1, 1])
    n = len(pts); K = Locks(np.array(pts), np.array(ways), R.uniform(.085, .125, n), R.uniform(.012, .018, n), .22, np.array(own), 9); return forge('feather', lambda p: [K.shape(p, HD, HC_ * 1.3, HT)], (-.32, .0, -.85), (.32, .28, .55), .0062, 9000, bend, detail=.9)
def hoof(J, s):
    E = J[4]
    def shapes(p):
        q = (p - E * [s, 1, 1]) * [s, 1, 1]; x, y, z = q.T; r = np.hypot(x, z - .012 + .38 * y); w = .074 - .38 * y; d = np.maximum(np.maximum(r - w, y - .036), -y - .055); shoe = np.maximum(np.maximum(np.abs(r - w + .004) - .016, np.abs(y + .044) - .012), -.0 - y - .055 + .0); rings = np.sin(y * 260) * .5 + .5
        cuff = np.maximum(np.abs(r - w - .002) - .010, np.abs(y - .034) - .010); return [Shape(d, lambda k: tint(p[k], (40, 34, 50)), lambda k: rings[k] * .35, (.12, .36)), Shape(shoe, lambda k: silver(p[k]), None, MS), Shape(cuff, lambda k: silver(p[k]), None, MS)]
    return shapes

# ---- the horse's armour
def rim(s, off, o, w=.0095, th=.015): return np.maximum(np.abs(s - off) - th, np.abs(o + w) - w) - .003   # stands a hair proud of its plate
def studs(p, C, r): return np.linalg.norm(p[:, None] - C[None], axis=2).min(1) - r
def peytral(p):
    """Three broad lames across the chest, a crescent on the middle one."""
    m = fold(p); x, y, z = m.T; s = trunk(m); out = []
    for i, (y0, y1, w, o) in enumerate(((.97, 1.14, .235, .044), (.86, 1.01, .225, .034), (.76, .90, .19, .024))):
        q = np.maximum.reduce([np.abs(x) - w, y - y1 + .05 * (x / w)**2, y0 + .16 * (x / w)**2 * .5 - y - .02 * np.cos(x * 0), .06 - z]); out += [Shape(np.maximum(np.abs(s - o) - .011, q), lambda k: lacquer(p[k]), lambda k, q=q: 1 - step(.003, .008, np.abs(q[k] + .040)), MV), Shape(rim(s, o + .002, q), lambda k: silver(p[k]), None, MS)]
    v = y - 1.055; moon = np.maximum(np.maximum(np.hypot(x, v) - .046, .040 - np.hypot(x, v - .020)), np.abs(s - .058) - .008); out.append(Shape(np.where(z > 0, moon, 9), lambda k: silver(p[k]), None, MS)); gem = np.where(z > 0, np.maximum(np.hypot(x, v - .020) - .021, np.abs(s - .060) - .010), 9.); out.append(Shape(gem, lambda k: (tint(p[k], MAG), .8), None, (0, .2))); return out
FLANK = [(-.03, .84), (.06, .92), (.08, 1.08), (.02, 1.17), (-.16, 1.165), (-.30, 1.13), (-.33, .99), (-.25, .86), (-.14, .80)]
def flank(p):
    m = fold(p); x, y, z = m.T; s = trunk(m); q = np.maximum(poly(z, y, FLANK), .05 - x); ribs = np.abs(((z + .02 * np.sin(y * 9)) / .085) % 1 - .5) * .085; strap = np.maximum(np.abs(s - .020) - .012, np.abs(z + .115 + .10 * (y - 1)) - .026); buckle = np.maximum(np.maximum(np.abs(z + .115 + .10 * (y - 1)) - .036, np.abs(y - .90) - .030), np.abs(s - .044) - .013)
    return [Shape(np.maximum(np.abs(s - .026) - .011, q), lambda k: lacquer(p[k]), lambda k: np.maximum((1 - step(.003, .009, np.abs(q[k] + .045))), .7 * (1 - step(.002, .008, ribs[k])) * (q[k] < -.055)), MV), Shape(rim(s, .028, q), lambda k: silver(p[k]), None, MS), Shape(np.where(x > .0, strap, 9), lambda k: tint(p[k], (62, 44, 58)), lambda k: (np.abs(np.abs(z[k] + .115 + .10 * (y[k] - 1)) - .019) < .003) * .8, (0, .7)), Shape(buckle, lambda k: silver(p[k]), lambda k: (np.maximum(np.abs(z[k] + .115 + .10 * (y[k] - 1)) - .021, np.abs(y[k] - .90) - .016) < 0) * .9, MS)]
def croup(p):
    """Lames over the rump, one under the next, like the plates of a beetle."""
    m = fold(p); x, y, z = m.T; s = trunk(m); out = []
    for i, (z0, z1, y0, o) in enumerate(((-.76, -.62, .97, .024), (-.68, -.50, .93, .033), (-.57, -.38, .95, .042))):
        q = np.maximum.reduce([z - z1, z0 - .05 * np.cos(x * 14) - z, y0 - y]); out += [Shape(np.maximum(np.abs(s - o) - .010, q), lambda k: lacquer(p[k]), lambda k, q=q: 1 - step(.003, .008, np.abs(q[k] + .036)), MV), Shape(rim(s, o + .002, q, .011, .016), lambda k: silver(p[k]), None, MS)]
    ridge = np.maximum(np.maximum(s - .064, x - .014), np.maximum(z + .40, -.74 - z)); return out + [Shape(np.where(y > 1.0, ridge, 9), lambda k: silver(p[k]), None, MS)]
def limbplate(J, s, back):
    """What each leg wears: a plate on the thigh, a cop on the knee, a sleeve on the cannon bone."""
    A, B, C, D, E = J
    def shapes(p):
        q = p * [s, 1, 1]; full = leg(q, J, back); x, y, z = q.T; out = []
        a = A + (B - A) * (.62 if back else .66) + [.05, 0, 0]; ax = unit(B - A); t = (q - a) @ ax; w = z - a[2] - t * ax[2] / max(-ax[1], .3) * 1.; o = poly(w, -t, [(-.095, .10), (0, .135), (.095, .10), (.10, -.02), (.055, -.12), (0, -.155), (-.055, -.12), (-.10, -.02)]); o = np.maximum(o, A[0] + .035 - x)
        out += [Shape(np.maximum(np.abs(full - .014) - .010, o), lambda k: lacquer(p[k]), lambda k: 1 - step(.003, .008, np.abs(o[k] + .034)), MV), Shape(rim(full, .017, o, .011, .010), lambda k: silver(p[k]), None, MS)]
        f = unit(np.array([.25, 0, 1.]) if not back else np.array([.55, 0, .55])); c = C + (np.array([0, .0, 0]) if not back else np.array([0, .03, .02])); r = q - c; h = r @ f; rr = np.sqrt((r[:, 0]**2 + (r[:, 1] * .82)**2 + r[:, 2]**2)); wing = np.maximum(np.abs(rr - .083) - .010, .018 - h - .35 * np.clip(r[:, 1], 0, 1)); fin = np.maximum(np.maximum(np.abs(r @ np.cross(f, [0, 1., 0])) - .010, rr - .118), np.maximum(.070 - rr, .05 - h)); edge = np.maximum(np.abs(rr - .085) - .015, np.abs(.018 - h - .35 * np.clip(r[:, 1], 0, 1) + .010) - .010)
        out += [Shape(wing, lambda k: silver(p[k]), lambda k: dents(p[k], .04) * .25, MS), Shape(fin, lambda k: silver(p[k]) * .9, None, MS), Shape(edge, lambda k: black(p[k]), None, MK), Shape(sphere(q, c + f * .094, .021), lambda k: lacquer(p[k], PLUM), None, MV)]
        ax = unit(D - C); L = np.linalg.norm(D - C); t = (q - C) @ ax; ctr = C + t[:, None] * ax; r = np.linalg.norm(q - ctr, axis=1); b = lambda a_, b_: np.maximum(a_ * L - t, t - b_ * L); R_ = .064 - .010 * np.clip(t / L, 0, 1); az = np.arctan2(q[:, 0] - ctr[:, 0], q[:, 2] - ctr[:, 2])
        out += [Shape(np.maximum(np.abs(r - R_) - .009, b(.34, .84)), lambda k: lacquer(p[k]), lambda k: np.maximum(1 - step(.002, .007, np.abs(((az[k] / 2.0) + .5) % 1 - .5) * .12), .8 * (1 - step(.0015, .005, np.abs(np.abs(t[k] / L - .66 + .07 * np.abs(((az[k] / 1.0) % 2) - 1)) * L - .014)))), MV)]
        for c_ in (.34, .84): out.append(Shape(np.maximum(np.abs(r - R_ - .003) - .015, np.abs(t - c_ * L) - .016), lambda k: silver(p[k]), None, MS))
        return out
    return shapes

# ---- the knight
def bust(m):
    d = ellipsoid(m, (0, 1.24, .215), (.150, .19, .120)); d = melt(d, ellipsoid(m, (0, 1.475, .195), (.205, .185, .145)), .07); d = melt(d, ellipsoid(m, (.105, 1.515, .275), (.115, .090, .075)), .04); d = melt(d, ellipsoid(m, (.20, 1.575, .19), (.115, .070, .085)), .05); return melt(d, limb(m, [(0, 1.58, .18), (0, 1.70, .195), (0, 1.80, .215)], (.088, .068, .066))[0], .05)
def under(p):
    """The mail shirt, and the arms in it."""
    d = bust(fold(p))
    for s in (1, -1): S, E, W = ARM[s]; a = limb(p, [S, (S + E) / 2 + [s * .012, 0, -.01], E], (.092, .082, .062))[0]; a = melt(a, limb(p, [E, (E + W) / 2, W], (.062, .058, .044))[0], .03); d = melt(d, a, .045)
    k = mail(p); return [Shape(d, lambda i: tint(p[i], (74, 70, 90)) * (1 - .55 * k[i])[:, None], lambda i: k[i] * .8, (.32, .44))]
def upper(p): x, y, z = p.T; return dict(neck=step(1.66, 1.76, y) * step(.12, .09, np.abs(x)))
CUIR = [(-.3, 1.70), (0, 1.625), (.06, 1.640), (.105, 1.685), (.165, 1.665), (.205, 1.58), (.215, 1.47), (.19, 1.385), (.10, 1.335), (0, 1.315), (-.3, 1.30)]
GEM = np.array([0, 1.505]);
def cuirass(p):
    m = fold(p); x, y, z = m.T; s = bust(m) if False else melt(ellipsoid(m, (0, 1.475, .195), (.205, .185, .145)), melt(ellipsoid(m, (.105, 1.515, .275), (.115, .090, .075)), ellipsoid(m, (0, 1.24, .215), (.150, .19, .120)), .04), .07); f = z > .2; o = np.maximum(poly(x, y, CUIR), np.maximum(-(z - .02), 0) * 0 - .5); r = np.hypot(x, y - GEM[1]); d = np.maximum(np.maximum(np.abs(s - .026) - .012, o), np.where(f, .058 - r, -9)); keel = np.maximum(np.maximum(s - .052 + x * 1.5, x - .014), np.maximum(o + .02, np.where(f, 0, 9))); keel = np.where(r < .085, 9., keel)
    seam = np.minimum.reduce([np.abs(o + .040), np.abs(r - .105), np.abs(x - .105 - .25 * (y - 1.47)) + 9 * (r < .105)]); g = s - .022; bez = np.hypot(r - .066, g - .012) - .016; gem = np.sqrt((x / .056)**2 + ((y - GEM[1]) / .056)**2 + ((g - .002) / .036)**2) - 1; gem = np.where(f, gem * .036, 9.); bez = np.where(f, bez, 9.); pr = np.arctan2(x, y - GEM[1]); prong = np.where(f, np.sqrt((np.abs((pr / (2 * np.pi) * 8) % 1 - .5) / 8 * 2 * np.pi * .066)**2 + (r - .062)**2 + (g - .026)**2) - .011, 9.)
    def glow(k): t = np.clip(r[k] / .056, 0, 1); a = np.abs(((pr[k] + .3) / (2 * np.pi) * 6) % 1 - .5); c = ramp(np.clip(t * .8 + .25 * (a < .04) + .12 * speck(p[k], 40), 0, 1), PINK, MAG, (186, 24, 170), (110, 14, 120)); return c, .95 - .45 * t
    return [Shape(d, lambda k: lacquer(p[k]), lambda k: 1 - step(.003, .009, seam[k]), MV), Shape(rim(s, .028, o, .0095, .016), lambda k: silver(p[k]), None, MS), Shape(keel, lambda k: silver(p[k]), None, MS), Shape(bez, lambda k: silver(p[k]), None, MS), Shape(gem, glow, None, (0, .16)), Shape(prong, lambda k: silver(p[k]), None, MS)]
def faulds(p):
    """Bands about the waist, silver over black, and a short skirt of plates."""
    m = fold(p); x, y, z = m.T; s = ellipsoid(m, (0, 1.24, .215), (.150, .30, .120)); out = []
    for i, c in enumerate((1.335, 1.290, 1.245, 1.200)): out.append(Shape(np.maximum(np.abs(s - .020 - .005 * i + .10 * (y - c)) - .011, np.abs(y - c + .012 * np.cos(x * 12)) - .026), (lambda k: silver(p[k])) if i % 2 == 0 else (lambda k: black(p[k])), lambda k, c=c: dents(p[k], .04) * .25, MS if i % 2 == 0 else MK))
    belt = np.maximum(np.abs(s - .042) - .014, np.abs(y - 1.160) - .024); out.append(Shape(belt, lambda k: tint(p[k], (62, 44, 58)), lambda k: (np.abs(np.abs(y[k] - 1.160) - .017) < .003) * .8, (0, .7))); buck = np.where(z > .2, np.maximum(np.maximum(np.hypot(x, y - 1.160) - .044, .030 - np.hypot(x - .014, y - 1.160)), np.abs(s - .056) - .014), 9.); out.append(Shape(buck, lambda k: silver(p[k]), None, MS))
    a = np.arctan2(x, z - .215); n = 9; w = (a / (2 * np.pi) * n + .5) % 1 - .5; ww = w / n * 2 * np.pi * .19; lng = 1.02 + .02 * np.cos(a * 2); q = np.maximum(np.abs(ww) - .058, np.maximum(y - 1.15, lng + 7.5 * ww**2 - y)); s2 = ellipsoid(m, (0, 1.10, .215), (.175, .55, .150)); out += [Shape(np.maximum(np.abs(s2 - .020 - .10 * (1.15 - y) - .02 * np.abs(w)) - .009, q), lambda k: lacquer(p[k]), lambda k: 1 - step(.002, .007, np.abs(q[k] + .024)), MV), Shape(rim(s2 - .10 * (1.15 - y) - .02 * np.abs(w), .022, q, .008, .013), lambda k: silver(p[k]), None, MS)]
    return out
def gorget(p):
    x, y, z = p.T; c = y - 1.655 - .10 * (z - .19); r = np.hypot(x, z - .19); R_ = .110 - .22 * c; return [Shape(np.maximum(np.abs(r - R_) - .010, np.abs(c - .012) - .040), lambda k: lacquer(p[k], VIO * .8), None, MV), Shape(np.hypot(r - R_ - .001, c - .050) - .0125, lambda k: silver(p[k]), None, MS), Shape(np.hypot(r - R_ - .002, c + .028) - .013, lambda k: silver(p[k]), None, MS)]

POLE = unit(np.array([.55, .83, .05]))
def pauldron(p):
    """A violet dome with a short horn, a black lame and a silver one under it."""
    c = S0[1] + [-.005, -.005, 0]; q = p - c; r = np.linalg.norm(q, axis=1); u = unit(np.cross(POLE, [0, 0, 1.])); v = np.cross(POLE, u); h = q @ POLE; th = np.arccos(np.clip(h / np.maximum(r, 1e-6), -1, 1)); az = np.arctan2(q @ v, q @ u); out = []
    for i, (R_, a, col, sf) in enumerate(((.176, .98, 0, MV), (.163, 1.34, 1, MK), (.150, 1.68, 2, MS))):
        lim = a + .10 * np.cos(az * 2 + .4) + (.05 * np.abs(np.sin(az * 4)) if i == 0 else 0); lame = np.maximum(np.abs(r - R_) - .009, (th - lim) * R_); tr = np.hypot(r - R_ - .002, (th - lim) * R_) - .0098; paint = (lambda k: lacquer(p[k]), lambda k: black(p[k]), lambda k: silver(p[k]))[col]
        out += [Shape(lame, paint, lambda k, lim=lim, R_=R_: np.maximum(1 - step(.003, .008, np.abs((th[k] - lim[k]) * R_ + .032)), (1 - step(.002, .007, np.abs(np.sin(az[k] * 2.5)) * .05)) * (i == 0) * (th[k] > .45)), sf), Shape(tr, (lambda k: silver(p[k])) if col != 2 else (lambda k: black(p[k])), None, MS if col != 2 else MK)]
    horn, t = limb(p, [c + POLE * .165, c + POLE * .225 + [.004, .0, -.01], c + POLE * .265 + [-.016, .022, -.03]], (.044, .031, .013), 6); col = np.hypot(np.hypot(q @ u, q @ v) - .050, h - .172) - .012; return out + [Shape(horn, lambda k: lerp(lacquer(p[k], VIO * .7), SIL * .8, np.clip(t[k] * 1.6 - .8, 0, 1)), lambda k: (np.abs((t[k] * 7) % 1 - .5) < .10) * .7, MV), Shape(col, lambda k: silver(p[k]), None, MS)]
def vambrace(s):
    S, E, W = ARM[s]; into, M = frame(E, W - E, (1, 0, 0)); L = np.linalg.norm(W - E); up = unit(np.array([s * .8, .15, -.5]))
    def shapes(p):
        q = into(p); t = q[:, 2] / L; r = np.hypot(q[:, 0], q[:, 1]); az = np.arctan2(q[:, 1], q[:, 0]); R_ = np.interp(t, [0, .3, 1.], [.082, .080, .060]); b = lambda a, c: np.maximum(a * L - q[:, 2], q[:, 2] - c * L); e = np.linalg.norm(p - E, axis=1); cop = np.maximum(np.abs(e - .090) - .010, .012 - (p - E) @ up); ce = np.maximum(np.abs(e - .092) - .015, np.abs((p - E) @ up - .018) - .009); pt = ellipsoid(p, E + up * .100, (.026, .026, .026)); flut = np.abs(np.sin(az * 5)) * .06
        return [Shape(np.maximum(np.abs(r - R_) - .009, b(.22, .96)), lambda k: lacquer(p[k]), lambda k: 1 - step(.002, .008, flut[k]), MV)] + [Shape(np.maximum(np.abs(r - R_ - .002) - .015, np.abs(t - c) * L - .013), lambda k: silver(p[k]), None, MS) for c in (.22, .96)] + [Shape(cop, lambda k: silver(p[k]), lambda k: dents(p[k], .04) * .25, MS), Shape(ce, lambda k: black(p[k]), None, MK), Shape(pt, lambda k: lacquer(p[k], PLUM), None, MV)]
    return shapes
def fist(s, axis, r0=.022):
    """A gauntlet closed round a bar at the wrist's end: `axis` is the bar's direction."""
    S, E, W = ARM[s]; f = unit(W - E); G = W + f * .070; into, M = frame(G, axis, f)   # x: the arm's way, y: across, z: along the bar
    flip = 1 if (M @ np.array([0, 1., 0])) @ np.array([s, 0, 0]) > 0 else -1
    def shapes(p):
        q = into(p) * [1, flip, 1]; x, y, z = q.T; out = [Shape(box(q, (-.030, .040, 0), (.052, .026, .055), .022), lambda k: black(p[k]), lambda k: dents(p[k], .035) * .3, MK), Shape(limb(p, [W - f * .03, W + f * .035], (.046, .044), 4)[0], lambda k: tint(p[k], (56, 48, 66)), None, (0, .7))]
        for i in range(4):
            c = -.043 + .0285 * i; R_ = r0 + .019; pts = [(-.012, .046, c), (R_ * .85, R_ * .80, c), (R_ * 1.12, -.004, c), (R_ * .55, -R_ * .95, c), (-R_ * .45, -R_ * .85, c)]; d, t = limb(q, pts, (.0165, .0165, .0155, .0145, .0125), 5); out.append(Shape(d, lambda k: black(p[k]) * 1.1, lambda k, t=t: (np.abs((t[k] * 3.2) % 1 - .5) < .09) * .9, MK)); kn = ellipsoid(q, (.022, .060, c), (.019, .013, .0135)); out.append(Shape(kn, lambda k: silver(p[k]), None, MS))
        d, t = limb(q, [(-.050, .010, -.045), (-.030, -.034, -.050), (.004, -.050, -.040)], (.019, .018, .014), 5); out.append(Shape(d, lambda k: black(p[k]) * 1.1, None, MK)); return out
    return shapes
SX = unit(STAFF[1] - STAFF[0]); SL = np.linalg.norm(STAFF[1] - STAFF[0])
BI, BM = frame(STAFF[1] + SX * .02, (0, -.03, -1), (-1, 0, 0))   # the blade's own plane: x out to its side, y up
def staff(p):
    t = (p - STAFF[0]) @ SX; r = np.linalg.norm(p - STAFF[0] - t[:, None] * SX, axis=1); az = np.arctan2(p[:, 0] - STAFF[0][0] - t * SX[0], p[:, 2] - STAFF[0][2] - t * SX[2]); g = (np.array([-.5, 1.27, .47]) - STAFF[0]) @ SX; grip = np.abs(t - g) - .16; rod = np.maximum(r - .0195 - .0025 * (grip < 0), np.maximum(-t, t - SL)); out = [Shape(rod, lambda k: lerp(lacquer(p[k], VIO * .62), tint(p[k], (70, 46, 58)), (grip[k] < 0) * 1.), lambda k: np.where(grip[k] < 0, (np.abs(((t[k] * 26 + az[k] / (2 * np.pi)) % 1) - .5) < .10) * .9, 0), (.1, .5))]
    for c, w in ((.30, .018), (.52, .012), (g - .17, .014), (g + .17, .014), (1.42, .012), (1.62, .018), (SL - .05, .030)): out.append(Shape(np.maximum(r - .0315 + .004 * np.cos((t - c) * 90), np.abs(t - c) - w), lambda k: silver(p[k]), None, MS))
    kn = ellipsoid(p, STAFF[0], (.036, .046, .036)); out.append(Shape(kn, lambda k: silver(p[k]), lambda k: (np.abs((az[k] / (2 * np.pi) * 8) % 1 - .5) < .07) * .8, MS))
    q = BI(p); x, y, z = q.T; x = x - .035; y = y - .235; a = np.hypot(x, y) - .225; b = .182 - np.hypot(x + .088, y - .046); o = np.maximum(a, b); th = np.clip(-a * .55, .0015, .020); blade = np.maximum(o, np.abs(z) - th); blade = blade * .8; eng = np.minimum(np.abs(a + .048), np.abs(b + .016))
    def edge(k): e = np.clip(-a[k] / .040, 0, 1); c = lerp(silver(p[k]) * 1.08, lacquer(p[k], PLUM), step(.80, 1.0, e)); return c
    out.append(Shape(blade, edge, lambda k: 1 - step(.002, .006, eng[k]), (.35, .26))); ck = BI(p); sock = ellipsoid(ck, (0, .0, 0), (.044, .040, .040)); out.append(Shape(sock, lambda k: black(p[k]), None, MK)); gem = np.maximum(np.linalg.norm(ck[:, :2] - [0, .0], axis=1) - .023, np.abs(ck[:, 2]) - .046); out.append(Shape(gem, lambda k: (tint(p[k], MAG), .9), None, (0, .2))); web = limb(ck, [(-.045, .055, 0), (0, .035, 0), (.055, .050, 0), (.115, .085, 0)], (.010, .024, .022, .011), 7)[0]; out.append(Shape(web, lambda k: silver(p[k]), None, MS)); return out
SC = np.array([.465, 1.265, .30]); SN = unit(np.array([.86, .02, .50])); si, SM = frame(SC, SN, (0, 0, -1))
def shield(p):
    q = si(p); u, v, w = q.T; r = np.hypot(u, v); az = np.arctan2(v, u); R0 = .215; dome = w - .055 * (1 - (r / R0)**2); d = np.maximum(np.abs(dome) - .011, r - R0); ring = np.hypot(r - .122, dome - .010); n = 12; k0 = np.abs((az / (2 * np.pi) * n) % 1 - .5) / n * 2 * np.pi; riv = np.sqrt((k0 * .172)**2 + (r - .172)**2 + (dome - .012)**2) - .0105; rays = np.abs((az / (2 * np.pi) * 24) % 1 - .5) * r * .26; cres = np.maximum(np.maximum(np.hypot(u, v) - .066, .058 - np.hypot(u - .026, v - .014)), np.abs(dome - .016) - .010); back = np.maximum(np.abs(box(q, (0, 0, -.035), (.020, .10, .016), .008)) - .004, 0 * r)
    return [Shape(d, lambda k: lerp(lacquer(p[k]), black(p[k]) * .75, (r[k] < .122) * 1.), lambda k: np.where(r[k] < .108, .8 * (1 - step(.0015, .006, rays[k])), 1 - step(.002, .007, np.abs(r[k] - .150))), (.2, .36)), Shape(np.hypot(r - R0, dome) - .0165, lambda k: silver(p[k]), lambda k: (np.abs((az[k] / (2 * np.pi) * 40) % 1 - .5) < .10) * .5, MS), Shape(ring - .0125, lambda k: (ramp(np.clip(.5 + .5 * speck(p[k], 24), 0, 1), (214, 30, 190), MAG, PINK), .95), None, (0, .2)), Shape(np.minimum(np.hypot(r - .102, dome - .008), np.hypot(r - .142, dome - .008)) - .0095, lambda k: silver(p[k]), None, MS), Shape(riv, lambda k: silver(p[k]), None, MS), Shape(cres, lambda k: silver(p[k]), None, MS), Shape(box(q, (0, 0, -.03), (.018, .09, .014), .008), lambda k: tint(p[k], (62, 44, 58)), None, (0, .7))]
HO = np.array([0, 1.90, -.035]); HR = .385
SPK = [(a, l) for a, l in zip(np.radians([-118, -92, -66, -44, -22, 0, 22, 44, 66, 92, 118]), (.085, .12, .10, .15, .12, .20, .12, .15, .10, .12, .085))]
def halo(p):
    q = p - HO; x, y, z = q.T; r = np.hypot(x, y); a = np.arctan2(x, y); prof = box2(r - HR, z, .036, .024, .010); inner = box2(r - HR + .040, z, .012, .032, .005); outer = box2(r - HR - .036, z, .010, .030, .005); groove = np.hypot(r - HR, np.abs(z) - .024) - .0095; n = 44; tick = np.abs((a / (2 * np.pi) * n) % 1 - .5) / n * 2 * np.pi * HR; out = [Shape(prof, lambda k: black(p[k]), lambda k: (1 - step(.002, .007, tick[k])) * (np.abs(r[k] - HR) > .012), MK), Shape(inner, lambda k: silver(p[k]) * .9, None, MS), Shape(outer, lambda k: lacquer(p[k], PLUM), None, MV), Shape(groove, lambda k: (ramp(np.clip(.5 + .6 * speck(p[k], 12), 0, 1), (120, 12, 120), (214, 30, 190), MAG), .55), None, (0, .3))]
    for th, l in SPK:
        d = np.array([np.sin(th), np.cos(th)]); s = x * d[0] + y * d[1] - HR - .030; c = np.abs(x * d[1] - y * d[0]); f = np.clip(s / l, 0, 1); w = np.interp(f, [0, .5, .93, 1.], [.035, .024, .013, .006]); sp = np.maximum(np.hypot(c, z * 1.2) - w, np.maximum(-s - .01, s - l)) * .85; f_ = f; out.append(Shape(sp, lambda k, f_=f_: ramp(np.clip(f_[k] + .06 * bumps(p[k], 9), 0, 1), VIO * .55, PLUM * .95, PLUM * 1.25, SIL * [1., .82, 1.]), lambda k, c=c: (1 - step(.001, .004, c[k])) * .5, (.3, .3))); out.append(Shape(np.maximum(np.hypot(c, z * 1.2) - .040, np.abs(s - .010) - .010), lambda k: silver(p[k]), None, MS))
    for s in (1, -1):   # held by two brackets from the shoulder blades
        d, t = limb(p, [(s * .09, 1.56, .055), (s * .13, 1.60, -.04), (s * .17, 1.60, -.055), (s * .205, HO[1] - HR * .85, HO[2])], (.026, .022, .022, .026), 6); out.append(Shape(d, lambda k: black(p[k]), lambda k, t=t: (np.abs((t[k] * 6) % 1 - .5) < .08) * .8, MK)); out.append(Shape(sphere(p, (s * .205, HO[1] - HR * .85, HO[2]), .040), lambda k: silver(p[k]), None, MS))
    return out

# ---- the helm
hi_, HM = frame(HEAD, (0, -.04, 1))
def shellhead(m): d = ellipsoid(m, (0, .020, -.018), (.108, .128, .128)); d = melt(d, ellipsoid(m, (0, -.055, .035), (.074, .085, .085)), .05); return melt(d, limb(m, [(0, -.02, .100), (0, -.075, .118), (0, -.125, .092)], (.042, .034, .018))[0], .035)
def helm(p):
    q = hi_(p); m = fold(q); x, y, z = m.T; s = shellhead(m); slit = np.maximum(np.maximum(np.abs(y - .006 - .22 * x) - .0135, x - .088), .02 - z); d = np.maximum(s, -np.maximum(slit, .0 - s - .030)); lamp = np.maximum(np.maximum(s + .012, np.abs(y - .006 - .22 * x) - .022), np.maximum(x - .094, .02 - z)); brow = np.maximum(np.maximum(np.abs(s - .008) - .010, np.abs(y - .036 - .30 * x) - .013), .0 - z + 0); lip = np.maximum(np.maximum(np.abs(s - .006) - .009, np.abs(y + .022 - .16 * x) - .008), .01 - z); keel = np.maximum(np.maximum(s - .016, x - .010 + .0 * y), np.maximum(y + .020, .02 - z)); keel = np.where(y < -.01, keel, 9.)
    holes = np.min([np.hypot(x - a, y - b) for a, b in ((.030, -.052), (.030, -.074), (.030, -.096), (.050, -.050), (.050, -.072))], 0) - .0052; seam = np.minimum(np.abs(z + .012 + .10 * (y - .02)) + 9 * (y < -.10), np.abs(y - .066 - .30 * x) + 9 * (z < 0)); ear = np.hypot(y + .004, z + .012); cup = np.maximum(ear - .046, np.abs(x - .110) - .014); er = np.hypot(ear - .046, x - .120) - .0095; eg = np.maximum(ear - .020, np.abs(x - .124) - .008)
    dia = np.maximum((np.abs(x) / .034 + np.abs(y - .098 - .0) / .048 - 1) * .026, np.abs(s - .012) - .013); dia = np.where(z > 0, dia, 9.); dg = np.maximum((np.abs(x) / .017 + np.abs(y - .098) / .026 - 1) * .014, np.abs(s - .022) - .010); dg = np.where(z > 0, dg, 9.); nr = np.hypot(x, z + .050); nape = []
    for i in range(3): y0 = -.062 - .036 * i; q_ = np.maximum(np.abs(y - y0) - .025, z + .030 + .06 * i * 0); n_ = np.abs(nr - .098 - .008 * i + .30 * (y - y0)); nape.append((np.maximum(n_ - .0065, q_), np.maximum(n_ - .0105, np.maximum(np.abs(y - y0 + .020) - .0065, z + .028))))
    # the crest: a broad blade of horn rising from the brow and falling back
    C = curve([(0, .110, .070), (0, .190, .080), (0, .285, .030), (0, .325, -.070), (0, .290, -.150)], 7); dd, t = chain(m * [1 / .52, 1, 1], C * [1, 1, 1], thick(len(C), .040, .040, .034, .025, .010)); crest = dd * .55
    ch = [limb(m, [(.082, .062, .015), (.150, .098, .000), (.205, .165, -.030), (.215, .245, -.050)], (.024, .021, .016, .007), 7), limb(m, [(.095, .010, -.050), (.150, .015, -.095), (.185, .055, -.150)], (.018, .015, .006), 6)]
    ring = [np.linalg.norm(m - a, axis=1) - r for a, r in (((.090, .066, .012), .029), ((.098, .010, -.052), .023))]; horn = lambda t: (lambda k: lerp(lacquer(p[k], VIO * .55), SIL * [.95, .86, 1.], np.clip(t[k] * 1.8 - .75, 0, 1)))
    out = [Shape(d, lambda k: np.where((slit[k] < .004)[:, None], 16, lacquer(p[k])), lambda k: np.maximum(1 - step(.002, .007, seam[k]), (holes[k] < 0) * (z[k] > 0) * 1.), MV), Shape(lamp, lambda k: (ramp(np.clip(x[k] / .09, 0, 1), PINK, MAG, (190, 20, 170)), 1.), None, (0, .3)), Shape(brow, lambda k: silver(p[k]), None, MS), Shape(lip, lambda k: silver(p[k]) * .85, None, MS), Shape(keel, lambda k: silver(p[k]), None, MS), Shape(cup, lambda k: silver(p[k]), None, MS), Shape(er, lambda k: black(p[k]), None, MK), Shape(eg, lambda k: lacquer(p[k], PLUM), None, MV), Shape(dia, lambda k: silver(p[k]), None, MS), Shape(dg, lambda k: (tint(p[k], MAG), .75), None, (0, .2)), *[c_ for a_, b_ in nape for c_ in (Shape(a_, lambda k: lacquer(p[k]), None, MV), Shape(b_, lambda k: silver(p[k]), None, MS))], Shape(crest, horn(t), lambda k: np.maximum((np.abs((t[k] * 11) % 1 - .5) < .07) * .55, 1 - step(.0015, .005, np.abs(x[k] - .010))), MV)]
    for (h, t_) in ch: out.append(Shape(h, horn(t_), lambda k, t_=t_: (np.abs((t_[k] * 9) % 1 - .5) < .09) * .6, MV))
    return out + [Shape(r, lambda k: silver(p[k]), None, MS) for r in ring]

def parts():
    P = [forge('hide', body, (-.4, .0, -1.1), (.4, 1.3, .6), .0085, 20000, bend, detail=.85, wear=(0, 0)), tail(), feather(), forge('peytral', peytral, (-.3, .7, .0), (.3, 1.2, .55), .0062, 9000, 'body', wear=(.3, .2)), forge('flank', flank, (-.35, .65, -.4), (.35, 1.25, .2), .0062, 9000, 'body', wear=(.3, .2)), forge('croup', croup, (-.35, .85, -.85), (.35, 1.3, -.3), .0062, 7000, 'body', wear=(.3, .2)),
        forge('mail', under, (-.65, 1.0, -.05), (.6, 1.9, .55), .0078, 9000, upper, wear=(0, 0)), forge('cuirass', cuirass, (-.3, 1.28, -.02), (.3, 1.75, .5), .0052, 12000, 'body', detail=1.4, wear=(.3, .2)), forge('faulds', faulds, (-.3, .95, -.02), (.3, 1.42, .5), .0056, 11000, 'body', detail=1.1, wear=(.3, .2)), forge('gorget', gorget, (-.16, 1.58, .02), (.16, 1.75, .38), .0060, 2000, 'body', wear=(.3, .2))]
    q = forge('pauldron_l', pauldron, (.05, 1.38, -.02), (.55, 1.88, .42), .0056, 7000, 'body', detail=1.2, wear=(.35, .2)); P += [q, mirrored(q, 'pauldron_r', 'body')]
    for s, ax in ((1, unit(np.cross(SN, [0, 0, 1.]))), (-1, SX)):
        S, E, W = ARM[s]; n = 'l' if s > 0 else 'r'; P += [forge('vambrace_' + n, vambrace(s), tuple(np.minimum(E, W) - .14), tuple(np.maximum(E, W) + .14), .0052, 4500, 'body', detail=1.1, wear=(.35, .2)), forge('fist_' + n, fist(s, ax), tuple(W - .16), tuple(W + .18), .0044, 5000, 'body', detail=1.2, wear=(.3, .2))]
    P += [forge('staff', staff, (-1.0, .0, .2), (-.2, 2.45, .6), .0052, 12000, 'body', detail=1.3, wear=(.35, .2)), forge('shield', shield, (.2, 1.0, .0), (.7, 1.55, .6), .0050, 9000, 'body', detail=1.4, wear=(.35, .2)), forge('halo', halo, (-.7, 1.4, -.15), (.7, 2.6, .12), .0058, 14000, 'body', detail=1.1, wear=(.3, .2)), forge('helm', helm, (-.26, 1.7, .0), (.26, 2.28, .5), .0044, 14000, 'head', soft=.005, detail=1.9, wear=(.3, .15))]
    for s, n in ((1, 'l'), (-1, 'r')):
        for J, b, k in ((F[s], 0, 'f'), (H[s], 1, 'b')): bone = f'leg_{k}{n}'; P += [forge(f'plate_{k}{n}', limbplate(J, s, b), (.02 if s > 0 else -.4, .1, J[2][2] - .35), (.4 if s > 0 else -.02, 1.1, J[2][2] + .45), .0056, 7000, bone, wear=(.35, .2)), forge(f'hoof_{k}{n}', hoof(J, s), tuple(J[4] * [s, 1, 1] - .12), tuple(J[4] * [s, 1, 1] + .12), .0062, 1600, bone, wear=(.3, .3))]
    return P
if __name__ == '__main__': run(parts, BONES, (), 2.4, faces=118000)
