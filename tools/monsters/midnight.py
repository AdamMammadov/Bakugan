"""
Midnight Arakhron, Arakhron evolved: it has grown out of the watch and moved into the tall clock in the hall. The case stands on its
back, black walnut with violet let into it, the pendulum going behind the glass, the wheels showing at the back, the bell on top; and
it has taken the two hands off the dial to fight with, so that for whoever meets it, it is always midnight.
"""
from creature import *
HERE = os.path.dirname(os.path.abspath(__file__)); P0 = load(os.path.join(HERE, 'arakhron.py'), 'shop'); N = load(os.path.join(HERE, 'arakhron.py'), 'hall')
STEEL, BLUED, BRASS, OLD, ENAM, INK, VELV, VIOL, GLOW, ROSE, BLUE, METAL, DARKM, ENAMEL = (getattr(N, k) for k in ('STEEL', 'BLUED', 'BRASS', 'OLD', 'ENAM', 'INK', 'VELV', 'VIOL', 'GLOW', 'ROSE', 'BLUE', 'METAL', 'DARKM', 'ENAMEL')); WAL, WALD, WALL_ = np.array([112, 66, 50.]), np.array([46, 24, 26.]), np.array([158, 98, 66.])
G = .50; UPW = np.array([0, G, 0]); lift = lambda f: lambda p: f(p - UPW)   # drawn with the floor at -G
A = {}
def mon(name):
    if not A: L = P0.parts(); fitted(L); A.update({q.name: q for q in L})
    return A[name]
