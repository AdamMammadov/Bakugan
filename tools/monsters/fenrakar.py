"""
Fenrakar, the wolf that was tied up under the sky. They bound it with three chains no smith could break, and it sat so many
winters looking up that its coat took the night in: the stars lie in its fur where they stood on the evening it got loose. The
collar and the shackles it still wears; the links it pulled in two swing from them and ring when it runs.
"""
from creature import *

NIGHT, DUSK, MIST, SILV = np.array([10, 11, 24.]), np.array([30, 33, 64.]), np.array([84, 84, 124.]), np.array([206, 206, 226.])
STAR, AURA, IRON, RUST, INK, GOLDY = np.array([240, 246, 255.]), np.array([150, 116, 236.]), np.array([96, 98, 110.]), np.array([146, 78, 48.]), np.array([16, 14, 22.]), np.array([214, 176, 98.])
FUR, METAL = (0, .90), (.65, .42)
SP = [(0, 1.66, .84), (0, 1.62, .46), (0, 1.52, -.04), (0, 1.52, -.52), (0, 1.48, -.86)]; T = Tube(SP, (.265, .360, .300, .265, .190), [(0, 1, 0)] * 5, 10)
LEGS = {'fl': [(.21, 1.42, .52), (.25, .98, .42), (.235, .54, .54), (.235, .10, .56)], 'fr': [(-.21, 1.42, .52), (-.25, 1.04, .66), (-.235, .62, .92), (-.23, .10, 1.06)], 'bl': [(.19, 1.36, -.66), (.27, .94, -.44), (.25, .56, -.88), (.245, .10, -.80)], 'br': [(-.19, 1.36, -.66), (-.27, .92, -.66), (-.25, .56, -1.16), (-.245, .10, -1.14)]}
TAIL = [(0, 1.52, -.94), (0, 1.40, -1.22), (.10, 1.16, -1.52), (.24, 1.06, -1.88), (.34, 1.20, -2.18)]
def legs(p):
    d = np.full(len(p), 9.); W = np.zeros(len(p), int); cl = d.copy()
    for i, (n, L) in enumerate(LEGS.items()):
        e = limb(p, L, (.200, .122, .080, .076) if n[0] == 'f' else (.235, .165, .074, .076), 9)[0]; f, c = paws(p, np.array(L[3]) * [1, 0, 1] + [0, 0, .045], .108, .072, .180, 4, .12, .024); e = melt(e, f, .035); w = np.minimum(e, c) < np.minimum(d, cl); W = np.where(w, i, W); d, cl = np.minimum(d, e), np.minimum(cl, c)
    return d, cl, W
NK = [(0, 1.62, .60), (0, 1.90, .86), (0, 2.10, 1.04)]
def trunk(p):
    m = fold(p); d = T.at(p)[0]; d = melt(d, ellipsoid(m, (.18, 1.48, .48), (.17, .30, .26)), .08); d = melt(d, ellipsoid(m, (.17, 1.32, -.66), (.19, .30, .32)), .08); return melt(d, limb(p, NK, (.330, .260, .215), 6)[0], .10)
def flesh(p): return melt(melt(trunk(p), legs(p)[0], .08), limb(p, TAIL, (.080, .075, .066, .055, .040), 9)[0], .06)
def lie(p):
    y, z = p[:, 1], p[:, 2]; b = step(1.25, 1.0, y); t = step(-1.0, -1.2, z); f = np.stack([p[:, 0] * .3, -.35 - .75 * b, -1. * (1 - .7 * b)], 1); return unit(f)
EYE = ((255, 255, 255), (206, 190, 255), (150, 110, 246), (50, 30, 110))
# ---- the night in its coat: real stars, small and great, and lines between a few of them
def sky():
    q, n, g = scatter(flesh, (-.6, .7, -1.2), (.6, 2.2, 1.1), 9000, 17); k = (q[:, 1] > .85) & (np.abs(n[:, 0]) > .1); q = q[k]; q = q[spaced(q, .085)]; q = q[g.permutation(len(q))]; r = np.where(np.arange(len(q)) < 34, g.uniform(.032, .050, len(q)), g.uniform(.008, .016, len(q))); big = q[:34]; L = []
    for i in range(len(big)):
        d = np.linalg.norm(big - big[i], axis=1); d[i] = 9
        for j in np.argsort(d)[:2]:
            if d[j] < .42 and big[i][0] * big[j][0] > 0 and (j, i) not in L: L.append((i, j))
    return q, r, [(big[i], big[j]) for i, j in L]
