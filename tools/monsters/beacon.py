"""
Beacon Borealdur, Borealdur evolved: the lighthouse fell into the sea in the long storm, and the bear carried the light ashore on its
own head. It wears the lantern room for a crown, glass, gallery and copper roof, with the flame burning; a cloak cut from the sails
of the boats it has brought home, the signal flags still on their lines; and it stands with both paws on the great anchor, and waits.
"""
from creature import *
HERE = os.path.dirname(os.path.abspath(__file__)); P0 = load(os.path.join(HERE, 'borealdur.py'), 'keeper0'); N = load(os.path.join(HERE, 'borealdur.py'), 'warden')
FUR0, FUR1, FUR2, BLACK, BRASS, IRON, LEATH, NAVY, WOOL, RED, GLASS, FLAME, METAL, HO = (getattr(N, k) for k in ('FUR0', 'FUR1', 'FUR2', 'BLACK', 'BRASS', 'IRON', 'LEATH', 'NAVY', 'WOOL', 'RED', 'GLASS', 'FLAME', 'METAL', 'HO')); SAIL, VERDI, YEL = np.array([238, 226, 196.]), np.array([92, 168, 146.]), np.array([240, 190, 60.])
A = {}
def mon(name):
    if not A: L = P0.parts(); fitted(L); A.update({q.name: q for q in L})
    return A[name]
# ---- broader, both paws before it on the anchor
N.TR = (.42, .56, .55, .50, .30); HY, HZ = 1.62, .96; HND = {s: np.array([.26 * s, HY, HZ]) for s in (1, -1)}; XA = np.array([1., 0, 0])
N.ARML = [(.48, 1.98, .02), (.90, 1.48, .30), (.30, HY - .05, HZ - .12)]; N.ARMR = [(-.48, 1.98, .02), (-.90, 1.48, .30), (-.30, HY - .05, HZ - .12)]; N.HAL, N.HAR = np.array(N.ARML[2]) + [0, .02, -.02], np.array(N.ARMR[2]) + [0, .02, .04]
N.LEG = {1: [(.26, .92, -.06), (.44, .52, .12), (.44, .12, .06)], -1: [(-.26, .92, -.06), (-.45, .54, .0), (-.47, .12, -.14)]}
N.fingers = lambda p: np.minimum(grasp(p, HND[1], XA, .046, .050, 4, .084), grasp(p, HND[-1], XA, .046, .050, 4, .084))
S1 = unit(np.cross(N.AX, unit(np.array([.10, .55, .83])))); S2 = np.cross(N.AX, S1); AK = .93; AM = Move(N.AO, np.stack([S2, S1, N.AX], 1), (0, HY - .52 * AK, HZ), np.array([[0, 1., 0], [0, 0, -1.], [1., 0, 0]]), AK)
# ---- the lantern room
LO, LU = HO + [0, .225, -.05], unit(np.array([0, .99, -.10])); lin, LM = frame(LO, LU, (1, 0, 0))
def lantern(p):
    q = lin(p); x, y, h = q.T; r = np.hypot(x, y); a = np.arctan2(y, x); k8 = np.round(a / (np.pi / 4)) * np.pi / 4; k12 = np.round(a / (np.pi / 6)) * np.pi / 6
    base = spun(r, h, [(0, -.09), (.150, -.08), (.180, -.02), (.240, .030), (.365, .052), (.372, .088), (.270, .092), (.262, .125), (0, .13)]) - .004; post = np.maximum(np.hypot(r * np.sin(a - k12), r - .345) - .0105, np.abs(h - .145) - .07); rail = np.minimum(np.hypot(r - .345, h - .212) - .0140, np.hypot(r - .345, h - .150) - .0085)
    prism = np.abs(((h - .13) / .0575) % 1 - .5) * 2; bull = np.exp(-((h - .345) / .060)**2); gl = np.maximum(r - .226 - .020 * (1 - prism) * (1 - bull) - .032 * bull, np.abs(h - .340) - .215) * .8; mul = np.maximum(np.hypot(r * np.sin(a - k8), r - .252) - .0155, np.abs(h - .340) - .22); hoops = np.min([np.hypot(r - .252, h - c) - .0150 for c in (.135, .262, .428, .552)], 0)
    rib = np.abs(r * np.sin(a - k8)); roof = spun(r, h, [(0, .55), (.315, .552), (.325, .580), (.262, .625), (.175, .715), (.090, .778), (.060, .800), (.060, .835), (.085, .850), (.075, .875), (0, .885)]) - .004; roof = roof - .012 * np.exp(-(rib / .013)**2) * (h > .60) * (h < .78); ball = np.linalg.norm(q - [0, 0, .925], axis=1) - .052; bm = base; m = np.minimum(np.minimum(np.minimum(base, post), np.minimum(rail, mul)), np.minimum(hoops, ball))
    strap = np.full(len(p), 9.); mm = fold(p); st = limb(mm, [HO + [.16, .24, .0], HO + [.268, .06, .02], HO + [.215, -.17, .06], HO + [.0, -.245, .12]], (.020, .020, .020, .020), 9)[0]
    def glass(k): t = np.abs(h[k] - .345) / .21; c = ramp(np.clip(t, 0, 1), FLAME * 1.02, (250, 255, 224), GLASS * 1.05, (96, 200, 196)); c = lerp(c, np.array([24, 96, 112.]), .50 * step(.55, .95, prism[k]) * (1 - bull[k])); return c, np.clip(1.15 - .75 * t, .30, 1.15)
    def copper(k): return lerp(beaten(p[k], (176, 104, 62), .03, .35), VERDI, np.clip(.62 + .5 * bumps(p[k], 5) + .3 * speck(p[k], 14) - .9 * np.exp(-(rib[k] / .016)**2), 0, 1))
    return [Shape(gl, glass, lambda k: .5 * step(.75, .98, prism[k]), (0, .06)), Shape(m, lambda k: beaten(p[k], BRASS, .022, .35, 1.), lambda k: dents(p[k], .025) * .25, METAL), Shape(roof, copper, lambda k: dents(p[k], .03) * .3, (.3, .55)), Shape(st, LEATH, None, (0, .6))]
