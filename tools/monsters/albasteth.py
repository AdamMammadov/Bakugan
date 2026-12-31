"""
Albasteth, the temple cat cut from one block of alabaster, honey-veined and so thin that a lamp behind it shows through. It wears
what the priests hung on it: a broad collar of glass beads, rings on ankles and ears, a pleated kilt-cloth over its back. Behind its shoulders two wings of enamelled feathers stand open and carry the disc of the morning between their tips.
"""
from creature import *

ALAB, HONEY, SHADE, GOLD = np.array([248, 240, 222.]), np.array([240, 212, 160.]), np.array([206, 188, 164.]), np.array([238, 182, 72.])
LAPIS, TURQ, CARN, LINEN, NIGHT = np.array([36, 66, 156.]), np.array([56, 178, 176.]), np.array([206, 84, 44.]), np.array([252, 248, 234.]), np.array([30, 28, 48.])
STONE, GILT, GLASS, CLOTH = (0, .24), (.66, .28), (0, .12), (0, .86)
SP = [(0, 1.62, .70), (0, 1.60, .40), (0, 1.52, -.06), (0, 1.56, -.52), (0, 1.54, -.80)]; SR = (.235, .300, .270, .270, .215); T = Tube(SP, SR, [(0, 1, 0)] * 5, 10)
TAIL = [(0, 1.62, -.88), (.05, 1.78, -1.22), (.16, 1.62, -1.58), (.30, 1.72, -1.90), (.34, 2.08, -2.00), (.26, 2.34, -1.84), (.20, 2.34, -1.68)]
LEGS = {'fl': [(.17, 1.50, .52), (.20, 1.04, .56), (.19, .56, .52), (.19, .13, .56)], 'fr': [(-.17, 1.50, .52), (-.20, 1.08, .72), (-.19, .62, .86), (-.18, .13, .94)], 'bl': [(.17, 1.44, -.62), (.23, .98, -.44), (.21, .58, -.86), (.20, .12, -.76)], 'br': [(-.17, 1.44, -.62), (-.23, .98, -.60), (-.21, .58, -1.06), (-.20, .12, -1.02)]}
def legs(p):
    d = np.full(len(p), 9.); W, U = np.zeros(len(p), int), np.zeros(len(p)); toe = d.copy()
    for i, (n, L) in enumerate(LEGS.items()):
        R = (.175, .105, .076, .080) if n[0] == 'f' else (.215, .150, .078, .078); e, t = limb(p, L, R, 9); q = p - np.array([L[3][0], 0, L[3][2]]); f = ellipsoid(q, (0, .070, .055), (.098, .078, .140))
        for x, z in ((-.066, .145), (-.022, .175), (.022, .175), (.066, .145)): f = melt(f, ellipsoid(q, (x, .045, z), (.028, .044, .056)), .012)
        e = np.maximum(melt(e, f, .05), .002 - p[:, 1]); w = e < d; d, W, U = np.where(w, e, d), np.where(w, i, W), np.where(w, t, U)
    return d, W, U
# ---- the head
HO = np.array([0, 2.36, 1.02])
def skull(m):
    d = melt(ellipsoid(m, HO + [0, .02, -.02], (.225, .205, .235)), ellipsoid(m, HO + [0, -.080, .170], (.100, .080, .120)), .07); d = melt(d, ellipsoid(m, HO + [.045, -.090, .235], (.055, .044, .050)), .03); d = melt(d, ellipsoid(m, HO + [0, -.155, .170], (.058, .040, .075)), .04); d = melt(d, limb(m, [HO + [.0, .12, .18], HO + [.0, -.015, .262]], (.040, .032), 4)[0], .05); return melt(d, ellipsoid(m, HO + [.145, -.050, .060], (.080, .085, .110)), .05)
EC, ein, EM = seat(skull, HO + [.112, .045, .175], (.52, .10, .85), .008)
EARO = HO + [.128, .158, -.030]; EM_ = frame((0, 0, 0), unit(np.array([.30, .95, -.05])), (.35, 0, .93))[1]
def veins(p):
    """Where the darker veins of the stone run."""
    e, i = grain(.55, 5).at(p + .05 * np.stack([bumps(p, 5), bumps(p + 7, 5), bumps(p + 3, 5)], 1)); return e + .030 * (rnd(i, 3) > .62)