from scipy.spatial import cKDTree
HERS = (*sky(), None); HERS = (*HERS[:3], cKDTree(HERS[0]))
def stars(p, sky=None):
    """How brightly the sky shines at a spot on the coat."""
    SQ, SR_, SL_, ST = sky or HERS; e, i = ST.query(p); r = SR_[i]; g = np.exp(-(e / (r * .55))**2) + .35 * np.exp(-(e / (r * 1.5))**2) * (r > .02); q = p - SQ[i]; big = r > .02; g = g + .6 * big * np.maximum(np.exp(-(np.abs(q[:, 1]) / .005)**2 - (e / (r * 2.2))**2), np.exp(-(np.hypot(q[:, 0], q[:, 2]) / .006)**2 - (e / (r * 2.2))**2)); l = np.zeros(len(p))
    for a, b in SL_: d = b - a; t = np.clip((p - a) @ d / (d @ d), 0, 1); l = np.maximum(l, .60 * np.exp(-(np.linalg.norm(p - a - t[:, None] * d, axis=1) / .0065)**2))
    return np.clip(np.maximum(g, l), 0, 1)
def milky(p): return np.exp(-((p[:, 1] - 1.50 - .32 * p[:, 2] - .10 * bumps(p, 2.5)) / .13)**2) * (.55 + .45 * bumps(p, 5))
def shade(p, f, k):
    h = hair(p[k], f[k]); c = furry(p[k], f[k], NIGHT, DUSK, MIST, h); low = step(1.20, .75, p[k, 1]) * .55 + .6 * step(1.35, 1.15, p[k, 1]) * step(.2, .05, np.abs(p[k, 0])); c = lerp(c, furry(p[k], f[k], MIST * .7, SILV * .85, SILV, h), np.clip(low * .55, 0, 1)); mk = np.clip(milky(p[k]), 0, 1); c = lerp(c, AURA * (.55 + .35 * h)[:, None], .72 * mk); s = stars(p[k]); return lerp(c, STAR, s), np.clip(1.1 * s + .24 * mk, 0, 1.1)
def coat(p):
    f = lie(p); d = flesh(p); cl = legs(p)[1]; return [Shape(d - .0065 * strands(p, f, 13, 4, 6), lambda k: shade(p, f, k), lambda k: np.clip(.42 - .5 * hair(p[k], f[k]), 0, 1), FUR), Shape(cl, INK * 2, None, (0, .35))]
def shag(name, keep, L, seed, box, room, faces, bone, rads=(.022, .034), gap=.046, cols=(NIGHT * 1.1, DUSK, MIST * 1.15, STAR), n=9000, way=None): return tufts(name, flesh, keep, way or (lambda q, o: unit(lie(q) + .34 * o)), lambda q: L + 0 * q[:, 0], rads, n, seed, box, gap, room, faces, bone, cols, .0098)
# ---- the head
HO = np.array([0, 2.20, 1.20])
def skull(m):
    d = melt(ellipsoid(m, HO + [0, .02, -.03], (.205, .190, .230)), ellipsoid(m, HO + [0, -.055, .26], (.088, .080, .195)), .09); d = melt(d, ellipsoid(m, HO + [.115, -.045, .05], (.090, .100, .130)), .06); d = melt(d, limb(m, [HO + [0, .10, .14], HO + [0, .005, .43]], (.050, .040), 4)[0], .04); d = melt(d, limb(m, [HO + [.030, .090, .235], HO + [.135, .125, .090]], (.028, .034), 3)[0], .03); return melt(d, limb(m, [HO + [0, -.115, .10], HO + [0, -.128, .385]], (.060, .040), 4)[0], .025)
