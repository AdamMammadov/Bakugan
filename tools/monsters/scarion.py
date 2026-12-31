"""
Scarion, the horned scarab of light: a beetle on six legs under a shell of pearl enamel let into gold. Two great horns arch
forward from its shoulders, hung with gold beads beneath, a third of solid gold curls up from its nose; light leaks from the
seam where its wing cases meet. Tawny bristles stand in the joints of the shell, as they do on any big beetle.
"""
from creature import *

PEARL, MILK, SHADE = np.array([232, 228, 218.]), np.array([246, 243, 235.]), np.array([186, 178, 166.])
GOLD, UMBER, NIGHT, TAN = np.array([222, 168, 62.]), np.array([74, 52, 40.]), np.array([30, 22, 20.]), np.array([176, 126, 66.])
CYAN, SUN = np.array([116, 230, 255.]), np.array([255, 218, 128.]); MG, GLAZE, HORN = (.70, .30), (.04, .24), (.08, .36)

# ---- skins
CRACK = grain(.17, 8); PIT = grain(.026, 3)
def enamel(d, p, dark=None, ln=None, gild=None):
    """Pearl enamel over the shell: a slow warm and cool shimmer, hairline cracks, thin at the edges. dark, gild: 0..1, shade and gold let into it."""
    h, i = CRACK.at(p); c0 = (1 - step(.0012, .0040, h)) * (rnd(i, 4) > .80)
    def paint(m):
        k = bumps(p[m], 4.2); c = ramp(np.clip(.55 + .32 * k + .10 * speck(p[m], 11), 0, 1), SHADE * 1.10, PEARL, MILK) + np.array([-4, 0, 7.]) * bumps(p[m][:, [2, 0, 1]], 3.1)[:, None]; c = lerp(c, SHADE * .62, .42 * c0[m])
        if dark is not None: c = lerp(c, (126, 100, 74), .75 * dark[m])
        if gild is not None: c = lerp(c, beaten(p[m], GOLD, .02, .15, 0), gild[m])
        return np.clip(c, 0, 255)
    def rel(m): r = .30 * c0[m] + .06 * step(0, .6, speck(p[m], 30)); return r if ln is None else np.maximum(r, ln[m])
    return Shape(d, paint, rel, GLAZE)
def gold(d, p, s=.040): return Shape(d, lambda m: lerp(beaten(p[m], GOLD, s, .06, 0), GOLD, .45 + 0 * m), lambda m: dents(p[m], s) * .22, MG)
def chitin(d, p, ln=None, col=UMBER):
    """The bare beetle under the enamel: brown horn, pitted all over, glossy."""
    n, i = PIT.near(p); q = 1 - step(.0045, .0085, n); return Shape(d, lambda m: ramp(np.clip(.5 + .35 * bumps(p[m], 5) + .12 * speck(p[m], 24), 0, 1), col * .62, col, col * 1.45) * (1 - .4 * q[m])[:, None], lambda m: np.maximum(.55 * q[m], 0 if ln is None else ln[m]), HORN)

# ---- the shell of its back
def case(p):
    """How far off the wing cases' curved face."""
    m = fold(p); d = ellipsoid(p, (0, .74, -.46), (.655, .565, .86)); return melt(d, ellipsoid(m, (.34, .93, -.02), (.27, .25, .26)), .16)
