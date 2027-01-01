"""
People drawn in code in the manner of animation, with the monsters' kit (tools/monsters/creature.py): clean colours, crisp
shadows, big drawn eyes, hair in broad pointed locks, coloured outlines. What a person needs on top of the kit is here:
the head, a face whose eyes and mouth change, hair, hands with fingers, folds in cloth. The game moves them with
src/three/brawlerRig.ts.

A head is drawn in its own space: y from -.9 (chin) to 1 (crown), x to its left, z forward. Every measure of a face is a
number in a Head, an Eyes and a Mouth, so no two people need look alike.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'monsters'))
from creature import *
from scipy.interpolate import PchipInterpolator

# What a surface is, as the game's light reads it (the first number of a Shape's `surf`; the second is how open to the light it lies)
CLOTH, SKIN_, HAIR, GLOSS = (0., 1.), (.35, 1.), (.7, 1.), (1., 1.)
# What it is woven of (the third number; 1: nothing one could see): the game lays the weave over it, fine as it is
CANVAS, JERSEY, NYLON, FLEECE, LEATHER = 0., .2, .4, .6, .8
def woven(what, open_=1., n=None, kind=0.): return (kind, open_, what) if n is None else np.c_[np.full(n, kind), np.broadcast_to(open_, n), np.full(n, what)]
def stitches(along, across, pitch=.0046, w=.0007): return (1 - step(w, w * 1.9, np.abs(across))) * (np.abs((along / pitch) % 1 - .5) < .33)
def aged(c, p, much=1.):
    """Cloth that has been worn and washed: no colour lies quite even."""
    return c * (1 + much * (.030 * speck(p, 11) + .026 * speck(p, 34, 2) + .022 * speck(p, 120, 4)))[:, None]


def cut(a, b, k):
    """a with b taken out of it, the edge rounded by k."""
    return -melt(-a, b, k)
def cel(name, shapes, lo, hi, cell, faces, bone, even=None, ink=1, clear=False, **k):
    """A part painted like animation. even(p, n): normals to light it by instead of its own (a face takes no lumpy
    shadows). ink: how thick its outline is, against the rest (0: none; or one for each point). clear: no shadows of its own in the gaps."""
    q = forge(name, shapes, lo, hi, cell, faces, bone, wear='cel', **k); q.even = even; q.ink = ink; q.clear = clear; return q
def bake(parts, bones, height, faces, drawn, quality=90, **more):
    """python3 tools/brawlers/<name>.py out.glb [picture size] [part,part...]"""
    out = sys.argv[1]; size = int(sys.argv[2]) if len(sys.argv) > 2 else 2048; P = parts(); total = sum(p.faces for p in P if not p.mesh)
    if len(sys.argv) > 3: P = [p for p in P if any(p.name.startswith(k) for k in sys.argv[3].split(','))]
    for p in P: p.faces = p.faces if p.mesh else int(p.faces * (faces * .7 if FAST else faces) / total); p.cell *= 1.2 if FAST else 1
    fitted(P); meshes, pics = build(P, size); by = {p.name: p for p in P}
    for n, (v, nn, u, f) in meshes.items():
        if by[n].even: meshes[n] = (v, by[n].even(v, nn), u, f)
    write_monster(out, P, meshes, pics, bones, height, ink=.00125, quality=quality, drawn=drawn(), **more)


class Turned:
    """A body given level by level, as on a lathe that knows front from side: at each height its half width, its front and
    its back. power: how square its corners are (2: round)."""
    def __init__(s, wide, front, back, power=2.15, mid=.42):
        lo = max(a[0][0] if a[0][0] < a[-1][0] else a[-1][0] for a in (wide, front, back)); hi = min(max(a[0][0], a[-1][0]) for a in (wide, front, back)); s.y = np.linspace(lo, hi, 900); f = lambda a: PchipInterpolator(*np.array(sorted(a)).T)(s.y); s.w, s.f, s.b = np.maximum(f(wide), 1e-4), f(front), f(back); s.p, s.mid = power, mid
    def at(s, y): return [np.interp(y, s.y, a) for a in (s.w, s.f, s.b)]
    def __call__(s, q, more=0.):
        y = q[:, 1]; w, f, b = s.at(y); c = b + (f - b) * s.mid; z = q[:, 2] - c; dz = np.maximum(np.where(z > 0, f - c, c - b), 1e-4) + more; w = w + more; r = (np.abs(q[:, 0] / w)**s.p + np.abs(z / dz)**s.p)**(1 / s.p); rad = np.hypot(q[:, 0], z); d = np.where(r > 1e-6, rad * (1 - 1 / np.maximum(r, 1e-6)), -np.minimum(w, dz)); return np.maximum(d, np.maximum(s.y[0] - y, y - s.y[-1]))


class Head(Turned):
    """The measures of a head (in head space)."""
    nose = (-.385, .715); ear = .19; wings = None; bridge_r = (.016, .020, .028)   # wings: (how thick, how far out)
    def __init__(s, wide=(), front=(), back=(), **k):
        for a, b in k.items(): setattr(s, a, b)
        W = [(1., .0), (.985, .15), (.95, .30), (.88, .44), (.76, .57), (.60, .670), (.40, .725), (.20, .730), (.0, .705), (-.18, .665), (-.32, .610), (-.44, .535), (-.55, .440), (-.65, .335), (-.74, .235), (-.81, .155), (-.855, .090), (-.880, .0)]
        Z = [(1., -.10), (.985, .05), (.95, .18), (.88, .32), (.76, .45), (.60, .555), (.40, .615), (.20, .632), (.06, .622), (-.10, .588), (-.24, .590), (-.36, .598), (-.47, .580), (-.55, .586), (-.63, .556), (-.71, .556), (-.79, .540), (-.845, .495), (-.880, .420)]
        K = [(1., -.10), (.985, -.28), (.95, -.44), (.88, -.60), (.76, -.74), (.60, -.85), (.40, -.92), (.20, -.93), (.0, -.88), (-.18, -.74), (-.32, -.50), (-.42, -.24), (-.52, -.02), (-.62, .14), (-.72, .26), (-.80, .33), (-.880, .40)]
        new = lambda base, a: sorted([b for b in base if all(abs(b[0] - c[0]) > .045 for c in a)] + list(a)); Turned.__init__(s, new(W, wide), new(Z, front), new(K, back), 2.2, .46); y, z = s.nose; s.bridge = curve([(0, y + .30, .588), (0, y + .14, z - .088), (0, y, z - .030)], 6)
    def skin(s, q):
        d = Turned.__call__(s, q); m = fold(q); n = chain(m, s.bridge, thick(len(s.bridge), *s.bridge_r))[0]; d = melt(d, n, .050)
        if s.wings: d = melt(d, ellipsoid(m, (s.wings[1], s.nose[0] - .008, s.nose[1] - .070), (s.wings[0], s.wings[0] * .85, s.wings[0] * 1.2)), .030)
        return d
    def ears(s, q):
        m = fold(q); u = m - np.array([.700, -.17, -.10]); a = .50; x, z = u[:, 0] * np.cos(a) - u[:, 2] * np.sin(a), u[:, 0] * np.sin(a) + u[:, 2] * np.cos(a); y = u[:, 1]; z = z + .25 * y
        o = (np.hypot(z / .105, np.where(y > 0, y / s.ear, y / (s.ear * 1.05))) - 1) * .10 + .10 * np.clip(-y, 0, 1) * (z < 0); plate = np.maximum(np.abs(x - .02) - .030, o); return cut(plate, ellipsoid(np.c_[x, y, z], (.07, .01, .005), (.05, s.ear * .66, .062)), .012)
    def front(s, x, y):
        """How far forward the skin is at x, y."""
        lo, hi = np.full(len(x), .0), np.full(len(x), .95)
        for _ in range(26): m = (lo + hi) / 2; i = s.skin(np.c_[x, y, m]) < 0; lo, hi = np.where(i, m, lo), np.where(i, hi, m)
        return lo


# ---- the face: eyes and a mouth in several drawings, one picture of masks the game colours and changes
CELL = 384
def raster(f, half):
    """f(u, v) over one cell of the picture (half: half its width and height). Its edges are soft by themselves, a dot wide."""
    a = (np.arange(CELL) + .5) / CELL * 2 - 1; u, v = np.meshgrid(a * half[0], -a * half[1]); return np.stack([np.asarray(c, float).reshape(CELL, CELL) for c in f(u.ravel(), v.ravel())], -1)
def inside(d, w=.0016): return 1 - step(-w, w, d)
def stroke(u, v, pts, rad, n=5): c = curve(np.c_[np.asarray(pts, float), np.zeros(len(pts))], n); return chain(np.c_[u, v, 0 * u], c, thick(len(c), *rad))[0]
class Eyes:
    """An eye from the front: u outwards from its middle, v up. Frames: open, half shut, shut, smiling, staring, wincing, sad, narrowed."""
    at = (.305, -.150); half = (.30, .30); iris = (-.004, -.030, .112, .150)   # its middle, its half width and height
    top = [(-.195, -.085), (-.160, .000), (-.060, .078), (.070, .108), (.165, .080), (.215, .005)]
    low = [(-.195, -.085), (-.125, -.145), (.000, -.170), (.110, -.155), (.190, -.085), (.215, .005)]
    lash = (.014, .030, .036, .036, .034, .016); wing = (.262, .046); crease = [(-.120, .098), (-.020, .152), (.090, .168), (.190, .132)]
    size = (1., 1.); slant = 0.; extra = ()   # how large, how much its outer corner is raised (radians); extra lashes: (from, to) in its own space
    def __init__(s, **k):
        for a, b in k.items(): setattr(s, a, b)
    def lids(s, k):
        T, L = np.array(s.top, float), np.array(s.low, float); mix = lambda o: L + (T - L) * o
        if k == 1: return mix(.50), L
        if k == 4: t = T.copy(); t[1:3, 1] -= (.030, .016); t[3:5, 1] += .010; return t, L
        if k == 6: t = mix(.84); t[1:3, 1] += .016; t[3:, 1] -= (.018, .034, .030); l = L.copy(); l[-1] = t[-1]; return t, l
        if k == 7: t = mix(.72); l = L.copy(); l[1:5, 1] += .022; return t, l
        return T, L
    def frame(s, k):
        def draw(u, v):
            u, v = (u * np.cos(s.slant) + v * np.sin(s.slant)) / s.size[0], (v * np.cos(s.slant) - u * np.sin(s.slant)) / s.size[1]; off = np.full(len(u), 9.)
            if k in (2, 3, 5):
                C = {2: [(-.190, -.085), (-.090, -.128), (.040, -.132), (.160, -.088), (.228, -.030)], 3: [(-.190, -.110), (-.110, -.005), (.010, .034), (.130, -.010), (.222, -.110)], 5: [(-.170, -.020), (-.040, -.062), (.120, -.080), (.222, -.070)]}[k]
                d = stroke(u, v, C, (.007, .017, .021, .020, .007))
                if k == 5: d = np.minimum(d, stroke(u, v, [(-.165, -.150), (-.030, -.104), (.120, -.082), (.215, -.072)], (.005, .012, .015, .009)))
                if k == 2:
                    for a, b in (((.150, -.096), (.205, -.128)), ((.190, -.064), (.250, -.082))): d = np.minimum(d, stroke(u, v, [a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 + .003), b], (.013, .008, .002)))
                e = stroke(u, v, [(a + .01, b + .085 + .02 * (k == 2)) for a, b in C[1:4]], (.001, .005, .001)) if k != 5 else off
                return inside(d), 0 * u, .55 * inside(e)
            T, L = s.lids(k); t, l = curve(np.c_[T, 0 * T[:, 0]], 6)[:, :2], curve(np.c_[L, 0 * L[:, 0]], 6)[:, :2]; W = thick(len(t), *s.lash) * (1 if k not in (1, 7) else .9); N = unit(np.c_[-np.gradient(t[:, 1]), np.gradient(t[:, 0])]); N[:, 1] = np.abs(N[:, 1]); up = t + N * W[:, None]; dy = t[-1, 1] - s.top[-1][1]
            hole = poly(u, v, np.vstack([t, l[::-1][1:-1]])); lash = np.minimum(poly(u, v, np.vstack([t, [(s.wing[0], s.wing[1] + dy * .8)], up[::-1]])), stroke(u, v, t[::3], (.004, .010, .013, .013, .012, .006), 2))
            lid = lambda x: np.interp(x, t[:, 0], t[:, 1])
            for x, bx, by in ((.186, .258, -.006),): a = (x, lid(x) + .012); b = (bx, lid(x) + by); lash = np.minimum(lash, stroke(u, v, [a, ((a[0] + b[0]) / 2, (a[1] + b[1]) / 2 - .006), b], (.013, .008, .0015)))
            for a, b in s.extra: lash = np.minimum(lash, stroke(u, v, [a, ((a[0] + b[0]) / 2 + .006, (a[1] + b[1]) / 2 - .008), b], (.012, .0075, .0012)))
            under = stroke(u, v, l[7:-1], (.0005, .004, .0075, .0110)); inner = stroke(u, v, [l[0], l[2], l[5]], (.007, .005, .0008)); h = inside(hole, .002); topd = np.interp(u, t[:, 0], t[:, 1]) - v
            dk = np.maximum(inside(lash), np.maximum(inside(under), inside(inner))); c = [(a, b + (T[:, 1] - np.array(s.top)[:, 1])[2:4].mean() * .75) for a, b in s.crease]
            return dk, h, np.where(h > .5, 1 - step(.040, .046, topd), .75 * inside(stroke(u, v, c, (.0006, .0045, .0050, .0008))))
        return raster(draw, s.half)
    def coloured(s, dark=(104, 26, 14), mid=(226, 92, 20), pale=(255, 206, 84), pupil=(.36, .40), rays=23, lights=((-.36, .44, .25, 1.25), (.38, -.40, .11, 1.)), rim=.50):
        """The iris, seen from the front: lit from below as through amber, with two lights in it."""
        dark, mid, pale = [np.asarray(c, float) for c in (dark, mid, pale)]
        def draw(x, y):
            a = np.hypot(x, y); t = .5 + y * .5; C = lerp(lerp(pale, mid, step(.16, .46, t)), dark, step(.46, .86, t)); w = np.arctan2(y, x); ray = .5 + .5 * np.sin(w * rays + 2.5 * np.sin(w * 7)); ring = (a > .46) * (a < .84); C = lerp(C, pale, ray * ring * (1 - step(.30, .62, t)) * .55); C = lerp(C, dark, (1 - ray) * ring * step(.4, .7, t) * .35)
            C = lerp(C, pale, (1 - step(.50, .62, np.hypot(x / .80, (y + .46) / .44))) * .70); C = lerp(C, dark * rim, step(.83, .90, a)); C = lerp(C, (30, 8, 14), 1 - step(.92, 1.06, np.hypot(x / pupil[0], y / pupil[1]))); C = lerp(C, mid, (1 - step(.0, .07, np.abs(np.hypot(x / pupil[0], y / pupil[1]) - 1.10))) * .5)
            for hx, hy, hr, hk in lights: C = lerp(C, (255, 255, 255), 1 - step(.90, 1.06, np.hypot(x - hx, (y - hy) / hk) / hr))
            return C.T / 255
        return raster(draw, (1.04, 1.04))
class Mouth:
    """Frames: a half smile, a grin, a shout, gritted teeth, down at the corners, talking, pleased, a crooked grin."""
    at = (0, -.585); half = (.24, .24); size = (1., 1.); fang = 0   # fang: a sharp tooth on that side
    def __init__(s, **k):
        for a, b in k.items(): setattr(s, a, b)
    def frame(s, k):
        def draw(u, v):
            u, v = u / s.size[0], v / s.size[1]; z = 0 * u
            def shape(top, low): return poly(u, v, np.vstack([curve(np.c_[np.array(top, float), np.zeros(len(top))], 6)[:, :2], curve(np.c_[np.array(low, float), np.zeros(len(low))], 6)[::-1][1:-1, :2]]))
            if k in (0, 4, 6):
                C = {0: [(-.110, .002), (-.040, -.018), (.050, -.010), (.118, .030), (.136, .044)], 4: [(-.090, -.030), (-.030, .002), (.040, .000), (.095, -.034)], 6: [(-.130, .034), (-.070, -.016), (.0, -.032), (.070, -.016), (.130, .034)]}[k]
                return inside(stroke(u, v, C, (.0035, .0075, .0085, .0080, .0035))), z, .5 * inside(stroke(u, v, [(-.030, -.075), (.0, -.079), (.030, -.075)], (.0005, .0045, .0005)))
            T, L = {1: ([(-.150, .040), (-.070, .010), (.0, .004), (.070, .010), (.150, .046)], [(-.150, .040), (-.100, -.056), (.0, -.104), (.100, -.054), (.150, .046)]), 2: ([(-.105, .034), (-.050, .062), (.0, .058), (.050, .062), (.105, .034)], [(-.105, .034), (-.100, -.040), (-.062, -.118), (.0, -.146), (.062, -.118), (.100, -.040), (.105, .034)]), 3: ([(-.130, .012), (-.050, .024), (.040, .022), (.125, .024)], [(-.130, .012), (-.090, -.048), (.030, -.056), (.125, .024)]), 5: ([(-.062, .004), (.0, .016), (.062, .006)], [(-.062, .004), (.0, -.060), (.062, .006)]), 7: ([(-.080, -.008), (.010, -.006), (.090, .020), (.140, .054)], [(-.080, -.008), (.020, -.060), (.110, -.030), (.140, .054)])}[k]
            d = shape(T, L); m = inside(d); t = np.array(curve(np.c_[np.array(T, float), np.zeros(len(T))], 9)); y = np.interp(u, t[:, 0], t[:, 1]); low = {1: .040, 2: .034, 3: .20, 5: .014, 7: .030}[k]; teeth = inside(d + .009) * (1 - step(low, low + .004, y - v)); tongue = inside(np.maximum(d + .009, np.hypot(u / .085, (v + {1: .120, 2: .150}.get(k, 9)) / .060) * .06 - .06))
            if k == 3: teeth = teeth * step(.0015, .004, np.abs(v + .014 - .10 * u * u)) * step(.001, .0035, np.abs((u + .5) % .046 - .023))
            if s.fang and k != 5: x0 = s.fang * .062; teeth = np.maximum(teeth, m * inside(poly(u, v, [(x0 - .015, .06), (x0 + .015, .06), (x0 + .002, np.interp(x0, t[:, 0], t[:, 1]) - low - .030)])))
            return np.maximum(m, inside(stroke(u, v, T, (.0015, .0050, .0060, .0050, .0015)))), teeth, tongue * (1 - teeth)
        return raster(draw, s.half)
def drawn_face(head, eyes, mouth, to_model, iris, even):
    """The picture (4 x 5 cells: eight eyes, eight mouths, the iris) and the plates it is shown on, laid on the head."""
    from kit import run as many
    job = [lambda k=k: eyes.frame(k) for k in range(8)] + [lambda k=k: mouth.frame(k) for k in range(8)] + [lambda: eyes.coloured(**iris) if isinstance(iris, dict) else eyes.coloured(*iris)]; R = many(lambda i: job[i](), len(job)); pic = np.zeros((CELL * 5, CELL * 4, 3), np.uint8)
    for i, r in enumerate(R): y, x = divmod(i, 4); pic[y * CELL:(y + 1) * CELL, x * CELL:(x + 1) * CELL] = np.clip(np.round(r * 255), 0, 255)
    plates = []
    for name, art, side in (('faceEyeL', eyes, 1), ('faceEyeR', eyes, -1), ('faceMouth', mouth, 1)):
        n = 22; a = np.linspace(-1, 1, n); u, v = [c.ravel() for c in np.meshgrid(a, a)]; x = (art.at[0] + u * art.half[0]) * side; y = art.at[1] + v * art.half[1]; z = head.front(x, y); q = np.c_[x, y, z]; nn = unit(np.stack([head.skin(q + e) - head.skin(q - e) for e in np.eye(3) * .01], 1)); p = to_model(q + nn * .010); i = np.arange(n * n).reshape(n, n); f = np.vstack([np.c_[i[:-1, :-1].ravel(), i[:-1, 1:].ravel(), i[1:, 1:].ravel()], np.c_[i[:-1, :-1].ravel(), i[1:, 1:].ravel(), i[1:, :-1].ravel()]])
        plates.append((name, 'head', p, even(p, nn), np.c_[u * .5 + .5, .5 - v * .5], f if side > 0 else f[:, ::-1]))
    return pic, plates


class Hair:
    """Locks of hair as animation draws them: broad, a little flat, ridged, pointed, each along its own line."""
    def __init__(s, lines, wide, middle=(0, .05, -.12), deep=.42, n=9, profs=None):
        """lines: points each lock runs through (its flat face looks away from the head's middle); wide: half its breadth; profs: how each swells along its line."""
        C, S, H, O, W, T = [], [], [], [], [], []
        for i, (l, w) in enumerate(zip(lines, wide)):
            prof = profs[i] if profs else (.55, .92, 1., .90, .62, .03)
            c = curve(l, max(4, round(n * 4 / (len(l) - 1)))); t = np.r_[0, np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))]; t = t / t[-1]; d = unit(np.gradient(c, axis=0)); u = unit(c - np.asarray(middle, float)); u = unit(u - (u * d).sum(1, keepdims=True) * d)
            for _ in range(6): u = unit(np.r_[u[:1], (u[:-2] + 2 * u[1:-1] + u[2:]) / 4, u[-1:]]); u = unit(u - (u * d).sum(1, keepdims=True) * d)
            C.append(c); O.append(u); S.append(np.cross(d, u)); H.append(w * np.interp(t, np.linspace(0, 1, len(prof)), prof)); W.append(np.full(len(c), i)); T.append(t)
        s.C, s.S, s.O, s.H, s.W, s.T = map(np.concatenate, (C, S, O, H, W, T)); s.deep = deep if np.ndim(deep) == 0 else np.asarray(deep, float)[s.W]; s.n = len(lines); s.last = np.r_[s.W[1:] != s.W[:-1], True]; s.tree = cKDTree(s.C)
    def at(s, p, k=8):
        """Distance, how far along (0..1), how far across (-1..1), which lock, and how high on its back (-1..1)."""
        _, j = s.tree.query(p, k=k); best = np.full(len(p), 9.); al, ac, hi = np.zeros((3, len(p))); who = np.zeros(len(p), int)
        for c in range(k):
            a = j[:, c]; a = np.where(s.last[a], a - 1, a); A, E = s.C[a], s.C[a + 1] - s.C[a]; t = np.clip(((p - A) * E).sum(1) / np.maximum((E * E).sum(1), 1e-12), 0, 1); q = p - A - t[:, None] * E; h = s.H[a] * (1 - t) + s.H[a + 1] * t; S = s.S[a] * (1 - t[:, None]) + s.S[a + 1] * t[:, None]; O = s.O[a] * (1 - t[:, None]) + s.O[a + 1] * t[:, None]; v, w = (q * S).sum(1), (q * O).sum(1); z2 = np.maximum((q * q).sum(1) - v * v - w * w, 0)
            th = np.maximum(h * (s.deep if np.ndim(s.deep) == 0 else s.deep[a]), .0012); x = np.abs(v) / np.maximum(h, 1e-4); d = np.where(x < 1, np.abs(w) - th * (.55 * np.sqrt(np.maximum(1 - x * x, 0)) + .45 * (1 - x)), np.hypot(np.abs(v) - h, w)); d = np.sqrt(np.maximum(d, 0)**2 + z2) + np.minimum(d, 0); f = d < best
            best = np.where(f, d, best); al = np.where(f, s.T[a] * (1 - t) + s.T[a + 1] * t, al); ac = np.where(f, v / np.maximum(h, 1e-4), ac); hi = np.where(f, w / th, hi); who = np.where(f, s.W[a], who)
        return best, al, ac, who, hi
    def mesh(s, place, rows=13, round_=12, each=None):
        """The locks as skins drawn along their lines, so their points stay sharp. place(q): from head space to the model's."""
        V, F, o = [], [], 0; lot = (rows, round_)
        for i in range(s.n):
            rows, round_ = each(i) if each else lot; a = np.arange(round_) / round_ * 2 * np.pi; ca, sa = np.cos(a), np.sin(a); sa = np.sign(sa) * (.55 * np.abs(sa) + .45 * (1 - np.abs(ca)))
            g = np.flatnonzero(s.W == i); w = np.linspace(0, 1, rows)**.92; at = lambda A: np.stack([np.interp(w, s.T[g], A[g, c]) for c in range(3)], 1); C, S, O = at(s.C), at(s.S), at(s.O); h = np.interp(w, s.T[g], s.H[g])[:, None, None]; th = np.maximum(h * (s.deep if np.ndim(s.deep) == 0 else s.deep[g[0]]), .0012); R = C[:, None] + S[:, None] * h * ca[None, :, None] + O[:, None] * th * sa[None, :, None]; m = rows; R = R[:-1].reshape(-1, 3); v = np.vstack([R, C[0], C[-1]]); r = np.arange(round_); n = (r + 1) % round_; f = []
            for j in range(m - 2): b = j * round_; f += [np.c_[b + r, b + n, b + round_ + n], np.c_[b + r, b + round_ + n, b + round_ + r]]
            b = (m - 2) * round_; f += [np.c_[n, r, np.full(round_, len(R))], np.c_[b + r, b + n, np.full(round_, len(R) + 1)]]; f = np.vstack(f); q = place(v); e = q[f]
            if np.einsum('ij,ij->', e[:, 0] - q.mean(0), np.cross(e[:, 1] - e[:, 0], e[:, 2] - e[:, 0])) < 0: f = f[:, ::-1]
            V.append(q); F.append(f + o); o += len(v)
        return np.vstack(V), np.vstack(F)


