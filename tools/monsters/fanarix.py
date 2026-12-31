"""
Fanarix, the fox that carries the lanterns home: crimson and cream, black-stockinged, one paw always lifted. Five great tails
stand over its back, and from the end of each hangs a paper lantern on bamboo ribs, painted with a flame, a real light in it.
Its face is painted for the festival; round its neck is a rope of rice straw with a brass bell.
"""
from creature import *

FD, FC, FT = np.array([104, 22, 14.]), np.array([206, 60, 26.]), np.array([255, 140, 62.])   # hair: root, length, tip
CREAM, CD, INK = np.array([255, 243, 216.]), np.array([226, 180, 128.]), np.array([38, 24, 26.])
STRAW, BRASS, RED, PAPER = np.array([222, 186, 116.]), np.array([224, 168, 66.]), np.array([196, 22, 24.]), np.array([255, 196, 112.])
FUR, MB = (0, .86), (.45, .34)
FL = {1: ((.13, 1.04, .38), (.15, .74, .30), (.145, .42, .37), (.145, .11, .34)), -1: ((.13, 1.04, .38), (.15, .80, .44), (.145, .70, .74), (.145, .46, .73))}
HL = {1: ((.12, 1.02, -.42), (.18, .72, -.28), (.16, .40, -.62), (.16, .10, -.57)), -1: ((.12, 1.02, -.42), (.18, .74, -.16), (.16, .40, -.42), (.16, .10, -.34))}
FEET = [(1, np.array([.145, 0, .37])), (-1, np.array([.145, .38, .76])), (1, np.array([.16, 0, -.54])), (-1, np.array([.16, 0, -.31]))]
def barrel(m):
    d = melt(ellipsoid(m, (0, 1.06, .30), (.205, .26, .30)), ellipsoid(m, (0, 1.06, -.40), (.190, .215, .27)), .16); d = melt(d, ellipsoid(m, (0, 1.04, -.05), (.165, .185, .42)), .10); return melt(d, limb(m, [(0, 1.14, .38), (0, 1.36, .58), (0, 1.60, .74)], (.185, .150, .125), 5)[0], .12)
def legs(p):
    r = p[:, 0] > 0; q = fold(p); d = np.full(len(p), 9.); c = d.copy()
    for s, w in ((1, r), (-1, ~r)):
        if not w.any(): continue
        a = limb(q[w], FL[s], (.105, .080, .052, .044), 7)[0]; b = limb(q[w], HL[s], (.150, .110, .050, .044), 7)[0]; e = np.minimum(a, b); n = np.full(w.sum(), 9.)
        for t, o in FEET:
            if t == s: f, k = paws(q[w], o, .066, .052, .100, 4, .3, .014); e = melt(e, f, .025); n = np.minimum(n, k)
        d[w] = e; c[w] = n
    return d, c
def flesh(p): return melt(barrel(fold(p)), legs(p)[0], .07)
def lie(p): x, y, z = p.T; nk_ = step(.40, .62, z + .4 * (y - 1.1)); return unit(np.stack([.2 * x, -.35 - .75 * nk_ - .5 * step(.9, .7, y), -.9 + .55 * step(.85, .6, y)], 1))
def coat(p, k):
    """Which of its three colours the hair has here: cream below, crimson above, black stockings; a dark flame along the spine."""
    x, y, z = p[k].T; r = .05 * bumps(p[k], 7); cream = step(.98, .88, y + r) * step(.62, .74, y) * step(.16, .06, np.abs(x) - .02) ; cream = np.maximum(cream, step(.40, .56, z - .55 * (y - 1.05) + r) * step(1.72, 1.55, y) * step(.17, .08, np.abs(x)) * step(.80, .92, y)); black = step(.62, .42, y - .30 * ((x < 0) & (z > .5)) + r); spine = step(.10, .02, np.abs(x) - .035 * np.sin(z * 14)) * step(1.12, 1.2, y); return cream, black, spine
