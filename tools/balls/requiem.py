"""
Requiem Vesperoth's ball, the game's own design. Closed: the wings are turned inside out, so the ball is a globe of the night
sky, a full moon on one side and a thin one on the other, the arms in their silver laid over it, and where the wings end at
the back the organ stands, its pipes bent with the ball and lit in their mouths. Open: it gets up, lifts both wings and
plays. What is the same on the monster (tools/monsters/requiem.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
W = load(os.path.join(HERE, 'vesperoth.py'), 'cloak'); U = load(os.path.join(HERE, 'vesperoth.py'), 'raised')
R = load(os.path.join(HERE, '..', 'monsters', 'requiem.py'), 'organist'); V = R.V
import beast
carry, piece, thin, ab, off, clip, bk, mask, inner = (getattr(W, k) for k in ('carry', 'piece', 'thin', 'ab', 'off', 'clip', 'bk', 'mask', 'inner'))
BOX, SILVER, MS, SKIN, w0 = W.BOX, V.SILVER, V.MS, V.SKIN, W.w0; A = {}
def mon(name):
    if not A: P = R.parts() + [forge('brow', R.moon, (-.4, 2., .7), (.4, 2.7, 1.4), .0072, 5000, None, soft=.004, detail=1.2, wear=(.15, .2)), forge('bar', lambda p: R.case(p)[:2], (-.9, 1.4, -.85), (.9, 2.1, -.1), .0092, 6000, None, soft=.004, detail=.95, wear=(.1, .2))]; fitted(P); A.update({q.name: q for q in P})
    return A[name]

# ---- closed: the globe
TIPS = np.array([0., .42, 1.00, 1.62, 2.30, np.pi]); R0 = .86; WRIST = ab(.80, -.60)
def rim(ph): i = np.clip(np.searchsorted(TIPS, ph, side='right') - 1, 0, 4); f = np.clip((ph - TIPS[i]) / (TIPS[i + 1] - TIPS[i]), 0, 1); return R0 + .12 * np.sin(np.pi * f)**.9
def rear(p): a, b = off(p * [-1, 1, -1]); return np.hypot(a, b), np.arctan2(np.abs(a), b)
RC = [unit(np.outer(1 - t, WRIST) + np.outer(t, e)) for f in TIPS[1:5] for t in [np.linspace(0, 1, 30)] for e in [bk(-np.sin(f) * (R0 - .03), np.cos(f) * (R0 - .03))]]
GEM = unit(np.array([.72, .63, -.16])); GR = .165
class Dome:
    def on(s, a, b): return ab(a, b, .900)
LEFT = (([(.98, .10), (1.12, .34), (1.36, .30), (1.40, .04), (1.62, -.10), (1.30, -.22)], [(0, 1), (1, 2), (2, 3), (3, 0), (3, 4), (3, 5)]), ([(1.10, -.52), (1.32, -.66), (1.50, -.50), (1.72, -.62), (1.86, -.40)], [(0, 1), (1, 2), (2, 3), (3, 4)]), ([(.34, .98), (.52, 1.16), (.30, 1.34), (.60, 1.44)], [(0, 1), (1, 2), (2, 3)]))
RIGHT = (([(-.98, .26), (-1.20, .16), (-1.34, .36), (-1.58, .28), (-1.80, .40)], [(0, 1), (1, 2), (2, 3), (3, 4)]), ([(-1.04, -.36), (-1.22, -.20), (-1.44, -.30), (-1.40, -.56), (-1.14, -.62), (-1.66, -.14)], [(0, 1), (1, 2), (2, 3), (3, 4), (4, 0), (2, 5)]), ([(-.30, 1.10), (-.50, 1.00), (-.46, 1.30), (-.70, 1.36)], [(0, 1), (1, 2), (2, 3)]))
def disc_at(a, b, r): n = ab(a, b); X = unit(np.cross([0, 1., 0], n)); return n * .90, X, np.cross(n, X), r
SL, SR = R.Full(Dome(), LEFT, None, 3), V.Sky(Dome(), RIGHT, None, 6); SL.full = disc_at(1.66, .22, .150); SR.moon = disc_at(-1.62, .02, .125)
def sky(p):
    r = np.linalg.norm(p, axis=1); u = p / np.maximum(r, 1e-6)[:, None]; a, b = off(p); x = np.abs(a); near = np.full(len(p), 9.); m = fold(p)
    for c in RC: near = np.minimum(near, chain(m / np.maximum(r, 1e-6)[:, None], c, np.zeros(len(c)))[0])
    g, ph = rear(p); gem = np.arccos(np.clip(m @ GEM / np.maximum(r, 1e-6), -1, 1)) + W.ragged(p / np.maximum(r, 1e-6)[:, None], GR / .34); d = r - .914 + .036 * (1 - np.exp(-(near / .11)**2)) + .016 * np.exp(-(p[:, 0] / .016)**2); d = np.maximum(d, (inner(b) - x) * .85 * (b < .75) * (u[:, 2] > 0) - 9 * ((b >= .75) | (u[:, 2] <= 0))); d = np.maximum(d, .035 - mask(p)); d = np.maximum(d, (rim(ph) - g) * .88); d = np.maximum(d, (GR - .012 - gem) * .9); d = np.maximum(d, .80 - r)
    def paint(k): c1, g1 = SL.paint(u[k] * .90); c2, g2 = SR.paint(u[k] * .90); s = p[k, 0] > 0; dk = 1 - .35 * np.exp(-(near[k] / .045)**2); return np.where(s[:, None], c1, c2) * dk[:, None], np.where(s, g1, g2)
    return [Shape(d, paint, None, (0, .42))]
def bones(p):
    m = fold(p); d = np.full(len(p), 9.); j = np.full(len(p), 9.); r = np.linalg.norm(p, axis=1); a, b = off(p); x = np.abs(a); uz = p[:, 2]
    for c in RC:
        C = c * .902; d = np.minimum(d, chain(m, C, thick(len(C), .046, .038, .031, .026, .021))[0])
        for k, q_ in ((10, .053), (20, .044), (29, .036)): T = unit(C[min(k + 1, 29)] - C[k - 1]); q = m - C[k]; j = np.minimum(j, np.maximum(np.linalg.norm(q, axis=1) - q_, np.abs(q @ T) - q_ * .5))
    g, ph = rear(p); hem = np.hypot((x - inner(b)) * .85, r - .905) - .0155; hem = np.maximum(hem, np.maximum(b - .60, np.maximum(-1.28 - b, -uz))); edge = np.hypot((g - rim(ph)) * .88, r - .905) - .0165; cut = .036 - mask(p)
    return [Shape(np.maximum(d, cut), lambda k: hide(p[k], SKIN * 1.12, .03), lambda k: creases(p[k], .03) * .6, (0, .5)), Shape(np.maximum(np.minimum(np.minimum(j, hem), edge), cut), lambda k: beaten(p[k], SILVER, .018, .25), lambda k: dents(p[k], .018) * .3, MS)]
ARM = [ab(.70, .84, .760), ab(.90, .46, .866), ab(.95, -.05, .888), WRIST * .890]; AC = curve(ARM, 8)
def arms(p):
    """Laid over the globe, the plate with the moon's faces turned out, the thumbs hooked over the edge of the wings."""
    m = fold(p); f, t = limb(m, ARM, (.094, .094, .082, .074), 8); on = np.maximum(.46 - t, t - .88) * 1.45; sh = np.maximum(np.abs(f - .012) - .014, on); rm = np.min([np.hypot(f - .022, (t - k) * 1.45) - .0155 for k in (.46, .88)], 0); hand = melt(ellipsoid(m, WRIST * .895, (.092, .092, .092)), limb(m, [WRIST * .9, ab(.66, -.49, .925), ab(.55, -.34, .922)], (.056, .047, .038), 6)[0], .03); cap = ellipsoid(m, ab(.535, -.305, .920), (.042, .046, .042)); r = np.full(len(p), 9.); lit = np.zeros(len(p))
    for i, k in enumerate((.52, .595, .67, .745, .82)): c = np.array([np.interp(k, np.linspace(0, 1, len(AC)), AC[:, j]) for j in range(3)]); X = unit(c); v = unit(ARM[3] - ARM[1]); v = unit(v - (v @ X) * X); q = m - c - X * .095; y_, x_ = q @ v, q @ np.cross(v, X); e = np.hypot(x_, y_); w = (e < r) & (q @ X > -.055); r = np.where(w, e, r); lit = np.where(w, (np.hypot(x_ - (i - 2) * .027, y_) > .029) if i != 2 else 1., lit)
    disc = step(.036, .032, r); cut = .02 - mask(p); return [Shape(np.maximum(np.minimum(f, hand), cut), lambda k: hide(p[k], SKIN * 1.1, .03), lambda k: creases(p[k], .03) * .7, (0, .5)), Shape(np.minimum(np.minimum(sh, rm), cap), lambda k: (lerp(beaten(p[k], SILVER, .020, .3), np.where((lit[k] > .5)[:, None], np.array([240, 236, 255.]), np.array([26, 20, 48.])), disc[k]), disc[k] * lit[k] * .75), lambda k: np.maximum(dents(p[k], .020) * .3 * (1 - disc[k]), 1 - step(.0, .005, np.abs(r[k] - .038))), MS)]