# ---- hands: y along the fingers, x towards the thumb, z out of the back
FINGERS = (('index', .0262, .0870, .066, .0094), ('middle', .0088, .0915, .073, .0097), ('ring', -.0088, .0880, .068, .0092), ('little', -.0255, .0790, .054, .0083))
def finger_lines(curl=.16):
    """Each finger's joints, a little bent, as a hand at rest is."""
    L = {}
    for i, (n, x, y, l, r) in enumerate(FINGERS):
        a = np.array([x, y, .0005 - .002 * abs(i - 1)]); pts = [a]; an = curl * (.7 + .25 * i); out = (x - .002) * 1.5
        for f in (.44, .31, .25): pts.append(pts[-1] + l * f * unit(np.array([out, np.cos(an), -np.sin(an)]))); an += curl * 1.3
        L[n] = np.array(pts)
    L['thumb'] = np.array([(.0190, .0160, -.0060), (.0385, .0400, -.0110), (.0520, .0640, -.0140), (.0585, .0850, -.0155)]); return L
LINES = finger_lines()
def fingers(q):
    """The palm, all fingers, and for each point: which finger (0: thumb .. 4: little) and how far along it."""
    pal = Turned([(-.012, .0235), (.004, .0255), (.030, .0345), (.060, .0395), (.085, .0385), (.098, .030)], [(-.012, .0170), (.030, .0135), (.070, .0125), (.098, .0095)], [(-.012, -.0165), (.030, -.0175), (.070, -.0145), (.098, -.0095)], 2.5, .5)(q)
    pal = melt(pal, ellipsoid(q, (.0195, .0300, -.0080), (.0175, .0280, .0125)), .012); d = np.full(len(q), 9.); who = np.zeros(len(q), int); t = np.zeros(len(q))
    for i, (n, r) in enumerate((('thumb', .0125),) + tuple((f[0], f[4]) for f in FINGERS)):
        e, u = limb(q, LINES[n], (r * 1.06, r * .98, r * .96, r * .74), 5); f = e < d; who = np.where(f, i, who); t = np.where(f, u, t); d = np.minimum(d, e) if i else e
    return pal, d, who, t