EC, ein, EM = seat(skull, HO + [.088, .040, .185], (.50, .14, .84), .008); EA = HO + [.118, .150, -.060]; EF = frame((0, 0, 0), unit(np.array([.26, .92, -.30])), (.95, 0, .35))[1]
def head(p):
    m = fold(p); L = m - HO; d = skull(m); q = ein(m); le = np.linalg.norm(q, axis=1); d = -melt(-d, le - .040, .010); lipy = L[:, 1] + .098 - .06 * np.clip(L[:, 0] - .02, 0, 1) + .035 * np.sin(np.clip((L[:, 2] - .05) / .38, 0, 1) * np.pi * 1.5) * .5; mo = np.abs(lipy) + 9 * (L[:, 2] < .06); d = -melt(-d, mo - .010, .010); te = np.full(len(p), 9.)
    for z, h, r in ((.352, .040, .018), (.285, .010, .011), (.245, .010, .011)): w = np.interp(z, [.18, .40], [.092, .052]); te = np.minimum(te, limb(m, [HO + [w, -.085, z], HO + [w * 1.02, -.105 - h, z + .008]], (r, r * .55), 3)[0])
    nose = melt(ellipsoid(m, HO + [0, -.018, .452], (.046, .034, .032)), ellipsoid(m, HO + [.022, -.026, .444], (.028, .026, .030)), .015); nose = -melt(-nose, np.linalg.norm(m - HO - [.026, -.024, .474], axis=1) - .011, .005); e = (m - EA) @ EF; x, y, h = e.T; t = np.clip(h / .30, 0, 1); w = (.098 * (1 - t**1.6)**.75 + .014) * np.sqrt(np.clip((h + .08) / .14, .02, 1)); ear = np.maximum(np.maximum(np.hypot(x, y * 1.5) - w, h - .305), -.09 - h) * .85; fr = y if EF[2, 1] > 0 else -y; hol = np.maximum(np.hypot(x, (fr - .045) * 1.3) - w + .022, .035 - h); nick = np.hypot(x - .080, h - .18) - .030 + 9 * (p[:, 0] < 0); ear = np.maximum(np.maximum(ear, -hol), -nick)
    f = np.stack([.4 * np.sign(p[:, 0]) * np.clip(L[:, 0] * 5, 0, 1), -.30 - .4 * np.clip(-L[:, 1] * 3, 0, 1), -.9 * np.ones(len(p))], 1); wild = step(.36, .10, L[:, 2]) * step(.05, .09, le); ink = lambda k: np.maximum(step(.056, .043, le[k]), step(.013, .006, mo[k]))
    def paint(k): c, g = shade(p, f, k); mask = np.maximum(step(.02, -.03, L[k, 1] + .02 - .10 * np.clip(L[k, 0] * 5, 0, 1)), step(.05, .02, np.hypot(L[k, 0] - .072, (L[k, 1] - .115) * .8))); c = lerp(c, furry(p[k], f[k], MIST, SILV * .92, STAR), .88 * mask); sc = np.abs(L[k, 0] - .10 + .30 * (L[k, 1] - .03)) + 9 * ((np.abs(L[k, 1] - .06) > .11) | (p[k, 0] > 0)); c = lerp(c, np.array([176, 130, 140.]), step(.009, .004, sc) * .9); return lerp(c, INK, .95 * ink(k)), g * (1 - mask) * .8
    return [Shape(d - .005 * strands(p, f, 16, 4, 6) * wild, paint, lambda k: np.maximum(np.clip(.40 - .5 * hair(p[k], f[k]), 0, 1) * .85 * wild[k], step(.013, .004, mo[k])), FUR), Shape(nose, lambda k: INK * (1.3 + .4 * speck(p[k], 60))[:, None], None, (0, .2)), Shape(ear, lambda k: lerp(furry(p[k], np.tile(EF[:, 2], (len(k), 1)), NIGHT, DUSK * .9, MIST), MIST * 1.1, .8 * step(.012, -.004, hol[k])), lambda k: np.clip(.36 - .5 * hair(p[k], np.tile(EF[:, 2], (len(k), 1))), 0, 1), FUR), Shape(te, (244, 238, 220), None, (0, .22)), Shape(le - .036, iris(q, .036, EYE, (.9, .9), .30, (16, 10, 30), 1.1), None, (0, .05)), Shape(lids(q, .036, .004, .018, .55, .008, 4.), INK * 1.3, None, (0, .4))]
