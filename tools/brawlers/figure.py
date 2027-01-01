"""
What the people of tools/brawlers have in common: a skeleton, a head with its own measures and its own skin, hair lock by
lock, hands, and the tools their clothes are cut with. Nothing here decides how anyone looks: every measure, colour, fold
and seam is given by the person's own file, so that no two of them share a face, a build or a coat.
"""
from person import *
from cloth import sew
from functools import cache
from scipy.spatial import cKDTree

WHITE, GREY = np.array([246, 242, 238.]), np.array([186, 188, 202.])
A = lambda *c: np.array(c, float)
def paint(n, *layers):
    """Colours laid over each other: the first everywhere, then (where, colour)."""
    c = np.tile(np.asarray(layers[0], float), (n, 1)) if np.ndim(layers[0]) == 1 else np.array(layers[0], float)
    for w, col in layers[1:]: w = np.broadcast_to(np.asarray(w, float), (n,)); c = c * (1 - w[:, None]) + np.asarray(col, float) * w[:, None]
    return c
def line(d, w=.0012): return 1 - step(w, w * 2.4, np.abs(d))
def glow(q, c, r, k=2): return np.exp(-(((q - np.asarray(c, float)) / np.asarray(r, float))**2).sum(1)**(k / 2))
def meet(a, b, k=.006): return -melt(-a, -b, k)   # where both are, the edge rounded
def bell(v, m, w): return np.exp(-((v - m) / w)**2)
def slash(x, y, c, h, w, lean=.42): return np.maximum(np.abs(y - c) - h, np.abs(x - lean * (y - c)) - w * (1 - .55 * (y - c) / h))
def ang(a): return np.angle(np.exp(1j * a))
def round_(p, C, t, side):
    """The angle round a limb, 0 towards `side`, and how far out."""
    i = np.clip((t * (len(C) - 1)).astype(int), 0, len(C) - 2); T = unit(C[i + 1] - C[i]); w = p - C[i]; w = w - (w * T).sum(1, keepdims=True) * T; side = np.asarray(side, float); u = unit(side - (T @ side)[:, None] * T); return np.arctan2((w * np.cross(T, u)).sum(1), (w * u).sum(1)), np.linalg.norm(w, axis=1)
def ring(az, *pts):
    """Points round the head, az degrees from its front to its left: (how far out, how high)."""
    a = np.radians(az); return [(r * np.sin(a), y, r * np.cos(a) * 1.04 - .10) for r, y in pts]
def lock(bone, wide, pts, tip=0., prof=None, rows=13, sides=12, deep=1., tint=0, on=(0., 1.)): return dict(on=on, bone=bone, wide=wide, pts=[tuple(map(float, a)) for a in pts], tip=tip, prof=prof or (.55, .92, 1., .90, .62, .03), rows=rows, sides=sides, deep=deep, tint=tint)
NAMES = ('thumb', 'index', 'middle', 'ring', 'little')
NAILS = []
for n_, b_ in zip(NAMES, ((.75, .0, .66),) + ((0, 0, 1.),) * 4): L_ = LINES[n_]; a_ = unit(L_[3] - L_[2]); z_ = np.array(b_); z_ = unit(z_ - (z_ @ a_) * a_); NAILS.append((L_[2], np.linalg.norm(L_[3] - L_[2]), a_, np.cross(a_, z_), z_, dict(thumb=.0105, index=.0078, middle=.0081, ring=.0077, little=.0068)[n_]))


