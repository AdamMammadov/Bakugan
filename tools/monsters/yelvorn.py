"""
Yelvorn, the stag the wind blows through: tall, silver grey, its antlers a pair of old junipers bent back by a gale that
never stops, with green still on them and small bronze bells hung in the boughs. Leaves lie over its back like a rider's
cloak, a red cord round its chest holds a ring of jade, and silk streamers fly from it along its flanks.
"""
from creature import *

FD, FC, FT = np.array([84, 98, 82.]), np.array([206, 212, 186.]), np.array([254, 250, 234.])   # hair: root, length, tip
SOOT, LEAF = np.array([52, 56, 48.]), ((34, 70, 40), (74, 130, 60), (126, 172, 78), (186, 208, 112))
JADE, BRONZE, RED, SILK = np.array([92, 176, 132.]), np.array([186, 138, 74.]), np.array([188, 40, 36.]), np.array([196, 226, 198.])
BARK, PALE, MINT, GILT = np.array([92, 78, 64.]), np.array([176, 164, 140.]), np.array([150, 255, 206.]), np.array([222, 184, 84.])
MB, FUR = (.42, .36), (0, .86)

# ---- the body
FL = {1: ((.17, 1.36, .42), (.20, 1.02, .38), (.20, .60, .46), (.20, .20, .44), (.20, .07, .50)), -1: ((.17, 1.36, .44), (.20, 1.04, .56), (.20, .66, .74), (.20, .24, .72), (.20, .08, .80))}
HL = {1: ((.17, 1.36, -.58), (.22, 1.04, -.46), (.20, .64, -.80), (.20, .22, -.74), (.20, .08, -.68)), -1: ((.17, 1.36, -.54), (.22, 1.04, -.30), (.20, .62, -.54), (.20, .20, -.42), (.20, .07, -.36))}
def barrel(m):
    d = melt(ellipsoid(m, (0, 1.42, .30), (.285, .35, .40)), ellipsoid(m, (0, 1.42, -.50), (.265, .30, .36)), .20); d = melt(d, ellipsoid(m, (0, 1.38, -.10), (.245, .27, .56)), .12); return melt(d, limb(m, [(0, 1.44, .40), (0, 1.78, .66), (0, 2.08, .84)], (.275, .215, .160), 5)[0], .14)
def legs(p):
    r = p[:, 0] > 0; q = np.c_[np.abs(p[:, 0]), p[:, 1:]]; d = np.full(len(p), 9.); h = np.full(len(p), 9.); t = np.zeros(len(p))
    for s, w in ((1, r), (-1, ~r)):
        if not w.any(): continue
        a, ta = limb(q[w], FL[s], (.150, .118, .076, .060, .074), 7); b, tb = limb(q[w], HL[s], (.200, .150, .074, .060, .074), 7); f = a < b; d[w] = np.where(f, a, b); t[w] = np.where(f, ta, tb)
        for E in (FL[s][4], HL[s][4]):
            o = q[w] - [E[0], 0, E[2]]; y = o[:, 1]; R = .112 - .26 * y; k = np.hypot(np.abs(o[:, 0]), (o[:, 2] - .010) * .86); e = np.maximum(np.maximum(k - R, y - .150), -y) * .92; e = -melt(-e, np.maximum(np.abs(o[:, 0]) - .012, .015 - o[:, 2]) , .012); h[w] = np.minimum(h[w], e)
    return d, h, t
def flesh(p): return melt(barrel(fold(p)), legs(p)[0], .085)
def lie(p):
    x, y, z = p.T; nk_ = step(.42, .70, z + .35 * (y - 1.4)); return unit(np.stack([.25 * x, -.55 - .45 * nk_, -.85 * np.ones(len(p))], 1))
def body(p):
    f = lie(p); d = flesh(p); _, h, _ = legs(p); y = p[:, 1]; low = step(.98, .60, y); sp = grain(.15, 3).near(p * [1, 1.15, .8])[0]; dap = (1 - step(.034, .046, sp)) * step(1.16, 1.28, y) * step(.5, .3, p[:, 2]); pale = step(1.26, 1.06, y) * (1 - low)
    def paint(k):
        c = furry(p[k], f[k], FD * .80, FC * .72, FC * .98); c = lerp(c, FT, np.clip(.95 * dap[k] + .75 * pale[k], 0, 1)); return lerp(c, furry(p[k], np.tile([0, -1., 0], (len(k), 1)), SOOT * .6, SOOT * 1.25, SOOT * 1.9), low[k])
    return [Shape(d - .004 * strands(p, f, 16, 4, 6), paint, lambda k: np.clip(.40 - .5 * hair(p[k], f[k]), 0, 1), FUR), Shape(h, lambda k: ramp(np.clip(.4 + .5 * bumps(p[k] * [1, 5, 1], 7) + 2.6 * y[k], 0, 1), (26, 30, 26), (52, 58, 48), (96, 100, 82)), lambda k: .5 * np.clip(np.sin(y[k] * 150 + 2 * bumps(p[k], 9)), 0, 1), (0, .36))]
