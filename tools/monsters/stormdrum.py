"""
Stormdrum Nilugor, Nilugor evolved: the old toad got up. It squats like a wrestler before the bout, a rope of blue and white cloth
round its middle with a bronze gong on it, the lotus on top of its head, a ruff of lily pads round its neck; behind it stands a hoop
of seven drums with rain painted on their skins, and it has the two sticks in its hands. When it plays, the weather comes.
"""
from creature import *
T = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'nilugor.py'), 'toad')
DEEP, TEAL, SEA, PALE, PAD, PADL, PADR, GOLD, GLOW, WET, W1, W2 = (getattr(T, k) for k in ('DEEP', 'TEAL', 'SEA', 'PALE', 'PAD', 'PADL', 'PADR', 'GOLD', 'GLOW', 'WET', 'W1', 'W2'))
LAC, LACD, BRONZE, VERD, SKINC, NAVY, CLOTH, WOOD, WOODD = np.array([150, 34, 40.]), np.array([70, 12, 22.]), np.array([196, 142, 74.]), np.array([70, 150, 128.]), np.array([240, 230, 204.]), np.array([30, 60, 128.]), np.array([238, 240, 236.]), np.array([186, 128, 70.]), np.array([96, 56, 30.]); MB = (.62, .34)
A = {}
def mon(name):
    if not A: P = T.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
HM = Move((0, .95, .30), np.eye(3), (0, 2.02, .12), rot((1, 0, 0), .06), 1.02)
def headcut(p): q = HM.back(p); x, y, z = q.T; return np.maximum(np.maximum(.20 - z + .15 * np.clip(y - 1.1, 0, 1), .44 - y), np.abs(x) - .74)
# ---- the body it sits in
LEG = [(.40, .66, .02), (1.00, .84, .34), (.80, .30, .16), (.86, .10, .30)]; FOOT = np.array([.88, 0, .34])
ARM = {1: [(.56, 1.66, -.02), (1.10, 1.46, .06), (1.10, 2.02, .40)], -1: [(-.56, 1.66, -.02), (-1.08, 1.26, .10), (-.96, 1.46, .74)]}
HD = {s: np.array(ARM[s][2]) for s in (1, -1)}; SX = {1: unit(np.array([-.28, .80, -.30])), -1: unit(np.array([.42, .62, .55]))}
def bulk(m): d = melt(ellipsoid(m, (0, 1.02, .02), (.74, .74, .66)), ellipsoid(m, (0, 1.62, .0), (.60, .46, .48)), .16); return melt(d, ellipsoid(m, (0, .74, .30), (.52, .42, .46)), .10)
def limbs(p):
    m = fold(p); a = limb(m, LEG[:2], (.36, .270), 7)[0]; a = melt(a, limb(m, LEG[1:3], (.245, .140), 6)[0], .05); a = melt(a, limb(m, LEG[2:], (.135, .095), 4)[0], .04); f, tip = T.fingers(m - FOOT, (-.55, -.12, .32, .80, 1.35), (.34, .46, .52, .46, .32), .042, .054, True); a = melt(a, f, .05); u = np.full(len(p), 9.); g = u.copy()
    for s in (1, -1): u = np.minimum(u, limb(p, ARM[s], (.200, .155, .112), 8)[0]); H = HD[s]; g = np.minimum(g, melt(ellipsoid(p, H - SX[s] * .0 + [-.02 * s, -.03, -.085], (.110, .105, .075)), grasp(p, H, SX[s], .046, .040, 4, .076), .02))
    return a, melt(u, g, .05), tip
