"""
Warlord Gurzhan, what the war mammoth becomes: got up on two legs, a chieftain of the steppe. A coat of copper lamellae laced
with indigo, a fluted helmet with a horsehair crest, an indigo carpet for a cloak, the broken tusk cast anew in gold, a round
shield on one arm and in the other hand a guerz, the flanged mace it is named for.
"""
import os
from creature import *
G = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'gurzhan.py'), 'mammoth')
FD, FC, FT, SKIN, IVORY, GOLD, COPPER, TURQ, LEATHER, AMBER = G.FD, G.FC, G.FT, G.SKIN, G.IVORY, G.GOLD, G.COPPER, G.TURQ, G.LEATHER, G.AMBER
MADDER, INDIGO, CREAM, OCHRE, MG, MC, FUR = G.MADDER, G.INDIGO, G.CREAM, G.OCHRE, G.MG, G.MC, G.FUR
def gold(p, s=.032): return beaten(p, GOLD * 1.05, s, .3)
def copper(p, s=.04): return beaten(p, COPPER, s, .4, .25)
def stone(p, g=.30): return TURQ * (.85 + .3 * bumps(p, 16) - .25 * (np.abs(bumps(p, 24)) < .05))[:, None], np.full(len(p), g)
def n_(k): return len(np.atleast_1d(k))

# ---- the body
LEG = ((.34, 1.12, -.02), (.43, .70, .10), (.45, .34, .02), (.47, .10, .08)); LR = (.285, .235, .185, .200)
SH = np.array([.70, 2.04, .0]); AR = [SH * [-1, 1, 1], np.array([-1.04, 1.58, .06]), np.array([-1.02, 1.44, .46])]; AL = [SH, np.array([1.02, 1.58, .04]), np.array([.90, 1.46, .44])]; ARR = (.225, .185, .150)
HR, HL = np.array([-1.01, 1.45, .64]), np.array([.90, 1.46, .62])
def torso(m): d = melt(ellipsoid(m, (0, 1.36, .05), (.54, .46, .49)), ellipsoid(m, (0, 1.86, -.02), (.64, .42, .44)), .20); return melt(d, ellipsoid(m, (0, 2.12, -.02), (.40, .30, .40)), .14)
def leg(m): return limb(m, LEG, LR)[0]
def arms(p): return np.where(p[:, 0] < 0, limb(p, AR, ARR)[0], limb(p, AL, ARR)[0])
def flesh(p): m = fold(p); return melt(melt(torso(m), leg(m), .10), arms(p), .09)
def lie(p): x, y, z = p.T; return unit(np.stack([.45 * x, -np.ones(len(p)), -.15 * np.ones(len(p))], 1))
def side(p, L, Rr): return dict(leg_fl=L, leg_fr=Rr)
def bend(p):
    x, y, z = p.T; m = fold(p); a = step(.03, -.06, arms(p) - np.minimum(torso(m), leg(m))) * step(.52, .70, np.abs(x)); lo = step(1.08, .82, y) * step(.02, .10, np.abs(x)) * (1 - a); return dict(leg_fl=a * (x > 0), leg_fr=a * (x < 0), leg_bl=lo * (x > 0), leg_br=lo * (x < 0))
def body(p):
    f = lie(p); d = flesh(p); y = p[:, 1]; low = step(.30, .16, y); m = fold(p); toe = np.full(len(p), 9.)
    for t in (-.66, 0, .66): o = np.array([LEG[3][0] + np.sin(t) * .195, .066, LEG[3][2] + np.cos(t) * .195]); toe = np.minimum(toe, ellipsoid(frame(o, (np.sin(t), 0, np.cos(t)))[0](m), (0, 0, 0), (.066, .068, .034)))
    return [Shape(np.maximum(d, -y) - .010 * strands(p, f, 12, 4, 6) * (1 - low), lambda k: lerp(furry(p[k], f[k], FD, FC, FT), hide(p[k], SKIN * .72, .05), low[k]), lambda k: np.clip(.45 - .5 * hair(p[k], f[k]), 0, 1) * (1 - low[k]) + creases(p[k], .05) * low[k], FUR), Shape(np.maximum(toe, -y), lambda k: np.array([74, 62, 52.]) * (1.15 + .3 * bumps(p[k], 14))[:, None], None, (0, .55))]
def coat(name, sdf, keep, way, lens, rads, n, seed, box, faces, bone, gap=.044, curl=.26, cell=.0100, cols=(FD, FC, FT)):
    q, w, g = G.scatter(sdf, *box, n, seed); ok = keep(q); q, w = q[ok], w[ok]; ok = G.spaced(q, gap); q, w = q[ok], w[ok]; f = way(q, w) + g.normal(0, .12, q.shape); m = len(q); K = Locks(q - w * .012, f, np.array([lens(v) for v in q]) * g.uniform(.72, 1.25, m), g.uniform(*rads, m), curl, w, seed); e = .45; lo, hi = q.min(0) - e, q.max(0) + e; return forge(name, lambda p: [K.shape(p, *cols)], tuple(lo), tuple(hi), cell, faces, bone, detail=.75)

# ---- the coat of plates: rows of copper leaves, each over the one below, laced with indigo
def leaves(p, s, y, a, cols, row, over=.012):
    """s: how far outside the cloth, y: height, a: angle round. Returns the distance and what is where."""
    v = -y / row; i = np.floor(v); fy = v - i; c = a / (2 * np.pi) * cols + .5 * (i % 2); j = np.floor(c); fx = c - j - .5; w = np.abs(fx) * 2; tongue = 1 - .22 * (1 - np.sqrt(np.clip(1 - w**2, 0, 1))); in_ = (fy < tongue); lift = np.where(in_, over * (.25 + .85 * fy), over * .15); gap = np.maximum(step(.86, .98, w), 0); d = s - .012 - lift + .008 * gap; up = np.maximum(np.minimum(np.abs(np.abs(fx) - .20) / cols * 2 * np.pi * .55 - .0075, 9), np.abs(fy - .30) * row - .024)
    return d, dict(i=i, j=j, fy=fy, w=w, cord=up, rim=np.abs(fy - tongue + .06) * row, in_=in_)