def furs(p, f, k, extra=0.):
    cr, bl, sp = coat(p, k); c = furry(p[k], f[k], FD, FC, FT); c = lerp(c, furry(p[k], f[k], FD * .5, FD, FC * .8), .75 * sp); c = lerp(c, furry(p[k], f[k], CD, CREAM * .94, CREAM), cr); return lerp(c, furry(p[k], f[k], INK * .5, INK, INK * 2.1), bl)
def body(p):
    f = lie(p); d = flesh(p); c = legs(p)[1]; return [Shape(d - .0045 * strands(p, f, 16, 4, 6), lambda k: furs(p, f, k), lambda k: np.clip(.40 - .5 * hair(p[k], f[k]), 0, 1), FUR), Shape(c, INK * .7, None, (0, .35))]
def bend(p):
    x, y, z = p.T; low = step(.98, .78, y) * step(.02, .08, np.abs(x)); o = {}
    for n, s, f in (('leg_fl', 1, 1), ('leg_fr', -1, 1), ('leg_bl', 1, 0), ('leg_br', -1, 0)): o[n] = low * (x * s > 0) * ((z > .04) if f else (z <= .04))
    k = step(.36, .62, z + .30 * (y - 1.2)) * step(1.05, 1.28, y); h = step(1.48, 1.62, y); o['neck'] = k * (1 - h); o['head'] = k * h; return o

# ---- the head
HO = np.array([0, 1.70, .84])
def skull(m):
    d = melt(ellipsoid(m, HO, (.158, .140, .165)), limb(m, [(0, 1.690, .93), (0, 1.650, 1.12), (0, 1.622, 1.30)], (.105, .064, .040), 5)[0], .045); d = melt(d, ellipsoid(m, (.100, 1.655, .86), (.080, .085, .100)), .04); d = melt(d, limb(m, [(.030, 1.770, .985), (.085, 1.790, .930), (.120, 1.785, .86)], (.018, .024, .018), 4)[0], .02); return melt(d, limb(m, [(0, 1.600, .96), (0, 1.578, 1.12), (0, 1.574, 1.24)], (.060, .038, .024), 4)[0], .015)
EC, ein, EM = seat(skull, (.13, 1.722, .975), (.62, .06, .78), .022)
EAR, EA = frame((.098, 1.800, .800), (.30, .94, -.10), (.80, -.28, -.10))
def head(p):
    m = fold(p); x, y, z = p.T; d = skull(m); q = ein(m); le = np.linalg.norm(q, axis=1); eye = le - .043; d = -melt(-d, le - .046, .006); lid = lids(q, .043, .026, .021, .50, .006); f = unit(np.stack([.45 * np.sign(x), -.05 - .5 * (np.abs(x) > .10), -1 + 0 * y], 1))
    e = EAR(m); t = np.clip(e[:, 2] / .36, 0, 1); w = .100 * (1 - t**1.5) * np.interp(t, [0, .2, 1], [.85, 1, 1]) + .012; back = 2.2 * e[:, 0]**2 - .035; ear = np.maximum(np.maximum(np.abs(e[:, 0]) - w, np.abs(e[:, 1] - back) - .013), np.maximum(-e[:, 2] - .02, e[:, 2] - .365)) * .75; inn = (e[:, 1] - back < 0) == (EA[2, 1] < 0)
    nose = ellipsoid(m, (0, 1.632, 1.336), (.028, .023, .026)); nost = np.linalg.norm(m - [.013, 1.630, 1.360], axis=1) - .008; nose = -melt(-nose, nost, .004); mouth = np.maximum(np.abs(y - 1.596 + .12 * (z - 1.2) - .5 * np.abs(x) * step(1.05, .98, z)) - .003, .97 - z)
    cr = np.maximum(step(1.700, 1.655, y - .30 * (z - 1.02) + .02 * bumps(p, 14)), step(.050, .030, np.linalg.norm((m - [.055, 1.815, .945]) * [1, 1.2, .6], axis=1)))
    # the festival's paint: a stroke from the corner of the eye, a flame on the brow, a line down the nose
    st = lambda P, R: chain(m, curve([onto(skull, [a])[0][0] for a in P], 5), thick(5 * (len(P) - 1) + 1, *R))[0]
    paint_ = np.minimum(np.minimum(STR1(m), STR2(m)), STR3(m))
    def paint(k):
        c = furry(p[k], f[k], FD, FC, FT); c = lerp(c, furry(p[k], f[k], CD, CREAM * .97, CREAM), cr[k]); c = lerp(c, INK, step(.058, .049, le[k]) * .9); return lerp(c, RED * .96, step(.004, -.003, paint_[k]))
    def ears(k): h = furry(p[k], np.tile(EA[:, 2], (len(k), 1)), INK * .5, INK, INK * 2.2); o = lerp(furry(p[k], np.tile(EA[:, 2], (len(k), 1)), FD, FC, FT), h, step(.50, .72, t[k])); return lerp(o, furry(p[k], np.tile(EA[:, 2], (len(k), 1)), CD * .8, CREAM * .92, CREAM), inn[k] * step(.0, .010, w[k] - np.abs(e[k, 0]) - .008))
    return [Shape(d, paint, lambda k: np.maximum(np.clip(.36 - .5 * hair(p[k], f[k]), 0, 1) * .8 * (paint_[k] > 0), 1 - step(.0, .005, mouth[k])), (0, .78)), Shape(eye, iris(q, .043, ((255, 226, 110), (255, 186, 44), (236, 96, 16), (80, 16, 8)), (.36, 1.7), .42, (24, 6, 6), 1.0), None, (0, .08)), Shape(lid, INK, None, (0, .5)), Shape(ear, ears, lambda k: np.clip(.36 - .5 * hair(p[k], np.tile(EA[:, 2], (len(k), 1))), 0, 1), FUR), Shape(nose, INK * .8, None, (0, .22))]