PIPES = [(i, .80 - (0, .09, .22, .38, .26)[abs(i)], (.068, .063, .058, .052, .058)[abs(i)]) for i in range(-4, 5)]; B0 = -.68
def organ(p):
    q = np.hypot(p[:, 1], p[:, 2]); be = np.arctan2(p[:, 1], -p[:, 2]); d = np.full(len(p), 9.); g = d.copy(); w = np.zeros(len(p), int); h = np.zeros(len(p)); an = np.zeros(len(p))
    for n, (i, top, Q) in enumerate(PIPES):
        X0 = i * .130; ro = np.sqrt(.852**2 - X0 * X0); x, z = p[:, 0] - X0, q - ro; y = (be - B0) * ro; H = (top - B0) * ro; r = np.hypot(x, z); M = .20 + .036 * (4 - abs(i)); foot = Q * np.interp(y, [0, .04, M, M + .015], [.46, .5, 1., 1.]); wall = np.maximum(np.abs(r - Q + .009) - .011, np.maximum(M - y, y - H)); cone = np.maximum(np.maximum(r - foot, -y), y - M - .01) * .97; e = np.minimum(wall, cone); L = Q * .78; arch = M + .022 + .062 * np.sqrt(np.clip(1 - (x / L)**2, 0, 1)); cut = np.maximum(np.maximum(np.abs(x) - L, np.maximum(M + .010 - y, y - arch)), -z); e = np.maximum(e, -cut); lips = np.maximum(np.maximum(np.abs(x) - L * 1.08, np.hypot(r - Q - .003, y - M - .003) - .012), -z); lip2 = np.maximum(np.hypot(r - Q - .003, y - arch - .003) - .009, np.maximum(np.abs(x) - L * 1.05, -z)); rings = np.min([np.hypot(r - Q - .002, y - k) - .0105 for k in (H - .012, H - .12, H - .29)], 0); e = np.minimum(np.minimum(e, rings), np.minimum(lips, lip2)); e = np.maximum(e, .79 - q); k = e < d; d = np.where(k, e, d); w = np.where(k, n, w); h = np.where(k, H - y, h); an = np.where(k, np.arctan2(x, z), an); g = np.minimum(g, np.maximum(np.maximum(r - Q * .80, .79 - q), np.maximum(M - .015 - y, y - H + .08)))
    def tin(k):
        c = R.METAL.near(p[k])[1]; c = beaten(p[k], SILVER * 1.03, .045, .18) * (.90 + .20 * rnd(c))[:, None] * (.92 + .12 * rnd(w[k], 5))[:, None]; en = (h[k] > .125) & (h[k] < .285); f = (h[k] - .125) / .16; di = np.abs((an[k] / (2 * np.pi) * 8 + f) % 1 - .5) + np.abs((an[k] / (2 * np.pi) * 8 - f) % 1 - .5); return np.where(en[:, None], lerp(np.tile(np.array([74, 34, 128.]), (len(k), 1)) * (1 + .2 * bumps(p[k], 12))[:, None], c, step(.46, .52, di)), c)
    return [Shape(d, tin, lambda k: .25 * dents(p[k], .05), (.72, .24)), Shape(g, lambda k: (ramp(np.clip(.5 + .5 * bumps(p[k], 6), 0, 1), (90, 30, 200), (160, 80, 250), (215, 160, 255)), .95), None, (0, .4))]