# ---- the cloak of sails
CA = 1.34
def cape(p):
    x, y, z = p[:, 0] / 1.12, p[:, 1], p[:, 2] - .06; a = np.arctan2(x, -z); r = np.hypot(x, z); t = np.clip((2.12 - y) / 1.9, 0, 1); R = np.interp(y, [.05, .5, 1.0, 1.5, 1.9, 2.08, 2.24], [1.10, .98, .86, .74, .61, .50, .34]) + (.010 + .060 * t) * np.cos(a * 9 + .6 * np.sin(a * 2)) + .012 * np.sin(y * 7 + a * 3); hem = .10 + .05 * np.sin(a * 4 + 1) + .02 * np.cos(a * 9); e = np.minimum(np.minimum((CA + .10 * t - np.abs(a)) * r, y - hem), 2.22 - y); d = np.maximum(np.abs(r - R) * .80 - .013, -e * .9); cord = np.hypot(np.maximum(np.abs(e) - .0, 0), r - R) - .024; s = a * .95; sm = np.abs(((s / .36) % 1) - .5) * .36; sm = .18 - sm; hz = np.abs(y - .62 - .01 * np.sin(a * 6)); hz = np.minimum(hz, np.abs(y - 1.66)); out = r > R
    u, v = s, y - 1.16; rr = np.hypot(u, v); th = np.arctan2(u, v); w8 = ((th + np.pi / 8) % (np.pi / 4)) - np.pi / 8; L8 = np.where(np.round(th / (np.pi / 4)) % 2 == 0, .36, .27); star_ = rr * np.cos(w8) + np.abs(rr * np.sin(w8)) * 3.1 - L8; rings_ = np.minimum(np.abs(rr - .395), np.abs(rr - .430)) - .006; pt = [(-.62, .48, .13, .10, NAVY * 1.5), (.70, 1.02, .10, .14, np.array([196, 168, 124.])), (.30, .36, .11, .09, RED * .92)]
    def paint(k):
        c = SAIL * (.95 + .06 * bumps(p[k], 3.5) + .05 * speck(p[k], 30))[:, None]; c = lerp(c, SAIL * [.80, .74, .62], .55 * step(.45, .0, y[k] + .12 * bumps(p[k], 4))); on = out[k]; c = np.where((on & (rings_[k] < 0))[:, None], NAVY * 1.25, c); c = np.where((on & (star_[k] < 0))[:, None], np.where((w8[k] > 0)[:, None], NAVY * 1.15, np.where((np.round(th[k] / (np.pi / 4)) % 2 == 0)[:, None], RED, VERDI * .9)), c)
        for a_, y_, w, h, C_ in pt: bx = np.maximum(np.abs(s[k] - a_) - w, np.abs(y[k] - y_) - h); c = np.where((bx < 0)[:, None], C_ * (.95 + .08 * speck(p[k], 40))[:, None], c); c = np.where(((np.abs(bx + .012) < .004) & (np.sin((s[k] + y[k]) * 190) > 0))[:, None], WOOL * .92, c)
        q = np.minimum(sm[k], hz[k]); return lerp(c, SAIL * .62, .7 * step(.006, .002, np.abs(q - .012)) * (np.sin(y[k] * 170 + s[k] * 170) > -.2))
    return [Shape(d, paint, lambda k: .55 * step(.007, .002, np.minimum(sm[k], hz[k])), (0, .92)), Shape(cord, lambda k: ramp(np.clip(.5 + .5 * np.sin((y[k] + a[k]) * 95), 0, 1), np.array([136, 100, 60.]), np.array([206, 170, 112.])), lambda k: .6 * step(.1, -.7, np.sin((y[k] + a[k]) * 95)), (0, .85))]