def cat(p):
    m = fold(p); dT, t, a, v = T.at(p); lg, W, U = legs(p); d = melt(dT, lg, .10); hip = ellipsoid(m, (.16, 1.36, -.60), (.17, .29, .31)); sh = ellipsoid(m, (.17, 1.48, .48), (.14, .28, .23)); d = melt(melt(d, hip, .08), sh, .07); nk = limb(p, [(0, 1.66, .56), (0, 1.94, .82), (0, 2.22, .96)], (.235, .165, .150), 7)[0]; d = melt(d, nk, .09); hd = skull(m); d = melt(d, hd, .06); tl, tu = limb(p, TAIL, (.075, .058, .052, .050, .048, .046, .055), 12); d = melt(d, tl, .05); er = earcup(m); d = melt(d, er[0], .025); q = ein(m); al, lid = almond(q); d = d + .016 * step(.012, -.006, al) * (q[:, 2] > -.10); L = m - HO; mo = np.abs(L[:, 1] + .130 - .16 * L[:, 0] + .5 * L[:, 0]**2) + 9 * (L[:, 2] < .16) + 9 * (L[:, 0] > .092); ph = np.maximum(np.abs(L[:, 0]) - .003, np.abs(L[:, 1] + .095) - .03) + 9 * (L[:, 2] < .2); d = d + .010 * step(.010, .002, np.minimum(mo, ph)); nose = np.hypot(L[:, 0] / .034, (L[:, 1] + .052) / .022) + 9 * (L[:, 2] < .24); cr = veins(p); inside = er[1]
    wn = np.abs(bumps(p * [1, 2.1, 1.2] + .3 * np.stack([bumps(p, 2)] * 3, 1), 2.3))
    def paint(k):
        c = ramp(np.clip(.62 + .28 * bumps(p[k], 2.2) + .10 * speck(p[k], 7), 0, 1), HONEY * .98, ALAB * .97, ALAB, np.array([255, 252, 244.])); c = lerp(c, HONEY * .88, .75 * step(.11, .0, wn[k])); g = step(.050, .004, cr[k]) * (.35 + .65 * step(-.5, .5, bumps(p[k], 3.7))) * step(-.05, .10, hd[k]); c = lerp(c, np.array([214, 158, 96.]), .62 * g**1.6); c = lerp(c, HONEY * [.98, .80, .72], .85 * step(.012, -.01, inside[k])); c = lerp(c, NIGHT, step(1.1, .9, nose[k])); c = lerp(c, NIGHT * 1.2, .9 * step(.006, .002, np.minimum(mo, ph)[k])); c = lerp(c, LAPIS * .55, step(.007, .002, lid[k]) * (q[k, 2] > -.10)); return c, .10 * step(.2, .9, c[:, 0] / 255)
    return [Shape(d, paint, None, STONE)]
def almond(q):
    """The painted eye: how far outside the opening, and how near the line drawn round it with its long tail and the drop below."""
    a, b = q[:, 0], q[:, 1] - .22 * q[:, 0]; al = np.hypot(a / .062, b / (.036 * np.sqrt(np.clip(1 - (a / .066)**2, .04, 1)))) - 1; al = al * .034; tail = np.maximum(np.abs(b + .004 - .10 * (a - .05)) - .010 * step(.20, .06, a), np.maximum(.045 - a, a - .19)); drop = np.hypot(np.maximum(np.abs(b + .066 + .55 * np.clip(a + .02, 0, 1)) - .001, 0), 9 * np.maximum(np.abs(a - .005) - .034, 0)) - .006; brow = np.maximum(np.abs(b - .074 + 3.0 * (a - .02)**2) - .0085, np.abs(a - .03) - .105); return al, np.minimum(np.minimum(np.abs(al - .007) - .009, tail), np.minimum(brow, drop))
def earcup(m):
    """A tall ear, hollow in front: the ear and how deep inside its hollow."""
    q = (m - EARO) @ EM_; x, y, h = q[:, 0], q[:, 1], q[:, 2]; t = np.clip(h / .46, 0, 1); w = (.108 * (1 - t**1.8)**.72 + .013) * np.sqrt(np.clip((h + .075) / .12, .02, 1)); f = q @ (EM_.T @ np.array([.42, 0, .90])); s = q @ (EM_.T @ np.array([.90, 0, -.42])); out = np.maximum(np.maximum(np.hypot(s, f * 1.30) - w, h - .47), -.08 - h); hol = np.maximum(np.hypot(s, (f - .050) * 1.10) - w + .020, .045 - h); return np.maximum(out, -hol) * .85, np.maximum(hol, out)
