"""
Maelstrom Thalgrim, Thalgrim evolved: grown too great for a helmet, it wears a whole wrecked galleon the way a hermit crab
wears a shell. Its face looks out of the torn bow under a crown of white coral, two arms are wound round ship's cannons, six
carry the wreck; the stern windows and the lanterns burn with sea fire, its blue ring is painted on the torn sails.
"""
import os
from creature import *
T = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'thalgrim.py'), 'captain')
Arm, WET, MG, MB, MI, BRASS, RING = T.Arm, T.WET, T.MG, T.MB, T.MI, T.BRASS, T.RING
WOOD, GREY, WEED, CLOTH = np.array([92, 62, 40.]), np.array([104, 98, 86.]), np.array([44, 76, 52.]), np.array([150, 164, 152.])
FIRE, VERD, BONE = np.array([84, 226, 220.]), np.array([70, 138, 118.]), np.array([226, 220, 204.])

# ---- the hull: how high it lies, how wide it is
def night(p, *a, plain=T.skin):
    """The same skin, older and darker, violet in its depths."""
    c, l = plain(p, *a); k = np.clip(.50 + .35 * bumps(p, 3.1), 0, 1)[:, None] * (1 - np.clip(a[0], 0, 1))[:, None] * (1 - np.clip(l, 0, 1))[:, None]; return c * (1 - k) + c * [2.1, .66, 1.08] * k, l
T.skin = night   # (its head and beard too)
ZB, ZS = .46, -1.52   # the torn bow, the stern
def keel(z): return .84 + .05 * ((z + .5) / 1.)**2 + .20 * step(-1.10, -1.60, z)
def rail(z): u = (z + .45) / 1.05; return 1.56 + .15 * u * u
def beam(z): return .30 + .29 * np.clip(1 - np.abs((z + .42) / 1.45)**2.4, 0, 1)
def side(y, z):
    """Half the width of the hull at a height, and how far up its side that is (0 keel, 1 rail)."""
    k, t = keel(z), rail(z); v = (y - k) / (t - k); u = np.clip(v, 0, 1.6); return beam(z) * np.where(u < .62, np.sqrt(np.clip(1 - np.clip(1 - u / .62, 0, 1)**2.2, 0, 1)), 1 - .20 * ((u - .62) / .5)**2), v
def torn(v, s, n=11, a=.30, seed=0): r = np.floor(np.clip(v, 0, .999) * n); return a * (rnd(r * 7 + 31 * (s > 0) + seed) - .15)
def planks(p, along, up, n, L=.55):
    """Weathered planking: its colour and its seams (1 in a seam)."""
    r = np.floor(up * n); f = up * n - r; b = along / L + rnd(r * 3 + 5) * 3; q = np.floor(b); g = b - q; seam = np.maximum(1 - step(.03, .11, np.minimum(f, 1 - f)), 1 - step(.004, .016, np.minimum(g, 1 - g))); h = rnd(r * 13 + q * 5)
    w = np.stack([along, 0 * along, 0 * along], 1); gr = np.sin(up * n * 26 + 5 * bumps(p * [1, 1, .25], 9)) * .5 + .5; c = WOOD * (.62 + .50 * h + .22 * gr)[:, None]; c = lerp(c, GREY * (.75 + .3 * gr)[:, None], np.clip(.45 * bumps(p, 5) + .30 + .3 * (h > .75), 0, .8)); nail = step(.030, .018, np.hypot((np.minimum(g, 1 - g) - .06) * L, (np.abs(f - .5) - .26) / n)); return c * (1 - .70 * seam - .4 * nail)[:, None], np.maximum(seam, np.clip(.35 - .35 * gr, 0, .4))
def weedy(p, c, a): k = np.clip(a + .55 * bumps(p, 6) + .25 * speck(p, 24), 0, 1)[:, None] * .85; return c * (1 - k) + WEED * (.7 + .5 * bumps(p, 16))[:, None] * k
PORTS = (-.12, -.50, -.88); PY = .66
def port(y, z, k):
    """About a gun port: along the hull, up it."""
    y0 = keel(PORTS[k]) + PY * (rail(PORTS[k]) - keel(PORTS[k])); return z - PORTS[k], y - y0
