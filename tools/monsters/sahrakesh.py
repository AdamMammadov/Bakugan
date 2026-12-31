"""
Sahrakesh, the serpent of the old caravanserai: a great cobra, coiled on the warm stones of its courtyard, wearing the hall it
guards. Its hood is a wall of glazed tile, turquoise and lapis round a golden star; its belly is fired brick; and the
scales down its back are cut and glazed to match. It sways before it strikes.
"""
from creature import *

TURQ, LAPIS, GOLD, WHITE = np.array([26, 158, 164.]), np.array([26, 52, 128.]), np.array([226, 170, 66.]), np.array([240, 234, 214.])
SANDY, OCHRE, BRICK, RUST, NIGHT, CORAL = np.array([222, 186, 132.]), np.array([196, 136, 72.]), np.array([164, 92, 58.]), np.array([116, 58, 40.]), np.array([18, 26, 56.]), np.array([206, 74, 48.])
SKIN, GLAZE, GILT = (0, .46), (0, .14), (.62, .30)
def coil(): # a loose heap of two turns, then up and over
    L = [(np.cos(a) * r, y, np.sin(a) * r * .92) for a, r, y in ((-2.7, 1.62, .080), (-2.0, 1.52, .115), (-1.2, 1.38, .165), (-.4, 1.30, .205), (.4, 1.24, .235), (1.2, 1.20, .250), (2.0, 1.16, .260), (2.8, 1.12, .270), (3.6, 1.05, .300), (4.4, .96, .390), (5.2, .84, .530), (6.0, .74, .660), (6.8, .66, .760), (7.6, .54, .850))]
    return L + [(-.20, .96, -.06), (-.26, 1.24, -.32), (-.06, 1.62, -.44), (.03, 2.02, -.30), (.01, 2.36, -.08), (0, 2.58, .16)]
SP = coil(); SR = (.050, .095, .150, .190, .220, .240, .250, .255, .260, .262, .262, .258, .250, .245, .240, .235, .215, .190, .165, .150)
bk = [np.array([0, 1., 0])] * 13 + [np.array([0, .9, -.4]), np.array([-.2, .4, -.9]), np.array([0, -.1, -1.]), np.array([0, 0, -1.]), np.array([0, .3, -1.]), np.array([0, .6, -.8]), np.array([0, .8, -.6])]
T = Tube(SP, SR, [unit(b) for b in bk], 12)
def star(x, y, n=8, r=1.):
    """How far outside an eight-pointed star of two squares; the points are cut short."""
    a = np.maximum(np.abs(x), np.abs(y)); b = (np.abs(x) + np.abs(y)) / 2**.5; return np.maximum(np.minimum(a, b) - .74 * r, np.hypot(x, y) - .985 * r)
def girih(x, y):
    """The tile pattern of the hood: stars on a lattice with crosses between them. -> how near a joint, which piece, which kind"""
    s = 1.; u, v = x / s, y / s; i, j = np.round(u), np.round(v); a, b = u - i, v - j; st = star(a, b, 8, .47); ins = star(a, b, 8, .27); joint = np.minimum(np.abs(st), np.abs(ins)); kind = np.where(ins < 0, 2, np.where(st < 0, 1, 0)); g = np.where(kind == 0, np.floor(u) * 13 + np.floor(v) * 5 + 3, i * 7 + j * 11); k = np.abs(np.abs(a) - np.abs(b)) / 2**.5; joint = np.where(kind == 1, np.minimum(joint, np.where(np.minimum(np.abs(a), np.abs(b)) < .8, np.minimum(k, np.minimum(np.abs(a), np.abs(b))), 9)), joint); return joint, g, kind
# ---- the hood: a broad shield behind the neck, hollowed towards the front
HO = np.array([.0, 2.12, -.25]); HU, HF = unit(np.array([0, .96, .22])), unit(np.array([0, -.20, .98]))
def flat(p):
    q = p - HO; y = q @ HU; k = step(-1.05, -.55, y) * step(.55, .30, y); return p + HF * ((q @ HF) * .85 * k)[:, None]