def eyes(p):
    m = fold(p); q = ein(m); al, _ = almond(q); d = np.maximum(ellipsoid(q, (0, 0, -.054), (.080, .062, .066)), al - .004); r = np.hypot(q[:, 0] - .002, q[:, 1]); slit = np.hypot((q[:, 0] - .002) / .011, q[:, 1] / .032)
    return [Shape(d, lambda k: (lerp(ramp(np.clip(r[k] / .055, 0, 1), (255, 236, 140), (250, 190, 60), (60, 190, 170), (20, 110, 130)), NIGHT * .5, step(1.15, .85, slit[k])), .75 * step(.9, 1.2, slit[k])), None, (0, .06))]
# ---- what it wears
NA, NB = np.array([0, 1.84, .74]), unit(np.array([0, .80, .60])); nin, NM = frame(NA, NB, (0, 0, 1))
def collar(p):
    """A broad collar of rows of glass, lying from the neck out over the shoulders."""
    skin = coat(p); q = nin(p); a = np.arctan2(q[:, 1], q[:, 0]); s = np.hypot(q[:, 0], q[:, 1]) - 1.05 * (q[:, 2] - .10); r = (s - .165) / .335; u = np.clip(r, 0, .999); row = np.floor(u * 7); f = u * 7 % 1; n = 34 + row * 7; b = a * n / (2 * np.pi); fb = np.abs(b % 1 - .5) * 2; bead = np.sqrt(np.clip(1 - fb**2, 0, 1)) * np.sqrt(np.clip(1 - (2 * f - 1)**2, 0, 1)); d = np.maximum(np.abs(skin - .012) - .016 - .012 * bead, np.maximum((r - 1) * .30, -r * .30)); edge = (row == 0) | (row == 6); hem = np.hypot(np.minimum(np.abs(r), np.abs(r - 1)) * .30, skin - .018) - .020; d = d * .85
    cols = np.array([GOLD, LAPIS, TURQ, CARN, LINEN, TURQ * .9, GOLD])
    med = p - onto1(np.array([0, 1.42, 1.02])); mz = np.hypot(med[:, 0], med[:, 1] - .02); disc = np.maximum(mz - .115, np.abs(med[:, 2]) - .016) - .010; an = np.arctan2(med[:, 1] - .02, med[:, 0])
    def paint(k): c = cols[row[k].astype(int)]; alt = (row[k] == 3) & (np.floor(b[k]) % 3 == 0); c = np.where(alt[:, None], GOLD, c); c = c * (.86 + .24 * rnd(np.floor(b[k]) * 9 + row[k], 1))[:, None]; return lerp(c, NIGHT, .75 * step(.30, .05, bead[k]))
    def sun(k): c = np.where((mz[k] < .060)[:, None], CARN, np.where((np.cos(an[k] * 12) > 0)[:, None], LAPIS, TURQ)); return lerp(c, GOLD * 1.02, np.maximum(step(.088, .094, mz[k]), step(.010, .006, np.abs(mz[k] - .062))))
    return [Shape(d, paint, lambda k: .8 * step(.35, .05, bead[k]), GLASS), Shape(hem, lambda k: beaten(p[k], GOLD, .02, .3, 1.), None, GILT), Shape(disc, sun, lambda k: .5 * step(.004, .001, np.abs(mz[k] - .062)), (.3, .2))]
def coat(p): m = fold(p); dT = T.at(p)[0]; nk = limb(p, [(0, 1.66, .56), (0, 1.94, .82), (0, 2.22, .96)], (.235, .165, .150), 7)[0]; return melt(melt(melt(dT, nk, .09), ellipsoid(m, (.17, 1.48, .48), (.14, .28, .23)), .07), ellipsoid(m, (.16, 1.36, -.60), (.17, .29, .31)), .08)
def onto1(o):
    o = np.array(o, float)[None]
    for _ in range(8): o = o - np.array([[0, 0, 1.]]) * coat(o)[:, None] * .8
    return o[0] + [0, 0, .035]
def cloth(p):
    """The pleated cloth over its back, with its hem of lapis and gold."""
    s = coat(p); x, y, z = p.T; pl = np.abs(((z * 15) % 1) - .5) * 2; drop = y - (1.10 + .05 * np.cos((z + .14) * 5) + .012 * pl); d = np.maximum(np.maximum(np.abs(s - .020 - .010 * pl) - .010, -drop), np.maximum(z - .20, -.44 - z)) * .85; e = np.minimum(drop, np.minimum(.20 - z, z + .44))
    def paint(k): c = LINEN * (.97 + .03 * bumps(p[k], 9) - .10 * (1 - pl[k]))[:, None]; c = lerp(c, LAPIS, step(.110, .100, e[k])); c = lerp(c, GOLD, np.maximum(step(.012, .006, np.abs(e[k] - .105)), step(.024, .016, e[k]))); dia = np.abs(((z[k] * 14) % 1) - .5) * .07 + np.abs(e[k] - .062); return np.where((dia < .022)[:, None], TURQ * 1.1, c)
    return [Shape(d, paint, lambda k: .4 * step(.2, .0, pl[k]), CLOTH)]
