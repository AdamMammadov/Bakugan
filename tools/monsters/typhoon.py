"""
Typhoon Zelmantis, Zelmantis evolved: the wanderer the morning the great wind comes. It has thrown the coat of rice straw over its
shoulders and goes on its four cane legs with four arms of jade now, two lifted and two low; and its paper fans have opened to
their whole round, one on either side like two suns, with the storm brushed on them, sea, rain and all.
"""
from creature import *
HERE = os.path.dirname(os.path.abspath(__file__)); P0 = load(os.path.join(HERE, 'zelmantis.py'), 'wanderer'); N = load(os.path.join(HERE, 'zelmantis.py'), 'storm')
JADE, CANE, CELA, MOSSY, STRAW, DRY, SAFF, EMBER, PAPER, INK, STONE, GLOSS, CLOTH, POLISH = (getattr(N, k) for k in ('JADE', 'CANE', 'CELA', 'MOSSY', 'STRAW', 'DRY', 'SAFF', 'EMBER', 'PAPER', 'INK', 'STONE', 'GLOSS', 'CLOTH', 'POLISH')); SLATE, FOAM, NIGHT = np.array([62, 96, 128.]), np.array([196, 222, 226.]), np.array([22, 40, 66.])
A = {}
def mon(name):
    if not A: L = P0.parts(); fitted(L); A.update({q.name: q for q in L})
    return A[name]
I = np.eye(3); TR = Move((0, 2.00, .24), I, (0, 2.40, .22), rot((1, 0, 0), -.16), 1.14)
# ---- arms: the low pair keeps the old shape, the lifted pair is new
ARMS = [([(.15, 2.52, .20), (.62, 2.20, .40), (.78, 2.58, .86)], unit(np.array([-.06, -.70, .70])), 1.24), ([(.14, 2.66, .14), (.66, 2.86, -.02), (1.00, 3.26, .34)], unit(np.array([.34, .62, .70])), 1.36)]
def armset(i):
    L, W, BL = ARMS[i]
    def shapes(p): N.ARM, N.EL, N.BW, N.BL = L, np.array(L[2]), W, BL; N.BN = unit(np.cross(W, [1., 0, .1])) * (1 if i == 0 else -1); N.BS = np.cross(N.BN, W); return N.arms(p)
    return shapes
N.WALK = [[(.11, 1.42, -.14), (.74, 1.98, .22), (1.18, .96, .62), (1.34, .07, .96)], [(.11, 1.30, -.34), (.88, 1.86, -.62), (1.34, .86, -1.10), (1.60, .07, -1.44)]]
def legcut(p): return N.legs(p)
# ---- the straw coat: three skirts of straw, each laid over the next
def spine(h): return np.stack([0 * h, h, np.interp(h, [1.3, 1.7, 2.1, 2.6], [-.18, -.02, .12, .24])], 1)
def coat():
    g = np.random.default_rng(6); Q, F, W, L, R = [], [], [], [], []
    for j, (y, r, l, n) in enumerate(((1.96, .30, .74, 64), (2.24, .33, .66, 62), (2.50, .26, .62, 54))):
        for m in range(2):
            a = (np.arange(n) + .5 * m) / n * 2 * np.pi + g.normal(0, .03, n); e = np.stack([np.sin(a), 0 * a, np.cos(a)], 1); open_ = np.abs(np.abs(a) - 0) ; keep = ~((np.cos(a) > .80)); a, e = a[keep], e[keep]; c = spine(np.full(len(a), y)); Q.append(c + e * np.array([r * 1.25, 0, r]) + [0, .012 * m, 0]); o = .78 - .10 * j; F.append(unit(e * o + np.array([0, -1., 0]) + g.normal(0, .07, e.shape))); W.append(unit(e + [0, .5, 0])); L.append(l * g.uniform(.82, 1.14, len(a))); R.append(g.uniform(.024, .036, len(a)))
    Q, F, W, L, R = map(np.concatenate, (Q, F, W, L, R)); return Locks(Q, F, L, R, .10, W, 6)