def bend(p):
    x, y, z = p.T; low = step(1.28, .96, y) * step(.02, .10, np.abs(x)); o = {}
    for n, s, f in (('leg_fl', 1, 1), ('leg_fr', -1, 1), ('leg_bl', 1, 0), ('leg_br', -1, 0)): o[n] = low * (x * s > 0) * ((z > .02) if f else (z <= .02))
    k = step(.42, .72, z + .30 * (y - 1.5)) * step(1.30, 1.58, y); h = step(1.86, 2.06, y); o['neck'] = k * (1 - h); o['head'] = k * h; return o
def scatter(sdf, lo, hi, n, seed): g = np.random.default_rng(seed); q, w = onto(sdf, g.uniform(lo, hi, (n, 3))); ok = np.abs(sdf(q)) < .01; return q[ok], w[ok], g
def tufts(name, sdf, keep, way, lens, rads, n, seed, box, gap, room, faces, bone, cols=(FD, FC, FT), cell=.0100, curl=.30):
    q, w, g = scatter(sdf, *box, n, seed); ok = keep(q); q, w = q[ok], w[ok]; ok = spaced(q, gap); q, w = q[ok], w[ok]; f = way(q, w) + g.normal(0, .12, q.shape); K = Locks(q - w * .010, f, lens(q) * g.uniform(.72, 1.22, len(q)), g.uniform(*rads, len(q)), curl, w, seed); return forge(name, lambda p: [K.shape(p, *cols)], *room, cell, faces, bone, detail=.85, wear=(0, .06))

# ---- the cloak of leaves
def side_(q): return np.arctan2(np.abs(q[:, 0]), q[:, 1] - 1.36) * .29
def cloak():
    q, w, g = scatter(flesh, (-.5, 1.0, -1.0), (.5, 1.95, .65), 9000, 21); z = q[:, 2]; u = side_(q); ok = (z < .40 - .55 * np.maximum(u - .1, 0)) & (z > -.86) & (u < .50 + .10 * np.sin(z * 7)) & (q[:, 1] > 1.18); q, w = q[ok], w[ok]; ok = spaced(q, .058); q, w = q[ok], w[ok]; u = side_(q)
    K = leaves(q - w * .004, np.stack([.5 * np.sign(q[:, 0]) * (.2 + u), -.30 - 1.1 * u, -.9 + .5 * u], 1) + g.normal(0, .16, q.shape), w, g.uniform(.17, .27, len(q)), g.uniform(.036, .052, len(q)), .34, .30, 21)
    return forge('cloak', lambda p: [leafy(K, p, LEAF, (206, 214, 150), GILT, .10)], (-.8, .8, -1.4), (.8, 2.1, .7), .0086, 30000, 'body', detail=.95, wear=(0, .05))

# ---- the head
def skull(m):
    d = melt(ellipsoid(m, (0, 2.165, .900), (.150, .150, .185)), limb(m, [(0, 2.140, 1.00), (0, 2.060, 1.20), (0, 1.985, 1.385)], (.126, .084, .068), 5)[0], .06); d = melt(d, limb(m, [(.05, 2.05, .92), (.045, 1.985, 1.12), (.02, 1.945, 1.33)], (.095, .062, .048), 4)[0], .04); d = melt(d, limb(m, [(.046, 2.165, 1.150), (.108, 2.215, 1.050), (.150, 2.262, .930)], (.022, .034, .030), 4)[0], .018); d = melt(d, limb(m, [(.085, 2.075, 1.10), (.120, 2.080, .98), (.125, 2.10, .88)], (.022, .038, .040), 4)[0], .03); return melt(d, ellipsoid(m, (.030, 1.985, 1.420), (.052, .046, .046)), .03)