def hood(p):
    q = p - HO; x, y = q[:, 0], q @ HU; z = q @ HF; ax = np.abs(x); s = np.clip(-y, 0, 1.2); r = np.where(y > 0, np.hypot(x / .84, y / .56), np.hypot(x / (.84 * (1 - .62 * np.clip(s, 0, 1)**1.35)), y / 1.02)); mid = .24 * np.clip(ax / .8, 0, 1.2)**1.8 + .05 * np.clip(np.abs(y) / .6, 0, 1.2)**2 - .02; th = .026 + .030 * np.exp(-(ax / .22)**2) + .016 * step(.90, .97, r); d = np.maximum(np.abs(z - mid) - th, (r - 1) * .62); return melt(d * .9, np.hypot((r - .985) * .62, z - mid) - .030, .02), x, y, z - mid, r
def hoodface(k, x, y, zz, r, p):
    front = zz[k] > 0; X, Y = x[k], y[k]; X0, X = X, np.abs(X) - .455; med = star(X / .235, (Y - .02) / .235, 8, 1.); j, g, kind = girih(X0 / .150, (Y - .02) / .150); gr = rnd(g, 1); rim = r[k] > .925; big = med < 0; inner = star(X / .235, (Y - .02) / .235, 8, .60); core = np.hypot(X, Y - .02) / .235
    c = np.where((kind == 0)[:, None], LAPIS * (.75 + .5 * gr)[:, None], np.where((kind == 1)[:, None], TURQ * (.80 + .4 * rnd(g + np.floor(np.arctan2(Y, X) * 3), 2))[:, None], WHITE * (.94 + .06 * gr)[:, None])); band = np.abs(med + .0) < .10
    cm = np.where((inner < 0)[:, None], np.where((core < .22)[:, None], GOLD * 1.05, np.where((np.cos(8 * np.arctan2(Y - .02, X)) > 0)[:, None], LAPIS * .9, CORAL)), np.where((np.cos(16 * np.arctan2(Y - .02, X)) > 0)[:, None], TURQ * 1.05, WHITE)); c = np.where(big[:, None], cm, c); c = np.where(band[:, None], GOLD * 1.02, c); joint = np.minimum(np.where(big, np.minimum(np.abs(inner), np.abs(core - .22)) * .235, j * .150), np.abs(np.abs(med) - .10) * .235); grout = step(.0055, .0025, joint); c = lerp(c, SANDY * .80, grout); c = lerp(c * (1 + .06 * speck(p[k], 30))[:, None], GOLD * (.94 + .08 * bumps(p[k], 20))[:, None], rim * 1.)
    who, yy, xx, e = scales(X0 / .115, (Y + 2) / .100, .8); cb = ramp(np.clip(rnd(who, 3) + .1, 0, 1), TURQ * .55, TURQ * .8, TURQ, LAPIS * 1.4); eyeb = np.hypot(X + .06, Y - .06); cb = lerp(cb, WHITE * .95, step(.215, .205, eyeb) * step(.140, .150, eyeb)); cb = lerp(cb, NIGHT, step(.105, .095, eyeb)); cb = lerp(cb, NIGHT, .7 * step(.10, .0, e)); cb = lerp(cb, GOLD, rim * 1.)
    glow = np.where(front & big & (inner < 0) & (core < .22), .55, 0); ln = np.where(front, grout * .9, .8 * step(.10, .0, e)) * ~rim + rim * .5 * step(.4, .8, np.cos(np.arctan2(Y, X0) * 60)); return np.where(front[:, None], c, cb), glow, ln
