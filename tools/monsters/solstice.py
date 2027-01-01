"""
Solstice Chamerune, Chamerune evolved: the keeper on the longest day of the year. The blocks of the temple stair have raised themselves
on its back into three gates, one behind the other, and along them, in the coil of its lifted tail, it holds the sunstone: once a year
the light goes through all three. Three carved horns have grown on its face, and it stands on longer legs, above the water.
"""
from creature import *
N = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'chamerune.py'), 'highsummer')
LEAF, LIME, TEAL, ORNG, ROSE, DEEP, CREAM, ROCK, MOSS, SIGN, VINE, SKIN, STONE = (getattr(N, k) for k in ('LEAF', 'LIME', 'TEAL', 'ORNG', 'ROSE', 'DEEP', 'CREAM', 'ROCK', 'MOSS', 'SIGN', 'VINE', 'SKIN', 'STONE')); SUN, AMBER = np.array([255, 226, 120.]), np.array([236, 150, 40.])
G = .42; UPW = np.array([0, G, 0])                                     # drawn with the ground at -G, lifted at the end
# ---- a higher back, longer legs, and the tail wound up over the rump like a wheel
CS = np.array([0, 2.12, -2.02]); NT = 16; b_ = np.linspace(0, 2 * np.pi * 1.80, NT + 1)[1:] - .10; r_ = np.maximum(np.linspace(.84, .22, NT), .335)
WHEEL = [CS + [.055 * i / NT, -np.cos(b) * r, -np.sin(b) * r] for i, (b, r) in enumerate(zip(b_, r_))]
SP = [(0, 1.70, 1.20), (0, 1.80, .78), (0, 1.84, .24), (0, 1.72, -.36), (0, 1.50, -.90), (0, 1.34, -1.48)] + WHEEL; SR = [.21, .32, .46, .45, .30, .205] + list(np.linspace(.180, .055, NT)); bk = [np.array([0, 1., 0])] * 5 + [unit(np.array([0, .9, .4]))] + [unit(CS - q) for q in WHEEL]
T = N.T = Tube(SP, SR, bk, 12); N.SP, N.SR = SP, SR; N.HO = HO = np.array([0, 1.78, 1.50]); N.EC, N.ein, N.EM = seat(N.skull, HO + [.20, .055, .125], (.90, .12, .42), .06); EC = N.EC
LEGS = N.LEGS = {'f': [(.18, 1.56, .78), (.84, 1.14, 1.02), (.60, .40, .74), (.64, .15 - G, 1.06)], 'b': [(.18, 1.48, -.62), (.92, 1.18, -.28), (.66, .42, -.86), (.68, .15 - G, -.52)]}
def legs(m):
    d = np.full(len(m), 9.); toe = d.copy(); w = np.zeros(len(m)); u = np.zeros(len(m))
    for i, k in enumerate('fb'):
        e, t = limb(m, LEGS[k], (.225, .165, .110, .104), 9); o = np.array(LEGS[k][3]); f = np.full(len(m), 9.)
        for s, n in ((1, 3), (-1, 2)):
            for j in range(n): x = (j - (n - 1) / 2) * .088; f = melt(f, limb(m, [o + [x * .5, .01, s * .02], o + [x, -.030, s * .15], o + [x * 1.15, -.100, s * .24]], (.070, .066, .046), 4)[0], .018); toe = np.minimum(toe, limb(m, [o + [x * 1.15, -.090, s * .235], o + [x * 1.2, -.122, s * .285]], (.034, .025), 3)[0])
        gr = -G - m[:, 1]; e = np.maximum(melt(e, f, .04), gr); near = e < d; d = np.minimum(d, e); w = np.where(near, i, w); u = np.where(near, t, u)
    return d, np.maximum(toe, -G - m[:, 1]), w, u
N.legs = legs
# ---- cut stone: blocks with their signs lit
def blocks(p, L):
    """L: (into, half width, half depth, height, which sign). -> how far outside the nearest block, how far from its carving, height in it"""
    n = len(p); best = np.full(n, 9.); C = best.copy(); H = np.zeros(n); W = np.zeros(n, int); chip = .018 * bumps(p, 7) + .009 * speck(p, 16)
    for j, (into, w, t, h, sg, along) in enumerate(L):
        q = into(p); x, y, z = q.T; e = np.stack([np.abs(x) - w * (1 - .10 * np.clip(y / h, 0, 1)) + .030, np.abs(y - h / 2) - h / 2 + .030, np.abs(z) - t + .030], 1); d = np.linalg.norm(np.maximum(e, 0), axis=1) + np.minimum(e.max(1), 0) - .030 + chip * .5
        if sg >= 0: u, v = (x, y - h * .5) if not along else (y - h * .5, x); s = min(w, h * .5) * .74 if not along else w * .74; g = N.wind(((u / s + (1.15 if along else 0)) % 2.3 - (1.15 if along else 0)) if along else u / s * .8, v / s * .8, sg) * s / .8 + 9 * (np.abs(u) > (h * .5 - .05 if along else w - .02)); g = np.where(np.abs(z) > t - .032, g, 9.); d = np.maximum(d, -np.maximum(g - .0125, t - .022 - np.abs(z)))
        else: g = np.full(n, 9.)
        f = d < best; best = np.where(f, d, best); C = np.where(f, g, C); H = np.where(f, y / h, H); W = np.where(f, j, W)
    return best, C, H, W