# ---- cloth
def creases(t, a, r, folds, eps=.0011):
    """Folds drawn one by one, as an artist sets them: each runs from (t0, angle0) to (t1, angle1) round a limb r thick, deep where
    it starts and dying out. folds: (t0, a0, t1, a1, how broad[, how bent]), t in model units, angles in degrees. Returns how far
    the cloth stands out (-1..1) and where a fold lies in its own shade (0..1)."""
    H, W = np.zeros(len(t)), np.zeros(len(t))
    for t0, a0, t1, a1, w, *b in folds:
        e0, e1 = t1 - t0, np.radians(a1 - a0) * r; n = np.hypot(e0, e1); e0, e1 = e0 / n, e1 / n; x, y = t - t0, np.angle(np.exp(1j * (a - np.radians(a0)))) * r; u = (x * e0 + y * e1) / n; v = y * e0 - x * e1; v = v - (b[0] if b else .12) * n * 4 * u * (1 - u) * (1 if e1 > 0 else -1); v = v * (1 if e1 > 0 else -1)
        T = step(-.06, .10, u) * np.clip(1.06 - u, 0, 1)**.8 * (u < 1.06); ww = w * T + 1e-6; H = np.where(np.abs(v) < 4 * w, H + .75 * np.exp(-((v - 1.35 * w) / (1.1 * w))**2) * T - np.exp(-(v / (.7 * w))**2) * T, H)
        W = np.maximum(W, step(-eps, eps, v) * (1 - step(ww - eps, ww + eps, v)) * (ww > .0012))
    return H, W
def pleats(t, a, at, wide, n, twist=0., side=None, spread=1.2, seed=0.):
    """Folds where cloth gives: n ridges round `at` (along t), `wide` of it, slanting by `twist` with the angle a; side: the angle they gather on. 0..1"""
    ph = (t - at) / wide; e = np.exp(-ph**2 * 1.4); f = ph * n * np.pi * .5 + twist * np.sin(a + seed) + .9 * np.sin(a * 2 + seed * 2.3) + seed; r = np.abs(np.sin(f)); r = 1 - r**.75; r = r * (1 if side is None else np.clip(.5 + .5 * np.cos(a - side), 0, 1)**(1 / spread)); return e * r