def rings(p):
    m = fold(p); d = np.full(len(p), 9.); c = d.copy()
    for n, L in LEGS.items():
        a, b = np.array(L[2]), np.array(L[3]); ax = unit(b - a); o = a + (b - a) * .46; q = p - o; h = q @ ax; r = np.linalg.norm(q - h[:, None] * ax, axis=1); cuff = np.maximum(np.abs(r - .086) - .015, np.abs(h) - .075) - .004; d = np.minimum(d, np.minimum(cuff, np.hypot(r - .094, np.abs(h) - .075) - .018)); c = np.minimum(c, np.maximum(np.abs(r - .100) - .012, np.abs(h) - .034))
    o = EARO + EM_ @ np.array([0, 0, .12]) + np.array([.098, .0, -.03]); q = p - o; hoop = np.hypot(np.hypot(q[:, 0], q[:, 1] + .055) - .055, q[:, 2]) - .013; d = np.minimum(d, hoop)
    e, u = limb(p, TAIL, (.075, .058, .052, .050, .048, .046, .055), 12)
    for f in (.70, .76, .82): d = np.minimum(d, np.hypot(np.maximum(np.abs(e - .006), 0), (u - f) * 2.4) - .020)
    return [Shape(d, lambda k: beaten(p[k], GOLD, .02, .3, 1.), None, GILT), Shape(c, lambda k: ramp(rnd(np.floor(np.arctan2(p[k, 0], p[k, 2] - .1) * 20), 2), LAPIS, TURQ, LAPIS * 1.2), None, GLASS)]
# ---- the wings, and the disc between them
WO, ARC = np.array([.15, 1.74, .26]), [(.15, 1.74, .26), (.44, 2.24, .02), (.80, 2.74, -.10), (1.12, 3.14, -.06)]
def feathers():
    c = curve(ARC, 12); T_ = unit(np.gradient(c, axis=0)); u = np.linspace(0, 1, len(c)); C, S, H, K = [], [], [], []; N = 14
    for row, (n, l0, l1, w, lift) in enumerate(((13, .62, 1.18, .064, 0.), (15, .34, .60, .052, .020), (18, .17, .27, .040, .038))):
        for i in range(n):
            t = .06 + .94 * i / (n - 1); o = np.array([np.interp(t, u, c[:, k]) for k in range(3)]); d = unit(np.array([np.sin(np.radians(36 + 50 * t)), -np.cos(np.radians(36 + 50 * t)), -.26])); L = l0 + (l1 - l0) * t**.8; s = np.linspace(0, 1, N)[:, None]; back = unit(np.cross(d, np.cross(np.array([0, .1, 1.]), d))); C.append(o + d * L * s + np.array([0, -.10, -.06]) * L * s**2 + back * (lift + .004 * (i % 2))); side_ = unit(np.cross(back, d)); S.append(np.tile(side_ + back * .10, (N, 1))); q = s[:, 0]; H.append(w * (1 + .25 * t) * np.clip(.55 + 1.6 * q, 0, 1) * np.sqrt(np.clip(1 - np.clip((q - .84) / .165, 0, 1)**2, .02, 1))); K.append((row, i))
    return Strips(np.array(C), np.array(S), np.array(H), .0085), np.array(K), c
FE, FK, FC = feathers()
def enamel(p, d, t, v, row, j):
    """Enamelled feathers: cells of coloured glass between gold wires, a red band and a white tip."""
    A = np.array([[LAPIS, TURQ], [TURQ, LAPIS * 1.1], [CARN, LAPIS]]); st = np.abs(v)
    def paint(k):
        c0 = A[row[k], j[k] % 2]; c = c0 * (.80 + .35 * t[k] + .06 * speck(p[k], 20))[:, None]; mid = step(.66, .62, t[k]); c = np.where((t[k] > .72)[:, None], np.where((t[k] > .86)[:, None], LINEN * .98, CARN), c); c = np.where((np.abs(t[k] - .72) < .016)[:, None] | (np.abs(t[k] - .86) < .013)[:, None], GOLD, c); c = lerp(c, GOLD * 1.02, np.maximum(step(.80, .88, st[k]), step(.14, .07, st[k]))); ch = np.abs(((t[k] * 11 + st[k] * 1.0) % 1) - .5); return lerp(c, GOLD * .95, .75 * step(.10, .04, ch) * mid)
    return Shape(d, paint, lambda k: .6 * np.maximum(step(.12, .04, np.abs(st[k] - .84)), step(.08, .02, np.abs(st[k] - .13))), (.25, .24))