# ---- the head
HC = np.array([0, 2.60, .20])
HK = 1.42
def inhead(p): q = p - HC; f = unit(np.array([0, -.14, .99])); u = unit(np.array([0, .99, .14])); return np.stack([q[:, 0], q @ u, q @ f], 1) / HK
def skull(m):
    d = melt(ellipsoid(m, (0, .02, .02), (.215, .135, .245)), ellipsoid(m, (0, -.016, .245), (.122, .078, .205)), .07); d = melt(d, ellipsoid(m, (.120, -.02, -.03), (.110, .105, .160)), .06); d = melt(d, limb(m, [(.060, .082, .330), (.140, .138, .165), (.160, .120, -.04)], (.022, .036, .030), 5)[0], .04); return d
EC, ein, EM = seat(skull, (.128, .058, .170), (.80, .16, .58), .016)
def head(p):
    q = inhead(p); m = fold(q); x, y, z = m.T; d = skull(m); e_ = ein(m); le = np.linalg.norm(e_, axis=1); mo = y + .062 - .045 * np.clip(.30 - z, 0, 1)**1.4 * 2.2; d = -melt(-d, np.maximum(np.abs(mo) - .0055, .02 - z), .008); d = -melt(-d, np.linalg.norm(m - [.045, .022, .418], axis=1) - .013, .008); d = -melt(-d, le - .055, .010); neck = T.at(flat(p))[0] * .8; d = np.maximum(melt(d, neck / HK, .06), (2.36 - p[:, 1]) / HK); who, yy, xx, e = scales(q[:, 0] / .060, (.6 - z) / .056, .8); top = y > -.02; low = mo < 0; band = step(.036, .030, np.abs(q[:, 0])) * (y > .0)
    def paint(k): c = ramp(np.clip(.25 + .6 * rnd(who[k], 1) + .15 * bumps(p[k], 7), 0, 1), OCHRE, SANDY * .95, SANDY * 1.08); c = lerp(c, TURQ * 1.02, .92 * step(.45, .62, rnd(who[k], 4)) * step(.05, .10, y[k]) * (z[k] < .30)); c = lerp(c, WHITE * .97, 1. * low[k] * step(.02, .06, z[k])); c = lerp(c, LAPIS, step(.012, .004, np.abs(y[k] - .035 - .10 * (z[k] - .1))) * step(.12, .02, z[k]) * step(.09, .12, x[k])); c = lerp(c, NIGHT, .92 * np.maximum(step(.068, .054, le[k]), step(.006, .003, np.abs(mo[k])) * (z[k] > .02))); return lerp(c, RUST, .5 * step(.12, .0, e[k]) * ~low[k])
    gem = ellipsoid(m, (0, .152, .070), (.036, .034, .052)); ring = np.hypot(np.maximum(np.abs(np.hypot(q[:, 0] / .040, (z - .07) / .056) - 1) * .045 - .0, 0), y - .146) - .010
    O = [Shape(d, paint, lambda k: np.maximum(.8 * step(.12, .0, e[k]) * ~low[k], 1 - step(0, .006, np.abs(mo[k])) * 1.) * 1., SKIN), Shape(le - .051, iris(e_, .051, ((255, 236, 150), (246, 190, 60), (210, 120, 30), (110, 46, 18)), (.30, 1.15), .52, (10, 8, 14), .9), None, (0, .05)), Shape(lids(e_, .051, .022, .030, .34, .008, 3.5), RUST * .9, None, (0, .5)), Shape(gem, lambda k: (ramp(np.clip((z[k] - .02) / .1, 0, 1), LAPIS, TURQ, (150, 250, 240)), np.full(len(k), .45)), None, (0, .05)), Shape(ring, lambda k: beaten(p[k], GOLD, .02, .3, 1.), None, GILT)]
    for o in O: o.d = o.d * HK
    return O
