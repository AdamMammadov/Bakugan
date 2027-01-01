"""
Molten Vitrok, Vitrok evolved: the scorpion reared up out of its own furnace. Eight iron legs carry it as before, but from the front of
the body stands a figure of blown glass, clear over the breast, the fire inside it to be seen; behind its head and shoulders curls a
great crest of drawn glass, every curl ending in a bead. It has two tails with a lamp on each, two pairs of arms, and in the smaller
pair the glassblower's own pipe with a gather of white-hot glass on the end.
"""
from creature import *
V = load(os.path.join(os.path.dirname(os.path.abspath(__file__)), 'vitrok.py'), 'glassworks')
NIGHT, RUBY, FLAME, AMBER, MILK, IRON, SOOT, TEAL, GLASS, MI, hot, iron, cane, murrine = (getattr(V, k) for k in ('NIGHT', 'RUBY', 'FLAME', 'AMBER', 'MILK', 'IRON', 'SOOT', 'TEAL', 'GLASS', 'MI', 'hot', 'iron', 'cane', 'murrine'))
A = {}
def mon(name):
    if not A: P = V.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
LOW = Move((0, .70, 0), np.eye(3), (0, .92, -.42), rot((1, 0, 0), .04), 1.16)
def hindcut(p): q = LOW.back(p); return np.maximum(q[:, 2] - .36, -9)
# ---- the figure of blown glass
TT = Tube([(0, .92, -.12), (0, 1.02, .16), (0, 1.30, .30), (0, 1.62, .30), (0, 1.96, .26), (0, 2.22, .30), (0, 2.40, .40)], (.40, .36, .235, .395, .345, .150, .150), [(0, 0, 1)] * 7, 12)
def figure(p):
    d, t, a, v = TT.at(p); hoop = np.minimum(np.abs(t - .335), np.minimum(np.abs(t - .735), np.abs(t - .06))) ; ribs = np.cos(a * 13 + 9 * t); d = d - .009 * ribs * step(.38, .46, t) * step(.80, .72, t); y = p[:, 1]; x = p[:, 0]
    up = y - 1.60; fl = np.abs(x + .03 * np.sin(up * 16)) / (.21 * np.interp(up, [-.26, -.08, .08, .34], [.55, 1, .62, .08])); win = step(1.35, 1.05, np.abs(a)) * step(.36, .42, t) * step(.74, .68, t)
    def blown(i):
        g = .14 + .10 * bumps(p[i], 3) + .18 * step(.40, .30, t[i]); c = hot(g); sw = a[i] / (2 * np.pi) * 6 + t[i] * 4.2; w, w2, w3 = cane(sw, .070), cane(sw + .5, .10), cane(sw + .24, .028); c = lerp(c, AMBER, .88 * w2); c = lerp(c, MILK, np.maximum(w, .9 * w3)); mc, on = murrine(p, i, .10, 7); low_ = step(.30, .24, t[i]); c = lerp(c, mc, on * low_ * .95)
        f = step(1.2, .2, fl[i] + .20 * bumps(p[i], 13)) * step(.36, .20, up[i]); gg = .52 + .46 * f; cl = hot(gg) * (1 - .20 * step(.0, -.8, ribs[i]) * (1 - f))[:, None]; e = step(.10, .5, win[i]); return lerp(c, cl, e), e * (.50 + .60 * f) + (1 - e) * (.25 * w2 + .2 * step(.40, .30, t[i]) * low_)
    cage = np.maximum(np.minimum(np.abs(np.abs(a) - 1.22) * .36, np.abs(np.abs(a) - .42) * .36) - .013, np.maximum(np.abs(d - .010) - .012, np.maximum(.335 - t, t - .735) * 1.2)); H = np.maximum(hoop * 1.6 - .030, np.abs(d - .008) - .024) - .006; n = np.round(a / (np.pi / 8)) * np.pi / 8; bolt = np.sqrt(((a - n) * .34)**2 + (hoop * 1.6)**2 + (d - .040)**2) - .018
    return [Shape(d, blown, None, GLASS), Shape(np.minimum(np.minimum(H, cage), bolt), lambda i: iron(p, i, .026), lambda i: dents(p[i], .026) * .4, MI)]