def low(p): return .655 + .10 * step(-.2, -1.25, p[:, 2]) + .05 * step(-.1, .1, p[:, 2])
def front(p): return p[:, 2] - .085 + .16 * np.clip(np.abs(p[:, 0]) - .12, 0, 1) - .12 * (p[:, 1] - 1.1)
def cases(p):
    m = fold(p); x, y, z = m.T; e = case(p) + .030 * np.exp(-(x / .045)**2); s = np.arctan2(x / .655, (y - .60) / .62); n = 5.0; w = s * n; f = np.abs(w - np.round(w)); i = np.round(w); tail_ = step(-1.24, -1.02, z) * step(.08, -.10, front(p)); stria = (1 - step(.05, .17, f)) * (i > 0) * (i < 8) * tail_; dot = 1 - step(.010, .017, np.hypot(f * .11, ((z / .052 + i * .5) % 1 - .5) * .052)); e = e + .014 * stria
    cut = np.maximum(np.maximum(low(p) - y, front(p)), .007 - x); d = np.maximum(np.abs(e + .024) - .030, cut) * .85; band = step(.030, .012, np.abs(np.abs(s - .905) - .0) * .30 + .02 * bumps(p, 9)) * tail_; rimd = np.hypot(np.maximum(np.abs(e + .012) - .008, 0), np.maximum(low(p) - y, front(p)) + .004) - .023; rimd = np.maximum(rimd, .010 - x); seam = np.maximum(np.hypot(e + .004, x - .020) - .0125, np.maximum(low(p) - y, front(p) + .02))
    light = np.maximum(np.maximum(x - .012, np.abs(e + .040) - .012), np.maximum(low(p) - y + .03, front(p) + .03)); return [enamel(d, p, .9 * stria * dot + .22 * stria, np.maximum(.9 * stria * dot, .3 * stria), band * (1 - .8 * stria)), gold(np.minimum(rimd, seam), p), Shape(light, lambda k: (np.tile(SUN, (len(k), 1)), .95), None, (0, .5))]
def belly(p):
    """Under the shell: the beetle itself, ringed, each ring edged with gold."""
    d = melt(ellipsoid(p, (0, .72, -.46), (.56, .36, .80)), ellipsoid(p, (0, .72, .34), (.44, .31, .42)), .12); y, z = p[:, 1], p[:, 2]; v = (z + 1.3) / .165 + .25 * (y - .6); f = v % 1; on = z < .12; ring = np.abs(np.where(f > .5, f - 1, f)); d = d + .020 * (1 - step(0, .16, ring)) * on; g = (np.abs(f - .16) < .055) * on * (y < .70); S = chitin(d, p, .8 * (1 - step(0, .12, ring)) * on); was = S.col; S.col = lambda m: lerp(was(m), beaten(p[m], GOLD, .02, .3, 0), g[m] * 1.); return [S]
OPEN = np.array([0, .700, .905]); OR = .315
def shield(p):
    m = fold(p); d = ellipsoid(p, (0, .80, .335), (.60, .455, .455)); d = melt(d, ellipsoid(m, (.265, 1.12, .335), (.20, .17, .21)), .12); return melt(d, ellipsoid(m, (.455, .80, .45), (.17, .17, .24)), .08) + .030 * np.exp(-((m[:, 0]) / .07)**2) * step(.9, 1.1, p[:, 1])
def pronotum(p):
    """The shield of its shoulders: a hollow in front for the head, a gold bead all round, gold let in along the bead."""
    m = fold(p); x, y, z = m.T; e = shield(p); hole = OR - np.linalg.norm((p - OPEN) * [1, 1.02, .9], axis=1); rear = -.030 - z + .10 * np.clip(x - .1, 0, 1) - .05 * (y - .9); under = .520 + .14 * step(.35, -.05, z) - y; cut = np.maximum(np.maximum(hole, rear), under); d = np.maximum(np.maximum(e, -e - .075), cut) * .88; line = np.abs(cut + .085 + .012 * bumps(p, 6)); gild = 1 - step(.008, .017, line); arc = np.abs(np.hypot(x - .02, (z - .34) * .9) - .120 - .06 * x) ; g2 = (1 - step(.008, .016, arc)) * (y > 1.02) * (x < .13)
    rimd = np.hypot(np.maximum(np.abs(e + .014) - .010, 0), cut + .004) - .024; return [enamel(d, p, None, .5 * np.maximum(gild, g2), np.maximum(gild, g2)), gold(rimd, p)]
def scute(p):
    """The little shield between the wing cases, with a stone in it."""
    q = p - [0, 0, -.050]; u, w = q[:, 2], case(p) + .010; d = poly(q[:, 0], u, [(-.105, .06), (.105, .06), (.050, -.07), (0, -.155), (-.050, -.07)]); g = np.maximum(np.maximum(d - .010, np.abs(w) - .026 + .10 * np.maximum(d + .025, 0)), .9 - p[:, 1]); st = ellipsoid(np.c_[q[:, 0], np.where(p[:, 1] > .9, w, 9), u], (0, .024, -.005), (.040, .026, .052)); return [gold(g, p), Shape(st, lambda m: (ramp(np.clip(.5 + .5 * bumps(p[m], 14), 0, 1), CYAN * .7, CYAN, (220, 250, 255)), .8), None, (0, .08))]