class Person:
    """Everything a person is, as numbers. The right hand (towards -x) is the one that throws."""
    who = ''; S = .162; HC = (0, 1.562, .012); F = None; eyes = None; mouth = None; iris = {}
    SKIN, RED, DEEP, PALE, LIP, DOT, NAIL = A(255, 194, 153), A(246, 128, 104), A(214, 132, 104), A(255, 226, 200), A(226, 118, 102), A(208, 124, 92), A(255, 220, 204)
    rosy = 1.; lips = (.34, .115, .030); freckles = (0, .20, .045); crease = (.34, .085, .070)   # lips: how strong, half as wide, half as high
    shoulder = (.140, 1.318, -.016); arm = (.245, .222); armway = ((.70, -.71, -.04), (.64, -.74, .20)); hip = (.074, .880, 0.); knee = (.092, .485, .012); ankle = (.104, .105, -.014); hand = 1.06; neck = (.060, .0485, .0490); collar = -.024
    brow = [(.082, .052), (.096, .112), (.300, .196), (.520, .176), (.310, .140)]; browcol = A(40, 34, 50); BASE, SHEEN = A(52, 46, 70), A(90, 76, 128); ramp = (); hairline = (.50, 1.15, .42); widow = .03; bald = None; roots = .075; scalpcol = None; flow = 1.
    more = {}; loose = {}   # bones of its own: (parent, where); what hangs: (from which bone, where its end lies, how stiff, how much the air moves it, dict(hang=, leg=, follow=, side=))
    def __init__(s, **k):
        for a, b in k.items(): setattr(s, a, b)
        s.HC = np.array(s.HC, float); m = lambda v, g: np.array([g * v[0], v[1], v[2]], float); side = (1, -1)
        s.SH = {g: m(s.shoulder, g) for g in side}; s.EL = {g: s.SH[g] + s.arm[0] * unit(m(s.armway[0], g)) for g in side}; s.WR = {g: s.EL[g] + s.arm[1] * unit(m(s.armway[1], g)) for g in side}; s.HP, s.KN, s.AN = ({g: m(v, g) for g in side} for v in (s.hip, s.knee, s.ankle)); s.HM = {}
        for g in side: f = unit(s.WR[g] - s.EL[g]); z = np.array([g * .7, .7, .0]); z = unit(z - (z @ f) * f); x = np.cross(f, z); s.HM[g] = np.stack([x * np.sign(x[2]), f, z], 1)
        s.BROW = curve([(*b, 0) for b in s.brow + [s.brow[0]]], 6)[:-1, :2]; sh, hp = s.shoulder[1], s.hip[1]; s.lev = lambda u: hp + u * (sh - hp)   # a height on the trunk: 0 at the hips, 1 at the shoulders
        o = lambda *q: tuple(s.out(q)); B = dict(spine=(None, (0, s.lev(.205), 0), None), chest=('spine', (0, s.lev(.548), 0), None), neck=('chest', (0, sh + .047, s.collar), None), head=('neck', (0, s.HC[1] - .753 * s.S, -.008), None), hairT=('head', o(0, .86, -.05), None), hairF=('head', o(.08, .84, .42), None), hairB=('head', o(0, .50, -.80), None))
        for g, n in ((1, 'L'), (-1, 'R')):
            B |= {'hair' + n: ('head', o(g * .74, .50, .05), None), 'brow' + n: ('head', o(g * .29, .12, .64), None), 'arm' + n: ('chest', tuple(s.SH[g]), None), 'fore' + n: ('arm' + n, tuple(s.EL[g]), None), 'hand' + n: ('fore' + n, tuple(s.WR[g]), None), 'leg' + n: (None, tuple(s.HP[g]), None), 'shin' + n: ('leg' + n, tuple(s.KN[g]), None), 'foot' + n: ('shin' + n, tuple(s.AN[g]), None)}
            for f in NAMES: L = LINES[f]; B |= {f + '1' + n: ('hand' + n, tuple(s.at_hand(g, L[0])), None), f + '2' + n: (f + '1' + n, tuple(s.at_hand(g, L[1])), None)}
        s.bones = Bones(B | {n: (up, tuple(map(float, at)), None) for n, (up, at) in s.more.items()}); s.sewn = {}
    def loc(s, p): return (p - s.HC) / s.S
    def out(s, q): return s.HC + np.asarray(q, float) * s.S
    def at_hand(s, g, q): return s.WR[g] + s.hand * (np.asarray(q, float) @ s.HM[g].T)

    # ---- the head
    def flesh(s, n, p):
        """Skin is never one colour."""
        return np.tile(s.SKIN, (n, 1)) * (1 + .014 * speck(p, 30, 3) + .010 * speck(p, 90, 5))[:, None]
    def below(s, q):
        """How far under the hairline a place is (it comes down to a point in the middle, by `widow`, and draws back at the temples)."""
        a, b, c = s.hairline; m = np.abs(q[:, 0]); return a - s.widow * (np.exp(-(m / .15)**2) - .45 * np.exp(-((m - .40) / .14)**2)) - b * np.clip(-q[:, 2] + c, 0, 1.0) - q[:, 1]
    def combing(s, q, k): an = np.arctan2(q[:, 0], q[:, 2] + .25); return speck(np.c_[an * 46, (q[:, 1] - q[:, 2]) * 2.2, an * 0], 1, k), speck(np.c_[an * 120, (q[:, 1] - q[:, 2]) * 4, an * 0 + 3], 1, k + 1)
    def marks(s, q, t, front): """What only this face has: t(colour, how much) lays a colour on it."""
    def skin(s, q):
        x, y, z = q.T; m = np.abs(x); f = fold(q); front = step(.05, .25, z); ny, nz = s.F.nose; c = [s.flesh(len(q), q * s.S)]; w0, lw, lh = s.lips; my = s.mouth.at[1]; R, D, r_ = s.RED, s.DEEP, s.rosy; nw = (s.F.wings or (0, .030))[1]
        def t(col, k): c[0] = lerp(c[0], col, np.clip(k, 0, 1))
        t(R, .34 * r_ * glow(f, (.43, -.40, .46), (.17, .085, .3))); t(R, .26 * r_ * glow(q, (0, ny + .01, nz), (.075, .055, .12))); t(R, .14 * r_ * glow(q, (0, -.80, .5), (.16, .07, .3))); t(R, .30 * step(.66, .74, m) * (np.abs(y + .18) < .26) * (z < .15)); t(D, .30 * glow(f, (.60, .10, .30), (.16, .30, .30))); t(D, .26 * glow(f, (.50, -.58, .32), (.16, .10, .3))); t(D, .40 * glow(f, (.085, ny + .20, .62), (.030, .16, .1))); t(D, .34 * glow(q, (0, my - .100, .55), (.085, .022, .2)))
        t(D * .92, .30 * glow(f, (.30, .035, .55), (.19, .045, .3)))
        # the nose: light down its ridge, its shaded side and underside, two nostrils
        t(s.PALE, .55 * glow(q, (-.012, ny + .17, nz - .03), (.022, .15, .1))); t(lerp(s.PALE, (255, 255, 255), .3), .75 * glow(q, (-.018, ny + .030, nz), (.022, .026, .06))); e = nw - .030; side = poly(x, y - ny, [(.016, .17), (.052 + e * .5, .045), (.070 + e, -.022), (.022 + e, -.030), (.020, .06)]); t(lerp(R, D, .6) * .98, .62 * inside(side, .018) * front); under = poly(x, y - ny, [(-.055 - e, -.030), (.055 + e, -.030), (.030 + e, -.060), (-.030 - e, -.060)]); t(D * .93, .60 * inside(under, .010) * front)
        t(s.LIP * .58, .75 * np.maximum(glow(q, (.030 + e * .7, ny - .040, nz - .05), (.016, .0075, .08)), glow(q, (-.030 - e * .7, ny - .040, nz - .05), (.014, .0070, .08))))
        # the lips: the upper one a shade deeper, a light on the lower one
        up = poly(x, y - my, [(-lw, .004), (-lw * .45, lh * .62), (-lw * .12, lh * .95), (0, lh * .78), (lw * .12, lh * .95), (lw * .45, lh * .62), (lw, .004), (0, -.016)]); low = poly(x, y - my, [(-lw * .92, -.004), (0, -.014), (lw * .92, -.004), (lw * .55, -lh * 1.05), (0, -lh * 1.36), (-lw * .55, -lh * 1.05)])
        t(s.LIP * .94, w0 * .9 * inside(up, .012) * front); t(s.LIP, w0 * inside(low, .014) * front); t(s.PALE, w0 * .9 * glow(q, (-.018, my - lh * .72, .56), (lw * .40, lh * .26, .3)))
        n, spread, size = s.freckles; r = np.random.default_rng(11 + len(s.who))
        for _ in range(n):
            a, b, w = r.normal(0, spread), ny + .115 + r.normal(0, size), r.uniform(.0045, .0092)
            if .05 < abs(a) < .50: t(s.DOT, r.uniform(.28, .62) * (1 - step(w * .6, w * 1.3, np.hypot(x - a, y - b + .25 * abs(a)))) * front)
        if s.roots:   # the hair does not begin at one line: single hairs in front of it
            v = s.below(q); g1, g2 = s.combing(q, 4); col = s.BASE * .62 if s.scalpcol is None else s.scalpcol; t(col, np.clip(1.25 - np.clip(v, 0, 9) / (s.roots * (.62 + .9 * g1 + .5 * g2).clip(.12)), 0, 1) * (.86 + .14 * g2) * (1 if s.bald is None else step(-.10, -.05, s.bald(q))))
        s.marks(q, t, front); return c[0]
    def cast(s, p, what, reach): return 1 - step(-.0008, .0034, np.min([what(p + unit(np.array([-.20, .86, .50])) * r) for r in reach], 0))
    def head(s, p):
        q = s.loc(p); sh, hc, S = s.shoulder[1], s.HC[1], s.S; d = s.F.skin(q); ear = s.F.ears(q); neck = limb(p, [(0, sh - .028, s.collar - .006), (0, (sh + hc) / 2 - .060, s.collar + .002), (0, hc - .092, -.006)], s.neck, 5)[0]; cy = sh + .054; pit = s.collar
        def face(k): return np.c_[np.full(len(k), .35), 1 - s.cast(p[k], lambda z: s.HA.at(s.loc(z))[0] * S + .0016, np.linspace(.006, .050, 12)) * (q[k, 2] > .1)]
        def throat(k): return np.c_[np.full(len(k), .35), 1 - s.cast(p[k], lambda z: s.F.skin(s.loc(z)) * S + .003, np.linspace(.015, .085, 8))]
        def bare(k):
            m = fold(p[k]); cord = limb(m, [(s.neck[1] + .010, hc - .087, -.030), (.040, cy + .033, .006), (.014, cy - .027, .020)], (.004, .004, .003), 5)[0]; c = s.flesh(len(k), p[k]); c = lerp(c, s.DEEP, .55 * np.exp(-np.clip(cord, 0, 1) / .006) * (p[k, 2] > -.01)); return lerp(c, s.DEEP, .35 * np.exp(-(np.hypot(p[k, 0], (p[k, 1] - cy) * .8) / .016)**2))
        def ear_(k): u = fold(q[k]) - [.70, -.17, -.10]; c = lerp(s.flesh(len(k), p[k]), s.RED, .12); return lerp(c, s.DEEP * .96, .5 * step(-.006, -.026, -np.abs(np.hypot(u[:, 1] / .135, (u[:, 2] + .02) / .070) - 1) * .07 - .018) * (np.abs(u[:, 1]) < .15))
        return [Shape(d * S, lambda k: s.skin(q[k]), None, face), Shape(ear * S, ear_, None, lambda k: np.c_[np.full(len(k), .35), 1 - .3 * step(-.030, -.020, -np.abs(s.F.ears(q[k])) - .012)]), Shape(neck, bare, None, throat)]
    def even(s, p, n):
        """The face is lit as one smooth shape."""
        q = s.loc(p); e = unit(np.c_[q[:, 0] * .95, (q[:, 1] + .12) * .62, q[:, 2] + .15]); own = np.maximum(glow(q, (0, s.F.nose[0] + .05, s.F.nose[1]), (.11, .16, .2)), .6 * glow(q, (0, s.mouth.at[1] - .035, .55), (.18, .10, .2))); k = (step(.05, .35, q[:, 2]) * step(-.94, -.80, q[:, 1]) * (1 - .55 * own))[:, None]; return unit(n * (1 - k) + e * k)
    def face_ink(s, p):
        q = s.loc(p); w = (s.F.wings or (0, .03))[1] * 2; nose = np.exp(-(np.linalg.norm((q - [0, s.F.nose[0] + .13, s.F.nose[1] - .06]) * [1.6 - w, .8, 1], axis=1) / .22)**6); lip = np.exp(-(np.linalg.norm(q - [0, s.mouth.at[1] - .055, .52], axis=1) / .22)**4); return 1 - nose - lip * .9
    def brow_(s, side):
        def shapes(p):
            q = s.loc(p); d = s.F.skin(q) * s.S; w = poly(q[:, 0] * side, q[:, 1], s.BROW); h = speck(np.c_[q[:, 0] * side * .9 + q[:, 1] * 1.5, q[:, 0] * side * .1, 0 * d], 85); return [Shape(np.maximum.reduce([np.abs(d - .0026) - .0014, (w + .0045 * h) * s.S, -q[:, 2] * s.S]), lambda k: s.browcol * (1. + .30 * h[k])[:, None])]
        return shapes

    # ---- the hair
    def over(s, pts, high=.05, n=5):
        """A line of hair that would run through the skull, lifted to lie on it."""
        c = curve(pts, n); lift = np.broadcast_to(np.asarray(high, float), (len(c),)) if np.ndim(high) == 0 else np.interp(np.linspace(0, 1, len(c)), np.linspace(0, 1, len(high)), high)
        for _ in range(4):
            d = Turned.__call__(s.F, c); g = np.stack([Turned.__call__(s.F, c + o) - Turned.__call__(s.F, c - o) for o in np.eye(3) * .01], 1); c = c + unit(g) * np.maximum(lift - d, 0)[:, None]
        for _ in range(2): c[1:-1] = (c[:-2] + 2 * c[1:-1] + c[2:]) / 4
        return c
    def hair(s, locks, strays=20, seed=4, middle=(0, .05, -.12), deep=.42):
        """locks: lock(...) each; strays: how many single strands have come loose from them."""
        r = np.random.default_rng(seed); L = list(locks); C = np.asarray(middle, float); pool = [l for l in L if l['wide'] > .06]
        for i in r.permutation(len(pool))[:strays]:
            l = pool[i]; w = l['wide']; c = curve(l['pts'], 6); d = unit(c[-1] - c[-5]); g = unit(np.cross(d, c[-1] - C)); a = r.uniform(.35, .55); k = r.choice((-1, 1)); at = lambda t: np.array([np.interp(t, np.linspace(0, 1, len(c)), c[:, j]) for j in range(3)]); up = unit(at(.7) - C); e = r.uniform(.05, .16)
            L.append(lock(l['bone'], r.uniform(.026, .046), [at(a) + up * .02 + g * k * w * .35, at((a + .9) / 2) + up * .05 + g * k * w * .75, at(.9) + up * .05 + g * k * (w * .8 + e * .4), c[-1] + d * e * .6 + g * k * e + up * .04], l['tip'], (.25, .8, 1., .85, .5, .05), sides=8, tint=l['tint'], on=(l['on'][0] + a * (l['on'][1] - l['on'][0]), l['on'][1])))
        s.LO = L; s.HA = Hair([l['pts'] for l in L], [l['wide'] for l in L], middle, [deep * l['deep'] for l in L], profs=[l['prof'] for l in L]); s.WIDE = np.array([l['wide'] for l in L]); s.TIP = np.array([l['tip'] for l in L]); s.TINT = np.array([l['tint'] for l in L])
    tints = None   # colours of single locks: [(base, sheen), ...]
    def locks(s, p):
        q = s.loc(p); d, t, a, i, h = s.HA.at(q); S = s.S; fl = s.flow
        def grain(k, fine, k2=0): w = s.WIDE[i[k]] * S; return speck(np.c_[(a[k] + .10 * np.sin(t[k] * 5 + i[k])) * w * fine, t[k] * 1.5 * fl + i[k] * 7.3, i[k] * 3.1], 1, k2)   # strands: thin across the lock, long along it
        def col(k):
            r = rnd(i[k], 1); T, tip = t[k], s.TIP[i[k]]; g1, g2, g3 = grain(k, 190), grain(k, 480, 1), grain(k, 1150, 2); base, sheen = (np.asarray(c, float) for c in zip(*([(s.BASE, s.SHEEN)] + list(s.tints or [])))); w = s.TINT[i[k]].astype(int); c = base[w] * 1.06; c = lerp(c, sheen[w], np.clip(.18 + .55 * g1 + .35 * g2, 0, 1) * .55)
            u = T + .085 * g1 + .075 * g2 + .045 * g3; e = 1 - .50 * tip + .10 * r; on = tip > .05
            for a0, a1, col_, much in s.ramp: c = lerp(c, col_, step(e + a0, e + a1, u) * on * much)
            return np.clip(c * (1 + .13 * g2 + .11 * g3)[:, None] * (.80 + .20 * step(.0, .35, T))[:, None] * (1 + .10 * (r - .5))[:, None], 0, 255)
        def strands_(k): w = .11 + .10 * t[k]; return np.maximum((1 - step(w * .4, w, np.abs(grain(k, 150, 4)))) * .55 * step(-.35, .25, grain(k, 60, 5)), (1 - step(.10, .30, np.abs(grain(k, 420, 6)))) * .26) * step(.97, .80, t[k]) * step(.02, .2, t[k])
        def surf(k): return np.c_[np.clip(.70 + .055 * grain(k, 300, 3) + .045 * grain(k, 800, 7), .56, .82), 1 - np.maximum(1 - step(-.70, -.20, h[k]), .8 * (1 - step(.0, .10, t[k])))]
        return [Shape(d * S, col, strands_, surf)]
    def hair_w(s, p):
        """A lock hangs from one bone, or from a row of them one after the other. (on: a loose end that leaves another lock hangs as that stretch of it does.)"""
        _, t, _, i, _ = s.HA.at(s.loc(p)); on_ = np.array([l['on'] for l in s.LO])[i]; t = on_[:, 0] + t * (on_[:, 1] - on_[:, 0]); o = {}; left = np.ones(len(p)); B = [l['bone'] if isinstance(l['bone'], tuple) else (l['bone'],) for l in s.LO]; deep = max(map(len, B)); k = .85 * step(.30, 1.05, t); n_ = np.array([len(b) for b in B])[i]
        share = np.where(n_ == 1, k, .92 * step(.10, .45, t)); o['head'] = 1 - share
        for c in range(deep):
            on = n_ > c; nx = np.where(n_ > c + 1, step((c + 1) / np.maximum(n_, 1) - .10, (c + 1) / np.maximum(n_, 1) + .22, t), 0.) * share; here = (share - nx) * on
            for name in {b[c] for b in B if len(b) > c}: m = np.array([len(b) > c and b[c] == name for b in B])[i]; o[name] = o.get(name, 0) + here * m
            share = nx
        return o
    def scalp(s, p):
        q = s.loc(p); cap = Turned.__call__(s.F, q * [.965, .97, .955] + [0, -.005, -.012]); cap = np.maximum(cap, np.maximum(s.below(q), -.72 - q[:, 1])); col = np.asarray(s.BASE * .62 if s.scalpcol is None else s.scalpcol, float)
        if s.bald is not None: cap = np.maximum(cap, -s.bald(q) - .06)
        def combed(k): g1, g2 = s.combing(q[k], 4); return np.tile(col, (len(k), 1)) * (1 + .26 * g1 + .20 * g2)[:, None]
        return [Shape(cap * s.S, combed, None, (.7, .0))]

    # ---- what moves with which bone
    def trunk_w(s, p): u = (p[:, 1] - s.hip[1]) / (s.shoulder[1] - s.hip[1]); c = step(.342, .685, u); return dict(chest=c, spine=step(.046, .274, u) * (1 - c))
    def arm_w(s, g):
        n = 'L' if g > 0 else 'R'; a, b = unit(s.EL[g] - s.SH[g]), unit(s.WR[g] - s.EL[g])
        def w(p): u = step(-.035, .070, (p - s.SH[g]) @ a); f = step(-.050, .050, (p - s.EL[g]) @ unit(a + b)); return {'chest': 1 - u, 'arm' + n: u * (1 - f), 'fore' + n: u * f}
        return w
    def top_w(s, p, much=.62):
        """A garment of the trunk: at the shoulders it goes a little with the arms."""
        o = s.trunk_w(p); x = p[:, 0]; y = p[:, 1]; X = s.shoulder[0]; k = step(X - .035, X + .035, np.abs(x)) * step(s.lev(.66), s.lev(.89), y) * much; r = x > 0; return {'chest': o['chest'] * (1 - k), 'spine': o['spine'] * (1 - k), 'armL': k * r, 'armR': k * ~r}
    def hand_w(s, g, over=0.):
        """over: how thick a glove is, so that its fingers bend with the ones inside."""
        n = 'L' if g > 0 else 'R'
        def w(p):
            q = (p - s.WR[g]) @ s.HM[g] / s.hand; pal, d, who, t = fingers(q); wr = step(-.024, .010, q[:, 1]); o = {'hand' + n: wr, 'fore' + n: 1 - wr}
            for i, f in enumerate(NAMES):
                m = (who == i) * (1 - step(-.002 + over * 1.2, .010 + over * 1.2, d)); L = LINES[f]; a = unit(L[1] - L[0]); u = (q - L[0]) @ a; k1 = step(-.007, .007, u) * m; j = (q - L[1]) @ unit(unit(L[1] - L[0]) + unit(L[2] - L[1])); k2 = step(-.006, .006, j) * k1; o[f + '1' + n] = k1 - k2; o[f + '2' + n] = k2; o['hand' + n] = o['hand' + n] - k1
            return o
        return w
    def leg_w(s, p):
        y = p[:, 1]; hy, ky = s.hip[1], s.knee[1]; u = step(hy + .045, hy - .105, y); k = step(.050, -.050, y - ky); r = step(-.030, .030, p[:, 0]); o = {}
        for n, z in (('L', r), ('R', 1 - r)): o['leg' + n] = u * z * (1 - k); o['shin' + n] = u * z * k
        return o
    def boot_w(s, g, at=.050, soft=.030): n = 'L' if g > 0 else 'R'; return lambda p: (lambda k: {'foot' + n: 1 - k, 'shin' + n: k})(step(at - soft, at + soft, p[:, 1] - s.ankle[1]))

    # ---- hands
    def hand_(s, g, glove=None, polish=None, dress=None):
        """A bare hand; glove: dict(fingers: how far up the fingers it goes (1: all), col, trim, what); dress(q, pal, d, who, t) -> more Shapes."""
        H = s.hand
        def shapes(p):
            q = (p - s.WR[g]) @ s.HM[g] / H; pal, d, who, t = fingers(q); wrist = limb(q, [(0, -.045, -.002), (0, .010, -.002)], (.0240, .0235), 3)[0]; bare = melt(melt(pal, d, .0055), wrist, .010); x, y, z = q.T; near = d < pal + .004; more = dress(q, pal, d, who, t) if dress else []
            if glove: far = glove.get('fingers', .33); full = far >= 1; th = glove.get('thick', .0036); cuff = glove.get('cuff', -.012); over = np.maximum.reduce([bare - th, np.where(near, t - np.where(who == 0, min(1.5, far + .17), far), -1) * .07 if not full else 0 * y - 9, cuff - y])
            if PLAIN[0]: return ([] if glove and full and cuff < -.044 else [Shape(bare * H, s.SKIN)]) + ([Shape(over * H, s.SKIN)] if glove else []) + more
            D = np.stack([limb(q, LINES[n], (r * 1.06, r * .98, r * .96, r * .74), 5)[0] for n, r in (('thumb', .0125),) + tuple((f[0], f[4]) for f in FINGERS)], 1); D = np.sort(D, 1); seam = near * (1 - step(.0006, .0030, D[:, 1] - D[:, 0])) * (t > .06); nail = np.full(len(q), 9.)
            for o, l, a, w, b, r in NAILS: v = q - o; u = v @ a; c = v @ w; h = v @ b; nail = np.minimum(nail, np.where(h > r * .20, np.hypot(np.maximum(np.abs(c) - r * .18, 0), np.maximum(np.abs(u - l * .72) - l * .22, 0)) - r * .50, 9.))
            joint = near * np.maximum(line(t - .46, .010), line(t - .76, .009)); palm = z < -.002
            def col(k):
                c = s.flesh(len(k), p[k]); red = near[k] * (.34 * np.exp(-((t[k] - .46) / .06)**2) + .26 * np.exp(-((t[k] - .76) / .05)**2) + .40 * step(.84, 1., t[k])) + .30 * np.exp(-((y[k] - .088) / .010)**2) * (z[k] > 0) + .20 * palm[k]; c = lerp(c, s.RED, np.clip(red, 0, .5)); c = lerp(c, s.PALE, .35 * palm[k] * (s.SKIN.mean() < 170)); c = lerp(c, s.DEEP, .5 * seam[k]); return lerp(lerp(c, s.DEEP * .9, (1 - step(.0, .0014, nail[k])) * .7), s.NAIL if polish is None else polish, inside(nail[k], .0003))
            o = [] if glove and full and cuff < -.044 else [Shape(bare * H, col, lambda k: np.maximum(joint[k] * np.where(palm[k], .50, .20), seam[k] * .45), lambda k: np.c_[np.where(nail[k] < 0, 1., .35), 1 - .6 * seam[k]])]
            if glove:
                C, T = glove['col'], glove.get('trim'); what = glove.get('what', LEATHER); edge = np.where(who == 0, t - min(1.5, far + .17), t - far); rim = near * (1 - step(.050, .060, np.abs(edge))) * (not full); hem = y < cuff + .007
                def gl(k): c = paint(len(k), C, (rim[k] + hem[k] > 0, T if T is not None else C)); return aged(c, p[k], 1.6)
                def sew_(k): rays = np.minimum.reduce([np.abs(x[k] - a - .1 * (y[k] - .05)) for a in (-.0175, .0, .0175)]); return np.maximum.reduce([line(rays, .0007) * (z[k] > .004) * ~near[k] * (y[k] > .028) * .8, seam[k] * .8, joint[k] * .28, line(y[k] - cuff - .0075, .0006) * .6]) * .9
                o.append(Shape(over * H, gl, sew_, woven(what, kind=1. if what == LEATHER else 0.)))
            return o + more
        return shapes

    # ---- clothes: what is sewn is worked out once, before the painting starts
    def sew(s, name, f): s.sewn[name] = cache(f); return s.sewn[name]
    def bare_arm(s, g, a=.0, b=1., rad=(.046, .043, .036, .0355, .030, .0245), marks=None):
        """The arm as it is, from a to b of its length."""
        C = curve([s.SH[g], (s.SH[g] + s.EL[g]) / 2 + [g * .003, .002, 0], s.EL[g], (s.EL[g] + s.WR[g]) / 2 + [g * .004, .002, .002], s.WR[g] + .010 * s.HM[g][:, 1]], 9)
        def shapes(p):
            d, t = chain(p, C, thick(len(C), *rad)); d = np.maximum(d, np.maximum(a - t, t - b) * (s.arm[0] + s.arm[1])); q = (p - s.EL[g]); pit = q @ s.HM[g][:, 2]
            def col(k): c = s.flesh(len(k), p[k]); c = lerp(c, s.RED, .22 * bell(t[k], .52, .05) * (pit[k] < .0)); c = lerp(c, s.DEEP, .30 * bell(t[k], .52, .03) * (pit[k] > .01)); return marks(c, p[k], t[k]) if marks else c
            return [Shape(d, col, None, SKIN_)]
        return shapes

    # ---- put together
    def body(s, faces=dict()):
        """The parts everyone has: head, brows, hair, scalp."""
        b = lambda *a: tuple(s.out(a)); sh = s.shoulder[1]; hn = s.HC[1] - s.S * .753
        def nape(p): k = step(hn - .09, hn, p[:, 1]); return dict(head=k, neck=(1 - k) * step(sh - .058, sh + .022, p[:, 1]), chest=1 - step(sh - .058, sh + .022, p[:, 1]))
        P = [cel('head', s.head, b(-.95, -1.7, -1.), b(.95, 1.05, 1.), .0048, 8000, nape, even=s.even, ink=s.face_ink, clear=True, detail=1.8)]
        for g, n in ((1, 'L'), (-1, 'R')): x = sorted((g * .05, g * .58)); P.append(cel('brow' + n, s.brow_(g), b(x[0], .0, .35), b(x[1], .30, .85), .0017, 700, 'brow' + n, even=s.even, ink=0, clear=True))
        q = cel('hair', s.locks, b(-1.6, -1.3, -1.8), b(1.7, 1.8, 1.15), .01, 99999, s.hair_w, clear=True, detail=1.3); q.mesh = lambda: s.HA.mesh(s.out, each=lambda i: (s.LO[i]['rows'], s.LO[i]['sides'])); q.whole = True; q.raised = True; q.ink = lambda p: np.where(s.WIDE[s.HA.at(s.loc(p))[3]] < .05, .40, .85); P.append(q)
        P.append(cel('scalp', s.scalp, b(-.9, -.9, -1.), b(.9, 1.1, .9), .0060, 1800, 'head', ink=0, clear=True, detail=.5)); return P
    def hands(s, **k):
        """k: R and L, what hand_ is given for each."""
        return [cel('hand' + n, s.hand_(g, **k.get(n, {})), tuple(s.WR[g] - .20), tuple(s.WR[g] + .20),   .0030, 6500, s.hand_w(g, (k.get(n, {}).get('glove') or {}).get('thick', 0.)), ink=.8, detail=1.1) for g, n in ((1, 'L'), (-1, 'R'))]
    def bake(s, parts, height, faces):
        def all_():
            P = parts()
            for q in P:
                use = [n for n in s.sewn if n == q.name or n in getattr(q, 'uses', ())]
                if use: q.prepare = lambda run, use=use: [s.sewn[n]() for n in use]
            return P
        ix = list(map(float, s.eyes.iris)); bake(all_, s.bones, height, faces, lambda: drawn_face(s.F, s.eyes, s.mouth, s.out, s.iris, s.even), quality=84, fine=(.75, .66), extras=dict(who=s.who, iris=ix, crease=list(s.crease), loose={n: dict(zip(('of', 'end', 'stiff', 'air'), v)) | (v[4] if len(v) > 4 else {}) for n, v in s.loose.items()}))