def wood(p, k): s = strands(p[k], np.array([1., 0, 0]), 26, 9, 1); return ramp(np.clip(.45 + .40 * s + .25 * bumps(p[k], 4), 0, 1), (20, 13, 20), (44, 28, 38), (78, 52, 62))
def core(p):
    r = np.linalg.norm(p, axis=1); g, ph = rear(p); o = rim(ph) - g; m = fold(p); gem = np.arccos(np.clip(m @ GEM / np.maximum(r, 1e-6), -1, 1)) + W.ragged(p / np.maximum(r, 1e-6)[:, None], GR / .34); d = r - np.where(o > -.05, .782, .840); d = np.maximum(d, .030 - mask(p)); return [Shape(np.maximum(d, (GR - .03 - gem) * .9), lambda k: np.where((o[k] > -.05)[:, None], wood(p, k), furry(p[k], np.array([0, -1., 0]), *W.DARK)), None, (0, .5))]
def bar(p):
    """What the pipes stand on."""
    r = np.linalg.norm(p, axis=1); y = (np.arctan2(p[:, 1], -p[:, 2]) - B0 + .075) * .85; x = p[:, 0]; d = np.maximum(np.maximum(np.abs(y) - .072, np.abs(x) - .57), np.maximum(r - .925, .77 - r)); mold = np.min([np.maximum(np.hypot(y - k, np.maximum(r - .925, -.03)) - .017, np.abs(x) - .59) for k in (.070, -.070)], 0); mold = np.maximum(mold, .85 - r); u = ((x / .13 + .5) % 1 - .5) * .13; ar = np.hypot(np.where(y > -.01, np.hypot(u, y + .01) - .040, np.abs(u) - .040), r - .926) - .0085; ar = np.maximum(ar, np.maximum(np.abs(y) - .062, np.abs(x) - .55)); back_ = p[:, 2] > 0
    return [Shape(np.where(back_, 9., d), lambda k: wood(p, k), None, (0, .42)), Shape(np.where(back_, 9., np.minimum(mold, ar)), lambda k: beaten(p[k], SILVER, .020, .3), lambda k: dents(p[k], .020) * .3, MS)]