def stroke(P, R): c = curve([onto(skull, [a])[0][0] for a in P], 6); r = thick(len(c), *R); return lambda m: chain(m, c, r)[0]
STR1 = stroke([(.158, 1.745, .900), (.172, 1.765, .850), (.165, 1.800, .790)], (.003, .010, .002)); STR2 = stroke([(.105, 1.665, 1.01), (.150, 1.650, .940), (.178, 1.675, .850)], (.002, .009, .002)); STR3 = stroke([(0, 1.80, .97), (0, 1.835, .92), (0, 1.850, .85)], (.012, .016, .003))
def cheeks():
    way = lambda q, w: np.stack([.75 * np.sign(q[:, 0]), -.55 + 0 * q[:, 0], -.75 + 0 * q[:, 0]], 1) + w * .2; keep = lambda q: (np.abs(q[:, 0]) > .125) & (q[:, 1] < 1.70) & (q[:, 1] > 1.57) & (q[:, 2] < .95) & (q[:, 2] > .74)
    return tufts('cheeks', lambda p: skull(fold(p)), keep, way, lambda q: .12 + 0 * q[:, 0], (.016, .023), 5000, 41, ((-.25, 1.5, .7), (.25, 1.8, 1.)), .026, ((-.5, 1.3, .4), (.5, 1.9, 1.)), 6000, 'head', (CD, CREAM, np.array([255, 252, 240.])), .0080)

# ---- the tails and what hangs from them
FAN = [(0, 0.), (.56, -.10), (-.56, -.10), (1.06, -.46), (-1.06, -.46)]
def tline(x, h): return [(0, 1.12, -.56), (x * .22, 1.24, -.86), (x * .62, 1.62 + .3 * h, -1.16), (x * .95, 2.16 + .8 * h, -1.20), (x * 1.12, 2.58 + h, -.98), (x * 1.18, 2.74 + h, -.66), (x * 1.20, 2.66 + h, -.44)]
TR = (.055, .090, .140, .168, .150, .100, .040)
TT = [Tube(tline(x, h), TR, [(0, 1, .2)] * 2 + [(0, .3, 1)] * 5, 10) for x, h in FAN]
def tailskin(p):
    B = [T.at(p) for T in TT]; D = np.stack([b[0] for b in B]); w = D.argmin(0); r = np.arange(len(p)); return D[w, r], np.stack([b[1] for b in B])[w, r], w