# ---- the great horns
HB = Tube([(.285, 1.10, .330), (.345, 1.36, .260), (.400, 1.60, .340), (.420, 1.735, .600), (.400, 1.715, .905), (.350, 1.545, 1.150), (.305, 1.375, 1.235)], (.165, .118, .112, .108, .098, .078, .056), [(0, .2, -1), (.1, .2, -1), (.1, .8, -.6), (.1, 1, 0), (.1, .9, .4), (.1, .5, .85), (0, .2, 1)], 12)
def horn(p):
    d, u, a, v = HB.at(p); ca = np.cos(a); keel = step(.80, 1., ca); body_ = d - .016 * keel * step(.08, .25, u) * step(.98, .8, u) + .012 * np.exp(-((np.abs(a) - 1.05) / .16)**2) * step(.10, .22, u) * step(.86, .78, u); tip = d - .013; tip = np.maximum(tip, (.835 - u) * 1.9); ringb = np.min([np.hypot(np.maximum(d - .010, -.02), (u - k) * 1.9) - .020 for k in (.115, .832)], 0); root = 1 - step(.06, .115, u); gild = (1 - step(.10, .19, np.abs(np.abs(a) - 1.05))) * step(.14, .19, u) * step(.82, .78, u); grow = np.abs((v * 2.1) % 1 - .5) * 2; g = (1 - step(0, .22, grow)) * step(.12, .2, u) * step(.62, .35, u)
    T = np.linspace(.36, .80, 7); C, N_, W_ = HB.on(T, 0 * T + np.pi, .012); R = np.linspace(.060, .036, 7); beads = np.min([sphere(p, c, r) for c, r in zip(C, R)], 0); cups = np.min([np.maximum(np.linalg.norm(p - c + n * r * .72, axis=1) - r * .86, (p - c) @ n + r * .30) for c, n, r in zip(C, N_, R)], 0); S = enamel(body_, p, .5 * g, .45 * g, gild); was = S.col; S.col = lambda m: lerp(was(m), UMBER * (1 + .2 * speck(p[m], 20))[:, None], .9 * root[m]); return [S, gold(np.minimum(np.minimum(tip, ringb), cups), p), Shape(beads, lambda m: ramp(np.clip(.5 + .4 * bumps(p[m], 8) + .1 * speck(p[m], 30), 0, 1), GOLD * .72, GOLD, SUN), None, (.72, .20))]
CHEEK = Tube([(.470, .80, .52), (.590, .800, .690), (.625, .855, .850), (.600, .945, .955)], (.105, .080, .062, .042), [(1, .2, 0), (1, .3, .1), (1, 0, .2), (1, 0, .2)], 10)
def spur(p): d, u, a, v = CHEEK.at(p); tip = np.maximum(d - .010, (.70 - u) * .62); return [enamel(d, p, (1 - step(0, .2, np.abs((v * 1.6) % 1 - .5) * 2)) * .4 * step(.6, .4, u)), gold(np.minimum(tip, np.hypot(np.maximum(d - .008, -.02), (u - .69) * .62) - .015), p, .02)]

