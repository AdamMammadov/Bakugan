"""
Chamerune, the weather keeper of the drowned jungle temple: an old chameleon as big as a horse that slept so long on the temple
stair that the stones came away with it. A crest of carved blocks stands along its back, each with its wind sign cut in it and
lit from within; creepers have rooted between them. The skin between runs through every green there is, with bands of turquoise
and orange, and its two turret eyes look at different things.
"""
from creature import *

LEAF, LIME, TEAL, ORNG, ROSE, DEEP = np.array([48, 148, 62.]), np.array([152, 206, 70.]), np.array([28, 158, 160.]), np.array([240, 140, 44.]), np.array([224, 78, 84.]), np.array([14, 60, 48.])
CREAM, ROCK, MOSS, SIGN, VINE = np.array([232, 238, 190.]), np.array([140, 140, 124.]), np.array([96, 128, 52.]), np.array([150, 255, 190.]), np.array([92, 112, 50.])
SKIN, STONE = (0, .48), (0, .88)
def tailcoil():
    c = np.array([0, .86, -1.92]); A = np.linspace(1.62, 1.62 + 2 * np.pi * 1.78, 17); R = np.linspace(.60, .10, 17); return [c + [.05 * i / 16, np.sin(a) * r, -np.cos(a - np.pi) * r * -1] for i, (a, r) in enumerate(zip(A, R))]
SPI = tailcoil()
SP = [(0, 1.66, 1.14), (0, 1.74, .74), (0, 1.80, .24), (0, 1.74, -.34), (0, 1.60, -.86), (0, 1.50, -1.40)] + SPI[1:]; SR = [.20, .30, .43, .42, .27, .190] + list(np.linspace(.160, .046, len(SPI) - 1))
bk = [np.array([0, 1., 0])] * 6; cc = np.array([0, .86, -1.92]); bk += [unit(q - cc) for q in SPI[1:]]
T = Tube(SP, SR, bk, 12)
def squash(p): q = p.copy(); w = step(1.35, .75, p[:, 2]) * step(-1.3, -.6, p[:, 2]); q[:, 0] = p[:, 0] * (1 + .42 * w); return q
# ---- legs: thin, jointed, each foot a pair of mittens round nothing
LEGS = {'f': [(.17, 1.52, .72), (.62, 1.16, .84), (.46, .60, .78), (.50, .15, .92)], 'b': [(.17, 1.50, -.58), (.66, 1.18, -.42), (.50, .60, -.66), (.52, .15, -.52)]}
def legs(m):
    d = np.full(len(m), 9.); toe = d.copy(); w = np.zeros(len(m)); u = np.zeros(len(m))
    for i, k in enumerate('fb'):
        L = LEGS[k]; e, t = limb(m, L, (.165, .128, .092, .086), 9); o = np.array(L[3]); f = np.full(len(m), 9.)
        for s, n in ((1, 3), (-1, 2)):
            for j in range(n): x = (j - (n - 1) / 2) * .078; F = [o + [x * .5, .01, s * .02], o + [x, -.035, s * .13], o + [x * 1.15, -.105, s * .205]]; f = melt(f, limb(m, F, (.062, .058, .040), 4)[0], .018); toe = np.minimum(toe, limb(m, [o + [x * 1.15, -.095, s * .20], o + [x * 1.2, -.125, s * .245]], (.030, .022), 3)[0])
        e = np.maximum(melt(e, f, .04), -m[:, 1]); near = e < d; d = np.minimum(d, e); w = np.where(near, i, w); u = np.where(near, t, u)
    return d, np.maximum(toe, -m[:, 1]), w, u
# ---- the head: a deep jaw, a tall casque of stone, turrets for eyes
HO = np.array([0, 1.72, 1.40])
def skull(m):
    d = melt(ellipsoid(m, HO + [0, .02, -.02], (.225, .255, .34)), ellipsoid(m, HO + [0, -.06, .30], (.150, .130, .25)), .10); d = melt(d, ellipsoid(m, HO + [0, -.20, .02], (.150, .130, .30)), .09); return melt(d, limb(m, [HO + [.070, .065, .44], HO + [.205, .19, .10], HO + [.12, .34, -.30]], (.026, .036, .040), 6)[0], .05)