BROW = W.Wrap(W.FO, np.eye(3), W.at(0, .34), (0, 1, 0), .850, 1.10, .46, lambda q: W.FACE.rise(q) + .175 * step(.24, .34, q[:, 1]))
def ears(p): return W.ears(p, ab(.40, .62), ab(1.02, 1.32))
def under_moon(q): return np.hypot(q[:, 0], q[:, 1] - .435) < .20
def closed_parts():
    n = 'all'; P = [piece('sky', sky, *BOX, .0090, 25000, n, soft=.003, detail=1.35, **w0), piece('core', core, *BOX, .0120, 4000, n, detail=.6, **w0), piece('bones', clip(bones, .985), *BOX, .0082, 13000, n, soft=.004, detail=.95, **w0), piece('arms', clip(arms, .990), *BOX, .0080, 8000, n, soft=.004, detail=1.1, wear=(.1, .2)), piece('organ', clip(organ, .985), *BOX, .0080, 17000, n, soft=.002, detail=1.1, wear=(.15, .2)), piece('bar', clip(bar, .985), *BOX, .0084, 5000, n, soft=.004, detail=.9, wear=(.1, .2)), piece('ruff', clip(W.hair_(), .975), *BOX, .0084, 14000, n, detail=.95, **w0), piece('topfur', clip(W.topfur(under_moon, ears), .965), *BOX, .0084, 6000, n, detail=.85, **w0), piece('ears', clip(ears, .985), *BOX, .0080, 7000, n, soft=.004, detail=1.1, **w0), piece('feet', clip(W.feet, .980), *BOX, .0084, 4000, n, soft=.004, detail=.9, **w0)]
    P += [piece('gem_' + e, clip(W.rock(GEM * [s, 1, 1], GR, ((0, 1, .062), (.075, 6, .050), (.135, 11, .036)), 20 + s), .990), *BOX, .0082, 5000, n, soft=.003, detail=1., wear=(0, .04)) for s, e in ((1, 'l'), (-1, 'r'))]
    return thin(P + [carry(q, W.FACE, n, faces=f, clip=.992, detail=d) for q, f, d in ((W.mon('head'), 21000, 1.3), (W.mon('headfur'), 7000, .9), (W.mon('jaw'), 5000, 1.2))] + [carry(mon('brow'), BROW, n, faces=4500, clip=.988, detail=1.2)], 134000)