def hull(p):
    x, y, z = p.T; m = np.abs(x); w, v = side(y, z); f = (m - w) * .78; cut = np.maximum(z - ZB - torn(v, x), ZS - z); lid = y - rail(z); low = keel(z) - y; d = np.maximum.reduce([f, -f - .050, cut, lid, low * .8]); hole = 9.; pr = np.full(len(p), 9.)
    for k in range(3): a, b = port(y, z, k); q = box2(a, b, .080, .074, .012); hole = np.minimum(hole, q); pr = np.minimum(pr, np.maximum(np.abs(q - .012) - .017, np.abs(f) - .026))
    d = np.maximum(d, -np.where(m > .2, hole, 9)); s = np.where(x > 0, 9., np.hypot(z + .32, (y - 1.06) * 1.3) - .13 - .075 * (rnd(np.floor(v * 11) + 77) - .3)); d = np.maximum(d, -s)   # (gun ports; a hole stove in its right side)
    wale = np.min([np.maximum(np.abs(f - .012) - .022, np.abs(v - c) - .030) for c in (.50, .85)], 0); wale = np.maximum(np.maximum(wale, cut + .04), -np.minimum(hole, s)); cap = np.maximum(np.maximum(np.abs(f + .02) - .050, np.abs(y - rail(z) - .012) - .022), cut + .03)
    ribs = np.maximum(np.maximum(np.abs(f + .062) - .030, np.abs(((z / .22) % 1) - .5) * .22 - .026), np.maximum(z - ZB - .10 - .12 * rnd(np.floor(v * 3) + 5 * (x > 0)), np.maximum(lid, low))); bow = z > .1; stem = np.maximum(np.maximum(m - .035, np.abs(y - keel(z) + .015) - .045), np.maximum(z - ZB + .05, ZS - .03 - z))
    cop = v < .40; g = grain(.085, 5); gi, gg = g.near(p * [1, 1.2, .8])
    def plate(k): c, _ = planks(p[k], z[k], v[k], 11); c = weedy(p[k], c, .52 - .9 * v[k]); h = rnd(gg[k]); u = beaten(p[k], VERD * (.65 + .5 * h[:, None]), .05, .5); return np.where(cop[k][:, None], u * (.55 + .45 * step(0, .012, gi[k]))[:, None], c)
    def lines(k): return np.where(cop[k], 1 - step(.002, .010, gi[k]), planks(p[k], z[k], v[k], 11)[1])
    gold = lambda k: beaten(p[k], BRASS, .04, .5, .7); beamy = lambda k: weedy(p[k], planks(p[k], z[k], y[k] * .5, 5, 1.2)[0] * .62, .05)
    return [Shape(d, plate, lines, (0, .8)), Shape(np.minimum(wale, stem), beamy, lambda k: planks(p[k], z[k], y[k] * .5, 5, 1.2)[1] * .6, (0, .75)), Shape(np.where(bow, ribs, 9.), beamy, None, (0, .85)), Shape(np.minimum(cap, np.where(m > .2, pr, 9)), gold, lambda k: dents(p[k], .04) * .3, MG)]