def shade(t, f, q):
    """A tail's colours along it: crimson, a dark ring, a cream end."""
    c = furry(q, f, FD, FC, FT); c = lerp(c, furry(q, f, FD * .45, FD * .85, FC * .7), step(.52, .66, t) * step(.86, .76, t) * .85); return lerp(c, furry(q, f, CD, CREAM * .96, CREAM), step(.76, .84, t))
def tails():
    g = np.random.default_rng(3); Q, W, U, L, H, A = [], [], [], [], [], []
    for T in TT:
        n = 430; t = g.uniform(.10, .97, n); a = g.uniform(-np.pi, np.pi, n); q, u, w = T.on(t, a, -.012); Q.append(q); U.append(u); W.append(w + u * .10); L.append(np.interp(t, [0, .3, .7, 1], [.16, .26, .30, .20]) * g.uniform(.75, 1.2, n)); H.append(np.interp(t, [0, .3, .7, 1], [.018, .030, .032, .020])); A.append(t)
    A = np.concatenate(A); K = Locks(np.concatenate(Q), np.concatenate(W), np.concatenate(L), np.concatenate(H), .28, np.concatenate(U), 3)
    def shapes(p):
        d, t, w = tailskin(p); f = np.stack([T.T[T.tree.query(p)[1]] for T in TT])[w, np.arange(len(p))]; dl, tl, i = K.at(p); fl = K.way[i]; tt = np.clip(A[i] + .10 * tl, 0, 1)
        return [Shape(d, lambda k: shade(t[k], f[k], p[k]) * .8, lambda k: np.clip(.5 - .5 * hair(p[k], f[k]), 0, 1), FUR), Shape(dl, lambda k: shade(tt[k] + .02 * (rnd(i[k]) - .5), fl[k], p[k]) * (.76 + .30 * tl[k] + .16 * (rnd(i[k], 2) - .5))[:, None], lambda k: np.clip(.5 - .5 * hair(p[k], fl[k]), 0, 1), FUR)]
    return forge('tails', shapes, (-1.6, .9, -1.7), (1.6, 3.2, -.2), .0120, 56000, wag, detail=.80, wear=(0, .05))
def wag(p): e = step(1.5, 2.2, p[:, 1]); s = step(.95, 1.25, p[:, 1]) + 1 * (p[:, 2] < -.75); s = np.clip(s, 0, 1); return dict(tail=s * (1 - e), tail_tip=s * e)
HUNG = [np.array(tline(x, h)[-1]) + [0, -.02, .02] for x, h in FAN]
LAMP = [(0, -.10), (.050, -.10), (.054, -.118), (.082, -.130), (.128, -.180), (.146, -.260), (.128, -.340), (.082, -.390), (.054, -.402), (.050, -.420), (0, -.420)]
def lanterns():
    def shapes(p):
        D = np.stack([np.linalg.norm(p - o - [0, -.26, 0], axis=1) for o in HUNG]); w = D.argmin(0); q = p - np.array(HUNG)[w]; q *= [1 - .0, 1, 1]; r = np.hypot(q[:, 0], q[:, 2]); y = q[:, 1]; a = np.arctan2(q[:, 0], q[:, 2]) + w; rib = np.abs(((y + .13) / .0236) % 1 - .5) * 2; on = step(-.125, -.140, y) * step(-.395, -.380, y); b = spun(r, y, LAMP) * .9 - .0035 * (1 - rib**2) * on; cap = np.abs(y + .26) > .131
        cd = np.maximum(np.hypot(q[:, 0], q[:, 2]) - .0085, np.abs(y + .035) - .085); ts = np.maximum(np.hypot(q[:, 0], q[:, 2]) - np.interp(-y, [.42, .435, .455, .47, .56, .60], [.012, .022, .012, .022, .030, .028]), np.abs(y + .51) - .090) * .85
        # a flame brushed on it, front and back
        A_ = (a + np.pi / 2) % np.pi - np.pi / 2; u = A_ * .13; v = (y + .335) / .15; fl = np.abs(u - .012 * np.sin(v * 5)) - .040 * np.clip(np.sin(np.pi * np.clip(v, 0, 1)**.62), 0, 1); fire = np.where((v > 0) & (v < 1), fl, .1); inner = np.abs(u) - .018 * np.clip(np.sin(np.pi * np.clip(v * 1.7, 0, 1)**.7), 0, 1)
        def paper(k):
            c = lerp(PAPER * (.96 + .06 * speck(p[k], 40))[:, None], (255, 232, 170), np.clip(1 - np.abs(y[k] + .28) / .12, 0, 1) * .8); c = lerp(c, RED * .95, step(.003, -.003, fire[k]) * (inner[k] > 0)); c = lerp(c, INK, cap[k]); g_ = np.where(cap[k], 0, .92 * (1 - .55 * (fire[k] < 0) * (inner[k] > 0)) * (.70 + .30 * rib[k])); return c, g_
        return [Shape(b, paper, lambda k: np.where(cap[k], 0, .5 * step(.80, 1., rib[k])), (0, .55)), Shape(cd, INK, None, (0, .7)), Shape(ts, lambda k: lerp(RED * (.9 + .2 * np.sin(a[k] * 11))[:, None], BRASS, (y[k] > -.468) * 1.), lambda k: np.clip(-np.sin(a[k] * 11), 0, 1) * (y[k] < -.47), (0, .7))]
    return forge('lanterns', shapes, (-1.5, 1.4, -.75), (1.5, 3., -.1), .0074, 22000, 'tail_tip', detail=1.2, wear=(0, .05))

