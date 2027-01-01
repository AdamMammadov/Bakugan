"""
Beacon Borealdur's ball, the game's own design. Closed: the lantern room of the lighthouse drawn round into a ball: the copper roof gone
green on top, under it the great lens in rings of prisms between brass bars with the flame behind it, and below the gallery rail the
sails drawn up tight with a rope, the signal flags strung round them. Through the round door in front the bear looks out, both paws on
the sill, the anchor hanging under it. Open: the bear stands with the lantern on its head, the cloak of sails behind it, both paws on the anchor.
What is the same on the monster (tools/monsters/beacon.py) is carried over from there; the rest is made for the ball.
"""
import os, sys
import numpy as np
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.join(HERE, '..', 'monsters')); sys.path.insert(1, HERE)
from creature import *
B = load(os.path.join(HERE, 'yelvorn.py'), 'wrapkit')
O = load(os.path.join(HERE, 'borealdur.py'), 'bearball'); C = O.C
M = load(os.path.join(HERE, '..', 'monsters', 'beacon.py'), 'beacon'); N = M.N; N.RIM = C.RIM
import beast
carry, piece, thin, at, ab, off, clip, Wrap, BOX = (getattr(B, k) for k in ('carry', 'piece', 'thin', 'at', 'ab', 'off', 'clip', 'Wrap', 'BOX'))
FUR0, FUR1, FUR2, PADC, BRASS, IRON, NAVY, WOOL, RED, GLASS, FLAME, METAL, FUR, SAIL, VERDI, YEL = (getattr(N, k, None) if hasattr(N, k) else getattr(M, k) for k in ('FUR0', 'FUR1', 'FUR2', 'PADC', 'BRASS', 'IRON', 'NAVY', 'WOOL', 'RED', 'GLASS', 'FLAME', 'METAL', 'FUR', 'SAIL', 'VERDI', 'YEL')); HEMP0, HEMP1 = np.array([136, 100, 60.]), np.array([212, 176, 116.])
A = {}
def mon(name):
    if not A: P = M.parts(); fitted(P); A.update({q.name: q for q in P})
    return A[name]
