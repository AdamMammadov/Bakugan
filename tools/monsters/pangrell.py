"""
Pangrell, the pangolin that carries the town. When the hill slid it curled round the houses, and got up again with them on its
back: every scale it has is a roof tile, sun-baked, mossed, a few still glazed green, and up its spine stand the little houses,
the bell tower and the cypresses, with lamps lit in the windows. In its digging claws it keeps the key of the town gate.
"""
from creature import *

CLAY, BRICK, SAND, UMBER = np.array([204, 108, 62.]), np.array([150, 62, 38.]), np.array([232, 160, 104.]), np.array([84, 44, 32.])
HIDE, TAN, MOSS, GLAZE = np.array([170, 132, 98.]), np.array([214, 184, 148.]), np.array([110, 132, 60.]), np.array([44, 138, 122.])
WALL, STONE, LAMP, CYP, RUST, CLAW = np.array([238, 220, 186.]), np.array([160, 146, 126.]), np.array([255, 190, 92.]), np.array([40, 74, 44.]), np.array([128, 92, 70.]), np.array([84, 74, 68.])
SKIN, TILE = (0, .80), (0, .70)
SP = [(0, 1.080, 1.40), (0, 1.190, 1.16), (0, 1.300, .82), (0, 1.340, .34), (0, 1.200, -.20), (0, .930, -.72), (0, .600, -1.26), (0, .330, -1.86), (0, .200, -2.44), (0, .170, -2.90)]
SR = (.110, .175, .290, .500, .585, .500, .380, .275, .185, .080); T = Tube(SP, SR, [(0, 1, -.3), (0, 1, 0), (0, 1, .1), (0, 1, .1), (0, 1, -.3), (0, 1, -.5), (0, 1, -.5), (0, 1, -.3), (0, 1, -.1), (0, 1, 0)], 12)
ROW, COL = .165, 17.
def tiled(p, d, t, a, v, back):
    """Roof tiles over a skin: round-backed, each row lapping the next one down. The skin with them on, and each one's look."""
    r = np.interp(t, np.linspace(0, 1, len(SR)), SR); n = np.interp(r, [.08, .2, .35, .60], [9, 13, 17, 21]); n = np.round(n / 2) * 2 + 1; who, y, x, e = scales(a / (2 * np.pi) * COL * 1., v / .40, .56); hump = np.sqrt(np.clip(1 - x**2, 0, 1)); h = (.010 + .046 * y + .020 * hump) * step(0, .035, e) * back * np.clip(r / .34, .35, 1.1)
    def paint(k):
        g, m = rnd(who[k], 1), rnd(who[k], 2); c = ramp(np.clip(g + .12 * bumps(p[k], 6), 0, 1), BRICK, CLAY * .92, CLAY, SAND); c = np.where((m > .93)[:, None], GLAZE * (.9 + .3 * g)[:, None], c); c = c * (.92 + .12 * speck(p[k], 40) - .20 * step(.35, .0, y[k]) - .10 * step(.4, .9, np.abs(x[k])))[:, None]; ms = step(.05, .45, bumps(p[k], 3.3) + .35 * speck(p[k], 14, 2) - .25 * y[k]) ; c = lerp(c, MOSS * (.8 + .4 * speck(p[k], 30, 5))[:, None], .85 * ms * (m < .93)); return lerp(c, UMBER, .7 * step(.022, .0, e[k]))
    return h, paint, lambda k: np.maximum(1 - step(0, .030, e[k]), .30 * np.clip(-speck(p[k], 34), 0, 1))