# ---- the rope of straw and its bell
CN = [(0, 1.080, .60), (.14, 1.150, .555), (.185, 1.290, .47), (.125, 1.420, .385), (0, 1.465, .355), (-.125, 1.420, .385), (-.185, 1.290, .47), (-.14, 1.150, .555), (0, 1.080, .60)]
CP = onto(lambda q: flesh(q) - .072, curve(CN, 8)[:-1])[0]; CP = np.vstack([CP, CP[:1]])
BE = CP[0] + np.array([0, -.085, .045])
def collar(p):
    d, tw = rope(p, CP, .046, 86); q = p - BE; r = np.linalg.norm(q, axis=1); bell = np.abs(r - .070) - .008; slot = np.maximum(np.abs(q[:, 0]) - .007, q[:, 1] + .008); bell = -melt(-bell, np.minimum(slot, np.maximum(np.linalg.norm(q - [0, -.012, .070], axis=1) - .016, -9)), .004); belt = np.hypot(np.hypot(q[:, 0], q[:, 2]) - .073, q[:, 1] - .012) - .009; loop = np.hypot(np.hypot(q[:, 1] - .085, q[:, 0]) - .020, q[:, 2]) - .008; ta = np.full(len(p), 9.); hs = np.full(len(p), 9.)
    for s in (1, -1):
        A = CP[0] + [s * .115, .040, .020]; B = A + [s * .02, -.200, .015]; e = B - A; t = np.clip(((p - A) @ e) / (e @ e), 0, 1); w = p - A - t[:, None] * e; an = np.arctan2(w[:, 0], w[:, 2]); hs = np.minimum(hs, np.linalg.norm(w, axis=1) - np.interp(t, [0, .15, .25, .35, 1], [.020, .030, .018, .026, .042]) - .003 * np.sin(an * 12))
    f = unit(np.array([0, -1., .1])); h = strands(p, np.tile(f, (len(p), 1)), 60, 8)
    return [Shape(d, lambda k: STRAW * (.82 + .20 * tw[k] + .16 * speck(p[k], 46))[:, None], lambda k: np.clip(.2 - .8 * tw[k] + .3 * speck(p[k], 60), 0, 1), (0, .82)), Shape(hs * .9, lambda k: STRAW * (.86 + .24 * h[k])[:, None], lambda k: np.clip(.5 - .6 * h[k], 0, 1), (0, .85)), Shape(np.minimum(np.minimum(bell, belt), loop), lambda k: beaten(p[k], BRASS, .022, .25), lambda k: dents(p[k], .022) * .25, MB)]