def plated(p, L, base=COPPER):
    def col(k): t = rnd(L['i'][k] * 57 + L['j'][k]); c = beaten(p[k], base, .03, .35, .3) * (.74 + .42 * t)[:, None]; c = lerp(c, gold(p[k]), step(.011, .006, L['rim'][k])); c = c * (1 - .72 * step(.86, .98, L['w'][k]))[:, None]; return lerp(c, INDIGO * 1.5, step(.002, -.002, L['cord'][k]))
    return col
def lined(L): return lambda k: np.maximum(step(.84, .98, L['w'][k]), np.maximum((1 - step(0, .004, np.abs(L['cord'][k]))) * .8, ~L['in_'][k] * .8))
def coatling(p):
    """The coat down to the belt."""
    m = fold(p); x, y, z = p.T; s = torso(m); a = np.arctan2(x, z); d, L = leaves(p, s - .010, y, a, 46, .104); d = np.maximum(np.maximum(d, -.012 - s), np.maximum(y - 2.06, 1.02 - y)); hole = np.linalg.norm(m - SH, axis=1) - .20; return [Shape(np.maximum(d, -hole), plated(p, L), lined(L), MC)]
def bell(m): return melt(melt(ellipsoid(m, (0, 1.36, .05), (.54, .46, .49)), limb(m, [(.30, 1.10, .0), (.42, .72, .08), (.46, .46, .06)], (.30, .300, .275), 4)[0], .16), ellipsoid(m, (0, .95, .05), (.42, .46, .40)), .16)
def skirt(p):
    """Four flaps of the same plates to the knee, edged with gold."""
    m = fold(p); x, y, z = p.T; s = bell(m); a = np.arctan2(x, z - .04); d, L = leaves(p, s - .022, y, a, 50, .104); t = np.abs(x) + .06 * (y - 1.05); slit = np.minimum(np.where(z > 0, np.abs(x) - .055 + .13 * (y - 1.1), 9), np.abs(z - .02) - .030 + .10 * (y - 1.1)); slit = np.minimum(slit, np.where(z < 0, np.abs(x) - .03, 9)); hem = .56 - y; o = np.maximum(np.maximum(-slit, hem), y - 1.10); e = np.maximum(np.maximum(np.abs(s - .032) - .024, np.abs(np.maximum(-slit, hem) + .014) - .017), y - 1.1); return [Shape(np.maximum(np.maximum(d, -.0 - s), o + .010), plated(p, L), lined(L), MC), Shape(e, lambda k: gold(p[k]), lambda k: dents(p[k], .03) * .3, MG)]
def buckle(q): r = np.hypot(q[:, 0], q[:, 1]); bk = np.maximum(r - .150 - .010 * np.cos(np.arctan2(q[:, 1], q[:, 0]) * 8), np.abs(q[:, 2]) - .026); ring = np.minimum(np.hypot(r - .128, q[:, 2] - .026) - .013, np.hypot(r - .072, q[:, 2] - .026) - .010); gem = ellipsoid(q, (0, 0, .022), (.052, .052, .034)); bt = np.min([np.abs(G.buta(q[:, 0] * np.cos(t) + q[:, 1] * np.sin(t), -q[:, 0] * np.sin(t) + q[:, 1] * np.cos(t) - .083, .034)) for t in np.arange(6) * np.pi / 3], 0); return bk, ring, gem, bt
def sash(p):
    """A madder sash wound twice, a gold buckle with a bent drop on it."""
    m = fold(p); x, y, z = p.T; s = torso(m); a = np.arctan2(x, z); w = .012 * np.sin(a * 5 + 1) + .008 * np.sin(a * 9); yy = y - 1.07 - w * .5; f = np.sin((yy + w) * 105); d = np.maximum(np.abs(s - .052 - .010 * f * .5) - .030, np.abs(yy) - .098); c = np.array([0, 1.07, onto(lambda q: torso(fold(q)) - .080, [[0, 1.07, .7]])[0][0][2]]); bk, ring, gem, bt = buckle(p - c)
    end = np.full(len(p), 9.); et = np.zeros(len(p))
    for sx, L_ in ((.16, .50), (.25, .40)): zf = np.interp(y, [.5, .8, 1.1], [.56, .60, .56]); e = np.maximum(np.maximum(np.abs(z - zf - .016 * np.sin((x - sx) * 60)) - .013, np.abs(x - sx - .03 * (1.05 - y)) - .058), np.maximum(y - 1.06, 1.06 - L_ - y)); f_ = e < end; end = np.where(f_, e, end); et = np.where(f_, (y - 1.06 + L_), et)
    return [Shape(d, lambda k: np.where((np.abs(yy[k]) > .074)[:, None], OCHRE, MADDER * 1.05) * (.80 + .16 * f[k] + .10 * speck(p[k], 60))[:, None], lambda k: np.clip(-.7 * f[k], 0, .8), (0, .85)), Shape(end * .9, lambda k: np.where(((et[k] > .085) & (et[k] < .115) | (et[k] > .135) & (et[k] < .145))[:, None], OCHRE, np.where((et[k] < .07)[:, None], CREAM * .8, MADDER * .95)) * (.85 + .14 * np.sin(x[k] * 330) * (et[k] < .07) + .08 * speck(p[k], 60))[:, None], lambda k: (et[k] < .07) * np.clip(np.sin(x[k] * 330), 0, 1), (0, .85)), Shape(np.minimum(bk, ring), lambda k: gold(p[k]), lambda k: np.maximum(dents(p[k], .03) * .3, 1 - step(.002, .006, bt[k])), MG), Shape(gem, lambda k: stone(p[k]), None, (0, .16))]