# ---- the irons
CO = np.array([0, 1.80, .76]); CU = unit(np.array([0, .78, .62])); cin, CMx = frame(CO, CU, (1, 0, 0))
def irons(p):
    q = cin(p); r = np.hypot(q[:, 0], q[:, 1] * 1.04); h = q[:, 2]; a = np.arctan2(q[:, 0], -q[:, 1]); d = np.maximum(np.abs(r - .385) - .034, np.abs(h) - .092) - .008; d = np.minimum(d, np.hypot(r - .400, np.abs(h) - .092) - .024); k_ = np.round(a / (np.pi / 5)) * np.pi / 5; st = np.sqrt((r * np.sin(a - k_))**2 + h**2 + (r * np.cos(a - k_) - .425)**2) - .040; d = np.minimum(d, st)
    lk = CMx @ np.array([0, -.455, -.01]) + CO; into, M = frame(lk, unit(np.array([0, .05, 1.])), (1, 0, 0)); e = into(p); x, y, z = e.T; body = np.maximum(np.maximum(np.abs(x) - .105, np.abs(y + .11) - .110), np.abs(z - .02) - .052) - .012; shk = np.hypot(np.hypot(x, np.maximum(y + .02, 0)) - .070, z - .02) - .020; shk = np.maximum(shk, -.02 - y); hole = np.minimum(np.hypot(x, y + .085) - .024, np.maximum(np.abs(x) - .011 + .10 * (y + .10), np.abs(y + .125) - .042)); body = np.maximum(body, -np.maximum(hole, .040 - z)); G = np.minimum(body, shk)
    cu = np.full(len(p), 9.)
    for n, L in LEGS.items():
        A, B = np.array(L[2]), np.array(L[3]); ax = unit(B - A); o = A + (B - A) * .52; w = p - o; hh = w @ ax; rr = np.linalg.norm(w - hh[:, None] * ax, axis=1); cu = np.minimum(cu, np.minimum(np.maximum(np.abs(rr - .102) - .020, np.abs(hh) - .068) - .006, np.hypot(rr - .112, np.abs(hh) - .066) - .017)); f = unit(np.array([.9 * np.sign(L[0][0]), 0, -.2])); ey = p - o - f * .150; cu = np.minimum(cu, np.hypot(np.hypot(ey @ ax, ey @ f) - .034, ey @ np.cross(ax, f)) - .014)
    rust = step(.10, .62, bumps(p, 5) + .45 * speck(p, 13))
    return [Shape(np.minimum(d, cu), lambda k: lerp(beaten(p[k], IRON, .040, .4), RUST * (.9 + .3 * speck(p[k], 26))[:, None], .75 * rust[k]), lambda k: dents(p[k], .035) * .4, METAL), Shape(G, lambda k: lerp(beaten(p[k], GOLDY, .03, .3, 1.), np.array([92, 116, 96.]), .5 * rust[k]), lambda k: dents(p[k], .03) * .3, (.65, .36))]
def hang(o, L): o = np.array(o, float); return curve([o + np.array(q) for q in L], 12)
CHAINS = {'neck': [hang(CO + CMx @ np.array([.415, -.10, -.04]), [(0, 0, 0), (.12, -.12, .02), (.17, -.36, -.03), (.13, -.60, .05)]), hang(CO + CMx @ np.array([-.415, -.10, -.04]), [(0, 0, 0), (-.12, -.10, -.06), (-.20, -.28, -.18), (-.19, -.44, -.30)])]}
for n, L in LEGS.items():
    A, B = np.array(L[2]), np.array(L[3]); o = A + (B - A) * .52 + unit(np.array([.9 * np.sign(L[0][0]), 0, -.2])) * .185; s = np.sign(L[0][0]); CHAINS['leg_' + n] = [hang(o, [(0, 0, 0), (.045 * s, -.10, -.03), (.09 * s, -.19, -.10), (.10 * s, -.225, -.26 if n in ('fl', 'br') else -.16)])]
def chains(n):
    def shapes(p):
        d = np.full(len(p), 9.)
        for c in CHAINS[n]:
            d = np.minimum(d, links(p, c, .092, .030, .032, .0140)); e, t = c[-1], unit(c[-1] - c[-3]); b = unit(np.cross(t, [.3, .2, 1.])); q = p - e - t * .062; a, x = q @ t, q @ b; g = np.hypot(np.hypot(np.maximum(np.abs(a) - .030, 0), x) - .036, q @ np.cross(t, b)) - .0145; d = np.minimum(d, np.maximum(g, -(np.hypot(a - .055, x - .030) - .040)))      # the last link stands open where it gave
        return [Shape(d, lambda k: lerp(beaten(p[k], IRON * 1.1, .02, .4), RUST, .65 * step(.05, .6, bumps(p[k], 7))), None, METAL)]
    return shapes