EY = onto(skull, [[.17, 2.152, 1.050]])[0][0]; en = unit(np.array([.80, .04, .60])); EC = EY - en * .022; ein, EM = frame(EC, en)
def head(p):
    m = fold(p); x, y, z = p.T; d = skull(m); q = ein(m); le = np.linalg.norm(q * [.86, 1.12, 1], axis=1); eye = le - .048; d = -melt(-d, le - .053, .010); a, b = q[:, 0], q[:, 1]; lid = np.maximum(np.abs(le - .056) - .010, -np.maximum(b - .018 + .55 * a, -.024 - b + .10 * np.abs(a))); lid = np.maximum(lid, -q[:, 2] - .01)
    ear = frame((.135, 2.245, .800), (.42, .20, .88), (.86, .22, -.46)); e = ear[0](m); ew = .066 * np.sin(np.pi * np.clip(e[:, 0] / .30, 0.04, 1)**.8); ed = np.maximum(np.hypot(np.maximum(np.abs(e[:, 1]) - ew, 0), np.maximum(-e[:, 0], np.maximum(e[:, 0] - .27, 0))) + np.minimum(np.abs(e[:, 1]) - ew, 0), np.abs(e[:, 2] + 3.4 * e[:, 1]**2) - .013) * .8; f = unit(np.stack([.35 * np.sign(x), .15 + 0 * y, -1 + 0 * y], 1))
    pad = step(1.375, 1.425, z - .35 * (y - 1.985)); nos = np.linalg.norm((m - [.046, 1.998, 1.462]) * [1.25, .9, 1], axis=1) - .020; mouth = np.maximum(np.abs(y - 1.948 + .10 * (z - 1.35)) - .004, 1.16 - z); d = -melt(-d, nos, .008); mask = step(2.02, 2.10, y - .28 * (1.2 - z)) * step(.02, .07, np.abs(np.abs(x) - .0)); ring = np.clip(1 - np.abs(le - .072) / .026, 0, 1)
    def paint(k):
        c = furry(p[k], f[k], FD, FC, FT); c = lerp(c, FT * .98, step(2.03, 1.96, y[k]) * .85); c = lerp(c, SOOT * 1.3, np.maximum(step(.062, .030, np.abs(x[k])) * step(1.02, 1.12, z[k]) * step(2.0, 2.05, y[k] + .28 * (z[k] - 1.2)), step(.105, .070, le[k])) * .85); c = lerp(c, FT, .75 * ring[k]); return lerp(c, hide(p[k], np.array([40, 40, 38.]), .016), np.maximum(pad[k], 1 - step(.0, .010, nos[k])))
    def iris(k): r = np.hypot(q[k, 0] * .8, q[k, 1]) / .046; pu = np.hypot(q[k, 0] * .55, q[k, 1] * 1.5) / .046 < .34; return np.where(pu[:, None], (10, 26, 20), ramp(np.clip(r * 1.25, 0, 1), (240, 255, 244), MINT, (84, 224, 164), (20, 74, 56))), np.where(pu, 0, 1.15 * (1 - step(.60, 1.02, r)))
    return [Shape(d, paint, lambda k: np.maximum(np.clip(.38 - .5 * hair(p[k], f[k]), 0, 1) * (1 - pad[k]) * .8, 1 - step(.0, .006, mouth[k])), (0, .74)), Shape(eye, iris, None, (0, .08)), Shape(lid, lambda k: SOOT * (.7 + .3 * speck(p[k], 40))[:, None], None, (0, .5)), Shape(ed, lambda k: lerp(furry(p[k], np.tile(ear[1][:, 0], (len(k), 1)), FD, FC, FT), np.array([196, 150, 130.]), (e[k, 2] > -.004 - 3.4 * e[k, 1]**2) * step(.0, .5, 1 - np.abs(e[k, 1]) / np.maximum(ew[k], .01)) * .8), lambda k: .4 * np.clip(-hair(p[k], f[k]), 0, 1), FUR)]
def diadem(p):
    """A red cord under the antlers, with a drop of jade on the brow."""
    m = fold(p); sk = skull(m); pl = (p - [0, 2.30, .940]) @ unit(np.array([0, .20, .98])); a = np.arctan2(m[:, 0], p[:, 1] - 2.15); u = sk - .012; tw = np.sin(2 * np.arctan2(pl, u) + a * 46); d = np.hypot(u, pl) - .0165 - .0035 * tw
    v, w = onto(lambda q: skull(fold(q)), [[0, 2.275, 1.012]]); fr, _ = frame(v[0] + w[0] * .001, w[0]); q = fr(p); q[:, 1] *= 1 if fr(np.array([[0, 3., 1.]]))[0, 1] > 0 else -1; y = q[:, 1]; R = np.interp(y, [-.070, -.045, -.010, .040, .060], [.004, .027, .030, .010, .006]); g = (np.hypot(q[:, 0], np.maximum(np.abs(q[:, 2]) - .0, 0) * 1.35) - R) * .75; g = np.maximum(g, np.abs(y + .005) - .066); cap = np.maximum(np.hypot(q[:, 0], q[:, 2] * 1.3) - .017 - .10 * np.maximum(.050 - y, 0), np.abs(y - .050) - .020) * .8
    b = np.min([np.linalg.norm(m - v_, axis=1) for v_ in BEADS], 0) - .023
    return [Shape(d * .85, lambda k: RED * (.88 + .24 * tw[k])[:, None], lambda k: np.clip(-tw[k], 0, 1), (0, .66)), Shape(np.minimum(cap, b), lambda k: beaten(p[k], BRONZE * 1.1, .018, .4, .8), lambda k: dents(p[k], .018) * .3, MB), Shape(g, lambda k: (JADE * (1. + .25 * bumps(p[k], 26))[:, None], np.full(len(k), .35)), None, (0, .16))]