def clasp(p):
    """The rope that ties the cloak across its chest, with a brass ring at either shoulder, and the signal flags on their lines."""
    C = curve([(-.60, 2.00, -.08), (-.56, 2.06, .20), (-.34, 1.96, .46), (0, 1.88, .575), (.34, 1.96, .46), (.56, 2.06, .20), (.60, 2.00, -.08)], 14); d, tw = rope(p, C, .036, 46); rg = np.full(len(p), 9.); m = fold(p); o = np.array([.56, 2.06, .20]); q = m - o; rg = np.hypot(np.hypot(q[:, 1], q[:, 2]) - .070, q[:, 0] - .035) - .020
    F = np.full(len(p), 9.); U, V, I = np.zeros(len(p)), np.zeros(len(p)), np.zeros(len(p), int); ln = F.copy()
    for j, c in enumerate(LINES):
        ln = np.minimum(ln, chain(p, c, np.full(len(c), .010))[0]); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))]; n = 4
        for i in range(n):
            f = (i + .62) / (n + .2) * s[-1]; at_ = lambda g: np.array([np.interp(g, s, c[:, k]) for k in range(3)]); a, b = at_(f - .078), at_(f + .078); x = unit(b - a); dn = unit(np.array([.10 * np.sin(i * 2 + j), -1., -.10])); dn = unit(dn - (dn @ x) * x); nn = np.cross(x, dn); q = p - (a + b) / 2; u, v, w = q @ x, q @ dn, q @ nn; w = w + .022 * np.sin(v * 22 + i) * np.clip(v / .18, 0, 1); e = np.maximum(np.maximum(np.abs(u) - .080, np.maximum(-v, v - .185 - .0)), np.abs(w) - .0075) * .9; g = e < F; F = np.where(g, e, F); U, V, I = np.where(g, u / .080, U), np.where(g, v / .185, V), np.where(g, j * n + i, I)
    def flags(k):
        u, v, i = U[k], V[k] * 2 - 1, I[k] % 8; W = WOOL; Cn = np.stack([np.broadcast_to(a, (len(k), 3)) for a in (np.where((np.abs(u) + np.abs(v) < .95)[:, None], RED, W), np.where(((u * v) > 0)[:, None], YEL, RED), np.where((np.abs(v) < .34)[:, None], W, NAVY * 1.5), np.where((np.hypot(u, v) < .52)[:, None], NAVY * 1.5, YEL), np.where((np.floor((u + 1) * 1.99) % 2 == np.floor((v + 1) * 1.99) % 2)[:, None], NAVY * 1.5, W), np.where((u > v)[:, None], YEL, RED), np.where((np.maximum(np.abs(u), np.abs(v)) < .42)[:, None], RED, np.where((np.maximum(np.abs(u), np.abs(v)) < .74)[:, None], W, NAVY * 1.5)), np.where((np.floor((v + 1) * 2.49) % 2 == 0)[:, None], YEL, NAVY * 1.5))]); return Cn[i, np.arange(len(k))] * (.95 + .07 * speck(p[k], 30))[:, None]
    return [Shape(d, lambda k: ramp(np.clip(.5 + .5 * tw[k], 0, 1), np.array([136, 100, 60.]), np.array([216, 182, 124.])), lambda k: np.clip(-.8 * tw[k], 0, 1), (0, .85)), Shape(rg, lambda k: beaten(p[k], BRASS, .02, .35, 1.), None, METAL), Shape(F, flags, None, (0, .9)), Shape(ln, np.array([196, 160, 104.]), None, (0, .85))]