# ---- open
SH = np.array([.60, .44, .06]); U.WR = WR = np.array([1.22, 1.28, .02]); U.ARM = [SH, (.98, .50, -.08), (1.16, .68, -.10)]
F1 = [WR, (1.46, 1.72, -.02), (1.66, 2.10, -.18), (1.78, 2.38, -.44)]; F2 = [WR, (1.66, 1.46, -.04), (2.04, 1.54, -.22), (2.34, 1.50, -.50)]; F3 = [WR, (1.64, 1.06, -.06), (1.94, .76, -.22), (2.14, .44, -.48)]; F4 = [WR, (1.42, .78, -.08), (1.50, .30, -.20), (1.52, -.16, -.40)]; F5 = [WR, (1.14, .68, -.12), (.90, .26, -.12), (.68, -.26, -.10)]
SHEET = V.Sheet([F1, F2, F3, F4, F5], R.OUT, .08, .17, sags=[1, 1, 1, .8]); NL = R.Full(SHEET, V.SIGNS, None, 3); _j = SHEET.tree.query(SHEET.on(np.array([1.50]), np.array([.40])))[1][0]; _X = unit(SHEET.Pv[_j]); NL.full = SHEET.P[_j], _X, np.cross(SHEET.N[_j], _X), .105; NR = V.Sky(SHEET, R.SIGNS_R, (1.48, .34, .092), 6)
def fingers(p): return V.fingers(p, (F1, F2, F3, F4), (.046, .034, .025, .019))
BACK = Move((0, 1.64, -.50), np.eye(3), (0, -.14, -.86), np.eye(3), .70)
def perch(s): n = unit(np.array([s * .70, .70, -.10])); X = unit(np.cross(n, [0, 0, 1.])); N = R.SN * [s, 1, 1]; Y = unit(np.cross(N, [0, 0, 1.])); return Move(R.SO * [s, 1, 1], np.stack([Y, N, np.cross(Y, N)], 1), n * .80, np.stack([X, n, np.cross(X, n)], 1), .74)
def open_parts():
    b = 'body'; P = [piece('body', W.body, *BOX, .0110, 8000, b, detail=.7, **w0), piece('fleece', W.fleece(1), *BOX, .0092, 19000, b, detail=.85, **w0), piece('coat', W.fleece(0), *BOX, .0094, 17000, b, detail=.75, **w0), carry(mon('pipes'), BACK, b, faces=19000, detail=1.), carry(mon('bar'), BACK, b, faces=5500, detail=.85), carry(mon('geode'), perch(1), b, faces=6500, detail=.9), carry(mon('geode_r'), perch(-1), b, faces=6500, detail=.9)]
    P += [carry(q, W.HEAD, 'head', faces=f, detail=d) for q, f, d in ((W.mon('head'), 20000, 1.2), (W.mon('headfur'), 8000, .85), (W.mon('jaw'), 5000, 1.1), (mon('brow'), 4500, 1.1))]
    lo, hi = (.4, -.7, -.7), (2.6, 2.6, .4); K = [piece('fingers', fingers, lo, hi, .0086, 6500, 'wing_l', soft=.004, detail=.9, **w0), piece('arm', U.arm, (.3, .1, -.4), (1.6, 1.8, .5), .0086, 6500, 'wing_l', soft=.004, detail=1., **w0)]; S = [piece('sail', V.skinned(SHEET, NL, .0095), lo, hi, .0100, 15000, 'wing_l', detail=1.25, wear=(0, .05)), piece('sail_', V.skinned(SHEET, NR, .0095), lo, hi, .0100, 15000, 'wing_l', detail=1.25, wear=(0, .05))]
    for q in K + S: q.bone = None
    M = [mirrored(q, q.name + '_r', None) for q in K] + [mirrored(S[1], 'sail_r', None)]
    for q in M: q.node = 'wing_r'
    return thin(P + K + S[:1] + M + [piece('leg_' + e, W.leg(s), (min(s * .15, s * .85), -1.4, -.4), (max(s * .15, s * .85), -.2, .5), .0088, 5000, 'leg_' + e, soft=.004, detail=.9, **w0) for s, e in ((1, 'l'), (-1, 'r'))], 172000)
MOVES = W.MOVES; LIFT = W.LIFT
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.05, rough=.5)