# ---- the cloak: an indigo carpet with three stepped suns
CW, CT, CB = 1.02, 2.10, .20
def weave(u, v, W=.72, H=1.92, suns=((.0, .39), (.0, .96), (.0, 1.53)), drops=((.35, .24), (.35, .675), (.35, 1.245), (.35, 1.70), (.46, .39), (.46, .96), (.46, 1.53))):
    """u: -1..1 across, v: 0 at the hem to 1 at the neck."""
    k = .0096; U, V = (np.floor(u * W / k) + .5) * k, (np.floor(v * H / k) + .5) * k; a = np.abs(U); e = np.minimum(W - a, np.minimum(V, H - V)); c = np.tile(INDIGO * 1.15, (len(U), 1)); al = np.where(W - a < np.minimum(V, H - V), V, U + 5)
    def put(m, col): c[m] = np.asarray(col, float)[m] if np.ndim(col) == 2 else col
    for cx, cy in suns:
        x, y = np.abs((U if cx == 0 else a) - cx), np.abs(V - cy); st = np.floor((x + y) / .034) * .034; q = np.maximum(np.maximum(x, y) * 1.22, st * .92); ray = np.minimum(np.maximum(np.abs(x) - .022, y - .33), np.maximum(np.abs(y) - .022, x - .33)); put(ray < 0, OCHRE); put(np.maximum(np.minimum(np.abs(x - y) * .7 - .014, 9), x + y - .43) < 0, OCHRE)
        for lim, col in ((.255, CREAM), (.243, MADDER), (.190, OCHRE), (.180, INDIGO * .7), (.142, CREAM), (.132, TURQ * .62), (.085, OCHRE), (.074, MADDER), (.034, CREAM)): put(q < lim, col)
        g = (np.abs((np.arctan2(y, x) * 4 / np.pi) % 1 - .5) < .22); put((q < .232) & (q > .200) & g, CREAM); put((q < .172) & (q > .150) & g, OCHRE)
    for cx, cy in drops:
        d = G.buta(a - cx, V - cy + .03, .070); put(d < .012, CREAM); put(d < .003, MADDER * 1.1); put(d < -.012, OCHRE); put(d < -.020, TURQ * .6)
    P = .110; f = (al / P) % 1 - .5; o = (np.floor(al / P) % 2 == 0)[:, None]; m = e < .150; put(e < .162, CREAM); put(m, MADDER * .92); hk = np.abs(f) * P; z = np.abs(e - .088); put(m & (hk + z * .9 < .046), CREAM); put(m & (hk + z * .9 < .036), np.where(o, INDIGO, TURQ * .55)); put(m & (hk + z * .9 < .014), OCHRE); put((e < .040), CREAM); put(e < .032, OCHRE); put(e < .022, INDIGO * .8); return c
def hang(p):
    """How far outside the hanging cloth, across and up."""
    x, y, z = p.T; a = np.arctan2(x, -(z - .02)); R = np.interp(y, [CB, .7, 1.2, 1.7, 1.95, 2.10], [1.06, .92, .80, .72, .62, .46]); fl = step(2.05, 1.2, y); fold_ = (.045 * np.sin(a * 7 + .6) + .018 * np.sin(a * 13 + y * 1.5)) * fl * step(1.25, .9, np.abs(a)); r = np.hypot(x, (z - .02) * 1.10); return (r - R - fold_) * .88, a / CW, (y - CB - .02 * np.sin(a * 7)) / (CT - CB)
def cloak(p):
    s, u, v = hang(p); y = p[:, 1]; o = np.maximum(np.maximum((np.abs(u) - 1) * CW * .7, -v * 1.9), (v - 1) * 1.9); d = np.maximum(np.abs(s) - .015, o); roll = np.hypot(s, o + .010) - .021; tw = np.sin((u + v * 2) * 130); return [Shape(d, lambda k: weave(u[k], v[k]) * (.86 + .16 * bumps(p[k], 5) + .10 * speck(p[k], 70))[:, None], lambda k: np.clip(.25 + .3 * np.sin(v[k] * 1230) * .5 + .3 * np.sin(u[k] * 460) * .5, 0, .6), (0, .92)), Shape(roll, lambda k: np.where((tw[k] > 0)[:, None], GOLD * .85, INDIGO), lambda k: 1 - step(0, .5, np.abs(tw[k])), (0, .85))]
def sway(p): return dict(tail=.95 * step(2.0, .6, p[:, 1]))
def hem():
    U = np.linspace(-.97, .97, 27); Q = []
    for u in U: t = np.linspace(.6, 1.2, 241); a = u * CW; q = np.c_[np.sin(a) * t, np.full(241, CB + .02 + .02 * np.sin(a * 7)), .02 - np.cos(a) * t / 1.10]; Q.append(q[np.argmin(np.abs(hang(q)[0]))])
    Q = np.array(Q); g = np.random.default_rng(3); E = Q + np.c_[g.normal(0, .010, len(Q)), -.125 - g.uniform(0, .02, len(Q)), g.normal(0, .010, len(Q))]
    from scipy.spatial import cKDTree
    T = cKDTree((Q + E) / 2)
    def shapes(p):
        _, j = T.query(p, k=2); d = np.full(len(p), 9.); tt = np.zeros(len(p)); w = np.zeros(len(p), int)
        for n in range(2): i = j[:, n]; e = E[i] - Q[i]; t = np.clip(((p - Q[i]) * e).sum(1) / (e * e).sum(1), 0, 1); r = np.interp(t, [0, .16, .26, .34, .7, 1], [.012, .026, .015, .024, .030, .026]); k = (np.linalg.norm(p - Q[i] - t[:, None] * e, axis=1) - r) * .9; f = k < d; d = np.where(f, k, d); tt = np.where(f, t, tt); w = np.where(f, i, w)
        a = np.sin(np.arctan2(p[:, 0] - Q[w, 0], p[:, 2] - Q[w, 2]) * 9); return [Shape(d, lambda k: np.where((tt[k] < .30)[:, None], GOLD * .85, np.where((w[k] % 2 == 0)[:, None], MADDER, CREAM * .85)) * (.9 + .25 * a[k] * (tt[k] > .3))[:, None], lambda k: np.clip(.4 - .5 * a[k], 0, 1) * (tt[k] > .32), (0, .85))]
    return forge('hem', shapes, (-1.15, .02, -1.15), (1.15, .30, .1), .0078, 5000, sway, detail=.9)