FC = at(0, .15); DOOR = .600; BACK = at(np.pi, -.60); EAVE, RAIL = .70, .03
def spots(p): r = np.linalg.norm(p, axis=1); u = unit(p); return r, u, np.arcsin(np.clip(u[:, 1], -1, 1)), np.arctan2(u[:, 0], u[:, 2]), np.arccos(np.clip(u @ FC, -1, 1))
def brassy(p): return lambda k: lerp(beaten(p[k], BRASS, .022, .35, 1.), np.array([92, 150, 124.]), .30 * step(.25, .75, bumps(p[k], 5) + .4 * speck(p[k], 14)))
# ---- closed: roof, lens, gallery, door
def room(p):
    r, u, la, lo, w = spots(p); cs = np.cos(la); k8 = (np.round(lo / (np.pi / 4) - .5) + .5) * np.pi / 4; k16 = np.round(lo / (np.pi / 12)) * np.pi / 12; f = (la - RAIL) / .0745; prism = np.abs((f % 1) - .5) * 2; up = f % 1; bull = np.exp(-((la - .345) / .060)**2)
    gl = np.maximum(r - .880 - .040 * np.where(la > .345, 1 - up, up) * (1 - bull) - .040 * bull, np.maximum(la - EAVE, RAIL - .02 - la) * .9); mx = np.abs(np.sin(lo - k8)) * cs * r; mul = np.maximum(np.hypot(mx, r - .925) - .0215, np.maximum(la - EAVE, RAIL - la)); hoops = np.min([np.hypot((la - c) * r, r - .922) - .0175 for c in (.215, .480)], 0)
    px = np.abs(np.sin(lo - k16)) * cs * r; rail = np.minimum(np.minimum(np.hypot((la - .135) * r, r - .965) - .0155, np.hypot((la - .075) * r, r - .962) - .0090), np.maximum(np.hypot(px, r - .958) - .0115, np.abs(la - .07) - .065)); floor = np.maximum(np.abs(r - .935) - .040, np.abs(la - RAIL + .02) * r - .026) - .006; eave = np.minimum(np.hypot((la - EAVE) * r, r - .940) - .034, np.linalg.norm(p - [0, .905, 0], axis=1) - .090); eave = np.minimum(eave, np.hypot((la - 1.30) * r, r - .935) - .022)
    door = np.maximum(np.abs(w - DOOR) * .94 - .036, np.abs(r - .935) - .034) - .010; x, y = np.array([1., 0, 0]), np.cross(FC, [1., 0, 0]); a = np.arctan2(u @ x, u @ y); kb = np.round(a / (np.pi / 8)) * np.pi / 8; bolt = np.sqrt((np.sin(a - kb) * np.sin(w))**2 + (w - DOOR)**2 + (r - .982)**2) - .021; cutd = (DOOR - w) * .9
    m = np.maximum(np.minimum(np.minimum(mul, hoops), np.minimum(np.minimum(rail, floor), eave)), cutd); m = np.minimum(np.minimum(m, door), bolt); gl = np.maximum(gl, cutd)
    rib = np.abs(np.sin(lo - k8)) * cs * r; roof = np.maximum(r - .915 - .016 * np.exp(-(rib / .016)**2) - .010 * bumps(p, 3.), (EAVE - la) * .9); roof = np.maximum(roof, cutd)
    def glass(k): t = np.abs(la[k] - .345) / .34; c = ramp(np.clip(t, 0, 1), FLAME * 1.02, (250, 255, 224), GLASS * 1.05, (96, 200, 196)); e = np.where(la[k] > .345, up[k], 1 - up[k]); c = lerp(c, np.array([24, 96, 112.]), .55 * step(.60, .98, e) * (1 - bull[k])); return c, np.clip(1.10 - .75 * t, .28, 1.1)
    def copper(k): return lerp(beaten(p[k], (176, 104, 62), .03, .35), VERDI, np.clip(.66 + .5 * bumps(p[k], 5) + .3 * speck(p[k], 14) + .25 * np.sin(la[k] * 9) - .9 * np.exp(-(rib[k] / .016)**2), 0, 1))
    return [Shape(gl, glass, lambda k: .5 * step(.75, .98, prism[k]), (0, .06)), Shape(m, brassy(p), lambda k: dents(p[k], .025) * .25, METAL), Shape(roof, copper, lambda k: dents(p[k], .03) * .3, (.3, .55))]
# ---- the sails, the flags strung over them
ROSE = (unit(np.cross([0, 1., 0], BACK)), unit(np.cross(BACK, unit(np.cross([0, 1., 0], BACK)))))
PATCH = [(1.25, -.78, .15, .11, NAVY * 1.5), (-1.55, -.62, .12, .15, np.array([196, 168, 124.])), (-.72, -1.02, .13, .10, VERDI * .9), (2.25, -1.02, .12, .12, RED * .92)]
def sails(p):
    r, u, la, lo, w = spots(p); cs = np.cos(la); g = np.sin(lo * 22 + 1.2 * np.sin(lo * 5 + la * 3)) * step(-.95, -1.35, la) + .6 * np.sin(lo * 13 + 2 * np.sin(lo * 3)) * step(-.35, -.05, la); d = np.maximum(r - .885 - .014 * g - .008 * bumps(p, 3.4), (la - RAIL) * .9); d = np.maximum(d, (DOOR - w) * .9); sm = np.abs(((lo / (np.pi / 6)) % 1) - .5); sm = (.5 - sm) * np.pi / 6 * cs * .9; hz = np.abs(la + .44 + .02 * np.sin(lo * 4)) * .9; s = lo * cs * .9; c_ = u @ BACK; q = np.stack([u @ ROSE[0], u @ ROSE[1]], 1) * .92; rr = np.where(c_ > 0, np.hypot(q[:, 0], q[:, 1]), 9.); th = np.arctan2(q[:, 0], q[:, 1]); w8 = ((th + np.pi / 8) % (np.pi / 4)) - np.pi / 8; L8 = np.where(np.round(th / (np.pi / 4)) % 2 == 0, .36, .27); star_ = rr * np.cos(w8) + np.abs(rr * np.sin(w8)) * 3.1 - L8; rings_ = np.minimum(np.abs(rr - .395), np.abs(rr - .430)) - .006
    def paint(k):
        c = SAIL * (.95 + .06 * bumps(p[k], 3.5) + .05 * speck(p[k], 30))[:, None]; c = lerp(c, SAIL * [.80, .74, .62], .5 * step(-.6, -1.4, la[k] + .2 * bumps(p[k], 4)) + .25 * step(.2, -.9, g[k])); c = np.where((rings_[k] < 0)[:, None], NAVY * 1.25, c); c = np.where((star_[k] < 0)[:, None], np.where((w8[k] > 0)[:, None], NAVY * 1.15, np.where((np.round(th[k] / (np.pi / 4)) % 2 == 0)[:, None], RED, VERDI * .9)), c)
        for a_, y_, w_, h, C_ in PATCH: bx = np.maximum(np.abs((lo[k] - a_) * cs[k] * .9) - w_, np.abs((la[k] - y_) * .9) - h); c = np.where((bx < 0)[:, None], C_ * (.95 + .08 * speck(p[k], 40))[:, None], c); c = np.where(((np.abs(bx + .013) < .0045) & (np.sin((s[k] + la[k]) * 190) > 0))[:, None], WOOL * .92, c)
        q_ = np.minimum(sm[k], hz[k]); return lerp(c, SAIL * .62, .7 * step(.006, .002, np.abs(q_ - .013)) * (np.sin(la[k] * 160 + s[k] * 160) > -.2))
    return [Shape(d, paint, lambda k: np.maximum(.55 * step(.007, .002, np.minimum(sm[k], hz[k])), .4 * step(-.1, -.9, g[k])), (0, .92))]