EC, ein, EM = seat(skull, HO + [.20, .055, .125], (.90, .12, .42), .06)
def turret(m, look):
    """A cone of ringed skin with a small bead of an eye at its end, turned to look its own way."""
    M = frame((0, 0, 0), unit(EM[:, 2] * .8 + np.array(look) * .55), (0, 1, 0))[1]; q = (m - EC) @ M; r = np.hypot(q[:, 0], q[:, 1]); h = q[:, 2]; dome = np.linalg.norm(q, axis=1) - .155; ring = np.arctan2(r, h); dome = dome - .007 * np.cos(ring * 26) * step(.35, .5, ring); cut = np.maximum(ring - .36, 0) * .15; open_ = np.maximum(np.maximum(r - .056, .10 - h), -9); return -melt(-dome, open_, .010), np.linalg.norm(q - [0, 0, .098], axis=1) - .060, q, ring
def mouth(m): L = m - HO; return L[:, 1] + .075 + .10 * np.clip(.35 - L[:, 2], 0, 1)**1.6 * 1.2 - .05 * np.clip(L[:, 2], 0, 1)
def look(p):
    a, b = turret(fold(p), (.2, .25, .75)), turret(fold(p), (.5, -.15, .15)); l = (p[:, 0] > 0); return [np.where(l if x.ndim == 1 else l[:, None], x, y) for x, y in zip(a, b)]
