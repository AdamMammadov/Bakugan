"""
Meridian Albasteth, Albasteth evolved: the cat of alabaster at noon. What was a disc carried on its wings has become its mane, a ring
of enamelled rays standing round its head like the sun at its height; it has the chest of a lioness now and four wings instead
of two, and under its lifted paw it keeps the globe of lapis on which the noon line goes round.
"""
from creature import *
N = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'albasteth.py'), 'noon')
ALAB, HONEY, GOLD, LAPIS, TURQ, CARN, LINEN, NIGHT, STONE, GILT, GLASS, CLOTH = (getattr(N, k) for k in ('ALAB', 'HONEY', 'GOLD', 'LAPIS', 'TURQ', 'CARN', 'LINEN', 'NIGHT', 'STONE', 'GILT', 'GLASS', 'CLOTH')); HO = N.HO
# ---- a deeper chest, longer stride, one forepaw up
N.SR = (.270, .345, .300, .290, .235); N.T = Tube(N.SP, N.SR, [(0, 1, 0)] * 5, 10); GC, GR = np.array([-.20, .40, 1.50]), .40
N.LEGS = LEGS = {'fl': [(.20, 1.50, .52), (.25, 1.02, .46), (.24, .56, .40), (.24, .13, .46)], 'fr': [(-.20, 1.50, .52), (-.26, 1.20, .86), (-.23, 1.10, 1.22), (-.20, .93, 1.44)], 'bl': [(.17, 1.44, -.62), (.27, .98, -.36), (.25, .58, -.80), (.24, .12, -.68)], 'br': [(-.17, 1.44, -.62), (-.27, .98, -.70), (-.25, .58, -1.20), (-.24, .12, -1.16)]}
def legs(p):
    d = np.full(len(p), 9.); W, U = np.zeros(len(p), int), np.zeros(len(p))
    for i, (n, L) in enumerate(LEGS.items()):
        up = n == 'fr'; R = (.205, .122, .088, .090) if n[0] == 'f' else (.235, .165, .086, .086); e, t = limb(p, L, R, 9); q = p - np.array([L[3][0], L[3][1] - .13, L[3][2]]); f = ellipsoid(q, (0, .070, .055), (.108, .080, .150))
        for x, z in ((-.074, .155), (-.025, .188), (.025, .188), (.074, .155)): f = melt(f, ellipsoid(q, (x, .045 - .02 * up, z), (.031, .046, .060)), .012)
        e = melt(e, f, .05); e = e if up else np.maximum(e, .002 - p[:, 1]); w = e < d; d, W, U = np.where(w, e, d), np.where(w, i, W), np.where(w, t, U)
    return d, W, U
N.legs = legs; N.TAIL = TAIL = [(0, 1.62, -.88), (-.05, 1.72, -1.26), (-.16, 1.60, -1.66), (-.26, 1.78, -2.02), (-.24, 2.16, -2.20), (-.12, 2.50, -2.14), (-.02, 2.74, -1.98)]
# ---- feathers of enamel, for any wing
def plumes(arc, rows, a0, a1, rake):
    c = curve(arc, 12); u = np.linspace(0, 1, len(c)); C, S, H, K = [], [], [], []; M = 14
    for row, (n, l0, l1, w, lift) in enumerate(rows):
        for i in range(n):
            t = .05 + .95 * i / (n - 1); o = np.array([np.interp(t, u, c[:, k]) for k in range(3)]); a = np.radians(a0 + (a1 - a0) * t); d = unit(np.array([np.sin(a), -np.cos(a), rake])); L = l0 + (l1 - l0) * t**.8; s = np.linspace(0, 1, M)[:, None]; back = unit(np.cross(d, np.cross(np.array([0, .1, 1.]), d))); C.append(o + d * L * s + np.array([0, -.10, -.06]) * L * s**2 + back * (lift + .004 * (i % 2))); S.append(np.tile(unit(np.cross(back, d)) + back * .10, (M, 1))); q = s[:, 0]; H.append(w * (1 + .25 * t) * np.clip(.55 + 1.6 * q, 0, 1) * np.sqrt(np.clip(1 - np.clip((q - .84) / .165, 0, 1)**2, .02, 1))); K.append((row, i))
    return Strips(np.array(C), np.array(S), np.array(H), .0090), np.array(K), c
HIGH = plumes([(.17, 1.76, .22), (.52, 2.44, -.10), (1.02, 3.02, -.24), (1.58, 3.44, -.16)], ((15, .74, 1.52, .076, 0.), (17, .40, .78, .060, .020), (20, .19, .32, .046, .038)), 30, 76, -.30)
LOW = plumes([(.17, 1.62, -.02), (.58, 1.84, -.34), (1.02, 1.90, -.62), (1.36, 1.82, -.80)], ((11, .46, .84, .066, 0.), (13, .22, .40, .048, .020)), 22, 74, -.46)
def wing(W, r0, r1):
    F, K, c = W
    def shapes(p): m = fold(p); d, t, v, i = F.at(m, 10); bone, u = chain(m, c, np.linspace(r0, r1, len(c))); return [N.enamel(p, d, t, v, K[i, 0], K[i, 1]), Shape(bone, lambda k: beaten(p[k], GOLD, .03, .3, 1.), None, GILT)]
    return shapes