def deckline(z): return rail(z) - .10
QZ, PZ, QY, PY2 = -.92, -1.24, 1.98, 2.32   # the quarterdeck and the poop: where each begins, how high it is
def broad(y, z): return np.interp(y, [1.4, 1.7, 2.0, 2.4], [.435, .425, .385, .345]) * (1 - .06 * (z + 1.2)) + .0
SASH = [(s, i) for s in (0, 1) for i in range(4)]
def castle(p):
    """The stern castle: two decks of cabin, windows alight on the transom and down the sides, carved gold round them."""
    x, y, z = p.T; m = np.abs(x); w = broad(y, z); hy = np.where(z < PZ, PY2, QY); back = ZS - .10 - .12 * np.clip((y - 1.3) / 1., 0, 1); body = np.maximum.reduce([(m - w) * .95, y - hy, back - z, 1.38 - y, z - QZ]); step_ = np.maximum.reduce([(m - w) * .95, y - QY, back - z, 1.38 - y, z - QZ]); body = np.minimum(step_, np.maximum.reduce([(m - w) * .95, y - PY2, back - z, 1.38 - y, z - PZ]))
    win = np.full(len(p), 9.); fr = np.full(len(p), 9.); bars = np.full(len(p), 9.)
    for y0, h, n, ww in ((1.62, .100, 4, .066), (2.02, .092, 3, .066)):
        for i in range(n):
            c = (i - (n - 1) / 2) * .185; a, b = x - c, y - y0; q = np.maximum(box2(a, b, ww, h, .02), 0 * a - 9); q = np.where(b > 0, np.maximum(np.hypot(a, np.maximum(b - h + ww, 0)) - ww, -9), q); on = np.abs(z - back); win = np.minimum(win, np.maximum(q, on - .012)); fr = np.minimum(fr, np.maximum(np.abs(q - .010) - .013, on - .030)); bars = np.minimum(bars, np.maximum(np.maximum(np.minimum(np.abs(a), np.minimum(np.abs(b), np.abs(b - .052) + .0)) - .0065, q), on - .020))
    for z0, y0, h in ((-1.10, 1.76, .078), (-1.40, 1.76, .078), (-1.42, 2.12, .070)): a, b = z - z0, y - y0; q = box2(a, b, .060, h, .022); on = np.abs(m - broad(y, z)); win = np.minimum(win, np.maximum(q, on - .012)); fr = np.minimum(fr, np.maximum(np.abs(q - .010) - .013, on - .030)); bars = np.minimum(bars, np.maximum(np.maximum(np.minimum(np.abs(a), np.abs(b)) - .0065, q), on - .020))
    trim = np.full(len(p), 9.); out = np.maximum((m - w) * .95, back - z)
    for y0, h, z1 in ((1.44, .020, QZ), (1.84, .022, QZ), (QY, .024, QZ), (PY2, .026, PZ), (2.20, .016, PZ)): trim = np.minimum(trim, np.maximum.reduce([np.abs(out - .010) - .024, np.abs(y - y0) - h, z - z1 - .02]))
    trim = np.minimum(trim, np.maximum(np.hypot(m - w, z - back) - .034, np.maximum(y - PY2, 1.40 - y))); post = np.full(len(p), 9.)
    for zz, yy, ln in ((np.linspace(QZ, PZ + .06, 4), QY, (QZ, PZ)), (np.linspace(PZ, ZS - .12, 5), PY2, (PZ, ZS - .14))):
        for a in zz: post = np.minimum(post, np.maximum(np.hypot(m - broad(yy, a) + .025, z - a) - .014 - .008 * np.sin(np.clip((y - yy) / .15, 0, 1) * np.pi), np.maximum(y - yy - .15, yy - y)))
        post = np.minimum(post, np.maximum(np.hypot(m - broad(yy, z) + .025, (y - yy - .16) * 1.2) - .022, np.maximum(z - ln[0] - .02, ln[1] - z)))
        a = ln[1] if yy == PY2 else ln[0]; post = np.minimum(post, np.maximum(np.hypot(z - a, (y - yy - .16) * 1.2) - .022, m - broad(yy, a) + .01))
        for c in (0, .13, .26): post = np.minimum(post, np.maximum(np.hypot(m - c, z - a) - .014 - .008 * np.sin(np.clip((y - yy) / .15, 0, 1) * np.pi), np.maximum(y - yy - .15, yy - y)))
    tr = z < back + .03; along = np.where(tr, x, z); up = (y - 1.3) / 1.1
    wood = lambda k: weedy(p[k], planks(p[k], along[k], up[k], 13)[0], .30 - .7 * up[k]); gold = lambda k: beaten(p[k], BRASS, .035, .5, .7)
    def glass(k): c = lerp(np.tile(FIRE, (len(np.atleast_1d(k)), 1)), (150, 250, 232), np.clip(.5 + .5 * bumps(p[k], 11), 0, 1)); return c, .62 + .16 * bumps(p[k], 9)
    return [Shape(body, wood, lambda k: planks(p[k], along[k], up[k], 13)[1], (0, .8)), Shape(win, glass, None, (0, .12)), Shape(np.minimum(fr, bars), gold, None, MG), Shape(trim, gold, lambda k: dents(p[k], .035) * .3, MG), Shape(post, gold, None, MG)]
def deck(p):
    x, y, z = p.T; m = np.abs(x); w, v = side(np.minimum(y, rail(z)), z); d = np.maximum.reduce([np.abs(y - deckline(z)) - .025, m - w + .02, z - .30 - .16 * rnd(np.floor(x * 11 + 60)), QZ - .05 - z]); hatch = np.maximum(np.maximum(box2(x, z + .74, .15, .10, .01), np.abs(y - deckline(z) - .03) - .035), -np.maximum(np.maximum(np.abs(((x / .06) % 1) - .5) * .06 - .018, np.abs(((z / .06) % 1) - .5) * .06 - .018), -(y - deckline(z) - .02)))
    return [Shape(d, lambda k: weedy(p[k], planks(p[k], z[k], x[k] + 2, 12)[0], -.05), lambda k: planks(p[k], z[k], x[k] + 2, 12)[1], (0, .8)), Shape(hatch, lambda k: WOOD * (.55 + .2 * bumps(p[k], 20))[:, None], None, (0, .8))]