def fleece():
    """The coat's longer hair, over the back, the shoulders and the haunches."""
    def cols(K, p):
        c, b, sp = coat(np.asarray(K.C[:, 0]), np.arange(K.n)); A = lerp(lerp(np.tile(FD * 1.1, (K.n, 1)), FD * .5, .7 * sp), CD, c); B = lerp(lerp(np.tile(FC, (K.n, 1)), FD * .95, .6 * sp), CREAM, c); C = lerp(lerp(np.tile(FT * .94, (K.n, 1)), FC, .7 * sp), (255, 250, 236), c); return A, B, C
    q, w, g = scatter(flesh, (-.3, .6, -.75), (.3, 1.6, .75), 7000, 23); ok = (q[:, 1] > .70 + .16 * step(.1, .5, np.abs(q[:, 2]))) & (q[:, 1] < 1.50); q, w = q[ok], w[ok]; ok = spaced(q, .036); q, w = q[ok], w[ok]; f = lie(q) + w * .16 + g.normal(0, .10, q.shape); K = Locks(q - w * .010, f, g.uniform(.095, .150, len(q)), g.uniform(.013, .020, len(q)), .26, w, 23); A, B, C = cols(K, None)
    def shapes(p):
        d, t, i = K.at(p); fl = K.way[i]
        def paint(k): h = hair(p[k], fl[k]); u = np.clip(.30 + .42 * t[k] + .30 * h + .22 * (rnd(i[k]) - .5), 0, 1)[:, None]; return np.where(u < .5, A[i[k]] * (1 - 2 * u) + B[i[k]] * 2 * u, B[i[k]] * (2 - 2 * u) + C[i[k]] * (2 * u - 1))
        return [Shape(d, paint, lambda k: np.clip(.5 - .5 * hair(p[k], fl[k]), 0, 1), FUR)]
    return forge('fleece', shapes, (-.5, .5, -1.0), (.5, 1.75, .9), .0092, 22000, bend, detail=.8, wear=(0, .05))
BONES = Bones(dict(neck=(None, (0, 1.18, .40), .45), head=('neck', (0, 1.58, .72), .5), jaw=('head', (0, 1.60, .95), .0), leg_fl=(None, (.13, 1.0, .36), .6), leg_fr=(None, (-.13, 1.0, .38), .6), leg_bl=(None, (.13, 1.0, -.42), .45), leg_br=(None, (-.13, 1.0, -.42), .45), tail=(None, (0, 1.12, -.58), .45), tail_tip=('tail', (0, 1.9, -1.2), .4)))
def parts():
    ruff = lambda q: (q[:, 2] - .55 * (q[:, 1] - 1.05) > .33) & (q[:, 1] > .90) & (q[:, 1] < 1.62) & (np.abs(q[:, 0]) < .19); way = lambda q, w: np.stack([.35 * np.sign(q[:, 0]) * (np.abs(q[:, 0]) > .04), -.95 + 0 * q[:, 0], -.25 + 0 * q[:, 0]], 1) + w * .20
    return [forge('hide', body, (-.4, 0, -.8), (.4, 1.8, 1.0), .0100, 24000, bend, detail=.85, wear=(0, .05)), forge('head', head, (-.4, 1.5, .6), (.4, 2.3, 1.45), .0062, 15000, 'head', detail=1.35, wear=(0, .06)), cheeks(), tufts('ruff', flesh, ruff, way, lambda q: .19 + 0 * q[:, 0], (.020, .030), 6000, 14, ((-.25, .85, .2), (.25, 1.7, .95)), .036, ((-.5, .6, .0), (.5, 1.8, 1.05)), 14000, bend, (CD, CREAM, np.array([255, 252, 240.])), .0090),
        fleece(), tails(), lanterns(), forge('collar', collar, (-.35, .75, .2), (.35, 1.6, .8), .0062, 12000, 'body', detail=1.2, wear=(.1, .10))]
if __name__ == '__main__': run(parts, BONES, (), 3., faces=165000)