COAT = coat()
def straw(p):
    s = COAT.shape(p, DRY * .92, STRAW * .88, STRAW * 1.10); m = np.full(len(p), 9.); tw = np.zeros(len(p))
    for y, r in ((1.97, .315), (2.25, .345), (2.51, .275)):
        t = np.linspace(.62, 2 * np.pi - .62, 60); c = spine(np.full(60, y)) + np.stack([np.sin(t) * r * 1.25, 0 * t + .01, np.cos(t) * r], 1); d, w = rope(p, c, .036, 42); f = d < m; m = np.minimum(m, d); tw = np.where(f, w, tw)
    return [s, Shape(m, lambda k: lerp(SAFF, EMBER, step(-.2, .5, tw[k])), lambda k: np.clip(-.7 * tw[k], 0, 1), CLOTH)]
# ---- the two great fans, opened to the full round
FR = 1.30; FC = {s: np.array([1.16 * s, 3.02, -.66]) for s in (1, -1)}; FD = {s: frame(FC[s], unit(np.array([.34 * s, .10, 1.])), (0, 1, 0)) for s in (1, -1)}; NF = 30
def waves(x, y, s):
    """A great sea brushed in ink: the swell, its curls of foam, the slanting rain, and a low sun."""
    return x, y
def suns(p):
    sd = np.where(p[:, 0] > 0, 1, -1); q = np.where((sd > 0)[:, None], FD[1][0](p), FD[-1][0](p)); v, u, z = q.T; u = -u * 1.; r = np.hypot(u, v); a = np.arctan2(u, v); gap = np.abs(np.abs(a) - np.pi) * r; f = a / (2 * np.pi) * NF; near = np.round(f); tri = np.abs(f - near) * 2; an = near / NF * 2 * np.pi; z = z + .13 * (r / FR)**2; pl = .050 * (r / FR) * (tri - .5); R = FR - .018 * tri; d = np.maximum(np.maximum(np.abs(z - pl) * .8 - .0085, r - R), np.maximum(.34 - r, .030 - gap)); lat = r * np.sin(a - an); rib = np.maximum(np.hypot(np.maximum(np.abs(lat) - .010 - .010 * step(.7, .1, r), 0), np.maximum(np.abs(z + .024 * (r / FR)) - .008, 0)) - .006, r - .985 * R); guard = np.hypot(np.maximum(np.abs(gap - .030) - .016, 0), np.maximum(np.abs(z) - .014, 0)) - .012; guard = np.maximum(guard, np.maximum(r - R - .02, .05 - r) + 0 * v) + 9 * (v > 0); pin = np.maximum(r - .105, np.abs(z) - .038) - .008; pin = np.minimum(pin, np.sqrt(r**2 + (z - .05)**2) - .055); hoop = np.hypot(r - .36, z) - .018
    xs, ys = u * sd, v; 
    def paint(k):
        X, Y = xs[k] / FR, ys[k] / FR; c = PAPER * (.98 + .03 * bumps(p[k], 5) - .07 * tri[k])[:, None]; c = lerp(c, FOAM * .98, .65 * step(-.2, .9, Y)); sun = np.hypot(X + .34, Y - .42); c = np.where((sun < .20)[:, None], EMBER * 1.06, c)
        for j, (h, am, ph, C_) in enumerate(((.16, .13, .4, SLATE * 1.35), (-.10, .15, 2.2, SLATE), (-.38, .12, 4.0, SLATE * .72), (-.66, .09, 5.3, NIGHT * 1.2))):
            w = X * 5.2 + ph; cr = h + am * (1 - np.abs(np.sin(w / 2 + .35 * np.sin(w)))**.8 * 1.6); under = cr - Y; c = np.where((under > 0)[:, None], C_, c); li = np.abs(((under / .055) % 1) - .5) < .13; c = np.where(((under > .05) & (under < .30) & li)[:, None], FOAM * .92, c); fo = under + .030 * np.cos(w * 7) ; c = np.where(((fo > -.016) & (fo < .034))[:, None], np.array([250, 250, 242.]), c); dr = np.hypot(((X * 15 + j * .4) % 1) - .5, ((Y - cr) * 15) - .9 - .5 * np.sin(np.floor(X * 15 + j * .4) * 2.4)) < .20; c = np.where((dr & (np.sin(w / 2 + .35 * np.sin(w))**2 < .25))[:, None], np.array([250, 250, 242.]), c)
        rn = np.abs((((X * .94 - Y * .34) * 15) % 1) - .5) < .035; c = np.where((rn & (Y > .22) & (np.sin(np.floor((X * .94 - Y * .34) * 15) * 3.1 + Y * 9) > .1) & (sun > .22))[:, None], SLATE, c); return lerp(c, SAFF * .95, step(.945, .955, r[k] / R[k]))
    return [Shape(d, paint, lambda k: .5 * (step(.12, .02, tri[k]) + step(.90, .98, tri[k])), (0, .72)), Shape(np.minimum(np.minimum(rib + 9 * (r < .10), guard), hoop), lambda k: ramp(np.clip(.5 + .5 * bumps(p[k] * [3, 3, 3], 3), 0, 1), DRY * .7, DRY, STRAW * .8), None, (0, .4)), Shape(pin, lambda k: beaten(p[k], (196, 150, 74), .02, .3, 1.), None, (.5, .35))]