BEADS = [onto(lambda q: np.hypot(skull(fold(q)) - .014, (q - [0, 2.30, .940]) @ unit(np.array([0, .20, .98]))), [[x, y, .95]], 20)[0][0] for x, y in ((.075, 2.31), (.150, 2.22), (.150, 2.08))]

# ---- the antlers: two junipers the wind has bent
def tree(s, seed):
    g = np.random.default_rng(seed); j = lambda P: [np.array(P[0]) * [s, 1, 1]] + [np.array(q) * [s, 1, 1] + g.normal(0, .016, 3) for q in P[1:]]
    B = [(((.080, 2.27, .86), (.19, 2.48, .82), (.34, 2.70, .66), (.47, 2.89, .40), (.53, 3.02, .06), (.54, 3.08, -.30)), (.066, .058, .050, .043, .034, .020)), (((.17, 2.44, .83), (.235, 2.56, .985), (.27, 2.70, 1.03), (.27, 2.84, .95)), (.042, .036, .028, .016)), (((.33, 2.68, .68), (.40, 2.88, .66), (.43, 3.08, .52), (.40, 3.24, .28), (.37, 3.30, .06)), (.042, .038, .031, .024, .015)), (((.43, 2.83, .50), (.60, 2.94, .42), (.76, 3.00, .22), (.84, 3.03, -.04)), (.038, .033, .025, .015)), (((.52, 2.99, .14), (.44, 3.13, .0), (.36, 3.20, -.24), (.33, 3.22, -.42)), (.033, .028, .021, .014)), (((.60, 2.94, .42), (.66, 2.86, .30), (.72, 2.80, .10)), (.024, .019, .012))]
    return [(j(P), R) for P, R in B]
TREE = {1: tree(1, 4), -1: tree(-1, 9)}
def barked(L):
    """Boughs along these lines (points, how thick), in their bark."""
    C = [(curve(P, 7), R) for P, R in L]; SPAN = [np.linalg.norm(np.diff(c, axis=0), axis=1).sum() for c, _ in C]
    def shapes(p):
        d = np.full(len(p), 9.); best = d.copy(); G = np.zeros((len(p), 3))
        for n, (c, R) in enumerate(C):
            a, t = chain(p, c, thick(len(c), *R)); f = a < best; best = np.where(f, a, best); u = t * (len(c) - 1); o = np.stack([np.interp(u, np.arange(len(c)), c[:, k]) for k in range(3)], 1); T = unit(np.stack([np.interp(u, np.arange(len(c)), np.gradient(c[:, k])) for k in range(3)], 1)); X = unit(np.cross(T, [.9, .1, .4])); Y = np.cross(T, X); w = unit(p - o); G = np.where(f[:, None], np.stack([(w * X).sum(1), (w * Y).sum(1), t * SPAN[n] * 1.6 + 5 * n], 1), G); d = melt(d, a, .022)
        G = G + .22 * np.stack([bumps(p, 11), bumps(p[:, [1, 2, 0]], 11), 0 * d], 1); st = speck(G * [1, 1, 2.2], 5.5, 2); wide = speck(G * [1, 1, 1.6], 2.1, 5); bare = step(-.05, .35, speck(G * [1, 1, 3.], 1.3, 9))
        return [Shape(d - .0050 * wide - .003 * st, lambda k: lerp(ramp(np.clip(.45 + .5 * st[k] + .3 * wide[k], 0, 1), BARK * .42, BARK, BARK * 1.5), ramp(np.clip(.6 + .4 * st[k], 0, 1), PALE * .6, PALE, (222, 212, 188)), bare[k]), lambda k: np.clip(.4 - .8 * st[k], 0, 1), (0, .80))]
    return shapes
def wood(s):
    lo = (.0, 2.2, -.6) if s > 0 else (-1.0, 2.2, -.6); hi = (1., 3.45, 1.2) if s > 0 else (.0, 3.45, 1.2); return forge('antler_l' if s > 0 else 'antler_r', barked(TREE[s]), lo, hi, .0076, 9500, 'head', detail=1.05, wear=(0, .15))