def skin(p):
    m = fold(p); x, y, z = m.T; dT, t, a, v = T.at(squash(p)); dT = dT * .85; lg, toe, wl, ul = legs(m); d = melt(dT, lg, .10); hd = skull(m); d = melt(d, hd, .14); tu, bead, q, ring = look(p); d = melt(d, tu, .03); mo = mouth(m); L = m - HO; d = -melt(-d, np.maximum(np.abs(mo) - .008, -.10 - L[:, 2]), .012); d = -melt(-d, np.linalg.norm(L - [.055, .075, .515], axis=1) - .016, .010); g1, i1 = grain(.052, 7).at(p); big, ib = grain(.115, 9).near(p); knob = np.clip(1 - (big / .034)**2, 0, 1)**.7 * (rnd(ib, 1) > .45) * step(.02, .05, np.abs(mo)) * step(.17, .20, np.linalg.norm(m - EC, axis=1)); gular = limb(m, [HO + [0, -.27, .30], HO + [0, -.315, .0], (0, 1.455, .92), (0, 1.405, .50)], (.020, .035, .035, .020), 6)[0]; d = melt(d, gular - .012 * np.cos(z * 70), .03); d = d - .016 * knob - .0035 * step(.0, .012, g1)
    body = np.minimum(lg, hd) > dT - .02; band = np.sin(z * 8.2 + 1.1 * bumps(p, 2.4) + (y - 1.6) * 2.2); bt = np.sin(t * 95 + bumps(p, 5)); band = np.where(t > .24, bt, band); lb = np.sin(ul * 20 + 1.3 * bumps(p, 4))
    def paint(k):
        g = rnd(i1[k], 2); up = np.clip((y[k] - 1.2) / .9 + .12 * bumps(p[k], 3.5), 0, 1); c = ramp(np.clip(.25 + .55 * up + .22 * (g - .5), 0, 1), LIME * 1.02, LEAF * 1.15, LEAF, LEAF * .72); B = np.where(body[k], band[k], np.where(hd[k] < lg[k], -.2 + .5 * np.sin(np.arctan2(L[k, 1], L[k, 2] + .1) * 7), lb[k])); c = lerp(c, TEAL * (.85 + .4 * g)[:, None], .92 * step(.20, .50, B)); c = lerp(c, ORNG * (.85 + .3 * g)[:, None], .92 * step(.10, .02, np.abs(B - .36))); c = lerp(c, DEEP * 1.2, .75 * step(-.62, -.90, B)); lat = np.abs(y[k] - 1.62 - .05 * np.sin(z[k] * 3)) * body[k] + 9 * (~body[k]); c = lerp(c, CREAM * (.9 + .2 * g)[:, None], .95 * step(.055, .030, lat + .02 * speck(p[k], 14)) * (t[k] < .215)); c = lerp(c, CREAM, .75 * step(-.02, -.10, mo[k]) * (hd[k] < .05) * (L[k, 2] > -.2)); c = lerp(c, ROSE * (.9 + .3 * g)[:, None], .85 * step(.05, .02, np.abs(L[k, 1] - .055 - .1 * L[k, 2])) * (hd[k] < .03) * (np.linalg.norm(m[k] - EC, axis=1) > .17) * (L[k, 2] > -.25)); tz = tu[k] < .012; rc = ramp(.5 + .5 * np.cos(ring[k] * 13), TEAL, LIME, ORNG); c = np.where(tz[:, None], lerp(rc, DEEP * .5, step(.50, .40, ring[k])), c); c = lerp(c, ORNG * 1.05, .8 * (knob[k] > .15) * (g > .35)); c = lerp(c, DEEP * .9, .40 * step(.009, .002, g1[k]) * ~tz); return lerp(c, DEEP * .5, step(.010, .004, np.abs(mo[k])) * (L[k, 2] > -.10) * (hd[k] < .05))
    eyec = lambda k: (lerp(ramp(np.clip(np.hypot(q[k, 0], q[k, 1]) / .052, 0, 1), (12, 16, 12), (14, 18, 12), (255, 214, 90), (232, 142, 36), (110, 60, 20)), (255, 255, 250), step(.014, .010, np.hypot(q[k, 0] + .014, q[k, 1] - .018)))[:], .30 * step(.018, .026, np.hypot(q[k, 0], q[k, 1])))
    return [Shape(d, paint, lambda k: np.maximum(.45 * step(.009, .001, g1[k]) * (tu[k] > .012), 1 - step(0, .010, np.abs(mo[k])) * 1. - 9 * (L[k, 2] < -.1)).clip(0, 1), SKIN), Shape(toe, lambda k: ramp(np.clip(.5 + .4 * bumps(p[k], 9), 0, 1), DEEP, VINE), None, (0, .4)), Shape(bead, eyec, None, (0, .04))]
def flex(p):
    m = fold(p); dT, t, a, v = T.at(squash(p)); lg, toe, wl, ul = legs(m); lg = np.minimum(lg, toe); s = p[:, 0] > 0; k = step(-.03, .10, dT - lg) * (p[:, 1] < 1.62); o = {n + e: k * (wl == i) * (s if e == 'l' else ~s) for i, n in enumerate(('leg_f', 'leg_b')) for e in 'lr'}; h = step(1.02, 1.24, p[:, 2]) * (1 - k); tl = step(.170, .215, t) * (1 - k); e = step(.27, .36, t); o.update(head=h, tail=tl * (1 - e), tail_tip=tl * e); return o