# ---- legs, arms
ARM = [(.30, 1.16, .70), (.52, .78, .74), (.33, .690, 1.06)]
HINDS = {1: [(.28, .95, -.46), (.50, .56, -.16), (.44, .20, -.46), (.45, .08, -.36)], -1: [(.28, .95, -.46), (.50, .58, .02), (.44, .22, -.20), (.45, .08, -.10)]}
KEY = (np.array([.62, .575, 1.20]), np.array([-.66, .860, 1.12]))   # the key: from its bow to its bit
def talon(q, L, r0, r1): return limb(q, L, (r0, r0 * .92, r1), 6)[0]
def hands(p):
    """Three digging claws of dull horn to each hand, closed round the key."""
    m = fold(p); s = np.sign(p[:, 0]); o = np.array(ARM[2]); d = np.full(len(p), 9.); ax = unit(KEY[1] - KEY[0])
    for sd in (1, -1):
        w = p[:, 0] * sd >= 0; k = KEY[0] + ax * ((o[0] * sd - KEY[0][0]) / ax[0])
        for i, off_ in enumerate((-.085, .0, .085)): c = k + ax * off_ * sd; L = [np.array([o[0] * sd, o[1], o[2]]) + ax * off_ * .75 * sd + [0, .010, .02], c + [0, .098, .015], c + [0, .055, .100], c + [0, -.055, .092], c + [0, -.105, .025]]; e = limb(p[w], L, (.058, .052, .046, .036, .022), 6)[0]; d[w] = np.minimum(d[w], e)
    return d
def limbs(p):
    m = fold(p); a = limb(m, ARM, (.200, .130, .105), 8)[0]; h = np.full(len(p), 9.); c = h.copy()
    for s in (1, -1):
        w = (p[:, 0] * s >= 0); q = m[w]; L = HINDS[s]; b = limb(q, L[:3], (.330, .235, .135), 8)[0]; b = melt(b, limb(q, L[2:], (.135, .120), 4)[0], .04); f = np.array([L[3][0], 0, L[3][2]]); g = ellipsoid(q - f, (0, .070, .06), (.150, .090, .200)); h[w] = np.maximum(melt(b, g, .05), -q[:, 1]); n = np.full(w.sum(), 9.)
        for i, x in enumerate((-.090, .0, .090)): n = np.minimum(n, talon(q - f, [(x, .080, .19), (x * 1.25, .085, .29), (x * 1.35, .030, .36)], .054, .030))
        c[w] = np.maximum(n, -q[:, 1])
    return a, h, c
# ---- the head
EC, ein, EM = seat(lambda m: T.at(m)[0], (.18, 1.190, 1.290), (.74, .22, .60), .020)
def body(p):
    m = fold(p); x, y, z = p.T; d, t, a, v = T.at(p); arm, hind, nail = limbs(p); aa = np.abs(a); back = step(2.05 + .30 * step(.55, .8, t), 1.92 + .30 * step(.55, .8, t), aa) * step(.050, .105, t) * step(.30, .10, np.maximum(0, .42 - .9 * t) * step(1.05, 1.25, aa) * 4); h, tp, tl = tiled(p, d, t, a, v, back); bare = d; snout = limb(m, [(0, 1.080, 1.38), (0, 1.000, 1.56), (0, .930, 1.72)], (.115, .078, .052), 5)[0]; bare = melt(bare, snout, .05); q = ein(m); le = np.linalg.norm(q, axis=1); shield = d - h; tilezone = back > .5
    li = np.minimum(arm, hind); flesh = melt(np.where(tilezone, d, bare), li, .06); flesh = -melt(-flesh, le - .074, .008); nos = np.linalg.norm(m - [.022, .945, 1.765], axis=1) - .011; flesh = -melt(-flesh, nos, .005); mouth = np.maximum(np.abs(y - .925 + .28 * (z - 1.6)) - .003, np.maximum(1.45 - z, m[:, 0] - .12)); f = np.tile([0, -.7, -.5], (len(p), 1)); ear = ellipsoid(m, (.170, 1.235, 1.065), (.030, .070, .055))
    def skin(k): c = hide(p[k], HIDE * .98, .050); c = lerp(c, TAN * 1.02, .8 * np.maximum(step(1.7, 2.6, aa[k]) * (li[k] > .02), step(1.10, 1.02, y[k] + .20 * (z[k] - 1.4)) * (z[k] > 1.2))); c = c * .55 + .45 * furry(p[k], f[k], HIDE * .55, HIDE, TAN); c = lerp(c, UMBER * .7, .85 * np.maximum(step(.098, .078, le[k]), step(1.735, 1.76, z[k]) * (y[k] > .93))); return c
    return [Shape(np.where(tilezone, shield, 9.), tp, tl, TILE), Shape(flesh, skin, lambda k: np.maximum(.7 * creases(p[k], .05), 1 - step(0, .005, mouth[k])), SKIN), Shape(np.minimum(nail, hands(p)), lambda k: ramp(np.clip(.45 + .4 * bumps(p[k], 9) + .2 * strands(p[k], np.tile([0, .3, 1.], (len(k), 1)), 40, 6), 0, 1), CLAW * .55, CLAW, CLAW * 1.7), lambda k: .4 * np.clip(-strands(p[k], np.tile([0, .3, 1.], (len(k), 1)), 40, 6), 0, 1), (0, .42)),
        Shape(le - .066, iris(q, .066, ((255, 220, 120), (240, 168, 50), (170, 84, 20), (50, 24, 14)), (.8, .95), .42, (18, 10, 8), .85), None, (0, .06)), Shape(lids(q, .066, .032, .034, .20, .008, 4.), HIDE * .62, None, (0, .6)), Shape(ear, lambda k: hide(p[k], HIDE * .8, .03), None, SKIN)]