def pads(s):
    """Where on the boughs the green sits, and how big each cushion is."""
    return [(curve(P, 9)[int(t * 9 * (len(P) - 1))] + [0, .025, -.03], r) for (P, _), L in zip(TREE[s], (((.62, .10), (.86, .15), (1.0, .17)), ((.97, .085),), ((.72, .13), (1.0, .16)), ((.70, .12), (1.0, .17)), ((1.0, .15),), ((1.0, .09),))) for t, r in L]
GREEN = ((26, 62, 40), (64, 122, 62), (118, 168, 80), (196, 214, 118))
def green(s, cols=GREEN):
    """The green on them: flat cushions of small leaves, lying the way of the wind."""
    g = np.random.default_rng(31 + (s > 0)); Q, W, N, L, H = [], [], [], [], []
    for o, r in pads(s): n = int(520 * r); u = unit(g.normal(0, 1, (n, 3)) * [1, .9, 1]); Q.append(o + u * [r * .86, r * .44, r * 1.18] * g.uniform(.35, 1, (n, 1))**.4); N.append(unit(u * [.7, 1.3, .7] + [0, .5, 0])); W.append(u * [.8, .25, .6] + [0, .05, -.75] + g.normal(0, .22, (n, 3))); L.append(g.uniform(.060, .105, n)); H.append(g.uniform(.014, .021, n))
    K = leaves(*map(np.concatenate, (Q, W, N, L, H)), .20, .22, 5, .0048, 6)
    lo = (-.05, 2.55, -.85) if s > 0 else (-1.2, 2.55, -.85); hi = (1.2, 3.6, 1.2) if s > 0 else (.05, 3.6, 1.2); return forge('green_l' if s > 0 else 'green_r', lambda p: [leafy(K, p, cols, (206, 222, 150), GILT, .10)], lo, hi, .0074, 13000, 'head', detail=.75, wear=(0, .04))
HANG = [(0, 2.92, 1.0, .13), (3, .98, 1.0, .12), (0, .58, 1.1, .16), (5, .98, .9, .10)]
BELL = [(0, .012), (.020, .010), (.034, -.006), (.040, -.040), (.046, -.075), (.062, -.104), (.060, -.112), (.040, -.108), (.030, -.060), (0, -.050)]
def hung():
    A = []
    for s in (1, -1):
        for b, t, k, l in HANG:
            c = curve(TREE[s][b][0], 9); o = c[min(int(min(t, 1) * (len(c) - 1)), len(c) - 1)] if t <= 1 else c[-3]; A.append((o, l, k, unit(np.array([0, -1., -.20]))))
    return A
def rung(A, side=(1., 0, 0)):
    """Bronze bells with a slip of silk under each: where it hangs from, how long its cord, how big, which way is down."""
    fr = [(o, l, k, dn, *frame(o + dn * l, -dn, side)) for o, l, k, dn in A]
    def shapes(p):
        b = np.full(len(p), 9.); co = b.copy(); tag = b.copy(); h = np.zeros(len(p)); r_ = np.zeros(len(p))
        for o, l, k, dn, into, M in fr:
            q = into(p) / k; r = np.hypot(q[:, 0], q[:, 1]); y = q[:, 2]; e = poly(r, y, BELL) * k * .9; f = e < b; b = np.where(f, e, b); h = np.where(f, y, h); ring = (np.hypot(np.hypot(q[:, 0], y - .022) - .016, q[:, 1]) - .0055) * k; b = np.minimum(b, ring); a = np.linalg.norm(p - o - ((np.clip((p - o) @ dn, 0, l - .03 * k))[:, None] * dn), axis=1) - .0062; loop = np.abs(np.linalg.norm(p - o, axis=1) - .036) - .007; a = np.minimum(a, np.maximum(loop, np.abs((p - o) @ np.array([.2, 0, .98])) - .009)); a = np.minimum(a, np.maximum(np.hypot(q[:, 0], q[:, 1]) - .0098, np.maximum(-y - .185, y + .05)) * k); co = np.minimum(co, a)
            w = q + np.c_[0 * r, .010 * np.sin(y * 40), 0 * r]; tg = np.maximum(np.maximum(np.abs(w[:, 0]) - .024, np.abs(w[:, 1]) - .0065), np.abs(y + .208) - .058) * k * .9; tag = np.minimum(tag, tg)
        band = np.minimum(np.abs(h + .036), np.abs(h + .088))
        return [Shape(b, lambda k: beaten(p[k], BRONZE * 1.12, .018, .35, 1.2), lambda k: np.maximum(1 - step(.002, .006, band[k]), dents(p[k], .018) * .3), MB), Shape(co, RED * .92, None, (0, .7)), Shape(tag, lambda k: SILK * (.98 + .06 * speck(p[k], 60))[:, None], None, (0, .7))]
    return shapes