# ---- the mane: the sun
MC = HO + [0, .03, -.13]; MF = frame(MC, unit(np.array([0, .10, 1.])), (1, 0, 0))[1]
def rays():
    C, S, H, K = [], [], [], []; M = 14; s = np.linspace(0, 1, M)
    for row, (n, r0, L, w, z0, bend_, ph) in enumerate(((26, .20, .74, .070, -.05, -.16, 0.), (26, .20, .54, .062, -.02, -.07, .5), (22, .18, .34, .056, .015, .0, 0.))):
        for i in range(n): a = (i + ph) / n * 2 * np.pi; e = MF[:, 0] * np.sin(a) + MF[:, 1] * np.cos(a); tn = MF[:, 0] * np.cos(a) - MF[:, 1] * np.sin(a); l = L * (1 - .30 * step(.3, 1., -np.cos(a))) * (1 if row else 1 - .14 * (i % 2)); C.append(MC + e * (r0 + l * s)[:, None] + MF[:, 2] * (z0 + bend_ * s**2 + .006 * (i % 2))[:, None]); S.append(np.tile(tn, (M, 1))); H.append(w * np.clip(.62 + .9 * s, 0, 1) * np.sqrt(np.clip(1 - np.clip((s - .80) / .205, 0, 1)**2, .02, 1))); K.append((row, i))
    return Strips(np.array(C), np.array(S), np.array(H), .0095), np.array(K)
RY, RK = rays(); RC = np.array([[GOLD * 1.04, CARN], [TURQ, LAPIS * 1.1], [LAPIS, GOLD]])
def mane(p):
    d, t, v, i = RY.at(p, 10); row, j = RK[i, 0], RK[i, 1]; st = np.abs(v); q = (p - MC) @ MF; r = np.hypot(q[:, 0], q[:, 1]); a = np.arctan2(q[:, 1], q[:, 0]); z = q[:, 2] + .105; disc = np.maximum(r - .290, np.abs(z) - .030 - .030 * np.clip(1 - (r / .29)**2, 0, 1)) - .012; rim = np.hypot(r - .305, z) - .030; ray = np.abs(((a * 16 / (2 * np.pi)) % 1) - .5) * 2
    def paint(k):
        c = RC[row[k], j[k] % 2] * (.80 + .32 * t[k] + .06 * speck(p[k], 20))[:, None]; lit = (row[k] == 0) & (j[k] % 2 == 0); c = np.where(((t[k] > .78) & ~lit)[:, None], LINEN * .98, c); c = np.where((np.abs(t[k] - .78) < .016)[:, None], GOLD, c); c = lerp(c, GOLD * 1.02, np.maximum(step(.78, .86, st[k]), step(.14, .07, st[k]))); ch = np.abs(((t[k] * 8 + st[k]) % 1) - .5); return lerp(c, GOLD * .95, .75 * step(.10, .04, ch) * (t[k] < .76)), .30 * lit * step(.2, 1., t[k])
    def sun(k): t_ = r[k] / .29; c = ramp(np.clip(t_, 0, 1), (255, 252, 226), (255, 236, 160), (252, 206, 96), (236, 164, 52)); return lerp(c, (255, 250, 220), .8 * step(.30, .16, ray[k]) * step(.45, .55, t_)), .95 * step(1.02, .1, t_) + .15
    return [Shape(d, paint, lambda k: .6 * np.maximum(step(.12, .04, np.abs(st[k] - .82)), step(.08, .02, np.abs(st[k] - .13))), (.30, .24)), Shape(disc, sun, None, (0, .3)), Shape(rim, lambda k: beaten(p[k], GOLD, .025, .35, 1.), None, GILT)]
# ---- the plume of its tail, the globe under its paw
def brush():
    C, S, H, K = [], [], [], []; o = np.array(TAIL[-1]); f = unit(o - np.array(TAIL[-2])); M = 12; s = np.linspace(0, 1, M)
    for i, a in enumerate((-.95, -.50, -.05, .40, .85)): x = np.array([1., 0, 0]); d = unit(f * np.cos(a) + x * np.sin(a)); L = .62 - .12 * abs(a); C.append(o - f * .05 + d * (L * s)[:, None] + np.array([0, -.05, -.16]) * (s**2)[:, None] + np.array([0, .006, .006]) * (i % 2)); S.append(np.tile(unit(np.cross(d, np.cross(x, f))), (M, 1))); H.append(.078 * np.clip(.45 + 1.3 * s, 0, 1) * np.sqrt(np.clip(1 - np.clip((s - .80) / .205, 0, 1)**2, .02, 1))); K.append((i % 2, i))
    return Strips(np.array(C), np.array(S), np.array(H), .0090), np.array(K)