def flesh(p): a, u, _ = limbs(p); return melt(melt(bulk(fold(p)), a, .10), u, .08)
def skin(p):
    m = fold(p); x, y, z = p.T; a, u, tip = limbs(p); bl = bulk(m); li = np.minimum(a, u); d = melt(melt(bl, a, .10), u, .08); bel = step(.02, .16, z - .30 * np.abs(x) + .05 * bumps(p, 3)) * step(.60, .46, np.abs(x)) * (bl < li + .04); d1, i1 = W1.near(p); r1 = .030 + .026 * rnd(i1, 1); aa = np.clip(1 - (d1 / r1)**2, 0, 1)**.7 * (rnd(i1, 2) > .30) * (1 - bel); d2, i2 = W2.near(p); r2 = .015 + .009 * rnd(i2, 1); bb = np.clip(1 - (d2 / r2)**2, 0, 1)**.7 * (rnd(i2, 2) > .35) * (d1 > r1 * 1.15) * (1 - bel); near = step(.0, .10, np.minimum(tip, .2)) * step(.10, .25, y); d = d - near * (.028 * aa + .009 * bb); bars = step(.10, .45, np.sin(17 * limb(m, LEG[:3], (.3, .2, .1), 6)[1] + 1.2 * bumps(p, 4))) * (a < bl + .02) * (1 - bel); navel = np.hypot(x, y - .98) - .035 + 9 * (z < 0); d = -melt(-d, navel + .5 * np.maximum(.60 - z, 0), .03)
    def paint(k):
        c = ramp(np.clip(.50 + .34 * bumps(p[k], 3.1) + .16 * speck(p[k], 9) - .16 * step(.9, .3, y[k]), 0, 1), DEEP, TEAL * .9, TEAL * 1.25, SEA); c = lerp(c, DEEP * .9, .62 * bars[k]); c = lerp(c, SEA * 1.12, .60 * aa[k] + .35 * bb[k]); shine = step(.35, .9, aa[k]) * (rnd(i1[k], 5) > .60) * near[k]; c = lerp(c, GLOW, .85 * shine); c = lerp(c, lerp(PALE * (.96 + .05 * bumps(p[k], 9))[:, None], np.array([120, 176, 168.]), .22 * step(.1, .9, speck(p[k], 11, 3) * .6 + bumps(p[k], 6) * .5)), bel[k]); return lerp(c, PALE * .92, .8 * step(.012, -.02, tip[k])), .95 * shine
    return [Shape(d, paint, lambda k: .55 * creases(p[k], .06, 3) * (1 - .8 * bel[k]), WET)]
def bend(p):
    a, u, _ = limbs(p); b = bulk(fold(p)); x = p[:, 0]; o = {}; ka = step(-.05, .08, b - a) * step(.50, .72, np.abs(x)) * (a < u); ku = step(-.05, .08, b - u) * step(.52, .70, np.abs(x)) * (u <= a)
    for n, s in (('leg_bl', 1), ('leg_br', -1)): o[n] = ka * (x * s > 0)
    for n, s in (('leg_fl', 1), ('leg_fr', -1)): o[n] = ku * (x * s > 0)
    return o
# ---- the rope round its middle, and the gong
RW = 1.02
def girdle(p):
    t = np.linspace(0, 2 * np.pi, 80); C = onto(lambda q: np.maximum(bulk(q) - .055, -9), np.stack([.74 * np.sin(t), RW - .30 + .05 * np.cos(t) - .02, .02 + .70 * np.cos(t)], 1))[0]; C[-1] = C[0]; d, tw = rope(p, C, .078, 70); G = C[0] + [0, -.02, .10]; q = p - G; q = q @ rot((1, 0, 0), -.10); r = np.hypot(q[:, 0], q[:, 1]); z = q[:, 2]; a = np.arctan2(q[:, 1], q[:, 0]); g = np.maximum(r - .215, np.abs(z) - .022) - .008; g = g - .014 * step(.196, .204, r) - .016 * np.clip(1 - (r / .055)**2, 0, 1) * (z > 0) - .007 * step(.4, .8, np.sin(r * 95 - a * 2)) * (r > .07) * (r < .19) * (z > 0); ring = np.hypot(np.hypot(q[:, 0], q[:, 1] - .245) - .040, z) - .013
    fr = np.full(len(p), 9.)
    for s in (1, -1): b0 = C[0] + [.23 * s, -.05, .055]; e = p - b0; t_ = np.clip(-e[:, 1] / .42, 0, 1); an = np.arctan2(e[:, 0], e[:, 2] - .04 * t_); fr = np.minimum(fr, np.maximum(np.hypot(e[:, 0] - .03 * s * t_, e[:, 2] - .04 * t_) - np.interp(t_, [0, .1, .2, .3, 1], [.040, .055, .036, .050, .075]) - .005 * np.sin(an * 10), np.maximum(-e[:, 1] - .42, e[:, 1])))
    band = np.sin(p[:, 1] * 34 + 0) ; return [Shape(d, lambda k: lerp(CLOTH * (.92 + .06 * tw[k])[:, None], NAVY * 1.1, step(-.1, .1, np.sin(np.arctan2(p[k, 0], p[k, 2]) * 23 + 3 * tw[k]))), lambda k: np.clip(.1 - .8 * tw[k], 0, 1), (0, .8)), Shape(np.minimum(g, ring) * .9, lambda k: lerp(beaten(p[k], BRONZE, .026, .3), VERD, .6 * step(.1, .6, bumps(p[k], 6)) * step(.05, .12, r[k])), lambda k: .5 * step(.2, -.4, np.sin(r[k] * 95 - a[k] * 2)) * (r[k] > .07) * (r[k] < .19) * (z[k] > 0), MB), Shape(fr * .9, lambda k: lerp(np.tile(CLOTH * .96, (len(k), 1)), NAVY, step(.0, .1, band[k])), None, (0, .85))]