N.LEGS = [[(.22, 1.04, .62), (.64, 1.66, 1.16), (.98, 2.10, .98), (1.04, 2.14, 1.44)], [(.30, 1.02, .46), (1.10, 1.94, .88), (1.60, .72, 1.26), (1.76, .055 - G, 1.50)], [(.30, 1.02, .22), (1.14, 1.90, .02), (1.72, .68, -.08), (1.94, .055 - G, -.14)], [(.22, 1.04, .04), (.92, 1.92, -.70), (1.36, .74, -1.36), (1.54, .055 - G, -1.72)]]
# ---- the tall clock
CO, CK = np.array([0, 1.02, -.60]), .90; cin, CM = frame(CO, unit(np.array([0, .992, -.125])), (1, 0, 0))
def box(x, y, h, hx, hy, h0, h1, r=.012): e = np.stack([np.abs(x) - hx + r, np.abs(y) - hy + r, np.abs(h - (h0 + h1) / 2) - (h1 - h0) / 2 + r], 1); return np.linalg.norm(np.maximum(e, 0), axis=1) + np.minimum(e.max(1), 0) - r
DH = 1.97                                                             # height of the middle of the dial
def inside(p): q = cin(p) / CK; return q[:, 0], -q[:, 1], q[:, 2]   # across, towards the front, up the case
def case(p):
    x, y, h = inside(p); sx = np.sign(x); ax = np.abs(x)
    wood = np.minimum(np.minimum(box(x, y, h, .47, .31, .0, .36), box(x, y, h, .36, .235, .34, 1.52)), box(x, y, h, .49, .315, 1.50, 2.44)); arch = np.maximum(np.maximum(np.hypot(x, (h - 2.36) * .92) - .49, np.abs(y) - .315), 2.40 - h); wood = np.minimum(wood, arch)
    m = np.full(len(p), 9.)
    for c, hx, hy, r in ((.36, .445, .285, .036), (.05, .485, .325, .045), (1.50, .455, .285, .040), (1.56, .495, .325, .024), (2.43, .515, .340, .030)): e = np.stack([ax - hx, np.abs(y) - hy], 1); m = np.minimum(m, np.hypot(np.maximum(np.where((e > 0).all(1), np.linalg.norm(np.maximum(e, 0), axis=1), e.max(1)), -9), h - c) - r)
    wood = melt(wood, m, .014); rim_ = np.hypot(np.hypot(x, (h - 2.36) * .92) - .495, np.maximum(np.abs(y) - .300, 0)) - .030; wood = np.minimum(wood, np.maximum(rim_, 2.38 - h))
    col = np.hypot(ax - .455, y - .290) - .036 + .006 * np.cos(h * 42 + np.arctan2(ax - .455, y - .29) * 2); col = np.maximum(col, np.abs(h - 1.99) - .42); wd = np.maximum(ax - .225, np.where(h > 1.24, np.hypot(x, h - 1.24) - .225, np.maximum(.50 - h, ax - .225))); wood = np.maximum(wood, -np.maximum(wd, .085 - y)); dl = np.hypot(x, h - DH); wood = np.maximum(wood, -np.maximum(dl - .405, .270 - y)); lu = np.maximum(np.hypot(x, h - 2.42) - .31, 2.455 - h); wood = np.maximum(wood, -np.maximum(lu, .285 - y)); bw = np.maximum(np.maximum(ax - .36, np.abs(h - 1.96) - .36), y + .24); wood = np.maximum(wood, -bw)
    for a, c in ((.47, .31),): foot = np.linalg.norm(np.stack([ax - .40, np.abs(y) - .24, h + .035], 1), axis=1) - .082; wood = np.minimum(wood, foot)
    panel = np.minimum(np.abs(np.maximum(ax - .34, np.abs(h - .195) - .085)), np.where(y > 0, np.abs(wd - .050), np.abs(np.maximum(ax - .24, np.abs(h - .93) - .40)))); side = np.abs(np.maximum(np.abs(y) - .145, np.minimum(np.abs(h - .93) - .44, np.abs(h - 1.96) - .32))); fc = np.maximum(ax - .0, 0) ; isside = ax > np.where(h > 1.5, .47, np.where(h > .36, .345, .455)); inl = np.where(isside, side, panel); cv = np.where(isside, np.abs(np.abs(y) - .075 * np.sin(h * 11)) + 9 * (np.abs(h - .93) > .40), np.abs(ax - .17 - .060 * np.sin(h * 26)) + 9 * (np.abs(h - .195) > .07)); inl = np.minimum(inl, cv)
    def walnut(k): g = strands(np.stack([x[k], h[k], y[k]], 1), np.tile([.04, 1., 0], (len(k), 1)), 22, 6, 2); c = ramp(np.clip(.42 + .34 * g + .26 * np.sin(x[k] * 21 + 2.2 * bumps(p[k], 2.4) + h[k] * 2), 0, 1), WALD, WAL * .80, WAL, WALL_ * .85); li = step(.011, .006, inl[k]); return lerp(c, VIOL * 1.1, li), .30 * li
    # brass: bezels, columns, hinges, handle of the door, bell and its little hammer
    bz = np.minimum(np.hypot(dl - .412, y - .318) - .026, np.maximum(np.hypot(wd, y - .238) - .018, h - 1.49)); bz = np.minimum(bz, np.maximum(np.hypot(lu, y - .318) - .018, 2.44 - h)); bell = spun(np.hypot(x, y), h - 2.84, [(0, .30), (.055, .300), (.130, .255), (.165, .160), (.185, .060), (.235, .000), (.222, -.020), (0, .03)]) - .004; bell = np.minimum(bell, np.linalg.norm(np.stack([x, y, h - 3.175], 1), axis=1) - .040); stem = np.maximum(np.hypot(x, y) - .035, np.abs(h - 2.85) - .09); knob = np.linalg.norm(np.stack([x - .262, y - .262, h - .96], 1), axis=1) - .026; fin = spun(np.hypot(ax - .43, y), h - 2.44, [(0, 0), (.070, 0), (.062, .035), (.030, .055), (.064, .115), (.056, .165), (.020, .200), (0, .225)]) - .003; br = np.min([bz, bell, stem, knob, fin, col], 0)
    # behind the glass: the pendulum, and at the back the wheels
    pd = np.minimum(np.maximum(np.hypot(x + .10 * (1.40 - h), y - .150) - .011, np.abs(h - 1.02) - .42), np.maximum(np.hypot(x + .070, h - .68) - .118, np.abs(y - .155) - .016 - .020 * np.clip(1 - (np.hypot(x + .07, h - .68) / .118)**2, 0, 1)) - .006); W = np.full(len(p), 9.); ws = ((0., 2.03, .215, 20, -.262), (.205, 1.80, .130, 13, -.285), (-.215, 1.82, .150, 14, -.248), (-.17, 2.24, .095, 9, -.290), (.19, 2.25, .105, 10, -.255))
    for gx, gh, gr_, n, gy in ws: W = np.minimum(W, N.gear(np.stack([x - gx, h - gh, y - gy], 1), gr_, n, .015))
    br = np.minimum(br, np.minimum(pd, W)); ruby = np.min([np.linalg.norm(np.stack([x - gx, h - gh, y - gy + .036], 1), axis=1) - .020 for gx, gh, gr_, n, gy in ws], 0)
    dark = np.minimum(np.maximum(np.maximum(wd - .01, np.abs(y - .078) - .012), h - 1.49), np.maximum(np.maximum(ax - .365, np.abs(h - 1.96) - .365), np.abs(y + .225) - .012))
    def night(k): f = y[k] > 0; gl = np.exp(-(np.hypot(x[k] + .05, h[k] - .80) / .36)**2); c = lerp(VELV * .7, VIOL * 1.1, gl * f); st, si = grain(.085, 6).near(np.stack([x[k], h[k], 0 * h[k]], 1)); s_ = (st < .006 + .006 * rnd(si, 1)) & f; return np.where(s_[:, None], GLOW * [1.2, 1.3, 1.], c), np.where(s_, .9, .35 * gl * f)
    K_ = .40 / .725; nu = N.numerals(x / K_, (h - DH) / K_) * K_; an = np.arctan2(x, h - DH); mi = np.minimum(np.minimum(np.abs(dl - .366), np.abs(dl - .383)) - .0022, np.maximum(np.abs(((an * 60 / (2 * np.pi)) + .5) % 1 - .5) * dl * 2 * np.pi / 60 - .0028, np.abs(dl - .3745) - .009)); dial = np.maximum(dl - .408, np.abs(y - .282) - .012); hubm = np.maximum(dl - .030, np.abs(y - .300) - .020); ro = np.abs(np.hypot(x, h - DH) - .165 - .022 * np.cos(an * 12)) - .003
    def face(k): c = lerp(np.array([252, 244, 255.]), np.array([206, 176, 246.]), np.clip(dl[k] / .40, 0, 1)**2); c = lerp(c, INK, step(.0026, -.001, np.minimum(np.minimum(nu, mi), ro)[k])); return c, .62 * step(-.001, .0026, np.minimum(np.minimum(nu, mi), ro)[k])
    luna = np.maximum(lu - .005, np.abs(y - .292) - .012)
    def sky(k): X, H = x[k], h[k] - 2.455; mo = np.hypot(X, H - .135) - .090; cr = np.hypot(X - .035, H - .155) - .012; st = np.min([np.hypot(X - a, H - b) for a, b in ((-.20, .06), (-.15, .17), (.19, .08), (.15, .19), (-.235, .02), (.24, .03), (-.10, .24), (.09, .25))], 0) - .009; c = lerp(VIOL * .9, INK * 1.6, np.clip(H / .3, 0, 1)); m_ = np.minimum(mo, st) < 0; c = np.where(m_[:, None], np.array([255, 240, 206.]) * (1 - .10 * (bumps(p[k], 16) > .2))[:, None], c); return c, .85 * m_
    O = [Shape(wood, walnut, lambda k: .6 * step(.009, .003, inl[k]), (0, .30)), Shape(br, lambda k: beaten(p[k], BRASS, .022, .3, 1.), None, METAL), Shape(dark, night, None, (0, .5)), Shape(dial, face, None, ENAMEL), Shape(hubm, lambda k: beaten(p[k], BRASS, .02, .3, 1.), None, METAL), Shape(luna, sky, None, ENAMEL), Shape(ruby, lambda k: (ROSE * 1.15, np.full(len(k), .25)), None, (0, .06))]
    for o in O: o.d = o.d * CK
    return O