def girth(la, R, a0, a1, sag=None, n=90): t = np.linspace(0, 1, n); return np.array([at(a0 + (a1 - a0) * x, la if sag is None else sag(x), R) for x in t])
NS = 7; A0 = .82; SPAN = (2 * np.pi - 2 * A0) / NS; TOPL, SAG = -.085, .125
def string(x): f = (x * NS) % 1; return TOPL - SAG * 4 * f * (1 - f)
ROPES = [(girth(-.055, .925, .66, 2 * np.pi - .66), .030, 60), (girth(-1.30, .905, 0, 2 * np.pi), .034, 16), (girth(-1.22, .905, 0, 2 * np.pi), .034, 18)]; LINE = girth(0, .938, A0, 2 * np.pi - A0, string, 7 * 16 + 1)
def bunting(p):
    r, u, la, lo, w = spots(p); d, tw = np.full(len(p), 9.), np.zeros(len(p))
    for c, h, n in ROPES: e, t = rope(p, c, h, n); f = e < d; d, tw = np.where(f, e, d), np.where(f, t, tw)
    ln = chain(p, LINE, np.full(len(LINE), .0115))[0]; x = ((lo % (2 * np.pi)) - A0) / (2 * np.pi - 2 * A0); k_ = np.round(x * NS * 4 - .5) + .5; xc = k_ / (NS * 4); ok = (x > 0) & (x < 1); uu = (x - xc) * (2 * np.pi - 2 * A0) * np.cos(la) * .93 / .078; f0 = (xc * NS) % 1; slope = -SAG * 4 * (1 - 2 * f0) * NS / (2 * np.pi - 2 * A0); top = TOPL - SAG * 4 * f0 * (1 - f0) + slope * uu * .078 / .93; v = (top - la) * .93; h = r - .936 - .012 * np.sin(v * 24 + k_) * np.clip(v / .18, 0, 1); F = np.maximum(np.maximum((np.abs(uu) - 1) * .078, np.maximum(-v, v - .185)), np.abs(h) - .0085) * .85; F = np.where(ok, F, 9.); V_ = v / .185; I = k_.astype(int)
    def flags(k):
        a, v_, i = uu[k], V_[k] * 2 - 1, (I[k] * 5 + 3) % 8; W = WOOL; Cn = np.stack([np.broadcast_to(q, (len(k), 3)) for q in (np.where((np.abs(a) + np.abs(v_) < .95)[:, None], RED, W), np.where((a * v_ > 0)[:, None], YEL, RED), np.where((np.abs(v_) < .34)[:, None], W, NAVY * 1.5), np.where((np.hypot(a, v_) < .52)[:, None], NAVY * 1.5, YEL), np.where((np.floor((a + 1) * 1.99) % 2 == np.floor((v_ + 1) * 1.99) % 2)[:, None], NAVY * 1.5, W), np.where((a > v_)[:, None], YEL, RED), np.where((np.maximum(np.abs(a), np.abs(v_)) < .42)[:, None], RED, np.where((np.maximum(np.abs(a), np.abs(v_)) < .74)[:, None], W, NAVY * 1.5)), np.where((np.floor((v_ + 1) * 2.49) % 2 == 0)[:, None], YEL, NAVY * 1.5))]); return Cn[i, np.arange(len(k))] * (.95 + .07 * speck(p[k], 30))[:, None]
    return [Shape(d, lambda k: ramp(np.clip(.5 + .5 * tw[k], 0, 1), HEMP0, HEMP1), lambda k: np.clip(-.8 * tw[k], 0, 1), (0, .85)), Shape(F, flags, None, (0, .9)), Shape(ln, HEMP1, None, (0, .85))]