# ---- the head
HC = np.array([0, .690, .800]); NOSE = Tube([(0, .735, .930), (0, .725, 1.100), (0, .800, 1.265), (0, .960, 1.350), (0, 1.150, 1.345), (0, 1.275, 1.290)], (.120, .094, .080, .066, .052, .038), [(0, -1, 0), (0, -1, .5), (0, -.5, 1), (0, 0, 1), (0, .2, 1), (0, .4, 1)], 12)
EYE = np.array([.178, .730, .842]); ein, EM = frame(EYE, unit(np.array([.78, .26, .57])), (0, 1., 0)); FAC = grain(.017, 12)
def skull(m): d = melt(ellipsoid(m, (0, .690, .800), (.205, .170, .205)), ellipsoid(m, (0, .635, .950), (.150, .090, .115)), .07); return d
def head(p):
    m = fold(p); x, y, z = m.T; d = skull(m); q = ein(m); r = np.hypot(q[:, 0], q[:, 1] * 1.10); d = np.maximum(d, .066 - np.linalg.norm(m - EYE, axis=1)); S = chitin(d, p); eye = ellipsoid(q, (0, 0, .004), (.076, .070, .052)); fd, fi = FAC.at(p); ring = np.hypot(r - .083, q[:, 2] - .002) - .017; brow = np.maximum(np.maximum(np.abs(d - .014) - .014, np.maximum(.755 - y - .20 * np.clip(z - .8, 0, 1), .770 - z)), .100 - r); brow = np.maximum(brow, z - .985)
    lip = np.maximum(ellipsoid(m, (0, .640, .985), (.140, .040, .110)), .555 - y); ed = np.maximum(np.abs(ellipsoid(m, (0, .640, .985), (.140, .040, .110))) - .010, np.abs(y - .640) - .012)
    # mouth: two blunt mandibles and the feelers hanging by them
    man = limb(m, [(.085, .585, .955), (.105, .560, 1.040), (.050, .552, 1.095)], (.042, .038, .026), 5)[0]; pal = limb(m, [(.105, .560, .930), (.150, .500, .985), (.150, .455, 1.030)], (.020, .018, .016), 5)[0]; ball = sphere(m, (.150, .440, 1.042), .036)
    a0 = limb(m, [(.165, .665, .955), (.245, .670, 1.020), (.300, .700, 1.070)], (.022, .020, .019), 5)[0]; club = np.min([ellipsoid(frame(np.array([.318, .712, 1.088]), unit(np.array([.75, .25 + k, .55])), (0, 1., 0))[0](m), (0, 0, .050), (.040, .013, .062)) for k in (-.55, 0., .55)], 0)
    face = Shape(eye, lambda k: (ramp(np.clip(.25 + .5 * step(0, .006, fd[k]) + .25 * np.clip((q[k, 0] + q[k, 1]) / .07, -1, 1), 0, 1), CYAN * .35, CYAN * .85, CYAN, (226, 252, 255)), .20 + .65 * step(0, .006, fd[k])), lambda k: .5 * (1 - step(0, .005, fd[k])), (0, .10)); return [S, enamel(np.minimum(brow, lip), p), gold(np.minimum(np.minimum(ring, ed), np.minimum(ball, club)), p, .018), chitin(np.minimum(np.minimum(man, pal), a0), p), face]
def nose(p):
    """Solid gold, ringed at its root like any horn that grew."""
    d, u, a, v = NOSE.at(p); w = (v * 1.55) % 1; ring = np.abs(w - .5) * 2; k = step(.60, .30, u); d = d - .010 * step(.2, .8, ring) * k + .010 * np.exp(-(np.sin(a) / .22)**2) * (np.cos(a) < 0) * step(.25, .4, u); S = gold(d, p, .034); was, rel = S.col, S.ln; S.col = lambda m: was(m) * (1 - .45 * (1 - step(0, .35, ring[m])) * k[m] + .15 * step(.6, 1., u[m]))[:, None]; S.ln = lambda m: np.maximum(rel(m), .8 * (1 - step(0, .28, ring[m])) * k[m]); return [S]