BR, BK = brush()
def plume(p): d, t, v, i = BR.at(p, 5); o = np.array(TAIL[-1]); return [N.enamel(p, d, t, v, BK[i, 0], BK[i, 1]), Shape(np.linalg.norm(p - o + unit(o - np.array(TAIL[-2])) * .02, axis=1) - .078, lambda k: beaten(p[k], GOLD, .02, .3, 1.), None, GILT)]
GT = rot((0, 0, 1), .38)
def globe(p):
    q = (p - GC) @ GT; r = np.linalg.norm(q, axis=1); la = np.arcsin(np.clip(q[:, 1] / np.maximum(r, 1e-6), -1, 1)); lo = np.arctan2(q[:, 0], q[:, 2]); m = np.abs(((lo / (np.pi / 6)) % 1) - .5); mer = (.5 - m) * np.pi / 6 * np.cos(la) * GR; par = np.min([np.abs(la - x) for x in (-.95, -.48, .48, .95)], 0) * GR; noon = np.hypot(r - GR, q[:, 0] * np.where(q[:, 2] > -9, 1, 1)) - .026; ring = np.hypot(r - GR, np.abs(la) * GR) - .020; ln = np.minimum(mer, par); foot = np.maximum(np.abs(np.hypot(p[:, 0] - GC[0], p[:, 2] - GC[2]) - .20) - .035, np.abs(p[:, 1] - .035) - .030) - .008; stars, si = grain(.115, 4).near(q); st = (stars < .010 + .012 * rnd(si, 1)) & (rnd(si, 2) > .45)
    def paint(k): c = LAPIS * (.72 + .24 * bumps(q[k], 4) + .16 * speck(q[k], 12))[:, None]; c = lerp(c, LAPIS * .45, .6 * step(.2, .7, bumps(q[k], 3))); c = np.where(st[k][:, None], GOLD * 1.1, c); return lerp(c, GOLD, step(.008, .004, ln[k]))
    return [Shape(r - GR, paint, None, (0, .10)), Shape(np.minimum(np.minimum(noon, ring), foot), lambda k: (beaten(p[k], GOLD, .02, .3, 1.), .28 * (noon[k] < .004)), None, GILT)]
BONES = Bones(dict(neck=(None, (0, 1.78, .66), .24), head=('neck', (0, 2.20, .94), .14), jaw=('head', (0, 2.2, 1.2), .0), leg_fl=(None, LEGS['fl'][0], .24), leg_fr=(None, LEGS['fr'][0], .10), leg_bl=(None, LEGS['bl'][0], .28), leg_br=(None, LEGS['br'][0], .28), wing_l=(None, (.17, 1.76, .1), .2), wing_r=(None, (-.17, 1.76, .1), .2), tail=(None, TAIL[0], .12), tail_tip=('tail', TAIL[3], .14)))
def wingside(p): return dict(wing_l=(p[:, 0] > 0) * 1., wing_r=(p[:, 0] <= 0) * 1.)
def parts():
    return [forge('cat', N.cat, (-.65, 0, -2.45), (.65, 3., 1.75), .0106, 46000, N.bend, soft=.005, detail=1.15, wear=(0, .06)), forge('eyes', N.eyes, (-.26, 2.25, 1.), (.26, 2.55, 1.4), .0050, 1800, 'head', detail=1.6, wear=(0, .02)), forge('mane', mane, (-1.1, 1.3, .4), (1.1, 3.5, 1.3), .0088, 26000, 'head', soft=.003, detail=1.15, wear=(0, .06)), forge('collar', N.collar, (-.70, 1.0, .1), (.70, 2.3, 1.4), .0070, 17000, lambda p: dict(neck=step(1.70, 2., p[:, 1])), soft=.003, detail=1.35, wear=(0, .06)), forge('cloth', N.cloth, (-.65, .95, -.6), (.65, 2., .35), .0080, 8000, 'body', soft=.003, detail=1.1, wear=(0, .06)), forge('rings', N.rings, (-.65, .0, -2.45), (.65, 3., 1.7), .0078, 8000, N.bend, detail=.9, wear=(.1, .1)), forge('high', wing(HIGH, .070, .038), (-3.1, .9, -1.3), (3.1, 4.0, .7), .0102, 42000, wingside, soft=.003, detail=1., wear=(0, .06)), forge('low', wing(LOW, .056, .032), (-2.4, .9, -1.7), (2.4, 2.2, .3), .0092, 17000, wingside, soft=.003, detail=1., wear=(0, .06)), forge('plume', plume, (-.7, 2.3, -2.5), (.7, 3.6, -1.5), .0076, 4000, 'tail_tip', soft=.003, detail=1., wear=(0, .05)), forge('globe', globe, GC - [.47, .41, .47], GC + [.47, .47, .47], .0084, 8000, 'body', soft=.003, detail=1.15, wear=(0, .06))]
if __name__ == '__main__': run(parts, BONES, (), 3.7, faces=180000)