# ---- the bear in the door
FACE = Wrap(O.FACE.a, O.FACE.A, FC, (0, 1, 0), .872, 1.36, .30, O.FACE.rise)
def ruff(p):
    """The white coat that fills the doorway round its face."""
    r, u, la, lo, w = spots(p); f = unit(u * (u @ FC)[:, None] - FC + 1e-6); d = np.maximum(r - .872 - .0085 * strands(p, f, 10, 4, 5), (w - DOOR) * .9); return [Shape(d, lambda k: O.LIT * furry(p[k], f[k], FUR0, FUR1, FUR2), lambda k: .8 * np.clip(.42 - .5 * hair(p[k], f[k]), 0, 1), FUR)]
def tuft():
    g = np.random.default_rng(8); Q, F = [], []; x, y = np.array([1., 0, 0]), np.cross(FC, [1., 0, 0])
    for t, n in ((.37, 24), (.44, 28)):
        for i in range(n): a = (i + .5 * (t > .4)) / n * 2 * np.pi + g.normal(0, .05); e = x * np.sin(a) + y * np.cos(a); q = FC * np.cos(t) + e * np.sin(t); Q.append(q * .880); F.append(unit(e * np.cos(t) - FC * np.sin(t) + q * .14 + g.normal(0, .10, 3)))
    Q, F = np.array(Q), np.array(F); ok = O.clear(Q, FC, .15, .43); Q, F = Q[ok], F[ok]; return Locks(Q, F, .155 * g.uniform(.75, 1.15, len(Q)), g.uniform(.028, .040, len(Q)), .14, unit(Q), 8)
TF = tuft()
def tufted(p): return [TF.shape(p, FUR0 * O.LIT, FUR1 * O.LIT, FUR2 * O.LIT)]
def mitts(p):
    """Its two paws on the sill of the door."""
    m = fold(p); d = np.full(len(p), 9.); nail = d.copy(); f = np.tile([0, 1., .2], (len(p), 1))
    for i in range(4): x = .20 + .088 * i; o = DOOR * .92; y = .15 - np.sqrt(max(o * o - x * x, .01)); d = melt(d, limb(m, [ab(x * .98, y + .17, .890), ab(x, y + .07, .965), ab(x * 1.01, y - .03, .985), ab(x * 1.02, y - .10, .955)], (.046, .054, .052, .036), 5)[0], .010); nail = np.minimum(nail, limb(m, [ab(x * 1.02, y - .100, .970), ab(x * 1.02, y - .150, .962)], (.019, .013), 3)[0])
    return [Shape(d - .004 * strands(p, f, 16, 4, 6), lambda k: furry(p[k], f[k], FUR0, FUR1, FUR2), lambda k: np.clip(.35 - .5 * hair(p[k], f[k]), 0, 1) * .8, FUR), Shape(nail, PADC, None, (0, .35))]