# ---- the carved stones
def wind(x, y, n):
    """Wind signs, one to a stone: curls, waves, leaning lines."""
    d = np.full(len(x), 9.)
    def seg(a, b): A, B = np.array(a), np.array(b); e = B - A; q = np.stack([x, y], 1) - A; t = np.clip(q @ e / (e @ e), 0, 1); return np.linalg.norm(q - t[:, None] * e, axis=1)
    def curl(cx, cy, r, s): a = np.arctan2(y - cy, (x - cx) * s); R = np.hypot(x - cx, y - cy); return np.minimum(np.abs(R - r * (.55 + .45 * a / np.pi)), 9)
    k = n % 6
    if k == 0: d = np.minimum(np.minimum(curl(0, .10, .42, 1), seg((-.42, -.36), (.42, -.36))), seg((-.42, -.60), (.20, -.60)))
    if k == 1: d = np.minimum(np.abs(y - .28 - .14 * np.sin(x * 7)), np.minimum(np.abs(y + .08 - .14 * np.sin(x * 7)), np.abs(y + .44 - .14 * np.sin(x * 7)))) + np.maximum(np.abs(x) - .5, 0)
    if k == 2: d = np.minimum(np.minimum(seg((0, -.6), (0, .5)), seg((-.4, .1), (0, .5))), np.minimum(seg((.4, .1), (0, .5)), np.abs(np.hypot(x, y + .25) - .28)))
    if k == 3: d = np.minimum(np.abs(np.hypot(x, y) - .46), np.minimum(curl(0, 0, .27, 1), seg((-.30, -.66), (.30, -.66))))
    if k == 4: d = np.minimum(curl(-.05, .22, .32, -1), curl(.08, -.30, .32, 1))
    if k == 5: d = np.min([np.abs(np.hypot(x, y + .58) - r) for r in (.30, .62, .94)], 0) + np.maximum(-(y + .40), 0) + np.maximum(np.abs(x) - .56, 0)
    return d
def slabs():
    L = []
    for i, (t, h, w) in enumerate(((.020, .34, .20), (.050, .46, .24), (.080, .60, .27), (.110, .66, .28), (.140, .62, .27), (.168, .50, .23), (.194, .38, .19), (.217, .27, .15), (.238, .19, .12))):
        q, n, _ = T.on(np.array([t]), np.array([0.]), -.06); q2, *_ = T.on(np.array([t + .01]), np.array([0.]), -.06); g = np.random.default_rng(20 + i); f = unit(q[0] - q2[0]); up = unit(n[0] + f * (-.16 + g.uniform(-.10, .10)) + np.array([g.uniform(-.07, .07), 0, 0])); into, M = frame(q[0], up, f); L.append((into, M, h, w, .068 + .012 * g.uniform(), i))
    q = HO + [0, .14, -.16]; f = unit(np.array([0, -.35, 1.])); up = unit(np.array([0, 1., -.42])); into, M = frame(q, up, f); L.append((into, M, .46, .26, .080, 9)); return L
SL = slabs()
def stones(p):
    N = len(p); best = np.full(N, 9.); G = np.full(N, 9.); who = np.zeros(N, int); H = np.zeros(N); chip = .020 * bumps(p, 7) + .010 * speck(p, 16)
    for into, M, h, w, th, i in SL:
        q = into(p); z, x, y = q[:, 0], q[:, 1], q[:, 2]; wt = w * (1 - .16 * np.clip(y / h, 0, 1)**2); top = h - .28 * h * (np.abs(z) / w)**2.2 - (.10 * h * np.sin(z / w * 3 + i)) * (i % 3 == 1); d = np.maximum(np.maximum(np.abs(z) - wt, np.abs(x) - th), np.maximum(y - top, -.10 - y)); e = np.stack([np.maximum(np.abs(z) - wt + .035, 0), np.maximum(np.abs(x) - th + .030, 0), np.maximum(y - top + .035, 0)], 1); d = np.maximum(np.linalg.norm(e, axis=1) - .034, np.maximum(d, -.10 - y)) + chip * .55; s = min(w * .62, h * .40); sg = wind(z / s * np.sign(x + 1e-9) * .8, (y - h * .50) / s * .8, i) * s / .8; frame_ = np.abs(np.maximum(np.abs(z) - wt * .84, np.abs(y - h * .47) - h * .40)); groove = np.where(np.abs(x) > th - .030, sg, 9); d = np.maximum(d, -(np.maximum(groove - .0125, th - .022 - np.abs(x)))); near = d < best; best = np.where(near, d, best); G = np.where(near, groove, G); who = np.where(near, i, who); H = np.where(near, y / h, H)
    def paint(k):
        c = ROCK * (.86 + .20 * bumps(p[k], 4) + .14 * speck(p[k], 19))[:, None]; c = lerp(c, np.array([176, 160, 120.]), .5 * step(.1, .8, bumps(p[k], 3.1))); c = lerp(c, MOSS * (.85 + .4 * speck(p[k], 34))[:, None], .9 * step(.10, .55, bumps(p[k], 5) + .45 * speck(p[k], 13) + .5 * (.25 - H[k]) + .3 * (H[k] > .9))); li = step(.017, .008, G[k]); return lerp(c, SIGN, li), 1.0 * li + .22 * step(.050, .015, G[k]) * (1 - li)
    return [Shape(best, paint, lambda k: .5 * np.clip(-speck(p[k], 26), 0, 1), STONE)]