def lean(p): t = TT.at(p)[1]; n = step(.80, .92, t); return dict(neck=n)
# ---- the head it had, set up high
HM = Move((0, .80, .86), np.eye(3), (0, 2.50, .60), rot((1, 0, 0), .16), .98)
def headcut(p): q = HM.back(p); return .46 - q[:, 2]
# ---- the crest of drawn glass
def curls():
    g = np.random.default_rng(12); L, R = [], []
    for i in range(30):
        a = (i / 29 - .5) * 4.5; ring = i % 3; o = np.array([.20 * np.sin(a), 2.34 + .16 * np.cos(a) - .10 * ring, .20 - .10 * ring]); u = unit(np.array([np.sin(a), .85 * np.cos(a) + .12, -.42 - .16 * ring])); n = g.uniform(.80, 1.08) * (1.02 - .12 * ring) * (1 - .10 * abs(a) / 2.2); s = np.sign(np.sin(a)) or 1.; b = unit(np.cross(u, [0, .2, 1.])) * s * (1 if g.random() < .8 else -1); c = [o, o + u * n * .35 + b * .02, o + u * n * .70 + b * .10]; cen = o + u * n * .80 + b * .25; r0 = .155 * g.uniform(.85, 1.15); f0 = unit(c[-1] - cen)
        w = np.cross(f0, unit(np.cross(u, b))); sg = 1 if (w @ u) > 0 else -1
        for k in range(1, 9): th = k * .62 * sg; r = r0 * (1 - .085 * k); c.append(cen + (f0 * np.cos(th) + w * np.sin(th)) * r + np.array([0, 0, .018 * k * (1 if i % 2 else -1)]))
        L.append(c); R.append((.052, .050, .044, .036, .030, .026, .024, .040))
    return L, R
CR = Vines(*curls(), n=5)
def crest(p):
    d, t, w, g = CR.at(p)
    def drawn(k): tt = t[k]; b = rnd(w[k], 1); c = hot(.24 + .66 * step(.15, .95, tt) + .10 * (b - .5)); sw = (p[k] @ np.array([4., 5.5, 3.]) + tt * 9); c = lerp(c, MILK, .85 * cane(sw, .06) * step(.75, .55, tt) * (b > .35)); return lerp(c, TEAL * 1.2, step(.965, .975, tt) * (b < .30)), .85 * step(.30, 1., tt) + .06
    return [Shape(d, drawn, None, GLASS)]
# ---- two tails
TM = {s: Move((0, .84, -1.24), np.eye(3), (.20 * s, 1.10, -1.76), rot((0, 0, 1), -.40 * s) @ rot((0, 1, 0), -.36 * s), 1.06) for s in (1, -1)}
def wag(s, tip):
    def w(p): u = V.TB.at(TM[s].back(p))[1]; e = step(.50, .72, u); return dict(tail=1 - e, tail_tip=e)
    return w
# ---- the arms: the great pincers from the shoulders, a smaller pair below them for the pipe
AM = {s: Move((.30, .74, .84), np.eye(3), (.33 * s, 1.96, .30), np.diag([s, 1., 1.]) @ rot((0, 1, 0), .34) @ rot((1, 0, 0), .10), 1.22) for s in (1, -1)}
P0, P1 = np.array([.86, 1.02, .92]), np.array([-.92, 1.86, 1.12]); PX = unit(P1 - P0); HDS = {1: P0 + (P1 - P0) * .20, -1: P0 + (P1 - P0) * .60}
def smallarm(s):
    H = HDS[s]; a = [(.26 * s, 1.52, .36), (.60 * s if s > 0 else -.56, 1.30 if s > 0 else 1.40, .62), H - PX * 0 + [0, -.02, -.12]]
    def shapes(p):
        u, tu = limb(p, a[:2], (.052, .088, .056), 6); f, tf = limb(p, a[1:], (.056, .092, .050), 6); j = np.minimum(np.linalg.norm(p - a[1], axis=1) - .078, np.linalg.norm(p - a[2], axis=1) - .070); g = melt(ellipsoid(p, H + [0, -.01, -.085], (.085, .075, .050)), grasp(p, H, PX, .030, .030, 3, .062), .015); th = np.where(u < f, tu, 1 + tf)
        return [Shape(np.minimum(u, f), lambda i: (lerp(hot(.16 + .28 * np.abs(np.sin(np.pi * th[i]))**3), MILK, cane(th[i] * 4 + .06 * np.sin(p[i] @ [30., 22, 0]), .06)), .10), None, GLASS), Shape(j, lambda i: iron(p, i, .026), lambda i: dents(p[i], .026) * .4, MI), Shape(g, lambda i: (hot(.12 + .10 * bumps(p[i], 8)), .03), None, GLASS)]
    return shapes