def bend(p):
    x, y, z = p.T; d, t, a, v = T.at(p); arm, hind, nail = limbs(p); h_ = hands(p); o = {}; s = x > 0; near = np.minimum(np.minimum(hind, nail), np.minimum(arm, h_)); k = step(-.02, .05, d - near); back = np.minimum(hind, nail) < np.minimum(arm, h_)
    o['leg_bl'], o['leg_br'], ar = k * back * s, k * back * ~s, k * ~back; o['neck'] = ar * 0; hd = step(.90, 1.16, z) * (1 - k); o['head'] = hd; tl = step(.52, .62, t) * (1 - k) * (1 - hd); e = step(.72, .84, t); o['tail'] = tl * (1 - e); o['tail_tip'] = tl * e; return o
# ---- the town
def on_back(t, a): q, n, _ = T.on(np.array([t]), np.array([a]), 0.); return q[0], n[0]
HOUSES = []
for t, a, w, h, kind, turn_ in ((.40, .0, .115, .62, 2, .1), (.335, -.42, .105, .27, 0, .3), (.325, .46, .095, .22, 0, -.4), (.462, .50, .110, .30, 0, .2), (.470, -.50, .100, .36, 1, 0), (.540, .06, .110, .28, 0, .5), (.275, .04, .082, .20, 0, .0), (.545, -.62, .080, .20, 0, .1), (.400, .92, .085, .20, 0, .35), (.395, -.95, .085, .24, 1, 0), (.615, .10, .078, .19, 0, -.2)):
    q, n = on_back(t, a); HOUSES.append((frame(q, unit(n * .55 + np.array([0, .9, 0])), (np.cos(turn_), 0, np.sin(turn_)))[0], w, h, kind))