# ---- the hoop of drums
HO = np.array([0, 2.02, -.80]); HR = 1.30; DA = [(i - 3) * .72 for i in range(7)]; DR, DD = .255, .17
DF = [frame(HO + HR * np.array([np.sin(a), np.cos(a), 0]) + [0, 0, .06], unit(np.array([-.16 * np.sin(a), -.16 * np.cos(a), 1.])), (np.cos(a), -np.sin(a), 0)) for a in DA]
def drums(p):
    Q = [f(p) for f, _ in DF]; D = np.stack([np.linalg.norm(q, axis=1) for q in Q]); w = D.argmin(0); q = np.stack(Q)[w, np.arange(len(p))]; x, y, z = q.T; r = np.hypot(x, y); a = np.arctan2(y, x); R = DR * (1 + .16 * (1 - np.clip(z / DD, -1, 1)**2)); d = np.maximum(r - R, np.abs(z) - DD) * .9; n = np.round(a / (np.pi / 12)) * np.pi / 12; st = np.sqrt((np.sin(a - n) * r)**2 + (np.abs(z) - DD + .030)**2 + (r - R)**2) - .016; lip = np.hypot(r - DR * .995, np.abs(z) - DD + .004) - .014; hr = p - HO; rr = np.hypot(hr[:, 0], hr[:, 1]); aa = np.arctan2(hr[:, 0], hr[:, 1]); hoop = np.hypot(rr - HR, hr[:, 2] + .05) - .050 - .006 * np.sin(aa * 46); hoop = np.where(np.abs(aa) > 2.55, 9., hoop); stay = np.min([limb(p, [HO + HR * np.array([np.sin(b), np.cos(b), -.04]), (.40 * np.sign(b), 1.30, -.52), (.20 * np.sign(b), 1.16, -.40)], (.050, .055, .05), 5)[0] for b in (-2.5, 2.5)], 0); cloud = w % 3
    def paint(k):
        f = (np.abs(z[k]) > DD - .020) & (r[k] < DR * .98); g = strands(p[k], np.tile([0, 0, 1.], (len(k), 1)), 30, 7); c = lerp(LAC * (.92 + .10 * g)[:, None], LACD, step(.2, .7, bumps(p[k], 4))); s = SKINC * (.94 + .06 * bumps(p[k], 9))[:, None] ; e = r[k] / DR
        ri = np.min([np.abs(np.hypot(x[k] - u, y[k] - v) - q_) for u, v, q_ in ((0, 0, .050), (0, 0, .095), (0, 0, .145))], 0) - np.interp(np.sin(a[k] * 1 + cloud[k] * 2), [-1, 1], [.004, .013]); sp = np.abs(((np.log(np.maximum(e, .05)) * 1.25 - a[k] / (2 * np.pi) * 1.) % 1) - .5) - .15; mark = np.where(cloud[k] == 0, ri, np.where(cloud[k] == 1, sp * .08, np.min([np.hypot(x[k] - u, np.where(y[k] > v, (y[k] - v) * .55, y[k] - v)) - .042 for u, v in ((-.085, .02), (.085, .02), (0, -.085), (0, .100))], 0))); s = lerp(s, NAVY, step(.004, -.004, mark) * (e < .72)); s = lerp(s, SKINC * .72, .6 * step(.75, 1., e)); s = lerp(s, LAC, step(.012, .008, np.abs(r[k] - DR * .82))); return np.where(f[:, None], s, c)
    return [Shape(d, paint, None, (0, .38)), Shape(np.minimum(st, lip), lambda k: beaten(p[k], BRONZE, .02, .3), None, MB), Shape(np.minimum(hoop, stay), lambda k: lerp(ramp(np.clip(.5 + .35 * bumps(p[k], 5) + .3 * np.sin(aa[k] * 46), 0, 1), WOODD, WOOD * .8, WOOD), PAD * .8, .5 * step(.2, .6, bumps(p[k], 3.4))), lambda k: .5 * step(-.2, -.9, np.sin(aa[k] * 46)), (0, .7))]