# ---- the long body
def body(p): return serpent(p, *T.at(flat(p)), SR)
def serpent(p, d, t, a, v, SR, late=.78):
    """Its long body on any line: glazed scales above, broad brick-edged plates below."""
    d = d * .8; aa = np.abs(a); bel = step(2.02, 2.14, aa + .10 * step(late, late + .08, t)); r = np.interp(t, np.linspace(0, 1, len(SR)), SR); n = 15; who, y, x, e = scales(a / (2 * np.pi) * n, v / .40, .8); hump = np.sqrt(np.clip(1 - x * x, 0, 1)); h = (.006 + .016 * y + .014 * hump) * (1 - bel) * np.clip(r / .2, .3, 1); br = v / .60; bf = (br % 1); h = h + bel * .034 * (1 - bf) * step(0, .10, bf); d = d - h; nk = step(.86, .90, t)
    dm = np.abs(((v / 1.62) % 1) - .5) * 2; diam = aa / 1.05 + dm * 1.0; edge = np.abs(diam - .80); inn = diam < .80; core = diam < .42
    def paint(k):
        g = rnd(who[k], 1); c = ramp(np.clip(g * .8 + .1 + .10 * bumps(p[k], 5), 0, 1), OCHRE * .9, OCHRE * 1.08, SANDY, SANDY * 1.08); z_ = np.where(inn[k][:, None], TURQ * (.72 + .5 * g)[:, None], c); z_ = np.where(core[k][:, None], LAPIS * (.85 + .5 * g)[:, None], z_); z_ = np.where((diam[k] < .16)[:, None], GOLD, z_); z_ = np.where((edge[k] < .07)[:, None], WHITE * (.90 + .1 * g)[:, None], z_); z_ = lerp(z_, NIGHT * 1.2, .60 * step(.14, .0, e[k])); b = ramp(rnd(np.floor(br[k]), 2), SANDY * 1.02, WHITE * .92, SANDY * .94); b = lerp(b, BRICK, .85 * step(.80, 1., bf[k])); return lerp(z_, b, bel[k])
    return [Shape(d, paint, lambda k: np.where(bel[k] > .5, step(.90, 1., bf[k]), .8 * step(.12, .0, e[k])), (0, .30))]
def shield(p):
    d, x, y, zz, r = hood(p)
    return [Shape(d, lambda k: hoodface(k, x, y, zz, r, p)[:2], lambda k: hoodface(k, x, y, zz, r, p)[2], GLAZE)]
def rings(p):
    """Gold rings with little bells on the end of its tail, and one round its neck."""
    d, t, a, v = T.at(p); o = np.full(len(p), 9.); 
    for c in (.035, .075, .115): o = np.minimum(o, np.hypot(d, (v - c * VL) * np.interp(t, np.linspace(0, 1, len(SR)), SR)) - .020)
    return [Shape(o, lambda k: beaten(p[k], GOLD, .02, .3, 1.), None, GILT)]
VL = float(T.at(np.array([SP[-1]], float))[3][0])
BONES = Bones(dict(neck=(None, (-.24, 1.22, -.30), .34), head=('neck', (0, 2.44, .04), .20), jaw=('head', (0, 2.5, .2), .0), tail=(None, (np.cos(-1.2) * 1.38, .165, np.sin(-1.2) * 1.27), .20), tail_tip=('tail', (np.cos(-2.0) * 1.52, .11, np.sin(-2.0) * 1.40), .20)))
def bend(p):
    t = T.at(p)[1]; u = step(.70, .80, t); h = step(.935, .965, t); e = step(.13, .07, t); f = step(.07, .03, t); return dict(neck=u * (1 - h), head=h, tail=e * (1 - f), tail_tip=f)
def parts():
    return [forge('body', body, (-1.9, -.1, -1.8), (1.6, 2.8, 1.6), .0118, 62000, bend, soft=.004, detail=1., wear=(0, .08)), forge('hood', shield, (-1., .95, -.85), (1., 2.95, .5), .0078, 26000, 'neck', soft=.004, detail=1.5, wear=(0, .05)), forge('head', head, (-.46, 2.2, -.4), (.46, 3.1, 1.05), .0080, 20000, 'head', soft=.004, detail=1.4, wear=(0, .08)), forge('rings', rings, (-1.9, -.1, -1.8), (.0, .5, .2), .0070, 5000, bend, detail=.9, wear=(.2, .2))]
if __name__ == '__main__': run(parts, BONES, (), 2.9, faces=140000)