def seat_(p):
    """Brass bands that bind the case to its back."""
    C = curve([(.0, 1.10, -.30), (.25, 1.16, -.36), (.43, 1.24, -.52)], 8); m = fold(p); d = limb(m, [(0, 1.16, -.10), (.24, 1.20, -.22), (.36, 1.20, -.36)], (.050, .044, .050), 6)[0]; w = limb(p, [(0, 1.12, -.08), (0, 1.16, -.34)], (.135, .175), 4)[0]; return [Shape(np.minimum(d, w), lambda k: beaten(p[k], BRASS, .024, .32, 1.), lambda k: dents(p[k], .03) * .2, METAL)]
# ---- the hands of the clock
HD = {s: np.array(N.LEGS[0][3]) * [s, 1, 1] for s in (1, -1)}; HF = {1: frame(HD[1], unit(np.array([-.30, .05, 1.])), unit(np.array([.26, .96, .04]))), -1: frame(HD[-1], unit(np.array([.34, -.28, .90])), unit(np.array([-.46, .82, .30])))}
def hands(p):
    f = p[:, 0] > 0; q = np.where(f[:, None], HF[1][0](p), HF[-1][0](p)); v, u, w = q.T; au = np.abs(u); L = np.where(f, 1.42, 1.08); rg = np.where(f, .84, .58)
    shaft = np.maximum(au - np.interp(v, [-.55, 0, .6, 1.4], [.020, .038, .040, .022]), np.maximum(-.58 - v, v - L + .05)); o = np.hypot(u, v - rg) - .125; hole = .070 - np.hypot(u, v - rg); pet = np.hypot(au - .105, v - rg - .205) - .075; tipl = L - rg - .10; t = np.clip((v - rg - .08) / tipl, 0, 1); leaf = np.maximum(au - .012 - np.where(f, .066, .135) * np.sin(np.pi * np.clip(t, 0, 1)**.62)**.9 * (1 - .25 * t), np.maximum(rg + .05 - v, v - L)); tail_ = np.abs(np.hypot(u, v + .60) - .085) - .024; cres = np.maximum(np.hypot(u, v + .66) - .120, .104 - np.hypot(u, v + .735)); fl = np.minimum(np.minimum(np.minimum(shaft, o), np.minimum(leaf, tail_)), np.where(f, 9, pet)); fl = np.maximum(fl, hole); ho2 = np.where(f, -9, .032 - np.hypot(au - .105, v - rg - .205)); fl = np.maximum(fl, ho2); d = np.maximum(fl, np.abs(w) - .020 - .016 * np.clip(-fl / .03, 0, 1)) * .85 - .004; edge = step(-.016, -.006, fl)
    grip = np.minimum(np.hypot(np.hypot(u, w) - .058, np.abs(v) - .045) - .022, np.maximum(np.hypot(u, w) - .062, np.abs(v) - .050))
    return [Shape(d, lambda k: (lerp(beaten(p[k], BLUED * 1.15, .03, .24, .6), GLOW, .85 * edge[k]), .55 * edge[k]), lambda k: dents(p[k], .04) * .15, (.5, .22)), Shape(grip, lambda k: beaten(p[k], BRASS, .02, .32, 1.), None, METAL)]