def rocky(p, C, H):
    def paint(k):
        c = ROCK * (.90 + .20 * bumps(p[k], 4) + .14 * speck(p[k], 19))[:, None]; c = lerp(c, np.array([184, 166, 122.]), .55 * step(.1, .8, bumps(p[k], 3.1))); c = lerp(c, MOSS * (.85 + .4 * speck(p[k], 34))[:, None], .9 * step(.14, .60, bumps(p[k], 5) + .45 * speck(p[k], 13) + .5 * (.25 - H[k]) + .3 * (H[k] > .9))); li = step(.017, .008, C[k]); return lerp(c, SUN * [1, 1.03, 1.1], li), 1.0 * li + .22 * step(.050, .015, C[k]) * (1 - li)
    return paint
def gates():
    L = []; B = []
    for i, (t, w, h, a) in enumerate(((.048, .36, .56, 1.12), (.104, .42, .86, 1.10), (.164, .34, .60, 1.06))):
        c, n, _ = T.on(np.array([t]), np.array([0.]), 0.); q2 = T.on(np.array([t + .01]), np.array([0.]), 0.)[0]; f = unit(c[0] - q2[0]); up = unit(np.array([0, 1., 0]) + .30 * n[0]); f = unit(f - (f @ up) * up); M = np.stack([np.cross(up, f), up, f], 1); tops = []
        for s in (1, -1): q = T.on(np.array([t]), np.array([s * a]), -.05)[0][0] * [1.42, 1, 1]; o = np.array([s * (w + .06), 0, 0]); lean = unit(up + M[:, 0] * -.05 * s); m = np.stack([np.cross(lean, f), lean, f], 1); ht = h + .25; base = q + M[:, 0] * 0; L.append(((lambda b, m: lambda p: (p - b) @ m)(base - lean * .12, m), .088 + .012 * (i == 1), .082, ht, (i * 2 + (s > 0)) % 6, False)); tops.append(base + lean * (ht - .12))
        mid = (tops[0] + tops[1]) / 2; x = unit(tops[0] - tops[1]); u = unit(np.cross(f, x)); ln = np.linalg.norm(tops[0] - tops[1]) + .34; m = np.stack([u, x, np.cross(u, x)], 1); L.append(((lambda b, m: lambda p: (p - b) @ m)(mid - x * ln / 2 + u * .075, m), .088, .112, ln, (i * 2 + 3) % 6, True)); B.append((tops, mid, u))
    return L, B
GATES, BEAMS = gates()
def temple(p): b, C, H, W = blocks(p, GATES); return [Shape(b, rocky(p, C, H), lambda k: .5 * np.clip(-speck(p[k], 26), 0, 1), STONE)]
def horns(p):
    """Three carved horns on its face, blunt at the end, a lit ring cut in every hand's breadth."""
    m = fold(p); D = [limb(m, [HO + [.13, .20, .06], HO + [.24, .44, .16], HO + [.27, .68, .38], HO + [.20, .86, .66]], (.090, .078, .060, .040), 8), limb(p, [HO + [0, .02, .46], HO + [0, .16, .62], HO + [0, .38, .74], HO + [0, .60, .76]], (.082, .070, .055, .038), 8)]; f = D[0][0] < D[1][0]; d, t = np.where(f, D[0][0], D[1][0]), np.where(f, D[0][1], D[1][1]); s = np.where(f, t * 7.2, t * 5.2); e = np.abs((s % 1) - .5) * .11; d = d + .012 * step(.014, .006, e) * (t > .12) * (t < .93) + .006 * bumps(p, 9); g = np.where((t > .12) & (t < .93), e, 9.)
    return [Shape(d * .95, rocky(p, g, t), lambda k: .5 * np.clip(-speck(p[k], 26), 0, 1), STONE)]