class Tube:
    """Cloth round a limb (a sleeve, a trouser leg, a scarf's end): cut a little too long, and fallen. at(p) gives the distance to it
    and, where it lay flat, how far along (t), at which angle from `side` (a), how many metres along (L), and how open it lies."""
    def __init__(s, P, name, C, R, under, long=.04, wide=.045, hold=(.045, .965), side=(0, 0, 1.), sign=1, **k):
        s.C = curve(C, 9); s.R = R; s.side = np.asarray(side, float); s.sign = sign; s.len = np.linalg.norm(np.diff(s.C, axis=0), axis=1).sum(); rad = thick(len(s.C), *R); T = unit(np.gradient(s.C, axis=0)); tr = cKDTree(s.C); u = lambda p: chain(p, s.C, rad)[1]; f = lambda v: (lambda p: v(u(p))) if callable(v) else v
        k = dict(stiff=.20, span=2.6) | k; h = hold if callable(hold) else (lambda t: (t < hold[0]) | (t > hold[1])); pad = max(R) + .035
        s.g = P.sew(name, lambda: sew(lambda p: chain(p, s.C, rad)[0], lambda p: chain(p, s.C, thick(len(s.C), *under))[0], s.C.min(0) - pad, s.C.max(0) + pad, axis=lambda p: T[tr.query(p)[1]], long=f(long), wide=f(wide), hold=lambda p: h(u(p)), **k))
    def at(s, p):
        G = s.g(); d = G(p); fl = G.rest(p); _, t = chain(fl, s.C, thick(len(s.C), *s.R)); a, _ = round_(fl, s.C, t, s.side); return d, t, a * s.sign, t * s.len, lambda k: G.open(p[k])