# ---- the legs: hip, knee, ankle, foot
LEGS = dict(f=[(.30, .60, .46), (.745, .830, .720), (.960, .235, .905), (1.040, .060, 1.090)], m=[(.40, .60, -.02), (.930, .850, .010), (1.200, .235, .030), (1.390, .060, .075)], b=[(.34, .62, -.52), (.800, .840, -.830), (1.010, .235, -1.130), (1.130, .060, -1.330)]); LEGS = {k: [np.array(q) for q in v] for k, v in LEGS.items()}
def along(p, A, B): e = B - A; L = np.linalg.norm(e); ax = e / L; t = (p - A) @ ax; w = p - A - t[:, None] * ax; up = unit(np.array([0, 1., 0]) - ax[1] * ax) if abs(ax[1]) < .9 else unit(np.array([A[0], 0, A[2] * .4]) - ax * (ax @ np.array([A[0], 0, A[2] * .4]))); return t / L, np.linalg.norm(w, axis=1), w @ up, w @ np.cross(ax, up), L
def leg(J):
    H, K, A, F = J
    def f(p):
        t, r, u, s, L = along(p, H, K); R = np.interp(t, [0, .25, .6, 1], [.105, .150, .138, .088]); fem = chain(p, curve([H, (H + K) / 2 + [0, .02, 0], K], 6), thick(13, .110, .150, .142, .092))[0]; plate = np.maximum(np.maximum(np.abs(fem - .016) - .017, .012 - u + .10 * (np.abs(t - .55) > .37)), np.abs(t - .55) * L - .37 * L * 1.) * .9; edge = np.maximum(np.hypot(fem - .018, np.maximum(.012 - u, np.abs(t - .55) * L - .37 * L)) - .016, 0 * t - 1)
        kn = ellipsoid(p, K, (.112, .112, .112)); capd = np.linalg.norm(p - K, axis=1); out = unit(K - (H + A) / 2); kcap = np.maximum(np.abs(capd - .118) - .014, .030 - (p - K) @ out); kring = np.hypot(capd - .120, (p - K) @ out - .030) - .016
        t2, r2, u2, s2, L2 = along(p, K, A); hw = np.interp(t2, [.1, .45, .85, 1], [.062, .088, .108, .092]); core = chain(p, np.stack([K, A]), np.array([.072, .062]))[0]; w2 = u2; tib = np.maximum(np.sqrt((s2 / 1.0)**2 + (np.where(w2 > 0, w2 / 1.18, w2))**2) - hw, np.abs(t2 - .56) * L2 - .36 * L2); tib = np.maximum(tib, -w2 - .028); fur = np.abs(np.abs(s2) - .040); g = (1 - step(.004, .011, fur)) * (w2 > .02); tib = tib + .010 * g
        rings = np.min([np.hypot(r2 - np.interp(k, [.1, .45, .85, 1], [.062, .088, .108, .092]) * .96, (t2 - k) * L2) - .024 for k in (.205, .920)], 0); ax = unit(A - K); upv = unit(np.array([0, 1., 0]) - ax[1] * ax) if abs(ax[1]) < .9 else unit(np.array([K[0], 0, K[2] * .4]) - ax * (ax @ np.array([K[0], 0, K[2] * .4]))); sp = np.min([chain(p, np.stack([K + (A - K) * k + upv * .075, K + (A - K) * (k + .10) + upv * (.150 + .02 * j)]), np.array([.036, .022]))[0] for j, k in enumerate((.36, .56, .76))], 0)
        toes = 9.; P = curve([A + [0, -.02, 0], A * .55 + F * .45 + [0, .000, 0], F], 6); n = 4; T = np.linspace(.12, .92, n); idx = (T * (len(P) - 1)).astype(int); beads = np.min([ellipsoid(p, P[i], (.070 - .003 * j, .064 - .003 * j, .070 - .003 * j)) for j, i in enumerate(idx)], 0); fd = unit((F - A) * [1, 0, 1]); sd = np.array([fd[2], 0, -fd[0]]); toe = np.min([limb(p, [F, F + fd * .070 + sd * k * .055 + [0, .012, 0], F + fd * .135 + sd * k * .075 + [0, -.022, 0]], (.046, .042, .036), 5)[0] for k in (-1, 1)], 0); tips = np.min([ellipsoid(p, F + fd * .150 + sd * k * .078 + [0, -.022, 0], (.036, .034, .036)) for k in (-1, 1)], 0); foot = np.maximum(melt(beads, toe, .02), .002 - p[:, 1]); tips = np.maximum(tips, .002 - p[:, 1])
        return [chitin(np.minimum(melt(np.minimum(fem, core), kn, .03), foot), p), enamel(np.minimum(plate, np.minimum(tib, kcap)), p, .6 * g, .6 * g), gold(np.minimum(np.minimum(edge, kring), np.minimum(np.minimum(rings, sp), tips)), p, .022)]
    return f