# ---- masts, sails and rigging
MM = [np.array(q) for q in ((0, 1.35, -.52), (.015, 2.3, -.60), (.05, 3.30, -.70))]; MZ = [np.array(q) for q in ((0, 2.2, -1.36), (.01, 2.8, -1.44), (.03, 3.02, -1.47))]
YA = [np.array(q) for q in ((-.80, 2.86, -.50), (.04, 3.00, -.60), (.84, 3.06, -.52))]; NEST = np.array([.035, 3.06, -.675])
def masts(p):
    d1, t1 = limb(p, MM, (.058, .052, .040), 5); d2, _ = limb(p, MZ, (.042, .036, .030), 4); d3, t3 = limb(p, YA, (.024, .040, .022), 5); d4, _ = limb(p, [(-.02, 2.16, -1.02), (.0, 2.62, -1.40), (.02, 2.98, -1.70)], (.022, .032, .018), 4); jag = p[:, 1] - 3.27 - .05 * rnd(np.floor(np.arctan2(p[:, 0], p[:, 2] + .7) * 2)); d1 = np.maximum(d1, jag); q = p - NEST; r = np.hypot(q[:, 0], q[:, 2]); h = q[:, 1]; nest = np.maximum(np.abs(r - .125 - .20 * np.maximum(h, 0)) - .014, np.abs(h - .055) - .060); nest = np.minimum(nest, np.maximum(r - .12, np.abs(h) - .014)); hoop = np.min([np.maximum(d1 - .013, np.abs(p[:, 1] - c) - .016) for c in (1.9, 2.3, 2.7, 2.94)] + [np.maximum(np.abs(r - .125 - .20 * np.maximum(h, 0)) - .022, np.abs(h - c) - .012) for c in (.02, .10)] + [np.maximum(d3 - .010, np.abs(np.abs(t3 - .5) - c) - .010) for c in (.12, .30, .46)], 0)
    wood = lambda k: WOOD * (.62 + .22 * strands(p[k], (0., 1., 0), 30, 5) + .16 * bumps(p[k], 7))[:, None]
    return [Shape(np.minimum.reduce([d1, d2, d3, d4]), wood, lambda k: np.clip(.3 - .4 * strands(p[k], (0., 1., 0), 30, 5), 0, .6), (0, .8)), Shape(nest, wood, lambda k: 1 - step(.03, .10, np.abs(((np.arctan2(q[k, 0], q[k, 2]) * 2.6) % 1) - .5)), (0, .8)), Shape(hoop, lambda k: T.rusty(p[k]), None, MI)]
def cloth(p, u, v, w, thick, shape, ring=None):
    """A torn sail: u across, v down it from the yard (0 to 1), w out of it."""
    n = bumps(p, 5.5) + .5 * bumps(p, 13); d = np.maximum(np.abs(w) - thick, shape); lit = np.zeros(len(p))
    if ring is not None: a = np.arctan2(ring[1], ring[0]); r = np.hypot(*ring[:2]) * (1 + .05 * n); lit = (1 - step(.028, .050, np.abs(r - ring[2]))) * step(-.7, -.1, n + .5 * np.sin(a * 5))
    hem = 1 - step(.0, .045, -shape)
    def paint(k): c = CLOTH * (.74 + .20 * n[k] + .10 * np.sin(u[k] * 70) * .5)[:, None]; seam = 1 - step(.004, .012, np.abs(((u[k] / .20) % 1) - .5) * .20); c = c * (1 - .35 * seam)[:, None]; c = weedy(p[k], c, .35 * v[k] - .15); c = lerp(c, FIRE, np.maximum(lit[k] * .95, .55 * hem[k])); return c, np.maximum(lit[k] * .75, .30 * hem[k])
    return Shape(d, paint, lambda k: np.maximum(1 - step(.004, .012, np.abs(((u[k] / .20) % 1) - .5) * .20), np.clip(speck(p[k], 60), 0, 1) * .3), (0, .9))
def ragged(u, seed, a=.16, f=7.): return a * (np.sin(u * f + seed) * .5 + np.sin(u * f * 2.7 + seed * 2.1) * .35 + .4 * np.abs(np.sin(u * f * 5.1 + seed)))
def mainsail(p):
    x, y, z = p.T; Y = np.interp(x, [YA[0][0], YA[1][0], YA[2][0]], [YA[0][1], YA[1][1], YA[2][1]]); v = (Y - y) / 1.02; b = np.clip(v, -.1, 1.3); bow = .30 * np.sin(np.clip(b, 0, 1.15) / 1.15 * np.pi * .80) * (1 - .55 * (x / .85)**2); Z = np.interp(x, [YA[0][0], 0, YA[2][0]], [YA[0][2], YA[1][2], YA[2][2]]) + .045 + bow; w = (z - Z) * .72; half = .74 + .06 * b
    foot = .92 + ragged(x, 1.) - .30 * step(.25, .75, x); tear = np.min([np.hypot((x - a) / c, (v - b_) / e) * min(c, e) - min(c, e) * (1 + .22 * np.sin(5 * np.arctan2(v - b_, x - a) + a * 9)) for a, b_, c, e in ((-.52, .60, .075, .13), (.50, .33, .06, .10), (-.30, .24, .04, .05))], 0); slit = np.maximum(np.abs(x - .30 - .05 * np.sin(v * 9)) - .030 * np.clip((v - .45) / .3, 0, 1), .45 - v)
    s = np.maximum.reduce([np.abs(x) - half + ragged(v, 3. + (x > 0), .05, 9), (v - foot) * .95, -v - .02, -tear * .9, -slit]); r = [Shape(np.where(True, 9., x), lambda k: np.zeros((len(np.atleast_1d(k)), 3)))]
    return [cloth(p, x, v, w, .0125, s * .8, ((x + .02), (v - .46) * 1.02, .235))]