def sticks(p):
    S = []
    for s in (1, -1): q = p - HD[s]; h = q @ SX[s]; r = np.linalg.norm(q - h[:, None] * SX[s], axis=1); S.append((np.maximum(r - .046 - .008 * step(.5, .72, h), np.abs(h - .27) - .50) - .006, r, h))
    d = np.minimum(S[0][0], S[1][0]); f = S[0][0] < S[1][0]; h = np.where(f, S[0][2], S[1][2]); X = np.where(f[:, None], SX[1], SX[-1]); tip = h > .60
    return [Shape(d, lambda k: lerp(lerp(ramp(np.clip(.5 + .45 * strands(p[k], X[k], 34, 7), 0, 1), WOODD, WOOD, WOOD * 1.25), LAC, tip[k]), GOLD, step(.030, .022, np.abs(h[k] - .60))), None, (0, .45))]
# ---- the ruff of leaves
def pads():
    F = []
    for i, a in enumerate(np.linspace(-2.75, 2.75, 11)): o = np.array([.62 * np.sin(a), 1.80 + .10 * np.cos(a) * 0 - .10 * np.cos(a), .02 + .56 * np.cos(a)]); n = unit(np.array([.55 * np.sin(a), .85, .45 * np.cos(a)])); F.append((frame(o + n * .012 * (i % 3), n, (-np.sin(a), .3, -np.cos(a)))[0], .27 + .04 * (i % 2), i))
    return F
PF = pads()
def ruff(p):
    D = [T.leafdisc(f(p), R, n) for f, R, n in PF]; d = np.stack([x[0] for x in D]); w = d.argmin(0); i = np.arange(len(p)); r, a, z = (np.stack([x[j] for x in D])[w, i] for j in (1, 2, 3)); vein = np.abs(((a / (2 * np.pi) * 14) % 1) - .5) * 2 * np.pi / 14 * r
    def paint(k): g = rnd(w[k], 1); c = lerp(PAD * (.80 + .4 * g)[:, None], PADL, np.clip(.30 + .25 * bumps(p[k], 8) + .3 * r[k]**3, 0, 1)); c = lerp(c, PADL * 1.12, .75 * (1 - step(.008, .022, vein[k]))); return lerp(c, PADR, np.maximum(step(.90, .98, r[k]) * .8, .75 * (z[k] < -.003)))
    return [Shape(d[w, i], paint, lambda k: .55 * (1 - step(.0, .016, vein[k])), (0, .34))]
LM = Move(T.LT, T.LM, HM.on((0, 1.36, .44)) + [0, -.005, -.10], frame((0, 0, 0), (0, .98, .12))[1], .86)
BONES = Bones(dict(head=(None, (0, 1.86, .02), .30), jaw=('head', (0, 1.9, .40), .0), leg_fl=(None, ARM[1][0], .30), leg_fr=(None, ARM[-1][0], .30), leg_bl=(None, LEG[0], .32), leg_br=(None, (-.40, .66, .02), .32), tail=(None, (0, 1.9, -.6), .2), tail_tip=('tail', (0, 3.0, -.8), .1)))
def parts():
    return [forge('hide', skin, (-1.6, 0, -.9), (1.6, 2.3, 1.2), .0112, 46000, bend, detail=.95, wear=(0, .10)), carry(mon('hide'), HM, 'head', 'head', faces=30000, cut=headcut, detail=1.25), carry(mon('lotus'), LM, 'head', faces=15000), forge('ruff', ruff, (-1.1, 1.3, -.9), (1.1, 2.3, 1.0), .0084, 13000, 'body', soft=.004, detail=1., wear=(0, .08)), forge('girdle', girdle, (-1., .2, -.9), (1., 1.3, 1.1), .0088, 17000, 'body', detail=1.15, wear=(.1, .10)), forge('drums', drums, (-1.75, .8, -1.2), (1.75, 3.7, -.3), .0104, 40000, 'tail', soft=.005, detail=1.05, wear=(.1, .15)), forge('sticks', sticks, (-1.4, 1.2, 0), (1.4, 2.8, 1.4), .0080, 4000, lambda p: dict(leg_fl=(p[:, 0] > 0) * 1., leg_fr=(p[:, 0] <= 0) * 1.), detail=1., wear=(0, .10))]
if __name__ == '__main__': run(parts, BONES, (), 3.4, faces=178000)