def pipe(p):
    q = p - P0; h = q @ PX; L = np.linalg.norm(P1 - P0); r = np.linalg.norm(q - h[:, None] * PX, axis=1); d = np.maximum(r - .024 - .010 * step(.10, .04, h) - .005 * step(.985, .995, np.abs(np.cos(h * 9))), np.abs(h - L / 2) - L / 2); wd = np.maximum(r - .036, np.abs(h - .27) - .17); o = p - P1 - PX * .13; hh = o @ PX; rr = np.linalg.norm(o - hh[:, None] * PX, axis=1); an = p @ np.array([5., 9, 4.]); G = spun(rr, hh, [(0, -.20), (.045, -.20), (.120, -.13), (.205, .0), (.215, .10), (.160, .215), (.070, .275), (0, .285)]) - .010 * np.sin(hh * 22 + 3 * np.arctan2(o[:, 1], o[:, 0]))
    return [Shape(d, lambda i: iron(p, i, .024), lambda i: dents(p[i], .024) * .3, MI), Shape(wd, lambda i: ramp(np.clip(.5 + .4 * strands(p[i], np.tile(PX, (len(i), 1)), 40, 7), 0, 1), (92, 52, 28), (150, 96, 52)), None, (0, .7)), Shape(G * .9, lambda i: (hot(np.clip(.98 - .34 * step(-.06, -.20, hh[i]) - .10 * bumps(p[i], 9) - .16 * step(.18, .28, hh[i]), 0, 1)), 1.05), None, GLASS)]
BONES = Bones(dict(neck=(None, (0, 2.24, .30), .30), head=('neck', (0, 2.42, .42), .30), jaw=('head', (0, 2.40, .70), .2), leg_fl=(None, (.33, 1.96, .30), .30), leg_fr=(None, (-.33, 1.96, .30), .30), leg_bl=(None, LOW.on((.36, .70, .0)), .30), leg_br=(None, LOW.on((-.36, .70, .0)), .30), tail=(None, (0, 1.10, -1.7), .30), tail_tip=('tail', (0, 2.2, -2.5), .35)))
def parts():
    P = [carry(mon('trunk'), LOW, 'body', 'hind', faces=21000, cut=hindcut, detail=1.1), forge('figure', figure, (-.7, .5, -.6), (.7, 2.6, .9), .0088, 21000, lean, soft=.005, detail=1.35, wear=(0, .15)), carry(mon('trunk'), HM, 'head', 'head', faces=14000, cut=headcut, detail=1.4), carry(mon('fangs'), HM, 'jaw', faces=4000), forge('crest', crest, (-1.6, 1.8, -1.2), (1.6, 3.8, .5), .0088, 27000, 'neck', soft=.004, detail=1., wear=(0, .10)), forge('pipe', pipe, (-1.4, .9, .7), (1., 2.3, 1.4), .0076, 11000, 'body', soft=.004, detail=1.1, wear=(.2, .25))]
    for s, e in ((1, 'l'), (-1, 'r')):
        P += [carry(mon(k + e), LOW, b, faces=7000) for k, b in (('legs_f', 'body'), ('legs_b', 'leg_b' + e))]; P += [carry(mon('tail'), TM[s], wag(s, 0), 'tail_' + e, faces=11000), carry(mon('lamp'), TM[s], 'tail_tip', 'lamp_' + e, faces=8000), carry(mon('claw_l'), AM[s], 'leg_f' + e, 'claw_' + e, faces=12000), forge('arm_' + e, smallarm(s), (-1.2, .9, .1), (1.2, 2.1, 1.4), .0080, 5000, 'body', soft=.005, detail=1., wear=(.1, .2))]
    return P
if __name__ == '__main__': run(parts, BONES, (), 3.5, faces=178000)