def mizzen(p):
    A, B, C = np.array([-.0, 2.20, -1.05]), np.array([.02, 2.95, -1.68]), np.array([.10, 2.36, -1.86]); e1 = unit(B - A); n = unit(np.cross(B - A, C - A)); e2 = np.cross(n, e1); q = p - A; u, v = q @ e1, q @ e2; sg = np.sign((C - A) @ e2); v = v * sg; L = np.linalg.norm(B - A); H = abs((C - A) @ e2); c = (C - A) @ e1; w = (q @ n - .10 * np.sin(np.clip(v / H, 0, 1) * np.pi) * np.sin(np.clip(u / L, 0, 1) * np.pi)) * .85; s = np.maximum.reduce([u - L, -u, -v - .01, (v - np.interp(u, [0, c, L], [0, H, .02])) * .7 + ragged(u, 2., .07, 11) * .6, -np.hypot(u - .52, v - .16) + .05]); return [cloth(p, u, v, w, .0125, s)]
def pennant(p):
    """A long torn pennant from the masthead."""
    x, y, z = p.T; t = np.clip((-z - .70) / .74, -.1, 1.1); Y = 3.19 + .06 * np.sin(t * 7) - .10 * t; X = .05 + .08 * np.sin(t * 6 + .6); s = np.maximum.reduce([np.abs(y - Y) - .078 * (1 - .62 * t) + .02 * np.abs(np.sin(t * 17)), -z - 1.40 - .04 * np.sin(y * 90), z + .69]); lit = np.clip(.3 + .8 * t, 0, 1); return [Shape(np.maximum(np.abs(x - X) * .8 - .011, s), lambda k: (lerp(RING * .55, FIRE, lit[k]) * (.8 + .25 * bumps(p[k], 9))[:, None], .25 + .4 * lit[k]), lambda k: np.clip(speck(p[k], 40), 0, 1) * .5, (0, .9))]
def shroud(s):
    top = np.array([.035 + s * .05, 2.92, -.665]); return [(top, np.array([s * (beam(z) * .86 + .02), rail(z) + .02, z])) for z in (-.26, -.42, -.58, -.74)]
def rigging(p):
    d = np.full(len(p), 9.)
    for s in (1, -1):
        S = shroud(s)
        for a, b in S: d = np.minimum(d, chain(p, [a, b], np.array([.0125, .0125]))[0])
        for t in np.linspace(.20, .94, 9):
            if s < 0 and .45 < t < .62: continue
            A, B = (S[k][0] * (1 - t) + S[k][1] * t for k in (0, 3)); d = np.minimum(d, chain(p, [A, (A + B) / 2 - [0, .012, 0], B], np.full(3, .0085))[0])
    for a, b in ((MM[2] * [1, 1, 1] - [0, .20, 0], (0, 2.98, -1.47)), (YA[0], (-.30, 2.36, -1.30)), (YA[2], (.30, 2.36, -1.30)), ((.0, 3.0, -1.47), (0, 2.46, -1.72))): a, b = np.array(a, float), np.array(b, float); d = np.minimum(d, chain(p, curve([a, (a + b) / 2 - [0, .06, 0], b], 5), np.full(11, .011))[0])
    return [Shape(d, lambda k: T.ROPE * (.52 + .22 * np.sin(p[k, 1] * 190 + p[k, 2] * 60) + .10 * speck(p[k], 60))[:, None], None, (0, .9))]
LAMPS = [np.array(q) for q in ((-.27, 2.60, -1.70), (0, 2.68, -1.76), (.27, 2.60, -1.70))]
def lanterns(p):
    """Three stern lanterns on iron arms, sea fire in them."""
    S = []; ir = np.full(len(p), 9.); gl = np.full(len(p), 9.)
    for c in LAMPS: q = p - c; r = np.hypot(q[:, 0], q[:, 2]); h = q[:, 1]; a = np.arctan2(q[:, 0], q[:, 2]); R = np.interp(h, [-.10, -.02, .08], [.050, .072, .058]); gl = np.minimum(gl, np.maximum(r - R + .012, np.abs(h) - .088)); st = np.maximum(np.hypot(np.sin(a * 3) / 3 * R, r - R) - .0105, np.abs(h) - .092); top = np.maximum(np.maximum(r - .078 * np.clip((.20 - h) / .11, .15, 1), .085 - h), h - .20); knob = sphere(q, (0, .205, 0), .022); base = np.maximum(r - .060, np.abs(h + .100) - .016); arm = limb(p, [c - [0, .11, 0], c + [0, -.20, .02], (c[0] * .95, 2.34, -1.60)], (.016, .020, .024), 5)[0]; ir = np.minimum.reduce([ir, st, top, knob, base, arm])
    return [Shape(ir, lambda k: beaten(p[k], BRASS, .03, .5, .7), None, MG), Shape(gl, lambda k: (np.tile(np.array([120, 244, 230.]), (len(np.atleast_1d(k)), 1)), np.full(len(np.atleast_1d(k)), .85)), None, (0, .1))]