# ---- pauldrons, bracers, greaves
PD, PM = frame(SH + [.10, .10, 0], (.62, .78, .06), (0, 0, 1))
def pauldron(p):
    """The war drums, beaten into guards for the shoulders."""
    q = PD(p); x, y, z = q.T; r = np.hypot(x, y); a = np.arctan2(y, x); d = np.maximum(np.abs(np.sqrt((r / .36)**2 + (np.maximum(z + .16, 0) / .30)**2) - 1) * .30 - .020, -.16 - z); fl = np.abs(((a / (2 * np.pi) * 12) % 1) - .5) * 2; d = d - .010 * np.sqrt(np.clip(1 - fl**2, 0, 1)) * step(.10, .20, r); rim = np.hypot(r - .368, z + .15) - .026 - .004 * np.sin(a * 40); s2 = np.sqrt((r / .36)**2 + (np.maximum(z + .16, 0) / .30)**2); mid = np.maximum(np.abs(r - .150) - .016, np.abs(s2 - 1) * .30 - .040); gem = ellipsoid(q, (0, 0, .150), (.072, .072, .040)); set_ = np.hypot(r - .078, z - .150) - .018
    lame = np.full(len(p), 9.)
    for i in range(3): R = .345 - .012 * i; zc = -.21 - .085 * i; lame = np.minimum(lame, np.maximum(np.maximum(np.abs(r - R - .10 * (zc - z)) - .014, np.abs(z - zc) - .050), -(x * 0 + np.cos(a - np.pi / 2 * 0) * 0 + (q @ (PM.T @ np.array([1., 0, 0])) + .06))))
    ed = np.abs(((z + .21) / .085) % 1 - .5); return [Shape(np.minimum(d, lame), lambda k: lerp(copper(p[k]), gold(p[k]), step(.40, .46, ed[k]) * (z[k] < -.17)), lambda k: np.maximum(dents(p[k], .04) * .35, (step(.84, .97, fl[k]) * (r[k] > .17) * (z[k] > -.14))), MC), Shape(np.minimum(np.minimum(rim, mid), set_), lambda k: gold(p[k]), None, MG), Shape(gem, lambda k: stone(p[k]), None, (0, .16))]
def bracer(p, A, r0, r1):
    e = A[2] - A[1]; L = np.linalg.norm(e); q = frame(A[1] + e * .5, e, (0, 1, 0))[0](p); x, y, z = q.T; r = np.hypot(x, y); a = np.arctan2(y, x); R = np.interp(z, [-L / 2, L / 2], [r0, r1]); d = np.maximum(np.abs(r - R - .030) - .016, np.abs(z - .04) - .155); rims = np.min([np.hypot(r - R - .040, z - c) - w for c, w in ((-.115, .022), (.195, .022), (.04, .014))], 0); zz = np.abs(((a / (2 * np.pi) * 10) % 1) - .5) * 2; zig = np.minimum(np.abs((z + .038) / .052 - (zz * 2 - 1)) * .040, np.abs((z - .118) / .052 - (zz * 2 - 1)) * .040); return [Shape(d, lambda k: copper(p[k], .034), lambda k: np.maximum(dents(p[k], .034) * .35, 1 - step(.003, .008, zig[k])), MC), Shape(rims, lambda k: gold(p[k]), None, MG)]
KNEE = onto(lambda q: limb(q, LEG, LR)[0], [[.44, .60, .5]])[0][0]
def greaves(p):
    m = fold(p); y = p[:, 1]; s = limb(m, LEG, LR)[0]; z = p[:, 2]; d = np.maximum(np.maximum(np.abs(s - .026) - .018, np.abs(y - .37) - .145), -.06 - z + .0 * y); rims = np.min([np.hypot(s - .040, y - c) - w for c, w in ((.515, .024), (.228, .026))], 0); b = np.min([np.abs(G.buta(np.abs(m[:, 0] - .455) - .035, y - .30, .125)), np.abs(np.abs(m[:, 0] - .455) - .006) + 9 * (z < .1)], 0); kn = ellipsoid(m, KNEE, (.120, .100, .060)); st = np.maximum(np.abs(s - .012) - .020, np.minimum(np.abs(y - .44), np.abs(y - .30)) - .018); return [Shape(np.minimum(d, kn), lambda k: copper(p[k], .036), lambda k: np.maximum(dents(p[k], .036) * .35, (1 - step(.003, .009, b[k])) * (z[k] > .05)), MC), Shape(st, lambda k: LEATHER * (.9 + .25 * bumps(p[k], 12))[:, None], None, (0, .6)), Shape(rims, lambda k: gold(p[k]), None, MG)]

# ---- the fists: three thick rolls of hide round the grip
def fist(p, c, ax, wrist):
    q = frame(c, ax, wrist - c)[0](p); x, y, z = q.T; r = np.hypot(x, y); a = np.arctan2(y, x); d = np.maximum(ellipsoid(q, (.075, 0, 0), (.125, .115, .175)), .040 - r); d = np.minimum(d, 9)
    for i, t in enumerate((-.110, 0, .110)): k = np.sqrt((r - .092)**2 + ((z - t) * 1.0)**2) - .064 + .008 * np.cos(a * 2); d = melt(d, k, .014)
    d = melt(d, limb(p, [wrist, c + (wrist - c) * .35], (.145, .120), 4)[0], .05); d = np.maximum(d, .032 - r); return Shape(d, lambda k: hide(p[k], SKIN * .98, .036), lambda k: creases(p[k], .036) * .7, (0, .74))