ANC = Wrap(C.AO + C.AX * .25, np.stack([np.cross(-C.AX, O.S1), -C.AX, O.S1], 1), at(0, -.83), (0, 1, 0), .935, .56, .36)
def closed_parts():
    n = 'all'; return thin([piece('room', clip(room, .990), *BOX, .0076, 32000, n, soft=.003, detail=1.15, wear=(.15, .15)), piece('sails', clip(sails, .970), *BOX, .0094, 13000, n, soft=.003, detail=1.35, wear=(0, .10)), piece('bunting', clip(bunting, .985), *BOX, .0078, 15000, n, soft=.002, detail=1.1, wear=(0, .08)), piece('coat', clip(ruff, .975), (-.7, -.6, .4), (.7, .8, 1.), .0092, 5000, n, detail=1., wear=(0, .05)), piece('tufts', clip(tufted, .985), (-.75, -.6, .4), (.75, .85, 1.02), .0086, 7000, n, detail=.9, wear=(0, .06)), carry(O.mon('head'), FACE, n, faces=17000, clip=.992, cut=O.facecut, detail=1.4), piece('ears', clip(O.ears(FC, .905, .41), .994), (-.6, .1, .4), (.6, .85, 1.02), .0076, 6000, n, detail=1.1, wear=(0, .05)), piece('mitts', clip(mitts, .995), (-.7, -.7, .4), (.7, .2, 1.03), .0078, 7000, n, detail=1.1, wear=(0, .05)), carry(O.mon('anchor'), ANC, n, faces=7000, clip=.992, detail=1.)], 98000)

# ---- open
UP = O.UP; HEAD = O.HEAD; SH = .86; SY = .44
ARM = {s: Move((.48 * s, 1.98, .02), np.eye(3), (.50 * s, SY, .20), np.eye(3), SH) for s in (1, -1)}; HOLD = Move((0, 1.98, .02), np.eye(3), (0, SY, .20), np.eye(3), SH); CAPE = Move((0, 1.34, .06), np.eye(3), (0, .33, .0), np.eye(3), 1.07)
def armcut(s):
    def cut(p): q = ARM[s].back(p); L = N.ARML if s > 0 else N.ARMR; d = limb(q, L, (.245, .180, .150), 8)[0]; d = melt(d, ellipsoid(q, (N.HAL + [0, 0, .06]) if s > 0 else N.HAR, (.17, .15, .16)), .05); return np.maximum(np.minimum(d, N.fingers(q)) - .016, -s * q[:, 0])
    return cut
def open_parts():
    O.PARTED[0] = 0; keep = lambda q: (np.abs(q[:, 1] + .34) > .16) & (q[:, 1] < -.2)
    S = [piece('pelt', O.pelt(.864), (-1.,) * 3, (1.,) * 3, .0100, 15000, 'body', detail=.9, wear=(0, .05)), O.locks('locks', keep, .858, .24, 9, 13000, 'body', gap=.070, rads=(.030, .046)), piece('belt', O.belt, (-1.,) * 3, (1.,) * 3, .0080, 8000, 'body', soft=.004, detail=1., wear=(0, .15)), carry(O.mon('head'), HEAD, 'head', faces=16000, detail=1.35), carry(O.mon('cowl'), HEAD, 'head', faces=14000, detail=1.5), carry(mon('lantern'), HEAD, 'head', faces=20000, detail=1.1), carry(mon('cape'), CAPE, 'cape', faces=17000, detail=.95), carry(mon('anchor'), HOLD, 'anchor', faces=8000, detail=.9), carry(mon('chain'), HOLD, 'anchor', faces=5000, detail=.8)]
    for s, e in ((1, 'l'), (-1, 'r')): S += [carry(mon('pelt'), ARM[s], 'arm_' + e, 'arm_' + e, faces=8000, cut=armcut(s), detail=.9), carry(mon('sleeves'), ARM[s], 'arm_' + e, 'sleeve_' + e, faces=5000, cut=O.half(ARM[s], s), detail=.8), carry(O.mon('pelt'), O.LGS[s], 'leg_' + e, 'leg_' + e, faces=7000, cut=O.legcut(s), detail=.9)]
    return thin(S, 156000)
MOVES = dict(head=dict(at=(0, .80, .15), fold=(0, -.05, .05)), cape=dict(at=(0, .60, -.50), fold=(0, .15, -.10)), anchor=dict(at=(0, .05, 1.0), fold=(0, -.10, .30)))
for s, e in ((1, 'l'), (-1, 'r')): MOVES['arm_' + e] = dict(at=(.52 * s, SY, .20), fold=(.16 * s, .05, .10)); MOVES['leg_' + e] = dict(at=(.36 * s, -.38, .02), fold=(.18 * s, -.15, 0))
LIFT = UP - .944
if __name__ == '__main__': beast.run(closed_parts, open_parts, MOVES, LIFT, metal=.0, rough=.7)