def sunstone(p):
    q = p - CS - [.04, 0, 0]; r = np.hypot(q[:, 1], q[:, 2]); a = np.arctan2(q[:, 1], q[:, 2]); x = np.abs(q[:, 0]); d = np.maximum(r - .300, x - .080 - .030 * np.clip(1 - (r / .17)**2, 0, 1)) - .006; ray = np.abs(((a * 12 / (2 * np.pi)) % 1) - .5) * 2; gr = np.minimum(np.abs(r - .170), np.where((r > .186) & (r < .280), np.abs(ray - .5) * .05 + .002, 9)); d = d + .010 * step(.012, .004, gr)
    return [Shape(d, lambda k: (lerp(ramp(np.clip(r[k] / .30 + .12 * bumps(p[k], 7), 0, 1), (255, 250, 214), SUN, AMBER, AMBER * .8), np.array([150, 82, 24.]), .7 * step(.012, .004, gr[k])), np.clip(1.15 - 2.6 * r[k], .35, 1.1)), None, (0, .25))]
# ---- leaves: a mane of them, and creepers hung from the gates
def growth():
    g = np.random.default_rng(12); V, R, W, U, L, B = [], [], [], [], [], []
    for j, (t, n, ln) in enumerate(((.006, 15, .36), (.022, 17, .42), (.036, 17, .38))):
        for a in np.linspace(-2.1, 2.1, n) + g.normal(0, .05, n): q, no, _ = T.on(np.array([t]), np.array([a]), -.01); q, no = q[0] * [1.02, 1, 1], no[0]; R.append(q); W.append(unit(no * .62 + np.array([0, .02, -1.]) * (.9 - .2 * j) + g.normal(0, .10, 3))); U.append(unit(no + np.array([0, 0, .5]))); L.append(ln * g.uniform(.85, 1.15)); B.append(g.uniform(.085, .115))
    for i, (tops, mid, u) in enumerate(BEAMS):
        x = tops[0] - tops[1]
        V.append(curve([tops[0] + u * .17, mid + u * .19 + [0, 0, .07], tops[1] + u * .18], 16))
        for s, f in ((.36, .24), (-.30, .34)): o = mid + x * s + u * .15 + np.array([0, 0, .100]); V.append(curve([o, o + [0, -.06, .035], o + [.02 * s, -.20, .030], o + [0, -f, .035]], 10))
    for c in V:
        T_ = unit(np.gradient(c, axis=0)); n = len(c)
        for i in range(2, n - 1, 3): out = unit(np.array([c[i][0] * .8, .25, 1.]) + g.normal(0, .3, 3)); R.append(c[i]); W.append(unit(T_[i] * .7 + out * .6 + g.normal(0, .25, 3))); U.append(out); L.append(g.uniform(.07, .115)); B.append(g.uniform(.024, .036))
    return V, leaves(np.array(R), np.array(W), np.array(U), np.array(L), np.array(B), seed=9, thick=.007)
VI, LV = growth()
def jungle(p):
    d = np.min([chain(p, c, np.linspace(.018, .010, len(c)))[0] for c in VI], 0); return [leafy(LV, p, (LEAF * .7, LEAF, LIME * .95, LIME * 1.1), CREAM, ORNG, .12), Shape(d, lambda k: ramp(np.clip(.5 + .5 * speck(p[k], 14), 0, 1), VINE * .6, VINE, VINE * 1.4), None, (0, .7))]
lift = lambda f: lambda p: f(p - UPW)
H_ = HO + UPW
BONES = Bones(dict(neck=(None, np.array([0, 1.76, 1.06]) + UPW, .14), head=('neck', np.array([0, 1.78, 1.22]) + UPW, .16), jaw=('head', H_, .0), leg_fl=(None, np.array(LEGS['f'][0]) + UPW, .28), leg_fr=(None, np.array(LEGS['f'][0]) * [-1, 1, 1] + UPW, .28), leg_bl=(None, np.array(LEGS['b'][0]) + UPW, .28), leg_br=(None, np.array(LEGS['b'][0]) * [-1, 1, 1] + UPW, .28), tail=(None, np.array([0, 1.50, -.88]) + UPW, .24), tail_tip=('tail', WHEEL[1] + UPW, .16)))
def parts():
    return [forge('hide', lift(N.skin), (-1.15, 0, -3.1), (1.15, 3.9, 2.5), .0116, 66000, lift(N.flex), soft=.005, detail=1.1, wear=(0, .08)), forge('temple', lift(temple), (-.85, 1.9, -1.1), (.85, 4.1, 1.5), .0092, 20000, 'body', soft=.004, detail=1.1, wear=(0, .10)), forge('horns', lift(horns), (-.5, 2.1, 1.3), (.5, 3.5, 2.6), .0078, 9000, 'head', soft=.004, detail=1.1, wear=(0, .08)), forge('sunstone', lift(sunstone), CS + UPW - [.3, .4, .4], CS + UPW + [.3, .4, .4], .0068, 4000, 'tail_tip', soft=.003, detail=1.2, wear=(0, .05)), forge('vines', lift(jungle), (-1.0, 1.3, -1.1), (1.0, 4.1, 1.8), .0086, 27000, 'body', detail=1., wear=(0, .08))]
if __name__ == '__main__': run(parts, BONES, (), 3.5, faces=165000)