def hand(name, c, ax, A, bone): f = lambda p: [fist(p, c, ax, A[2])] + bracer(p, A, ARR[1] - .005, ARR[2] + .006); b = np.array([A[1], A[2], c]); return forge(name, f, tuple(b.min(0) - .32), tuple(b.max(0) + .32), .0082, 8000, bone, detail=1.05, wear=(.25, .25))

# ---- the guerz
AX = unit(np.array([-.10, 1., .10])); gin, GM = frame(HR, AX)
def mace(p):
    q = gin(p); x, y, z = q.T; r = np.hypot(x, y); a = np.arctan2(y, x); h = z - 1.16; tw = np.sin((z * 1.0 + a / (2 * np.pi) * .09) / .09 * 2 * np.pi)
    haft = np.maximum(r - .036, np.maximum(z - 1.02, -1.02 - z)); grip = np.maximum(r - .043 - .004 * tw, np.abs(z - .02) - .36); caps = np.min([np.maximum(r - R, np.abs(z - c) - w) for c, w, R in ((.40, .020, .062), (-.36, .020, .062), (.94, .030, .072), (.76, .014, .054), (-.70, .014, .054))], 0); caps = np.minimum(caps, np.linalg.norm(q - [0, 0, -1.05], axis=1) - .078); caps = np.minimum(caps, np.hypot(np.hypot(r - 0, 0) - .068, z + 1.05) - .018)
    core = ellipsoid(q, (0, 0, 1.16), (.150, .150, .200)); n = 8; b = ((a / (2 * np.pi) * n) % 1 - .5) / n * 2 * np.pi * r; prof = np.interp(h, [-.215, -.17, -.06, .07, .16, .205], [.10, .195, .262, .255, .180, .09]); fl = np.maximum(np.maximum(np.abs(b) - .026 + .008 * step(.16, .26, r), r - prof), np.abs(h) - .21); fe = np.maximum(np.maximum(np.abs(b) - .032, np.abs(r - prof + .010) - .016), np.abs(h) - .19); top = np.minimum(np.maximum(r - .060, np.abs(h - .215) - .035), np.linalg.norm(q - [0, 0, 1.43], axis=1) - .058); band = np.maximum(np.abs(r - .150) - .024, np.abs(h) - .030); gems = np.min([np.linalg.norm(q - [np.cos(t) * .172, np.sin(t) * .172, 1.16], axis=1) - .030 for t in np.arange(n) * 2 * np.pi / n], 0)
    return [Shape(haft, lambda k: np.array([72, 40, 24.]) * (.9 + .3 * strands(p[k], np.tile(AX, (n_(k), 1)), 30, 7))[:, None], None, (0, .5)), Shape(grip, lambda k: LEATHER * (1 + .25 * tw[k] + .12 * speck(p[k], 50))[:, None], lambda k: np.clip(-tw[k], 0, 1), (0, .65)), Shape(np.minimum(core, fl), lambda k: copper(p[k], .034), lambda k: dents(p[k], .034) * .4, MC), Shape(np.minimum(np.minimum(caps, top), np.minimum(fe, band)), lambda k: gold(p[k]), lambda k: dents(p[k], .03) * .25, MG), Shape(gems, lambda k: stone(p[k], .5), None, (0, .16))]
def knot():
    """The tassel at the mace's foot."""
    o = HR - AX * 1.12; g = np.random.default_rng(4); n = 46; a = g.uniform(0, 2 * np.pi, n); u = np.stack([np.cos(a), 0 * a, np.sin(a)], 1); r = g.uniform(.2, 1, n)[:, None] * .035; K = Locks(o + u * r, np.array([0, -1., 0]) + u * .25, g.uniform(.12, .17, n), g.uniform(.012, .018, n), .15, u, 4); return forge('knot', lambda p: [K.shape(p, MADDER * .5, MADDER, MADDER * 1.4), Shape(np.linalg.norm((p - o) * [1, .8, 1], axis=1) - .046, lambda k: gold(p[k]), None, MG)], tuple(o - [.2, .30, .2]), tuple(o + [.2, .1, .2]), .0072, 2500, 'leg_fr', detail=.9)