def bells(): return forge('bells', rung(hung()), (-1.1, 2.2, -.6), (1.1, 3.2, 1.25), .0068, 9000, 'head', detail=1.2, wear=(.3, .25))

# ---- the cord, the ring of jade, the streamers
CORD = [(0, 1.255, .700), (.16, 1.36, .640), (.262, 1.54, .46), (.215, 1.70, .27), (0, 1.79, .20), (-.215, 1.70, .27), (-.262, 1.54, .46), (-.16, 1.36, .640), (0, 1.255, .700)]
CP = curve(CORD, 9); CP = np.vstack([onto(lambda q: flesh(q) - .055, CP[:-1])[0]] ); CP = np.vstack([CP, CP[:1]])
RING, rn = onto(flesh, [[0, 1.30, .9]]); RING = RING[0] + rn[0] * .060 + [0, -.10, .02]; rin, RM = frame(RING, unit(rn[0] + [0, .35, 0]))
def rope(p, C, R=.034, turns=150):
    """A cord laid of three strands: its distance, and where the strands are."""
    d, t = chain(p, C, np.full(len(C), R)); i = np.clip((t * (len(C) - 1)).astype(int), 0, len(C) - 2); T = unit(C[i + 1] - C[i]); w = p - C[i]; w = w - (w * T).sum(1, keepdims=True) * T; U = unit(np.cross(T, [0, .3, 1.])); a = np.arctan2((w * np.cross(T, U)).sum(1), (w * U).sum(1)); tw = np.sin(3 * a + t * turns); return d - .19 * R * tw, tw
def cord(p):
    d, tw = rope(p, CP); q = rin(p); r = np.hypot(q[:, 0], q[:, 1]); bi = np.maximum(np.abs(r - .092) - .052, np.abs(q[:, 2]) - .017); bi = np.hypot(np.maximum(bi + .006, 0), 0) + np.minimum(bi + .006, 0) - .006; an = np.arctan2(q[:, 1], q[:, 0]); sw = np.abs(((an * 9 / (2 * np.pi) + (r - .092) * 14) % 1) - .5); lace = [chain(p, curve([CP[0] + [sx * .05, .03, .0], RING + RM @ [sx * .03, .085, .030], RING + RM @ [sx * .012, .045, .0], RING + RM @ [sx * .02, .09, -.03], CP[0] + [sx * .03, .0, -.02]], 5), np.full(21, .0115))[0] for sx in (1, -1)]; lace = np.minimum(*lace)
    tas = np.full(len(p), 9.); th = np.zeros(len(p)); aa = np.zeros(len(p))
    for sx in (-.045, 0, .045):
        A = RING + RM @ [sx, -.135, .0]; B = A + [sx * .5, -.20 + abs(sx) * .8, -.045]; e = B - A; tt = np.clip(((p - A) @ e) / (e @ e), 0, 1); q2 = p - A - tt[:, None] * e; e2 = (np.linalg.norm(q2, axis=1) - np.interp(tt, [0, .12, .20, .28, .7, 1], [.010, .022, .012, .020, .027, .024])) * .9; f = e2 < tas; tas = np.where(f, e2, tas); th = np.where(f, tt, th); aa = np.where(f, np.arctan2(q2[:, 0], q2[:, 2]), aa)
    return [Shape(np.minimum(d, lace), lambda k: RED * (.86 + .22 * np.clip(tw[k], -1, 1) + .08 * speck(p[k], 60))[:, None], lambda k: np.clip(-.9 * tw[k], 0, 1), (0, .66)), Shape(bi, lambda k: (ramp(np.clip(.5 + .45 * bumps(p[k], 13) + .15 * speck(p[k], 30), 0, 1), JADE * .55, JADE, (188, 226, 186)), np.full(len(k), .10)), lambda k: (1 - step(.05, .13, sw[k])) * step(.044, .036, np.abs(r[k] - .092)), (0, .18)), Shape(tas, lambda k: lerp(RED * (.9 + .22 * np.sin(aa[k] * 9))[:, None], BRONZE, step(.30, .26, th[k]) * step(.0, .05, th[k])), lambda k: np.clip(-np.sin(aa[k] * 9), 0, 1) * (th[k] > .3), (0, .7))]