def helmwheel():
    c = np.array([0, QY + .27, -1.12]); return Move(T.HUB, T.WM, c, frame(c, (0, .10, -1))[1], .52)
def ports(p):
    """Six bronze guns run out of the ports, sea fire down their muzzles."""
    m = fold(p); d = np.full(len(p), 9.); r0 = np.full(len(p), 9.); e0 = np.zeros(len(p))
    for k in range(3): z0 = PORTS[k]; y0 = keel(z0) + PY * (rail(z0) - keel(z0)); x0 = side(np.array([y0]), np.array([z0]))[0][0]; q = m - [x0 - .10, y0, z0]; r = np.hypot(q[:, 1], q[:, 2]); h = q[:, 0]; R = np.interp(h, [-.05, .05, .18, .23, .26, .275], [.052, .050, .042, .046, .058, .048]) + .007 * (np.abs(h - .13) < .012); g = np.maximum(np.maximum(r - R, np.abs(h - .11) - .165), -np.maximum(r - .026, .16 - h)); f = g < d; d = np.where(f, g, d); r0 = np.where(f, r, r0); e0 = np.where(f, h, e0)
    return [Shape(d, lambda k: (lambda i: (lerp(beaten(p[k], T.BRONZE, .035, .5, .9), FIRE, i), i * .9))((r0[k] < .030) * (e0[k] > .1) * 1.), None, MB)]

# ---- the octopus: under the hull and out of the torn bow
G1 = Arm([(.24, .84, .52), (.44, .60, .78), (.58, .20, 1.00), (.78, .10, 1.24), (1.06, .085, 1.32), (1.28, .12, 1.18), (1.28, .24, 1.03), (1.17, .29, 1.03)], (.215, .195, .155, .124, .092, .062, .038, .018))
G2 = Arm([(.34, .84, -.20), (.72, .72, -.12), (1.04, .30, -.04), (1.32, .11, .02), (1.62, .085, -.06), (1.82, .13, -.26), (1.78, .26, -.40), (1.65, .31, -.36)], (.225, .205, .160, .126, .094, .064, .038, .018))
G3 = Arm([(.26, .84, -.95), (.56, .70, -1.22), (.74, .28, -1.52), (.90, .11, -1.78), (.88, .085, -2.06), (.68, .12, -2.22), (.50, .24, -2.16), (.52, .30, -2.02)], (.215, .195, .155, .124, .092, .062, .038, .018))
GROUND = (G1, G2, G3); g_ = np.random.default_rng(9)
def belly(m): d = limb(m, [(0, .86, .55), (0, .84, .0), (0, .84, -.6), (0, .92, -1.15)], (.36, .36, .34, .26), 6)[0]; return melt(d, ellipsoid(m, (0, 1.12, .30), (.42, .40, .40)), .10)
def flesh(p):
    m = fold(p); d = np.full(len(p), 9.); un = np.zeros(len(p)); al = np.zeros(len(p))
    for a in GROUND: e, t, c = a.near(m); f = e < d; un = np.where(f, c, un); al = np.where(f, t, al); d = melt(d, e, .07) if a is not G1 else e
    b = belly(m); return melt(d, b, .12), np.where(b < d - .02, 0, un), al
RG = T.Rings([k for a in GROUND for k in a.marks(g_)] + T.flip(k for a in GROUND for k in a.marks(g_)))
def body(p): d, u, _ = flesh(p); return [Shape(d, lambda k: night(p[k], step(.05, .55, u[k]), RG), lambda k: T.pores(p[k]) * (1 - .8 * step(0, .5, u[k])), WET)]
def bend(p): x, y, z = p.T; t = step(-1.08, -1.42, z) * step(.66, .34, y) * step(1.2, 1.0, np.abs(x)); e = step(-1.74, -2.0, z); return dict(tail=t * (1 - e), tail_tip=t * e)