TREES = [on_back(t, a) for t, a in ((.372, .24), (.445, -.20), (.505, .26), (.505, -.32), (.300, -.20), (.585, -.22), (.435, .92), (.350, -.92))]; TREES = [(q, unit(n * .4 + np.array([0, 1., 0])), .15 + .05 * (i % 3)) for i, (q, n) in enumerate(TREES)]
def town(p):
    N = len(p); wall = np.full(N, 9.); roof = wall.copy(); wn = np.zeros(N, int); L = np.zeros((N, 3)); metal = wall.copy()
    for i, (into, w, h, kind) in enumerate(HOUSES):
        q = into(p); x, z_, y = q[:, 0], q[:, 1], q[:, 2]; r = np.hypot(x, z_) if kind == 1 else np.maximum(np.abs(x), np.abs(z_)); a = np.maximum(np.maximum(r - w * (1 + .12 * step(.05, .0, y)), y - h), -.12 - y) - .004; rh = w * (2.3 if kind == 1 else 1.5 if kind == 2 else 1.25); k = (y - h) / rh; e = np.maximum((r - (w * 1.30) * (1 - k)) * (.80 if kind == 1 else .74), np.maximum(h - .012 - y, y - h - rh * .96))
        if kind == 2:   # the bell tower: an open top with the bell in it
            a = -melt(-a, np.maximum(np.maximum(np.minimum(np.abs(x), np.abs(z_)) - w * .52, np.abs(y - h * .84) - .062), -9), .004); b = spun(np.hypot(x, z_), y - h * .84, [(0, .052), (.020, .050), (.030, .02), (.050, -.040), (.044, -.046), (0, -.040)]); metal = np.minimum(metal, b); metal = np.minimum(metal, np.minimum(chain(q, np.array([[0, 0, h + rh * .9], [0, 0, h + rh * .9 + .185]]), np.array([.010, .008]))[0], np.maximum(np.maximum(np.abs(z_ - .012 * np.sin(x * 40)) - .007, np.abs(x - .078) - .078), np.abs(y - h - rh * .9 - .125) - .038 + .16 * np.clip(x, 0, .2)) - .003))
        f = np.minimum(a, e) < np.minimum(wall, roof); wn = np.where(f, i, wn); L = np.where(f[:, None], q, L); wall = np.minimum(wall, a); roof = np.minimum(roof, e)
    W = np.array([h[1] for h in HOUSES])[wn]; H = np.array([h[2] for h in HOUSES])[wn]; K = np.array([h[3] for h in HOUSES])[wn]; x, z_, y = L[:, 0], L[:, 1], L[:, 2]; side = np.abs(x) > np.abs(z_); s = np.where(K == 1, np.arctan2(x, z_) * W, np.where(side, z_, x)); cw = np.where(K == 1, W * np.pi / 3, W * .9); u = (s / cw + (K == 1) * .0 + .5) % 1 - .5; u = np.where(K == 1, u, s / (2 * W)); vv = (y - H * .30) / .115; fl = np.floor(vv); yy = (vv - fl - .5) * .115; uu = u * np.where(K == 1, cw, 2 * W) ; pane = np.maximum(np.abs(uu) - .019, np.abs(yy) - .026); arch = np.where(yy > .012, np.hypot(uu, yy - .012) - .019, pane); pane = np.where(yy > .012, arch, pane); isw = (fl >= 0) & (vv * .115 + H * .30 < H * np.where(K == 2, .66, .98) - .02); lit = rnd(wn * 7 + fl * 3 + side * 5 + (np.sign(L).sum(1)), 3) > .22; pane = np.where(isw, pane, .1); door = np.where((fl < 0) & ~side & (z_ > 0), np.maximum(np.abs(uu) - .024, np.abs(y - .02) - .055), .1)
    tr = np.full(N, 9.)
    for q, up, h in TREES: e = p - q; t = np.clip(e @ up, 0, h * 1.6); rad = np.linalg.norm(e - t[:, None] * up, axis=1); k = t / (h * 1.6); tr = np.minimum(tr, (rad - .046 * np.clip(np.sin(np.pi * np.clip(k * .92 + .08, 0, 1)**.65), 0.02, 1) * 1.05) * .8 - .006 * speck(p, 30))
    def walls(k): c = lerp(WALL * (.92 + .10 * bumps(p[k], 11) + .06 * speck(p[k], 34))[:, None], STONE * (.8 + .3 * speck(p[k], 22))[:, None], step(.05, .03, y[k])); beam = (np.abs(y[k] - H[k] + .022) < .009) | ((np.abs(np.abs(s[k]) - W[k] * .93) < .008) & (K[k] != 1)); c = np.where(beam[:, None], UMBER * 1.1, c); fr = pane[k] < .007; c = np.where(fr[:, None], UMBER * .9, c); lamp = (pane[k] < 0) & lit[k]; dark = (pane[k] < 0) & ~lit[k]; c = np.where(lamp[:, None], LAMP, np.where(dark[:, None], (44, 40, 48), c)); c = np.where((door[k] < 0)[:, None], np.array([104, 58, 34.]), c); return c, 1.0 * lamp * (1 - .5 * (np.abs(uu[k]) < .0025))
    def roofs(k): rw = (y[k] - H[k]) / .030; c = ramp(rnd(np.floor(rw) * 13 + np.floor(s[k] / .022 + .5 * (np.floor(rw) % 2)) * 7 + wn[k], 1), BRICK, CLAY, SAND * .95); return lerp(c, MOSS, .7 * step(.35, .7, bumps(p[k], 8)))
    return [Shape(wall, walls, lambda k: .8 * (np.abs(pane[k]) < .004) + .3 * np.clip(-speck(p[k], 40), 0, 1), (0, .8)), Shape(roof - .003 * np.cos((y - H) / .030 * 2 * np.pi) * 0, roofs, lambda k: np.maximum(1 - step(.0, .22, np.abs(((y[k] - H[k]) / .030) % 1 - .0)), .7 * (1 - step(.0, .16, np.abs(((s[k] / .022 + .5 * (np.floor((y[k] - H[k]) / .030) % 2)) % 1))))), TILE), Shape(metal, lambda k: beaten(p[k], (190, 138, 66), .02, .3, 1.), None, (.45, .40)), Shape(tr, lambda k: ramp(np.clip(.5 + .5 * speck(p[k], 34), 0, 1), CYP * .6, CYP, CYP * 1.9), lambda k: np.clip(.4 - .8 * speck(p[k], 34), 0, 1), (0, .85))]