def dim(o, much=.80): return 1 - much * (1 - o)

class Legs:
    """Trousers: a seat and two legs in one piece of cloth."""
    def __init__(s, P, name, seat, rad, under, way=None, foot=.062, long=.03, wide=.030, hold=None, top=None, blend=.030, over=None, **k):
        s.P, s.seat, s.rad = P, seat, rad; way = way or (lambda g: [P.HP[g] + [0, .01, -.004], (P.HP[g] + P.KN[g]) / 2 + [g * .010, 0, .010], P.KN[g] + [0, 0, .002], (P.KN[g] + P.AN[g]) / 2 + [g * .003, 0, -.010], P.AN[g] + [0, foot, 0]]); s.C = {g: curve(way(g), 9) for g in (1, -1)}; s.len = np.linalg.norm(np.diff(s.C[1], axis=0), axis=1).sum(); s.top = top
        both = lambda p, r: np.minimum(*[chain(p, s.C[g], thick(len(s.C[g]), *r))[0] for g in (1, -1)]); lo = np.minimum(s.C[1].min(0), s.C[-1].min(0)) - max(rad) - .04; hi = np.maximum(s.C[1].max(0), s.C[-1].max(0)) + max(rad) + .04; hi[1] = seat.y[-1] + .015
        s.under = over or (lambda p: np.minimum(both(p, under), seat(p) + .010)); s.cut = lambda p: melt(both(p, rad), seat(p), blend); s.g = P.sew(name, lambda: sew(s.cut, s.under, lo, hi, long=long, wide=wide, hold=hold, **(dict(stiff=.30, seed=3) | k)))
    def along(s, q, g): e, u = chain(q, s.C[g], thick(len(s.C[g]), *s.rad)); a, r = round_(q, s.C[g], u, A(g, 0, 0)); return e, u, a * g, r   # the angle: 0 outwards, +90 degrees forwards
    def which(s, q):
        best = np.full(len(q), 9.); who = np.ones(len(q)); a, t, r = np.zeros((3, len(q)))
        for g in (1, -1): e, u, an, rr = s.along(q, g); f = e < best; best = np.where(f, e, best); t = np.where(f, u, t); a = np.where(f, an, a); r = np.where(f, rr, r); who = np.where(f, g, who)
        return who, t, a, r
    def at(s, p):
        G = s.g(); d = G(p); d = np.maximum(d, p[:, 1] - s.top) if s.top else d; fl = G.rest(p); who, t, a, _ = s.which(fl); return d, fl, who, t, a, t * s.len, lambda k: G.open(p[k])
    def w(s, p):
        """What it moves with: below the seat each leg of cloth goes with the leg inside it, however wide it is."""
        P = s.P; y = p[:, 1]; hy, ky = P.hip[1], P.knee[1]; u = step(hy + .045, hy - .105, y); k = step(.050, -.050, y - ky); who = s.which(s.g().rest(p))[0] > 0; c = step(hy - .07, hy - .17, y); r = step(-.030, .030, p[:, 0]) * (1 - c) + who * c; o = {}
        for n, z in (('L', r), ('R', 1 - r)): o['leg' + n] = u * z * (1 - k); o['shin' + n] = u * z * k
        return o