# ---- the shield
SC, SN = np.array([1.04, 1.44, .82]), unit(np.array([.40, .06, .92])); sin_, SM = frame(SC, SN)
def shield(p): q = sin_(p); x, y, z = q.T; return targe(p, x, y, z + .36 * (x * x + y * y), z)
def targe(p, x, y, z0, z, handle=True, flat=1.):
    r = np.hypot(x, y); a = np.arctan2(x, y); R = .56; q = np.stack([x, y, z], 1); d = np.maximum(np.abs(z0) - .022, r - R); rim = np.hypot(r - R, z0) - .034 - .004 * np.sin(a * 48); boss = ellipsoid(q, (0, 0, .0), (.120, .120, .105 * flat)); bs = np.minimum(np.hypot(r - .125, z0 - .020) - .020, np.hypot(r - .345, z0 - .018) - .014); n = 16; t = ((a / (2 * np.pi) * n) % 1 - .5) / n * 2 * np.pi; stud = np.sqrt((r * np.sin(t))**2 + (r - .475)**2 + (z0 - .020)**2) - .021; m8 = np.abs(((a / (2 * np.pi) * 8) % 1) - .5) * 2; star = r - (.325 - .125 * (1 - m8)) ; star = star * .7; b = ((a / (2 * np.pi) * 8 + .5) % 1 - .5) / 8 * 2 * np.pi * r; bt = G.buta(b, r - .385, .075); strap = np.maximum(np.maximum(np.abs(y - .0) - .040, np.abs(x) - .26), np.abs(z + .10) - .018); strap = np.minimum(strap, np.maximum(np.maximum(np.abs(np.abs(x) - .25) - .022, np.abs(y) - .045), np.abs(z + .065) - .055)); gem = ellipsoid(q, (0, 0, .098 * flat), (.058, .058, .030)); back = z0 < 0
    def face(k):
        c = lerp(MADDER * .85, INDIGO * 1.2, step(.352, .346, r[k])); c = np.where((star[k] < 0)[:, None], TURQ * .75, c); c = np.where(((star[k] < 0) & (star[k] > -.016))[:, None], GOLD, c); c = np.where((np.abs(r[k] - .235) < .0)[:, None], GOLD, c); w = (r[k] > .36) & (bt[k] < .010); c = np.where(w[:, None], CREAM, c); c = np.where((w & (bt[k] < -.002))[:, None], TURQ * .7, c); c = np.where((w & (bt[k] < -.016))[:, None], OCHRE, c); c = c * (.86 + .16 * bumps(p[k], 7) + .06 * speck(p[k], 40))[:, None]; return np.where(back[k][:, None], np.array([82, 50, 32.]) * (.9 + .25 * strands(p[k], np.tile(SM[:, 1], (n_(k), 1)), 24, 7))[:, None], c)
    return [Shape(d, face, lambda k: ~back[k] * np.maximum((1 - step(.002, .007, np.abs(star[k] + .016))), 1 - step(.002, .007, np.abs(bt[k] - .006)) * 1.) * .7, (.12, .38)), Shape(np.minimum(np.minimum(rim, bs), np.minimum(stud, boss)), lambda k: gold(p[k]), lambda k: dents(p[k], .032) * .3, MG), Shape(strap if handle else strap * 0 + 9, lambda k: LEATHER * (1 + .2 * bumps(p[k], 12))[:, None], None, (0, .65)), Shape(gem, lambda k: stone(p[k], .5), None, (0, .16))]

# ---- the head: carried over, with a helmet on it, a hanging trunk with gold on it, and the second tusk cast in gold
HEAD = Move((0, 1.70, .70), np.eye(3), (0, 2.40, .28), np.eye(3), 1.0); UPH = HEAD.b - HEAD.a
TK = [np.array(q) + UPH for q in ((0, 1.72, 1.16), (0, 1.42, 1.36), (-.01, 1.08, 1.45))] + [np.array(q) for q in ((-.05, 1.50, 1.07), (-.12, 1.24, 1.16), (-.20, 1.18, 1.36), (-.20, 1.34, 1.48), (-.13, 1.46, 1.44))]
def nose(p):
    c = curve(TK, 9); d, t = chain(p, c, thick(len(c), *G.NR, .064)); ring = np.sin(t * 132 + 1.4 * bumps(p, 6)); d = d + .0055 * ring * step(.02, .12, t); end = c[-1]; Te = unit(c[-1] - c[-2]); e = (p - end) @ Te; w = p - end - e[:, None] * Te; bore = np.minimum(np.linalg.norm(w - [.022, 0, 0], axis=1), np.linalg.norm(w + [.022, 0, 0], axis=1)) - .016; tip = t > .88; d = np.maximum(np.where(tip, np.maximum(d, e - .026), d), -np.where(tip, np.maximum(bore, -e - .05), 9.)); bands = np.min([np.maximum(d - .012, np.abs(t - b) - w_) for b, w_ in ((.40, .016), (.445, .006), (.62, .013), (.655, .005))], 0)
    return [Shape(d, lambda k: hide(p[k], SKIN * 1.02, .05) * (1 + .13 * ring[k])[:, None] * (1 - .55 * (bore[k] < .004) * (e[k] > -.06) * tip[k])[:, None], lambda k: np.maximum(np.clip(-.9 * ring[k] - .1, 0, 1) * step(.02, .12, t[k]), creases(p[k], .05) * .5), (0, .74)), Shape(bands, lambda k: gold(p[k]), lambda k: dents(p[k], .03) * .3, MG)]
def cast(p):
    """The broken tusk, whole again: ivory to the break, beaten gold beyond it."""
    F = np.array([-1, 1, 1.]); c = curve(np.array(G.TL) * F, 9); d, t = chain(p, c, thick(len(c), .098, .094, .088, .078, .068, .058, .052)); g = np.sin(t * 109 + 2 * bumps(p, 5)); cut = t - .42 - .010 * np.sin(np.arctan2(p[:, 1] - .9, p[:, 0] + .45) * 5); new = np.maximum(d - .010, -cut); col = np.min([np.maximum(d - .022, np.abs(t - b) - w) for b, w in ((.44, .012), (.60, .009), (.64, .005), (.80, .008), (.97, .05))], 0); vine = np.abs(np.sin(t * 46) * .035 - (p[:, 1] - np.interp(t, np.linspace(0, 1, len(c)), c[:, 1])) * .8); gm = np.full(len(p), 9.)
    for b in (.52, .72): i = int(b * (len(c) - 1)); gm = np.minimum(gm, ellipsoid(p, c[i] + np.array([-.070, .02, .0]) * (1.05 if b < .6 else .86), (.026, .034, .034)))
    return [Shape(d, lambda k: lerp(SKIN * 1.1, ramp(np.clip(.30 + .5 * t[k] + .045 * g[k] + .2 * bumps(p[k], 9), 0, 1), IVORY * [.66, .54, .42], IVORY * .92, IVORY), step(.045, .085, t[k])), lambda k: np.clip(.10 - .16 * g[k], 0, .3), (0, .34)), Shape(np.minimum(new, col), lambda k: gold(p[k], .028), lambda k: np.maximum(dents(p[k], .028) * .35, (1 - step(.003, .008, vine[k])) * .8), MG), Shape(gm, lambda k: stone(p[k], .5), None, (0, .16))]