BONES = Bones(dict(neck=(None, NK[0], .24), head=('neck', (0, 2.06, 1.02), .15), jaw=('head', (0, 2.1, 1.3), .0), leg_fl=(None, LEGS['fl'][0], .30), leg_fr=(None, LEGS['fr'][0], .30), leg_bl=(None, LEGS['bl'][0], .32), leg_br=(None, LEGS['br'][0], .32), tail=(None, TAIL[0], .16), tail_tip=('tail', TAIL[2], .20)))
NAMES = ('leg_fl', 'leg_fr', 'leg_bl', 'leg_br')
def bend(p):
    lg, cl, W = legs(p); dT = trunk(p); up = (p[:, 1] - 1.86) * .72 + (p[:, 2] - .82) * .62; n = step(-.10, .14, up); h = step(.20, .32, up); t = step(-.94, -1.08, p[:, 2]) * (p[:, 1] > .85); t = t * (np.minimum(lg, cl) > .02); e = step(-1.40, -1.62, p[:, 2]); k = step(-.02, .12, dT - np.minimum(lg, cl)) * step(1.50, 1.24, p[:, 1]) * (1 - n) * (1 - t); o = {m: k * (W == i) for i, m in enumerate(NAMES)}; o.update(neck=n * (1 - h), head=h, tail=t * (1 - e), tail_tip=t * e); return o
def parts():
    mane = lambda q: (q[:, 2] > .42) & (q[:, 1] > 1.42) & ((q[:, 1] - 1.86) * .72 + (q[:, 2] - .82) * .62 < .24); back = lambda q: (np.abs(q[:, 0]) < .16) & (q[:, 1] > 1.6) & (q[:, 2] < .5) & (q[:, 2] > -.95); thigh = lambda q: (q[:, 1] > .88) & (q[:, 1] < 1.35) & (q[:, 2] < -.75); tail = lambda q: q[:, 2] < -1.10; belly = lambda q: (q[:, 1] < 1.30) & (np.abs(q[:, 0]) < .20) & (q[:, 2] > -.5) & (q[:, 2] < .55); tw = np.diff(np.array(TAIL), axis=0)
    def along(q, o): i = np.clip(np.searchsorted(-np.array(TAIL)[1:, 2], -q[:, 2]), 0, 3); return unit(unit(tw[i]) + .42 * o)
    S = (MIST * .8, SILV * .85, SILV)
    P = [forge('hide', coat, (-.6, 0, -2.4), (.6, 2.4, 1.5), .0106, 42000, bend, detail=1.1, wear=(0, .05)), forge('head', head, (-.45, 1.85, .85), (.45, 2.95, 1.9), .0066, 20000, 'head', detail=1.5, wear=(0, .06)), shag('mane', mane, .24, 5, ((-.6, 1.2, .3), (.6, 2.4, 1.3)), ((-.85, .9, -.1), (.85, 2.7, 1.5)), 22000, bend, (.026, .040), .056, way=lambda q, o: unit(np.array([0, -.55, -.62]) + .55 * o)), shag('crest', back, .16, 6, ((-.3, 1.4, -1.), (.3, 2.1, .6)), ((-.5, 1.2, -1.4), (.5, 2.4, .8)), 9000, bend), shag('breeches', thigh, .17, 8, ((-.6, .8, -1.3), (.6, 1.4, -.6)), ((-.8, .5, -1.6), (.8, 1.6, -.4)), 7000, bend, cols=S), shag('brush', tail, .36, 9, ((-.3, .8, -2.4), (.6, 1.6, -1.0)), ((-.65, .4, -2.95), (.95, 2.0, -.9)), 19000, bend, (.036, .054), .050, way=along), shag('belly', belly, .13, 10, ((-.3, 1., -.6), (.3, 1.4, .6)), ((-.5, .8, -.8), (.5, 1.5, .8)), 5000, bend, cols=S),
        forge('irons', irons, (-.6, .1, -1.4), (.6, 2.35, 1.5), .0082, 17000, bend2, soft=.004, detail=1.1, wear=(.2, .25))]
    for n in CHAINS: c = np.concatenate(CHAINS[n]); P.append(forge('chain_' + n, chains(n), tuple(c.min(0) - .17), tuple(c.max(0) + .17), .0066, 5000 if n == 'neck' else 2200, 'neck' if n == 'neck' else n, detail=.9, wear=(.2, .25)))
    return P
def bend2(p): n = (p[:, 1] > 1.25) * 1.; W = np.argmin([np.linalg.norm(p - (np.array(L[2]) + np.array(L[3])) / 2, axis=1) for L in LEGS.values()], 0); return dict(neck=n, **{m: (1 - n) * (W == i) for i, m in enumerate(NAMES)})
if __name__ == '__main__': run(parts, BONES, (), 2.9, faces=175000)