g0 = lambda a: LO + LM @ np.array([.345 * np.sin(a), -.345 * np.cos(a), .212])
LINES = [curve([g0(.95 * s) * [1, 1, 1], np.array([.60 * s, 2.58, .36]), np.array([.80 * s, 2.24, .20]), np.array([.62 * s, 2.03, -.06])], 16) for s in (1, -1)]
CH = curve([(0, HY + .18, HZ + .02), (.10, HY - .02, HZ + .15), (.17, HY - .40, HZ + .16), (.08, HY - .72, HZ + .10), (-.10, HY - .92, HZ + .09), (-.20, HY - 1.16, HZ + .12)], 14)
def chains(p): N.CH = CH; return N.chainmail(p)
BONES = Bones(dict(neck=(None, (0, 2.10, .06), .20), head=('neck', (0, 2.36, .18), .20), jaw=('head', (0, 2.4, .4), .0), leg_fl=(None, N.ARML[0], .10), leg_fr=(None, N.ARMR[0], .10), leg_bl=(None, N.LEG[1][0], .34), leg_br=(None, N.LEG[-1][0], .34), tail=(None, (0, 2.05, -.50), .20), tail_tip=('tail', (0, 1.0, -.80), .30)))
def sway(p): t = step(1.95, 1.5, p[:, 1]) * step(-.15, -.45, p[:, 2]); e = step(1.2, .6, p[:, 1]); return dict(tail=t * (1 - e), tail_tip=t * e)
def parts():
    ru = lambda q: (q[:, 1] < 1.0) & (q[:, 1] > .30) & (q[:, 2] > -.35); arm = lambda q: (np.abs(q[:, 0]) > .58) & (q[:, 1] > 1.25) & (q[:, 2] < .55)
    return [forge('pelt', N.pelt, (-1.3, 0, -.9), (1.3, 2.6, 1.3), .0124, 34000, N.bend, detail=.85, wear=(0, .05)), carry(mon('head'), Move(HO, np.eye(3), HO, np.eye(3), 1.0), 'head', faces=17000, detail=1.45), N.shag('thighs', ru, .17, 3, ((-.9, .25, -.7), (.9, 1.05, .6)), ((-1.1, .0, -1.), (1.1, 1.3, .9)), 12000, N.bend), N.shag('sleeves', arm, .17, 5, ((-1.25, 1.2, -.3), (1.25, 2.2, .6)), ((-1.4, .95, -.5), (1.4, 2.4, .9)), 12000, N.bend), carry(mon('cowl'), Move((0, 2.22, .13), np.eye(3), (0, 2.22, .13), np.eye(3), 1.04), 'neck', faces=16000, detail=1.6), forge('harness', N.harness, (-.8, .75, -.75), (.8, 2.35, .75), .0086, 9000, 'body', soft=.004, detail=.9, wear=(0, .15)),
        forge('lantern', lantern, (-.45, 2.25, -.5), (.45, 3.85, .75), .0070, 26000, 'head', soft=.003, detail=1.25, wear=(.1, .15)), forge('cape', cape, (-1.45, .0, -1.35), (1.45, 2.35, .4), .0120, 24000, sway, soft=.003, detail=1., wear=(0, .10)), forge('clasp', clasp, (-1.1, 1.75, -.3), (1.1, 3.0, .8), .0076, 11000, 'body', soft=.003, detail=1., wear=(0, .08)), carry(mon('anchor'), AM, 'body', faces=10000, detail=.95), forge('chain', chains, (-.5, .25, .8), (.5, 2.0, 1.35), .0074, 7000, 'body', detail=.8, wear=(.2, .25))]
if __name__ == '__main__': run(parts, BONES, (), 3.8, faces=178000)