HM = Move(P0.HO, np.eye(3), np.array(P0.HO) + [0, .02, .02], rot((1, 0, 0), -.06), 1.16)
def legbend(p): m = fold(p); D = np.array([limb(m, L, (.05, .05, .04, .03), 8)[0] for L in N.LEGS]); f = D[0] < D[1:].min(0); s = p[:, 0] > 0; return dict(leg_fl=f & s, leg_fr=f & ~s, leg_bl=~f & s, leg_br=~f & ~s)
def pt(*a): return np.array(a) + UPW
BONES = Bones(dict(neck=(None, pt(0, 1.05, .60), .10), head=('neck', pt(0, 1.04, .68), .12), jaw=('head', pt(.0, .95, .94), .06), leg_fl=(None, pt(.24, 1.04, .60), .20), leg_fr=(None, pt(-.24, 1.04, .60), .20), leg_bl=(None, pt(.27, 1.03, .20), .30), leg_br=(None, pt(-.27, 1.03, .20), .30), tail=(None, pt(0, 1.2, -.60), .0), tail_tip=('tail', pt(0, 3.5, -.9), .0)))
def parts():
    side = lambda p: dict(leg_fl=(p[:, 0] > 0) * 1., leg_fr=(p[:, 0] <= 0) * 1.); HL = Move(HM.a, HM.A, HM.b + UPW, HM.B, HM.s)
    return [forge('trunk', lift(N.trunk), (-.55, .7 + G, -.75), (.55, 1.55 + G, 1.12), .0084, 20000, 'body', soft=.004, detail=1.1, wear=(.1, .1)), carry(mon('head'), HL, 'head', faces=14000, detail=1.35), forge('legs', lift(N.legs), (-2.15, -.02, -1.95), (2.15, 2.9, 1.8), .0104, 44000, lift(legbend), soft=.004, detail=.9, wear=(.15, .15)), forge('case', lift(case), (-.65, .9 + G, -1.5), (.65, 4.05 + G, -.05), .0088, 52000, 'body', soft=.003, detail=1.25, wear=(.08, .12)), forge('bands', lift(seat_), (-.6, .9 + G, -.75), (.6, 1.5 + G, .15), .0080, 3000, 'body', detail=.9, wear=(.1, .1)), forge('hands', lift(hands), (-2.2, 1.2 + G, .8), (2.2, 3.7 + G, 2.3), .0080, 11000, side, soft=.003, detail=1.05, wear=(.12, .12))]
if __name__ == '__main__': run(parts, BONES, (), 3.9, faces=175000)