HY = [2.00, 2.12, 2.24, 2.36, 2.47, 2.56, 2.66, 2.74]; HR_ = [.345, .345, .312, .240, .150, .085, .046, .034]
def helmet(p):
    x, y, z = p.T; zz = z - .84; r = np.hypot(x * 1.04, zz * .98); a = np.arctan2(x, zz); R = np.interp(y, HY, HR_); fl = np.abs(((a / (2 * np.pi) * 10 + .5) % 1) - .5) * 2; s = (r - R) * .82 - .016 * np.sqrt(np.clip(1 - (1 - fl)**2, 0, 1)) * step(2.17, 2.24, y) * step(2.58, 2.44, y); lo = 2.02 + .115 * step(.05, .22, zz); d = np.maximum(np.where(y < 2.40, np.abs(s) - .020, s - .02), np.maximum(lo - y, y - 2.74)); band = np.maximum(np.abs((r - R) * .9) - .034, np.abs(y - lo - .055) - .050); lip = np.hypot((r - R) * .9 - .012, y - lo) - .024; lip = np.minimum(lip, np.hypot((r - R) * .9 - .014, y - lo - .108) - .017); rib = np.maximum(np.abs(((a / (2 * np.pi) * 10) % 1) - .5) * 2 * np.pi / 10 * r - .015, np.maximum(np.abs(s) - .032, np.maximum(2.17 - y, y - 2.64))); fin = np.minimum(np.linalg.norm(p - [0, 2.70, .84], axis=1) - .066, np.linalg.norm(p - [0, 2.82, .84], axis=1) - .040); fin = np.minimum(fin, np.maximum(np.hypot(x, zz) - .024, np.abs(y - 2.77) - .06)); fin = np.minimum(fin, np.hypot(np.hypot(x, zz) - .070, y - 2.62) - .020); n = 12; t = ((a / (2 * np.pi) * n) % 1 - .5) / n * 2 * np.pi; gm = np.sqrt((r * np.sin(t))**2 + (y - lo - .055)**2 + ((r - R) * .9 - .032)**2) - .026; b = ((a / (2 * np.pi) * 10) % 1 - .5) / 10 * 2 * np.pi * r; bt = np.abs(G.buta(((a / (2 * np.pi) * 10 + .5) % 1 - .5) / 10 * 2 * np.pi * r + .012, y - 2.255, .085))
    return [Shape(d, lambda k: copper(p[k], .036), lambda k: np.maximum(dents(p[k], .036) * .35, 1 - step(.003, .008, bt[k])), MC), Shape(np.minimum(np.minimum(band, lip), np.minimum(rib, fin)), lambda k: gold(p[k]), lambda k: dents(p[k], .03) * .3, MG), Shape(gm, lambda k: stone(p[k], .4), None, (0, .16))]
def crest():
    """Horsehair from the point of the helmet, falling back and to the sides."""
    from scipy.spatial import cKDTree
    g = np.random.default_rng(9); a = g.uniform(-2.3, 2.3, 150); n = len(a); u = np.stack([np.sin(a), 0 * a, -np.cos(a)], 1); L = g.uniform(.70, 1.12, n); K = Locks(np.array([0, 2.635, .84]) + u * .045, u, L, g.uniform(.020, .030, n), 0, None, 9); t = K.T[None, :, None]; w = np.cross(u, [0, 1., 0])[:, None] * g.normal(0, .07, (n, 1, 1)) * t**2
    K.C = np.array([0, 2.635, .84]) + u[:, None] * (.045 + .46 * L[:, None, None] * np.sin(t * 1.25)) + np.array([0, 1., 0]) * (.62 * t - (1.02 * L[:, None, None]) * t**2) + w; K.tree = cKDTree(K.C.reshape(-1, 3)); K.way = unit(u + [0, -.6, 0]); return forge('crest', lambda p: [K.shape(p, MADDER * .40, MADDER * 1.05, MADDER * 1.6)], (-.70, 1.9, .10), (.70, 2.95, 1.45), .0095, 9000, 'head', detail=.8)
def clasps(p):
    """Two gold discs that hold the cloak, a chain between them."""
    m = fold(p); c, w = onto(lambda q: torso(fold(q)) - .075, [[.36, 2.00, .42]]); c, w = c[0], w[0]; q = frame(c, w)[0](m); r = np.hypot(q[:, 0], q[:, 1]); a = np.arctan2(q[:, 1], q[:, 0]); d = np.maximum(r - .092 - .006 * np.cos(a * 10), np.abs(q[:, 2]) - .024); d = np.minimum(d, np.hypot(r - .066, q[:, 2] - .024) - .012); gem = ellipsoid(q, (0, 0, .024), (.040, .040, .026)); x = np.clip(p[:, 0], -.32, .32); n = 17; u = (x + .32) / .64 * n; i = np.floor(np.clip(u, 0, n - .001)); xc = -.32 + (i + .5) / n * .64; at = np.stack([xc, 2.0 - .16 * (1 - (xc / .36)**2), np.full(len(p), 0.)], 1); zc = np.interp(np.abs(xc), CZ[0], CZ[1]); at[:, 2] = zc; k = p - at; odd = i % 2 == 0; ln = np.where(odd, np.hypot(np.hypot(k[:, 0] / 1.5, k[:, 1]) - .017, k[:, 2]), np.hypot(np.hypot(k[:, 0] / 1.5, k[:, 2]) - .017, k[:, 1])) - .008; return [Shape(np.minimum(d, ln * .8), lambda k: gold(p[k]), None, MG), Shape(gem, lambda k: stone(p[k], .4), None, (0, .16))]
_cx = np.linspace(0, .36, 13); CZ = (_cx, onto(lambda q: torso(fold(q)) - .095, np.c_[_cx, 2.0 - .16 * (1 - (_cx / .36)**2), np.full(13, .6)])[0][:, 2])