# ---- the guns in its arms
GL, GD = np.array([-1.02, 1.17, .46]), unit(np.array([-.10, .10, 1.])); gin, GM = frame(GL, GD, (1, 0, 0)); GN = 1.12   # breech, and which way it points
def coil(z0, z1, turns, a0, r0, r1, n=24): t = np.linspace(0, 1, n); a = a0 + turns * 2 * np.pi * t; r = np.interp(z0 + (z1 - z0) * t, [0, GN], [.125, .092]) + r0 + (r1 - r0) * t; return [GL + GM @ np.array([r_ * np.cos(b), r_ * np.sin(b), z]) for r_, b, z in zip(r, a, z0 + (z1 - z0) * t)]
RA = Arm([(-.22, 1.10, .34), (-.50, 1.02, .30), (-.80, .90, .32), (-1.02, .88, .48)] + coil(.14, .66, 1.70, -1.45, .080, .028), (.170, .155, .135, .118, .104, .096, .088, .080, .072, .062, .050, .038, .022), n=4, hold=(.34, GL, GD))
def cannon(p):
    q = gin(p); x, y, z = q.T; r = np.hypot(x, y); a = np.arctan2(x, y); R = np.interp(z, [-.02, .0, .10, .42, .44, .80, .95, 1.02, 1.08, 1.12], [.105, .122, .128, .114, .102, .088, .084, .098, .116, .100]); rings = np.max([.016 * np.exp(-((z - c) / .016)**2) for c in (.03, .13, .43, .70, .97)], 0); d = np.maximum(np.maximum(r - R - rings, np.maximum(z - GN, -z - .01)), -np.maximum(r - .056, .62 - z)) * .92; knob = np.minimum(sphere(q, (0, 0, -.105), .048), np.maximum(r - .030, np.maximum(-.09 - z, z))); tr = np.maximum(np.hypot(y + .02, z - .47) - .036, np.abs(x) - .165)
    dol = np.hypot(np.hypot((z - .56) / 1.25, y - .085) - .052, np.abs(x) - .036) - .016; leaf = np.abs(np.sin(a * 5) * .024 + .024 - np.abs(z - .24)) * .7; i = (r < .060) * (z > .70) * 1.
    return [Shape(d, lambda k: (lerp(beaten(p[k], T.BRONZE * 1.05, .045, .5, .95), FIRE, i[k]), i[k] * .95), lambda k: np.maximum(dents(p[k], .05) * .35, (1 - step(.002, .007, leaf[k])) * (np.abs(z[k] - .24) < .055)), MB), Shape(np.minimum.reduce([knob, tr, dol]), lambda k: beaten(p[k], BRASS, .035, .5, .6), None, MG)]
def raised(a, seed):
    L = a.cups(.12); rg = T.Rings(a.marks(np.random.default_rng(seed), .12, .6))
    def shapes(p): d, t, c = a.near(p); return [Shape(d, lambda k: night(p[k], step(.05, .55, c[k]), rg), lambda k: T.pores(p[k]) * (1 - .8 * step(0, .5, c[k])), WET), T.cupped(p, L)]
    return shapes

# ---- its head in the torn bow, a crown of coral on it
HO = np.array([0, 1.52, .62]); HEAD = Move((0, 1.42, 0), np.eye(3), HO, frame(HO, (0, .02, 1))[1], 1.10)
def crown():
    """White coral grown up round the head like a crown, its tips alight."""
    g = np.random.default_rng(33); L = []
    def grow(a, d, l, r, n, s):
        b = a + d * l * .5 + g.normal(0, .010, 3); c = a + d * l; L.append(([a, b, c], (r, r * .88, r * (.80 if n else .62)), n))
        if n:
            v = unit(np.cross(d, [0, .2, 1.]) + g.normal(0, .22, 3))
            for k in (1, -1): grow(c - d * r * .4, unit(d + v * k * g.uniform(.42, .70) + [0, .22, -.04]), l * g.uniform(.66, .84), r * .74, n - 1, s)
    for x, z, w, l in ((.09, .54, .20, .175), (.25, .40, .60, .225), (.37, .16, 1.0, .235)): q, n = onto(lambda q: T.sac(HEAD.back(q)) * 1.1, [[x, 2.15, z]]); grow(q[0] - n[0] * .05, unit(np.array([w, 1.05, -.10 - .15 * w])), l, .054, 3, 1)
    base, bn = onto(lambda q: T.sac(HEAD.back(q)) * 1.1, [[np.sin(a) * .33, 2.02, .36 + np.cos(a) * .30] for a in np.linspace(-1.9, 1.9, 13)])
    def shapes(p):
        m = fold(p); d = np.full(len(p), 9.); t = np.zeros(len(p))
        for c, r, n in L: e, k = limb(m, c, r, 3); f = e < d; t = np.where(f, (3 - n) + k, t); d = melt(d, e, .012) if d.min() < 9 else e
        crust = limb(p, base, np.full(13, .046), 3)[0] + .020 * bumps(p, 21) + .010 * bumps(p, 47); tip = step(2.9, 3.9, t); d = melt(d, crust, .02); pb = lambda k: T.pebbles(p[k], .036)[0]
        return [Shape(d, lambda k: (lerp(BONE * (.80 + .18 * pb(k) + .10 * bumps(p[k], 12))[:, None], FIRE, tip[k] * .9), tip[k] * .7), lambda k: .55 * (1 - pb(k)), (0, .65))]
    return forge('crown', shapes, (-1.1, 1.8, -.3), (1.1, 3., 1.), .0078, 14000, 'head', detail=1., wear=(0, .15))