def struts(p):
    """Two bamboo stays from its back that carry the fans."""
    m = fold(p); L = [(.10, 2.26, -.02), (.42, 2.52, -.62), (1.16, 2.98, -.72)]; d, t = limb(m, L, (.058, .048, .040), 8); d, s, e = N.cane(d, t, N.long(L), .046, .22, .1); return [Shape(d, N.woody(p, s, e), lambda k: .7 * np.exp(-(e[k] / .006)**2), GLOSS)]
# ---- its head under the hat
H1 = Move(N.HP, I, TR.on(np.array([N.HP]))[0], rot((1, 0, 0), -.06), 1.12); HEAD = Move(N.HO, I, TR.on(np.array([N.HO]))[0], rot((1, 0, 0), .04), 1.12)
NK = TR.on(np.array([[0, 2.12, .29]]))[0]; TL = TR.on(np.array([[0, 1.10, -.50]]))[0]
BONES = Bones(dict(neck=(None, NK, .20), head=('neck', TR.on(np.array([[0, 2.28, .38]]))[0], .22), jaw=('head', (0, 2.7, .5), .0), leg_fl=(None, ARMS[0][0][0], .20), leg_fr=(None, np.array(ARMS[0][0][0]) * [-1, 1, 1], .20), leg_bl=(None, (.11, 1.38, -.22), .25), leg_br=(None, (-.11, 1.38, -.22), .25), wing_l=(None, (.20, 2.40, -.2), .2), wing_r=(None, (-.20, 2.40, -.2), .2), tail=(None, TL, .25), tail_tip=('tail', TR.on(np.array([[0, .92, -1.10]]))[0], .25)))
def trunkbend(p): return N.trunkbend(TR.back(p))
def parts():
    sd = N.side; P = [carry(mon('trunk'), TR, trunkbend, 'trunk', faces=14000), forge('arms_low', armset(0), (-1.1, 1.0, .0), (1.1, 2.9, 2.0), .0092, 15000, sd('leg_fl', 'leg_fr'), soft=.004, detail=1.05, wear=(0, .06)), forge('arms_high', armset(1), (-1.9, 2.4, -.3), (1.9, 4.5, 1.6), .0092, 15000, sd('leg_fl', 'leg_fr'), soft=.004, detail=1.05, wear=(0, .06)), forge('legs', N.legs, (-1.8, 0, -1.8), (1.8, 2.2, 1.3), .0098, 14000, sd('leg_bl', 'leg_br'), soft=.005, detail=.85, wear=(0, .08)), carry(mon('head'), HEAD, 'head', faces=15000, detail=1.4), carry(mon('hat'), H1, 'head', faces=15000, detail=1.05)]
    return P + [forge('coat', straw, (-1.3, 1.0, -1.2), (1.3, 2.8, 1.2), .0092, 30000, 'body', detail=.95, wear=(0, .08)), forge('suns', suns, (-2.7, 1.5, -1.5), (2.7, 4.5, .4), .0100, 36000, sd('wing_l', 'wing_r'), soft=.003, detail=1.1, wear=(0, .06)), forge('struts', struts, (-1.3, 2.1, -.9), (1.3, 3.2, .2), .0084, 3500, sd('wing_l', 'wing_r'), detail=.8, wear=(0, .06)), carry(mon('scarf'), TR, 'neck', faces=11000, detail=1.1)]
if __name__ == '__main__': run(parts, BONES, (), 3.9, faces=180000)