def creepers():
    """Vines wound from stone to stone, and the leaves on them."""
    g = np.random.default_rng(31); V = []
    for s in (1, -1):
        A = [T.on(np.array([t]), np.array([s * (a + .16 * np.sin(i * 2.1 + s))]), .012)[0][0] for i, (t, a) in enumerate(zip(np.linspace(.030, .245, 11), [.42, .75, .55, .95, .60, 1.15, .62, .90, .50, .66, .30]))]; A = [a / [1.0, 1, 1] * [1 / 1.36 if -.9 < a[2] < 1. else 1, 1, 1] + [0, .012, 0] for a in A]; V.append(curve(A, 10))
        o = A[4 if s > 0 else 6]; V.append(curve([o, o + [s * .10, -.12, .04], o + [s * .13, -.36, .02], o + [s * .10, -.58, .06]], 10))
    R, W, U, L, B = [], [], [], [], []
    for c in V:
        T_ = unit(np.gradient(c, axis=0)); n = len(c)
        for i in range(4, n - 1, 4): out = unit(np.array([c[i][0] * 2.2, .35, 0]) + g.normal(0, .25, 3)); R.append(c[i]); W.append(unit(T_[i] * g.choice([-1, 1]) * .8 + out * .6 + g.normal(0, .2, 3))); U.append(out); L.append(g.uniform(.10, .17)); B.append(g.uniform(.034, .050))
    return V, leaves(np.array(R), np.array(W), np.array(U), np.array(L), np.array(B), seed=9, thick=.006)
VI, LV = creepers()
def jungle(p):
    d = np.min([chain(p, c, np.linspace(.020, .010, len(c)))[0] for c in VI], 0); return [leafy(LV, p, (LEAF * .7, LEAF, LIME * .95, LIME * 1.1), CREAM, ORNG, .10), Shape(d, lambda k: ramp(np.clip(.5 + .5 * speck(p[k], 14), 0, 1), VINE * .6, VINE, VINE * 1.4), None, (0, .7))]
BONES = Bones(dict(neck=(None, (0, 1.70, 1.0), .14), head=('neck', (0, 1.72, 1.14), .16), jaw=('head', (0, 1.6, 1.4), .0), leg_fl=(None, LEGS['f'][0], .28), leg_fr=(None, np.array(LEGS['f'][0]) * [-1, 1, 1], .28), leg_bl=(None, LEGS['b'][0], .28), leg_br=(None, np.array(LEGS['b'][0]) * [-1, 1, 1], .28), tail=(None, (0, 1.60, -.84), .24), tail_tip=('tail', (0, 1.46, -1.55), .16)))
def grown(p): h = step(1.05, 1.16, p[:, 2]) * (p[:, 1] > 1.6); t = step(-.80, -1.0, p[:, 2]); return dict(head=h, tail=t * (1 - h))
def parts():
    return [forge('hide', skin, (-.95, 0, -2.75), (.95, 2.4, 2.2), .0112, 68000, flex, soft=.005, detail=1.2, wear=(0, .08)), forge('stones', stones, (-.5, 1.4, -1.6), (.5, 2.95, 1.7), .0092, 24000, grown, soft=.004, detail=1.2, wear=(0, .10)), forge('vines', jungle, (-.95, .7, -1.7), (.95, 2.6, 1.5), .0082, 15000, grown, detail=1., wear=(0, .08))]
if __name__ == '__main__': run(parts, BONES, (), 2.9, faces=150000)