# ---- bristles in the joints of the shell
def fringe():
    r = np.random.default_rng(4); R = []; W = []; L = []
    a = r.uniform(0, 2 * np.pi, 620); k = np.c_[np.cos(a), np.sin(a), 0 * a]; q = OPEN + k * (OR - .035) * [1, 1 / 1.02, 1] + np.c_[0 * a, 0 * a, -.12 + r.uniform(-.02, .03, len(a))]; R.append(q); W.append(np.c_[k[:, 0] * .10, k[:, 1] * .10 - .10, 0 * a + 1]); L.append(r.uniform(.05, .11, len(a)))
    b = r.uniform(-1.9, 1.9, 520); q = np.c_[np.sin(b) * .50, .74 + np.cos(b) * .40, -.065 + r.uniform(-.03, .03, len(b))]; w = np.c_[np.sin(b), np.cos(b), 0 * b - .75]; R.append(q); W.append(w); L.append(r.uniform(.05, .09, len(b)))
    R, W, L = np.concatenate(R), np.concatenate(W), np.concatenate(L); return Locks(R, W, L, r.uniform(.0055, .0085, len(R)), .22, None, 5)
BR = fringe()
def bristles(p): return [BR.shape(p, TAN * .55, TAN * 1.12, (240, 206, 144))]

BONES = Bones(dict(neck=(None, (0, .84, .02), .16), head=('neck', (0, .74, .62), .42), leg_fl=(None, tuple(LEGS['f'][0]), .5), leg_fr=(None, tuple(LEGS['f'][0] * [-1, 1, 1]), .5), leg_bl=(None, tuple(LEGS['b'][0]), .35), leg_br=(None, tuple(LEGS['b'][0] * [-1, 1, 1]), .35)))
def parts():
    P = [forge('belly', belly, (-.7, .2, -1.4), (.7, 1.2, .9), .0115, 9000, lambda p: dict(neck=step(-.05, .2, p[:, 2])), detail=.7, wear=(0, .10)), forge('cases', cases, (-.75, .5, -1.45), (.75, 1.45, .2), .0088, 26000, 'body', soft=.004, detail=1.35, wear=(.1, .25)), forge('pronotum', pronotum, (-.75, .4, -.15), (.75, 1.4, .95), .0088, 17000, 'neck', soft=.004, detail=1.2, wear=(.1, .25)), forge('scute', scute, (-.2, 1.1, -.3), (.2, 1.4, .1), .0068, 2500, 'body', detail=1.2, wear=(.2, .2)),
        forge('head', head, (-.45, .35, .5), (.45, 1., 1.25), .0068, 16000, 'head', soft=.004, detail=1.5, wear=(.1, .15)), forge('nose', nose, (-.2, .5, .8), (.2, 1.4, 1.5), .0076, 6000, 'head', detail=1.2, wear=(.2, .2)), forge('bristles', bristles, (-.7, .3, -.25), (.7, 1.3, 1.1), .0074, 13000, lambda p: dict(neck=step(-.1, .05, p[:, 2])), soft=.002, detail=.7)]
    h = forge('horn_l', horn, (.1, .95, .1), (.65, 1.95, 1.4), .0082, 13000, 'neck', soft=.004, detail=1.2, wear=(.1, .25)); c = forge('spur_l', spur, (.35, .65, .4), (.8, 1.1, 1.1), .0074, 3000, 'neck', detail=1.1, wear=(.1, .2)); P += [h, mirrored(h, 'horn_r', 'neck'), c, mirrored(c, 'spur_r', 'neck')]
    for k, b in (('f', 'leg_f'), ('m', None), ('b', 'leg_b')): J = LEGS[k]; q = forge(f'leg_{k}l', leg(J), tuple(np.min(J, 0) - .25), tuple(np.max(J, 0) + .25), .0082, 9500, b + 'l' if b else 'body', soft=.004, detail=1.1, wear=(.1, .25)); P += [q, mirrored(q, f'leg_{k}r', b + 'r' if b else 'body')]
    return P
if __name__ == '__main__': run(parts, BONES, (), 1.8, faces=165000)