gb = np.random.default_rng(12)
def crusted():
    """Barnacles along the waterline."""
    z = gb.uniform(-1.4, .38, 46); s = gb.choice([-1, 1], 46); y = keel(z) + gb.uniform(.18, .55, 46) * (rail(z) - keel(z)); w, _ = side(y, z); f = lambda q: (np.abs(q[:, 0]) - side(q[:, 1], q[:, 2])[0]) * .78; P, N = onto(f, np.c_[s * w, y, z]); ok = np.array([min(np.abs(q[2] - a) for a in PORTS) > .13 or q[1] < 1.15 for q in P]) & ~((P[:, 0] < 0) & (np.hypot(P[:, 2] + .32, P[:, 1] - 1.06) < .24)); b = T.limpets(P[ok], N[ok], gb.uniform(.022, .042, 46)[ok]); return forge('barnacles', lambda p: [b(p)], (-.8, .7, -1.6), (.8, 1.6, .6), .0068, 6000, 'body', detail=1., wear=(0, .2))
BONES = Bones(dict(neck=(None, (0, 1.20, .30), .45), head=('neck', (0, 1.34, .50), .5), jaw=('head', (0, 1.42, .90), .5), leg_fl=(None, (.22, 1.10, .34), .55), leg_fr=(None, (-.22, 1.10, .34), .55), tail=(None, (0, .60, -1.12), .4), tail_tip=('tail', (0, .10, -1.78), .5)))
def parts():
    A = {}; Q = T.parts(); fitted(Q); A.update({q.name: q for q in Q})
    P = [forge('hide', body, (-1.95, 0, -2.35), (1.95, 1.6, 1.45), .013, 24000, bend, detail=.75, wear=(0, .10))]
    for n, a, f in (('front', G1, 4000), ('side', G2, 4000), ('back', G3, 4000)):
        for s in (1, -1): P.append(forge(f'cups_{n}{"l" if s > 0 else "r"}', T.cups(a, s), (0 if s > 0 else -2., 0, -2.4), (2. if s > 0 else 0, 1., 1.5), .0088, f, bend, detail=.8, wear=(0, .15)))
    h = lambda p: dict(head=step(1.24, 1.44, p[:, 1]), neck=1 - step(1.24, 1.44, p[:, 1])); P += [carry(A['head'], HEAD, h, faces=18000, detail=1.15), carry(A['beard'], HEAD, 'jaw', faces=12000, detail=1.1), crown()]
    arm = forge('arm_r', raised(RA, 3), (-1.5, .6, 0), (-.1, 1.6, 1.4), .0092, 12000, 'leg_fr', detail=.95, wear=(0, .12)); gun = forge('gun_r', cannon, (-1.45, .9, .2), (-.75, 1.6, 1.8), .0074, 8000, 'leg_fr', detail=1.2, wear=(.35, .35)); P += [arm, gun, mirrored(arm, 'arm_l', 'leg_fl'), mirrored(gun, 'gun_l', 'leg_fl')]
    P += [forge('hull', hull, (-.75, .7, -1.7), (.75, 1.9, .9), .0088, 26000, 'body', detail=1.15, wear=(.05, .35)), forge('deck', deck, (-.7, 1.35, -1.1), (.7, 1.8, .55), .0088, 5000, 'body', detail=.8), forge('castle', castle, (-.6, 1.3, -1.8), (.6, 2.6, -.8), .0082, 17000, 'body', detail=1.15, wear=(.05, .35)), forge('masts', masts, (-.95, 1.2, -1.8), (.95, 3.4, -.3), .0085, 7000, 'body', detail=.9, wear=(.05, .3)), forge('mainsail', mainsail, (-1., 1.6, -.7), (1., 3.2, .1), .0085, 9000, 'body', detail=1., wear=(0, .2)), forge('mizzen', mizzen, (-.3, 2.0, -2.0), (.4, 3.1, -.9), .0080, 3500, 'body', detail=1., wear=(0, .2)), forge('pennant', pennant, (-.2, 2.9, -1.6), (.3, 3.4, -.6), .0076, 1800, 'body', detail=1.), forge('rigging', rigging, (-1., 1.4, -1.9), (1., 3.3, -.1), .0066, 9000, 'body', detail=.7), forge('lanterns', lanterns, (-.45, 2.2, -1.95), (.45, 3., -1.45), .0066, 5000, 'body', detail=1.2), carry(A['wheel'], helmwheel(), 'body', faces=3500, detail=.9), forge('ports', ports, (-.95, 1.0, -1.1), (.95, 1.6, .1), .0070, 4500, 'body', detail=1.1, wear=(.3, .3)), crusted()]
    return P
if __name__ == '__main__': run(parts, BONES, (), 3.3, faces=158000)