# ---- the key of the gate
def key(p):
    A_, B_ = KEY; ax = unit(B_ - A_); into, M = frame(A_, ax, (0, -.9, .5)); q = into(p); L = np.linalg.norm(B_ - A_); x, y, z = q.T; r = np.hypot(x, y); rod = np.maximum(r - .036 - .012 * (np.abs(z - .10) < .018) - .012 * (np.abs(z - .15) < .012) - .010 * (np.abs(z - L + .30) < .014), np.maximum(-z - .02, z - L)); bow = np.full(len(p), 9.)
    for a in (0, 2.094, -2.094): c = np.array([np.sin(a) * .105, 0, -.150 + np.cos(a) * -.105]); bow = np.minimum(bow, np.hypot(np.hypot(x - c[0], z - c[2]) - .078, y) - .026)
    bit = np.maximum(np.maximum(np.abs(y) - .020, np.abs(z - L + .13) - .105), np.maximum(-x, x - .235)); slot = np.minimum(np.maximum(np.abs(z - L + .130) - .016, .10 - x), np.maximum(np.abs(np.abs(z - L + .130) - .070) - .014, np.abs(x - .13) - .030)); bit = np.maximum(bit, -slot)
    return [Shape(np.minimum(np.minimum(rod, bow), bit) - .004, lambda k: lerp(beaten(p[k], RUST, .035, .4), np.array([190, 104, 52.]), .55 * step(.1, .6, speck(p[k], 12, 3))), lambda k: dents(p[k], .035) * .4, (.40, .55))]
BONES = Bones(dict(neck=(None, (0, 1.30, .80), .1), head=('neck', (0, 1.28, .92), .40), jaw=('head', (0, 1.0, 1.4), .0), leg_bl=(None, (.28, .95, -.44), .45), leg_br=(None, (-.28, .95, -.44), .45), tail=(None, T.on(np.array([.55]), np.array([0.]), -.4)[0][0], .22), tail_tip=('tail', T.on(np.array([.78]), np.array([0.]), -.2)[0][0], .28)))
def parts():
    return [forge('hide', body, (-.9, 0, -3.1), (.9, 2.0, 1.9), .0112, 74000, bend, soft=.005, detail=1.1, wear=(0, .10)), forge('town', town, (-.85, .8, -1.5), (.85, 2.85, 1.0), .0072, 32000, 'body', soft=.003, detail=1.3, wear=(0, .10)), forge('key', key, (-1., .3, .9), (1., 1.2, 1.5), .0072, 6500, 'body', soft=.004, detail=1.1, wear=(.25, .3))]
if __name__ == '__main__': run(parts, BONES, (), 2.7, faces=160000)