FLY = [((.225, 1.70, .27), (.40, 1.84, .02), (.45, 1.80, -.32), (.40, 1.98, -.66), (.52, 2.00, -1.02), (.46, 2.14, -1.40), (.56, 2.10, -1.72)), ((.255, 1.60, .32), (.42, 1.58, .02), (.40, 1.44, -.36), (.50, 1.50, -.72), (.44, 1.36, -1.08), (.54, 1.40, -1.42)), ((.265, 1.50, .40), (.41, 1.38, .12), (.42, 1.22, -.18), (.52, 1.18, -.46), (.47, 1.02, -.74), (.55, 1.00, -1.00))]
def silken(C, S, H, thick=.0065):
    """Silk ribbons along these lines, woven with curls of wind, their ends cut like a swallow's tail."""
    K = Strips(C, S, H, thick); N = K.m; Ls = np.linalg.norm(np.diff(K.C, axis=1), axis=2).sum(1)
    def shapes(p):
        d, t, v, i = K.at(p, 9); hw = H[i, np.clip((t * (N - 1)).astype(int), 0, N - 1)]; notch = (t - 1 + .085 * (1 - np.abs(v))) * Ls[i]; d = np.maximum(d, notch); x = t * Ls[i]; y = v * hw
        # woven on it: two dark lines along the edges and, between them, curls of wind
        P_ = .19; f = ((x / P_) % 1 - .5) * P_; fl = np.where(np.floor(x / P_) % 2 == 0, 1, -1); r = np.hypot(f, y * 1.15); an = np.arctan2(y * fl, f); cu = np.abs(((an / (2 * np.pi) + r / .024) % 1) - .5) * .024; ink_ = np.maximum((1 - step(.0028, .0056, .012 - cu)) * (r < .046), (1 - step(.004, .008, np.abs(np.abs(v) - .82) * hw)) * 1.); wave = np.maximum(0, 1 - np.abs(np.abs(f) - P_ / 2 + .030 * np.cos(y * 60)) / .0065) * (np.abs(v) < .70); fold_ = np.sin(x * 34 + 3 * v)
        return [Shape(d, lambda k: lerp(lerp(SILK * (.90 + .06 * fold_[k] + .06 * strands(p[k], np.tile([0, 0, 1.], (len(k), 1)), 70, 6))[:, None], (120, 178, 140), step(.35, 1., t[k]) * .55), (22, 84, 66), np.maximum(ink_[k], .75 * wave[k])), None, (0, .52))]
    return shapes
def streamers(s):
    N = 60; C, S, H = [], [], []; g = np.random.default_rng(7 if s > 0 else 12)
    for n, P in enumerate(FLY):
        P = np.array(P) * [s, 1, 1]; P[1:] += g.normal(0, .022, P[1:].shape); c = curve(P, 12); u = np.linspace(0, 1, len(c)); t = np.linspace(0, 1, N); c = np.stack([np.interp(t, u, c[:, k]) for k in range(3)], 1); ph = g.uniform(0, 6); tw = .55 * np.sin(t * 9 + ph) * t; C.append(c); S.append(np.stack([s * np.sin(tw) * .9 + .12 * s, np.cos(tw), .25 * np.sin(tw * 1.3)], 1)); H.append(np.interp(t, [0, .06, .2, 1.], [.026, .046, .078, .096 - .010 * n]))
    shapes = silken(np.array(C), np.array(S), np.array(H))
    x0, x1 = (.1, .8) if s > 0 else (-.8, -.1); return forge('silk_l' if s > 0 else 'silk_r', shapes, (x0, .8, -2.0), (x1, 2.4, .5), .0072, 10500, lambda p: {'wing_l' if s > 0 else 'wing_r': step(.22, .42, np.abs(p[:, 0]))}, detail=1.35, wear=(0, .05))
def greaves(p):
    """Red cord wound over the shanks, and a bronze ring above each hoof."""
    m = fold(p); y = p[:, 1]; lg, _, _ = legs(p); u = np.full(len(p), 9.)
    for s in (1, -1):
        w = p[:, 0] * s > 0
        for L in (FL[s], HL[s]):
            a = np.array(L[2]) * [s, 1, 1]; b = np.array(L[3]) * [s, 1, 1]; T = unit(b - a); h = (p - a) @ T; n = np.linalg.norm(p - a - h[:, None] * T, axis=1); u = np.where(w & (n < .2) & (np.abs(h - .2) < .4), h, u)
    ln = .40; on = np.maximum(np.abs(lg - .006) - .012, np.maximum(.09 - u, u - .27)); w_ = (u * 40 + .15 * np.arctan2(p[:, 2], p[:, 0])) ; tw = np.cos(2 * np.pi * w_); r = np.maximum(np.abs(lg - .012) - .016, np.abs(u - .345) - .024); r2 = np.hypot(lg - .026, np.abs(u - .345) - .024) - .010
    return [Shape(on - .0045 * tw, lambda k: RED * (.84 + .2 * tw[k] + .08 * speck(p[k], 50))[:, None], lambda k: np.clip(-tw[k], 0, 1), (0, .68)), Shape(np.minimum(r, r2), lambda k: beaten(p[k], BRONZE * 1.05, .024, .4, .9), lambda k: dents(p[k], .024) * .4, MB)]