def wings(p):
    m = fold(p); d, t, v, i = FE.at(m, 10); row = FK[i, 0]; j = FK[i, 1]; bone, u = chain(m, FC, np.linspace(.060, .034, len(FC)))
    return [enamel(p, d, t, v, row, j), Shape(bone, lambda k: beaten(p[k], GOLD, .03, .3, 1.), None, GILT)]
DC = np.array([0, 3.20, -.16])
def sundisc(p):
    q = p - DC; r = np.hypot(q[:, 0], q[:, 1]); a = np.arctan2(q[:, 1], q[:, 0]); z = q[:, 2]; d = np.maximum(r - .40, np.abs(z) - .030 - .035 * np.clip(1 - (r / .40)**2, 0, 1)) - .012; rim = np.hypot(r - .415, z) - .032; ray = np.abs(((a * 24 / (2 * np.pi)) % 1) - .5) * 2; ring = np.abs(r - .235); m = fold(p)
    hold = limb(m, [np.array(ARC[3]), (.84, 3.26, -.12), (.40, 3.16, -.16)], (.034, .026, .024), 7)[0]
    def paint(k): t = r[k] / .4; c = ramp(np.clip(t, 0, 1), (255, 252, 226), (255, 236, 160), (252, 206, 96), (236, 164, 52)); c = lerp(c, (255, 250, 220), .8 * step(.30, .16, ray[k]) * step(.55, .62, t)); return c, .95 * step(1.02, .1, t) + .15
    return [Shape(d, paint, lambda k: .5 * step(.014, .004, ring[k]) + .4 * step(.10, .03, np.abs(ray[k] - .24)) * (r[k] > .24), (0, .3)), Shape(np.minimum(rim, hold), lambda k: beaten(p[k], GOLD, .025, .35, 1.), None, GILT)]
BONES = Bones(dict(neck=(None, (0, 1.78, .66), .24), head=('neck', (0, 2.20, .94), .14), jaw=('head', (0, 2.2, 1.2), .0), leg_fl=(None, LEGS['fl'][0], .24), leg_fr=(None, LEGS['fr'][0], .24), leg_bl=(None, LEGS['bl'][0], .28), leg_br=(None, LEGS['br'][0], .28), tail=(None, TAIL[0], .12), tail_tip=('tail', TAIL[3], .14)))
def bend(p):
    lg, W, U = legs(p); dT = T.at(p)[0]; h = step(2.10, 2.26, p[:, 1] - .25 * (p[:, 2] - .95)) * (p[:, 2] > .6); n = step(1.74, 1.98, p[:, 1]) * (p[:, 2] > .5) * (1 - h); t = step(-.88, -1.02, p[:, 2]) * (p[:, 1] > 1.25); e = step(-1.45, -1.75, p[:, 2]); k = step(-.02, .12, dT - lg) * step(1.52, 1.30, p[:, 1]) * (1 - h) * (1 - n) * (1 - t); o = {n_: k * (W == i) for i, n_ in enumerate(('leg_fl', 'leg_fr', 'leg_bl', 'leg_br'))}; o.update(neck=n, head=h, tail=t * (1 - e), tail_tip=t * e); return o
def parts():
    return [forge('cat', cat, (-.6, 0, -2.2), (.6, 3., 1.5), .0102, 52000, bend, soft=.005, detail=1.2, wear=(0, .06)), forge('eyes', eyes, (-.26, 2.25, 1.), (.26, 2.55, 1.4), .0050, 1800, 'head', detail=1.6, wear=(0, .02)), forge('collar', collar, (-.62, 1.1, .1), (.62, 2.3, 1.3), .0068, 20000, lambda p: dict(neck=step(1.70, 2., p[:, 1])), soft=.003, detail=1.5, wear=(0, .06)), forge('cloth', cloth, (-.6, .95, -.6), (.6, 2., .35), .0078, 10000, 'body', soft=.003, detail=1.2, wear=(0, .06)), forge('rings', rings, (-.6, .0, -2.2), (.6, 3., 1.4), .0076, 9000, bend, detail=1., wear=(.1, .1)), forge('wings', wings, (-2.3, .85, -1.1), (2.3, 3.6, .7), .0088, 44000, 'body', soft=.003, detail=1.2, wear=(0, .06)), forge('disc', sundisc, (-1.3, 2.7, -.4), (1.3, 3.7, .2), .0080, 9000, 'body', soft=.004, detail=1.2, wear=(0, .05))]
if __name__ == '__main__': run(parts, BONES, (), 3.4, faces=175000)