BONES = Bones(dict(neck=(None, (0, 2.20, .05), .40), head=('neck', (0, 2.36, .22), .45), jaw=('head', tuple(np.array([0, 1.66, 1.12]) + UPH), -.65), leg_fl=(None, tuple(SH), .45), leg_fr=(None, tuple(SH * [-1, 1, 1]), .5), leg_bl=(None, LEG[0], .3), leg_br=(None, tuple(np.array(LEG[0]) * [-1, 1, 1]), .3), tail=(None, (0, 2.02, -.42), .16)))
def parts():
    T = [('leg_fl', AL), ('leg_fr', AR)]; low = lambda q: ~((q[:, 1] > 1.0) & (np.abs(q[:, 0]) < .60)); H = [G.forge('head', G.head, (-.72, 1.2, .4), (.72, 2.4, 1.45), .0086, 13000, 'head', detail=1.2, wear=(0, .10)), G.tuft(False), G.forge('tusk_l', G.tusk(G.TL, (.098, .094, .088, .078, .066, .054, .046), ((.13, .022), (.46, .013), (.50, .006)), .93), (0, .7, 1.), (.8, 1.7, 2.7), .0082, 6000, 'head', detail=1.1, wear=(0, .15)), G.forge('plate', G.plate, (-.3, 1.45, .8), (.3, 2.35, 1.5), .0066, 5000, 'head', detail=1.3, wear=(.35, .35)), forge('tusk_r', cast, (-.8, .7, 1.), (0, 1.7, 2.7), .0076, 7000, 'head', detail=1.2, wear=(.2, .2)), forge('helmet', helmet, (-.45, 1.95, .4), (.45, 2.95, 1.35), .0076, 11000, 'head', detail=1.3, wear=(.3, .3)), crest()]
    P = [forge('hide', body, (-1.35, 0, -.6), (1.35, 2.5, .75), .0125, 11000, bend, detail=.6, wear=(0, 0)), coat('mantle', lambda q: torso(fold(q)) - .04, lambda q: (q[:, 1] > 1.93) & (q[:, 2] < .40) & ~((np.abs(q[:, 0]) < .20) & (q[:, 2] > .2)), lambda q, w: np.stack([1.0 * np.sign(q[:, 0]) * np.minimum(np.abs(q[:, 0]) * 3, 1), -.75 + 0 * q[:, 0], .6 * w[:, 2]], 1) + w * .35, lambda v: .30, (.034, .050), 5000, 21, ((-.75, 1.7, -.6), (.75, 2.5, .6)), 15000, 'body', gap=.056),
        coat('sleeves', lambda q: arms(q), lambda q: (q[:, 1] < 1.86) & (q[:, 1] > 1.40) & (q[:, 2] < .22), lambda q, w: np.stack([.2 * np.sign(q[:, 0]), -1 + 0 * q[:, 0], 0 * q[:, 0]], 1) + w * .1, lambda v: .20, (.028, .040), 4000, 22, ((-1.3, 1.2, -.3), (1.3, 2., .5)), 9000, lambda p: dict(leg_fl=(p[:, 0] > 0) * 1., leg_fr=(p[:, 0] < 0) * 1.), gap=.046),
        coat('shanks', lambda q: leg(fold(q)), lambda q: (q[:, 1] < .74) & (q[:, 1] > .50), lambda q, w: np.tile([0, -1., 0], (len(q), 1)) + w * .12, lambda v: .17, (.026, .036), 2600, 23, ((-.8, .3, -.4), (.8, .9, .5)), 6000, lambda p: dict(leg_bl=(p[:, 0] > 0) * 1., leg_br=(p[:, 0] < 0) * 1.), gap=.046),
        forge('coat', coatling, (-.78, .98, -.60), (.78, 2.1, .66), .0082, 14000, 'body', detail=1.4, wear=(.2, .3)), forge('skirt', skirt, (-.92, .5, -.60), (.92, 1.15, .66), .0082, 14000, lambda p: (lambda t: dict(leg_bl=t * (p[:, 0] > 0), leg_br=t * (p[:, 0] < 0)))(.8 * step(1.05, .72, p[:, 1]) * step(.02, .12, np.abs(p[:, 0]))), detail=1.3, wear=(.2, .3)), forge('sash', sash, (-.72, .5, -.6), (.72, 1.25, .75), .0078, 8000, 'body', detail=1.1, wear=(.1, .2)),
        forge('cloak', cloak, (-1.05, .12, -1.12), (1.05, 2.16, .35), .0105, 15000, sway, detail=1.5, wear=(0, .1)), hem(), forge('pauldron_l', pauldron, (.38, 1.62, -.5), (1.28, 2.6, .5), .0082, 7500, lambda p: dict(leg_fl=np.full(len(p), .55)), detail=1.2, wear=(.35, .35)), forge('greaves', greaves, (-.78, .16, -.35), (.78, .72, .42), .0082, 8000, lambda p: dict(leg_bl=(p[:, 0] > 0) * 1., leg_br=(p[:, 0] < 0) * 1.), detail=1.1, wear=(.3, .3)),
        hand('fist_r', HR, AX, AR, 'leg_fr'), hand('fist_l', HL, SM[:, 0], AL, 'leg_fl'), forge('mace', mace, (-1.42, .18, .28), (-.62, 2.95, 1.10), .0078, 12000, 'leg_fr', detail=1.2, wear=(.35, .35)), knot(), forge('shield', shield, (.40, .82, .45), (1.68, 2.08, 1.20), .0082, 12000, 'leg_fl', detail=1.4, wear=(.25, .35)), forge('nose', nose, (-.45, 1.0, .5), (.4, 2.7, 1.65), .0088, 8000, 'jaw', detail=1.1, wear=(0, .10)), forge('clasps', clasps, (-.5, 1.75, .2), (.5, 2.15, .65), .0070, 4000, 'body', detail=1.1, wear=(.3, .3))]
    q = next(k for k in P if k.name == 'pauldron_l'); P.append(mirrored(q, 'pauldron_r', lambda p: dict(leg_fr=np.full(len(p), .55)))); fitted(H); return P + [carry(h, HEAD, 'head') for h in H]
if __name__ == '__main__': run(parts, BONES, (), 2.8, faces=150000)