def last(P, g, p, z0=.93, yaw=.16, wide=1.):
    """A foot's own space: x towards its inside... outwards on the left, y up, z to the toes; how far along it is, half its width there, and the outline of the sole."""
    w = (p - [P.AN[g][0], 0, P.AN[g][2]]) / z0; ca, sa = np.cos(yaw * g), np.sin(yaw * g); x, y, z = (w[:, 0] * ca - w[:, 2] * sa) * g, w[:, 1], w[:, 0] * sa + w[:, 2] * ca; c = np.clip((z + .060) / .225, 0, 1)
    wd = np.interp(c, [0, .12, .35, .68, .88, 1], [.030, .038, .037, .0475, .0435, .026]) * wide; mid = np.interp(c, [0, .5, 1], [0, .003, -.007]); return x, y, z, c, mid, np.hypot(np.maximum(np.maximum(-.030 - z, z - .132), 0), np.maximum(np.abs(x - mid) - wd + .030, 0)) - .030
def laces(q, n, x0, y0, dy, front, r=.0026, lift=.0030):
    """Laces crossing n times over the throat of a shoe; front(y): how far forward the throat is there."""
    d = np.full(len(q), 9.)
    for i in range(n):
        for g in (1, -1): a0, a1 = A(-x0 * g, y0 + dy * i), A(x0 * g, y0 + dy * (i + 1)); K = np.array([[u, v, front(v) + lift + .0016 * g * (1 - abs(u) / x0) - 11 * u * u] for u, v in (a0 * (1 - f) + a1 * f for f in np.linspace(0, 1, 7))]); d = np.minimum(d, chain(q, K, thick(7, r, r))[0])
    return d
def bow(q, at, size=.020, r=.0026):
    """A tied bow: two loops and two ends."""
    d = ellipsoid(q, at, (r * 2.0, r * 1.7, r * 1.7)); at = np.asarray(at, float)
    for g in (1, -1): d = np.minimum(d, np.minimum(limb(q, at + np.array([(0, 0, 0), (g * size * .7, size * .45, .003), (g * size * 1.05, size * .10, .004), (g * size * .6, -size * .18, .002), (0, 0, 0)]), (r, r, r), 6)[0], limb(q, at + np.array([(0, 0, 0), (g * size * .45, -size * .7, .002), (g * size * .75, -size * 1.35, -.002)]), (r, r, r), 5)[0]))
    return d