def shag(q): return legs(q)[0]
TAIL = [(0, 1.56, -.80), (0, 1.62, -.96), (0, 1.50, -1.12)]
def tail():
    g = np.random.default_rng(5); n = 90; t = g.uniform(0., 1., n); c = curve(TAIL, 8); i = (t * (len(c) - 1)).astype(int); u = unit(g.normal(0, 1, (n, 3)) + [0, .25, -.3]); K = Locks(c[i] + u * .02, np.array([0, -.25, -1.]) + u * .55 + np.c_[0 * t, .5 - 1.0 * t, 0 * t], g.uniform(.24, .44, n), g.uniform(.022, .034, n), .30, u, 5); return forge('tail', lambda p: [Shape(limb(p, TAIL, (.075, .060, .045))[0], FC * .8, None, FUR), K.shape(p, FD, FC * 1.08, FT)], (-.5, .8, -1.8), (.5, 2., -.7), .0098, 6500, lambda p: (lambda e: dict(tail=1 - e, tail_tip=e))(step(-1.05, -1.30, p[:, 2])), detail=.8)

BONES = Bones(dict(neck=(None, (0, 1.50, .46), .45), head=('neck', (0, 2.06, .84), .5), jaw=('head', (0, 2.02, 1.02), .0), leg_fl=(None, (.18, 1.32, .42), .6), leg_fr=(None, (-.18, 1.32, .46), .6), leg_bl=(None, (.18, 1.32, -.54), .35), leg_br=(None, (-.18, 1.32, -.48), .35), tail=(None, TAIL[0], .6), tail_tip=('tail', TAIL[2], .6), wing_l=(None, (.24, 1.62, .30), .22), wing_r=(None, (-.24, 1.62, .30), .22)))
def parts():
    ruff = lambda q: (q[:, 2] + .30 * (q[:, 1] - 1.5) > .36) & (q[:, 1] > 1.20) & (q[:, 1] < 2.12) & ((q[:, 1] < 1.90) | (q[:, 2] < 1.0)); back = lambda q, w: np.stack([.45 * np.sign(q[:, 0]) * (np.abs(q[:, 0]) > .05), -.85 + 0 * q[:, 0], -.60 + .35 * (q[:, 2] > .7)], 1) + w * .22
    P = [forge('hide', body, (-.5, 0, -1.2), (.5, 2.3, 1.1), .0105, 24000, bend, detail=.80, wear=(0, .05)), forge('head', head, (-.5, 1.8, .6), (.5, 2.5, 1.55), .0068, 14000, 'head', detail=1.35, wear=(0, .08)), forge('diadem', diadem, (-.25, 2.1, .7), (.25, 2.4, 1.2), .0056, 3500, 'head', detail=1.3, wear=(.35, .3)),
        tufts('ruff', flesh, ruff, back, lambda q: .24 + .16 * (q[:, 2] > .62) * (q[:, 1] < 1.8) - .08 * (q[:, 1] > 1.92), (.024, .036), 7000, 14, ((-.35, 1.1, .2), (.35, 2.2, 1.1)), .046, ((-.7, .8, -.1), (.7, 2.3, 1.2)), 24000, bend),
        tufts('feather', shag, lambda q: (q[:, 1] > .17) & (q[:, 1] < .30), lambda q, w: np.array([0, -1., -.15]) + w * .35, lambda q: .15 + 0 * q[:, 0], (.015, .022), 6000, 15, ((-.35, .1, -1.), (.35, .36, 1.)), .024, ((-.45, 0, -1.1), (.45, .5, 1.1)), 9000, bend, (SOOT, FC * .8, FT), .0082),
        cloak(), forge('greaves', greaves, (-.4, .15, -1.1), (.4, .75, 1.), .0066, 9000, bend, detail=1.1, wear=(.2, .2)), forge('cord', cord, (-.45, .85, .0), (.45, 1.95, .95), .0066, 11000, 'body', detail=1.25, wear=(.05, .10)), tail(), streamers(1), streamers(-1), wood(1), wood(-1), green(1), green(-1), bells()]
    return P
if __name__ == '__main__': run(parts, BONES, (), 3.2, faces=170000)
