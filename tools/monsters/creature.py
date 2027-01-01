"""
Monsters drawn in code, with the balls' own kit (tools/balls/kit.py): solids given by their distance, meshed, painted and
packed. What a creature needs on top of a ball is here: fur, beaten metal, leather, and a skeleton. Every part hangs on
a bone (or bends between several), named as the game moves them (src/three/pose.ts).
"""
import json, os, struct, sys
from io import BytesIO
from scipy.spatial import cKDTree
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'balls'))
from kit import FAST, PLAIN, Part, box, box2, build, chain, curve, ellipsoid, melt, poly, slab, speck, sphere, step, turn, unit
from plates import bumps

class grain:
    """Space broken into uneven cells of about `size`: how far a point is from the nearest border, and which cell holds it. Worked out
    on the spot from the cells round the point, so fine grain over a whole monster takes no memory."""
    NEAR = np.stack(np.meshgrid(*[np.arange(3)] * 3, indexing='ij'), -1).reshape(-1, 3) - 1
    def __init__(s, size, seed=1): s.size, s.seed = size, seed
    def spot(s, c):
        h = c[..., 0] * 73856093 ^ c[..., 1] * 19349663 ^ c[..., 2] * 83492791 ^ s.seed * 2654435; h = (h ^ (h >> 13)) * 1274126177 & 0x7fffffff; return h, np.stack([(h >> k & 1023) / 1023. for k in (2, 11, 20)], -1)
    def near(s, p):
        """How far from the middle of its cell, and which cell."""
        n = 20000
        if len(p) > n: r = [s.near(p[i:i + n]) for i in range(0, len(p), n)]; return np.concatenate([a for a, _ in r]), np.concatenate([b for _, b in r])
        q = p / s.size; h, o = s.spot(np.floor(q).astype(np.int64)[:, None] + s.NEAR); S = np.floor(q)[:, None] + s.NEAR + .08 + .84 * o; D = ((S - q[:, None])**2).sum(2); i = D.argmin(1); r = np.arange(len(p)); return np.sqrt(D[r, i]) * s.size, h[r, i] % 100003
    def at(s, p):
        n = 20000
        if len(p) > n: r = [s.at(p[i:i + n]) for i in range(0, len(p), n)]; return np.concatenate([a for a, _ in r]), np.concatenate([b for _, b in r])
        q = p / s.size + .16 * np.stack([bumps(p, 2.6 / s.size), bumps(p[:, [1, 2, 0]], 2.3 / s.size), bumps(p[:, [2, 0, 1]], 2.9 / s.size)], 1); c = np.floor(q).astype(np.int64)[:, None] + s.NEAR; h, o = s.spot(c); S = c + .08 + .84 * o; D = ((S - q[:, None])**2).sum(2); i = np.argpartition(D, 2, 1)[:, :3]; i = np.take_along_axis(i, np.argsort(np.take_along_axis(D, i, 1), 1), 1); r = np.arange(len(p)); a = S[r, i[:, 0]]; d = np.full(len(p), 9.)
        for k in (1, 2): b = S[r, i[:, k]]; d = np.minimum(d, (((a + b) / 2 - q) * unit(b - a)).sum(1))
        return np.maximum(d, 0) * s.size, h[r, i[:, 0]] % 100003
def thick(n, *r): return np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(r)), r)
def limb(q, pts, rad, n=9): c = curve(pts, n); return chain(q, c, thick(len(c), *rad))
def fold(p): return np.c_[np.abs(p[:, 0]), p[:, 1:]]
def ramp(t, *cols): C = np.asarray(cols, float); x = np.clip(t, 0, 1) * (len(C) - 1); return np.stack([np.interp(x, np.arange(len(C)), C[:, k]) for k in range(3)], 1)
def lerp(a, b, t): t = np.asarray(t); t = t[:, None] if t.ndim else t; return np.asarray(a, float) * (1 - t) + np.asarray(b, float) * t
def rnd(i, k=0.): h = np.sin(np.asarray(i, float) * 12.9898 + k * 78.233) * 43758.5453; return h - np.floor(h)
def frame(o, z, x=(1., 0, 0)):
    """Local axes at o: z along `z`, x as near `x` as it can be. Returns into(p) and the axes."""
    c = unit(np.asarray(z, float)); a = np.asarray(x, float); a = unit(a - (a @ c) * c); b = np.cross(c, a); M = np.stack([a, b, c], 1); o = np.asarray(o, float); return (lambda p: (p - o) @ M), M


class Shape:
    """One skin of a part: its distance, its colour (a constant, or f(which) giving colours, or colours and glow), its relief
    (f(which), 0 to 1 deep) and its surface (metalness, roughness: two numbers, or f(which))."""
    def __init__(s, d, col, ln=None, surf=(0, .8)): s.d, s.col, s.ln, s.surf = d, col, ln, surf
def forge(name, shapes, lo, hi, cell, faces, bone, soft=.009, **k):
    """A Part made of Shapes; `soft` rounds the corners between them; `bone` is the bone it rides on, or f(p) giving {bone: weight}."""
    def dist(p):
        was = PLAIN[0]; PLAIN[0] = True
        try:
            S = shapes(p); d = S[0].d   # run together by a hair's breadth, so where two skins meet the mesh has a small round corner, not a saw's edge
            for s in S[1:]: d = melt(d, s.d, soft)
            return d
        finally: PLAIN[0] = was
    def pick(p): S = shapes(p); return S, np.argmin([s.d for s in S], 0)
    def paint(p):
        S, w = pick(p); c = np.empty((len(p), 3)); g = np.zeros((len(p), 3))
        for i, s in enumerate(S):
            m = np.flatnonzero(w == i)
            if not len(m): continue
            r = s.col(m) if callable(s.col) else np.asarray(s.col, float); r, gl = r if isinstance(r, tuple) else (r, None); c[m] = r
            if gl is not None: g[m] = gl if np.ndim(gl) == 2 else c[m] * np.reshape(gl, (-1, 1))
        return c, g
    def lines(p):
        S, w = pick(p); o = np.zeros(len(p))
        for i, s in enumerate(S):
            if s.ln is None: continue
            m = np.flatnonzero(w == i)
            if len(m): o[m] = s.ln(m)
        return o
    def surface(p):
        S, w = pick(p); o = np.ones((len(p), 3))   # (a third number, where a Shape gives one: what it is woven of)
        for i, s in enumerate(S):
            m = np.flatnonzero(w == i)
            if len(m): v = np.asarray(s.surf(m) if callable(s.surf) else s.surf); o[m, :v.shape[-1]] = v
        return o if (o[:, 2] < 1).any() else o[:, :2]
    q = Part(name, dist, paint, lo, hi, cell, faces, lines=lines, node=name, surface=surface, **k); q.bone = bone; return q
def mirrored(part, name, bone):
    """The same part on the other side."""
    f = np.array([-1, 1, 1.]); lo = (-part.hi[0], *part.lo[1:]); hi = (-part.lo[0], *part.hi[1:])
    q = Part(name, lambda p: part.sdf(p * f), lambda p: part.paint(p * f), lo, hi, part.cell, part.faces, lines=lambda p: part.lines(p * f), node=name, surface=lambda p: part.surface(p * f), detail=part.detail, wear=part.wear); q.bone = bone; return q

def rot(axis, a):
    """The axes turned by `a` about `axis`, the right-handed way."""
    x, y, z = unit(np.asarray(axis, float)); K = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]]); return np.eye(3) + np.sin(a) * K + (1 - np.cos(a)) * K @ K
class Move:
    """Where a piece drawn for one body goes on another: its point `a` with axes A comes to `b` with axes B, `s` times as big."""
    def __init__(m, a, A, b, B, s): m.a, m.A, m.b, m.B, m.s = np.asarray(a, float), np.asarray(A, float), np.asarray(b, float), np.asarray(B, float), np.ones(3) * s
    def back(m, p): return m.a + (((p - m.b) @ m.B) / m.s) @ m.A.T
    def on(m, q): return m.b + (((np.asarray(q, float) - m.a) @ m.A) * m.s) @ m.B.T
def carry(q, m, bone, name=None, faces=None, clip=None, cut=None, detail=None):
    """A part of the monster, moved. clip: kept inside that radius; cut(p): kept where it is below zero."""
    k = m.s.min(); c = m.on(np.array([[(q.lo, q.hi)[i >> a & 1][a] for a in range(3)] for i in range(8)]))
    def sdf(p):
        d = q.sdf(m.back(p)) * k
        if clip: r = np.linalg.norm(p, axis=1); d = np.maximum(np.maximum(d, r - clip), .79 - r)   # (what lies under the hair is left out)
        return np.maximum(d, cut(p)) if cut else d
    r = Part(name or q.name, sdf, lambda p: q.paint(m.back(p)), tuple(c.min(0)), tuple(c.max(0)), max(q.cell * k, .0062), faces or q.faces, lines=lambda p: q.lines(m.back(p)), node=name or q.name, surface=lambda p: q.surface(m.back(p)), detail=detail or q.detail, wear=q.wear); r.bone = bone; return r
def load(path, name):
    """A design as a module of its own, so its colours and joints can be changed without touching the original."""
    import importlib.util
    s = importlib.util.spec_from_file_location(name, path); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); return m


# ---- skins
def strands(p, flow, f=62, s=7, k=0):
    """Noise drawn out along `flow`: hair. -1 to 1."""
    flow = np.asarray(flow, float); a = (p * flow).sum(-1, keepdims=True); return speck(p - flow * a * (1 - 1 / s), f, k)
def hair(p, flow): return .50 * strands(p, flow, 34, 6, 1) + .55 * strands(p, flow, 88, 9, 2)
def furry(p, flow, dark, col, tip, h=None):
    """Hair's colour: dark between the strands, each lock its own shade."""
    h = hair(p, flow) if h is None else h; b = strands(p, flow, 13, 4, 3); return ramp(.46 + .42 * h + .20 * b, dark, col, col, tip)
def dents(p, size=.055, seed=4):
    """Hammer marks: shallow bowls side by side."""
    g = grain(size, seed); d, _ = g.near(p); return np.clip(1 - (d / (size * .62))**2, 0, 1)
def beaten(p, col, size=.055, soot=0., patina=0., seed=4):
    """Beaten metal: every hammer mark its own tone, soot in the hollows, a little green where it is old."""
    g = grain(size, seed); d, i = g.near(p); c = np.asarray(col, float) * (.80 + .30 * rnd(i) + .12 * np.clip(d / size, 0, 1))[:, None]; b = bumps(p, 5.2) + .6 * speck(p, 22, 4)
    if patina: c = lerp(c, (74, 132, 116), np.clip(b - .35, 0, 1) * patina)
    return c * (1 - (soot + .25 * soot * speck(p, 9, 2)) * np.clip(.5 - bumps(p, 3.1), 0, 1))[:, None]
def wrinkle(p, size=.042, seed=9):
    """Folds of thick skin: long cells lying across, their edges broken up so no net shows. 0..1."""
    q = p + .35 * size * np.stack([speck(p, .5 / size, 3), speck(p, .5 / size, 4), speck(p, .5 / size, 5)], 1); a = grain(size * 1.9, seed).at(q * [1, 2.3, 1.2])[0]; b = grain(size * .55, seed + 1).at(q * [1, 1.5, 1])[0]
    keep = step(-.25, .55, speck(p, .45 / size, 11)); return np.maximum((1 - step(0, size * .34, a)) * keep, .30 * (1 - step(0, size * .16, b)))
def hide(p, col, size=.042, seed=9):
    """Bare thick skin."""
    return np.asarray(col, float) * (.97 + .15 * bumps(p, 7) + .07 * speck(p, 34) - .26 * wrinkle(p, size, seed))[:, None]
def creases(p, size=.042, seed=9): return .8 * wrinkle(p, size, seed)


class Locks:
    """Many tapering locks of hair, each a bent cone; a point looks only at the ones nearest to it."""
    N = 9
    def __init__(s, roots, ways, lens, rads, curl=.25, up=None, seed=0):
        """roots n x 3, ways n x 3 (which way they lie), up n x 3 (away from the skin): each starts out of the skin and lies down again."""
        from scipy.spatial import cKDTree
        n = len(roots); r = np.random.default_rng(seed); ways = unit(ways); up = unit(up if up is not None else ways); side = unit(np.cross(ways, up) + 1e-6); L = np.asarray(lens)[:, None]; t = np.linspace(0, 1, s.N); w = r.uniform(-1, 1, (n, 1)) * curl
        a, b, c, d = roots - up * .02, roots + (ways * .34 + up * .20) * L, roots + (ways * .74 + up * .16 + side * w * .5) * L, roots + (ways * 1.02 - up * .02 + side * w) * L
        s.C = sum(k[:, None] * v[:, None] for k, v in zip(((1 - t)**3, 3 * t * (1 - t)**2, 3 * t * t * (1 - t), t**3), (a, b, c, d))) if False else np.stack([(1 - u)**3 * a + 3 * u * (1 - u)**2 * b + 3 * u * u * (1 - u) * c + u**3 * d for u in t], 1)
        s.R = np.asarray(rads)[:, None] * np.interp(t, [0, .2, .5, .8, 1], [.75, 1.0, .82, .44, .14]); s.T = t; s.tree = cKDTree(s.C.reshape(-1, 3)); s.n = n; s.way = ways
    def at(s, p, k=5):
        """Distance to the nearest lock, how far along it, and which."""
        _, j = s.tree.query(p, k=k); best = np.full(len(p), 9.); at = np.zeros(len(p)); who = np.zeros(len(p), int)
        for c in range(k):
            i, m = np.divmod(j[:, c], s.N)
            for a in (np.maximum(m - 1, 0), np.minimum(m, s.N - 2)):
                A, B = s.C[i, a], s.C[i, a + 1]; e = B - A; t = np.clip(((p - A) * e).sum(1) / (e * e).sum(1), 0, 1); d = np.linalg.norm(p - A - t[:, None] * e, axis=1) - (s.R[i, a] * (1 - t) + s.R[i, a + 1] * t); f = d < best
                best = np.where(f, d, best); at = np.where(f, (a + t) / (s.N - 1), at); who = np.where(f, i, who)
        return best, at, who
    def shape(s, p, dark, col, tip, ember=None):
        d, t, i = s.at(p)
        def paint(m):
            q, w, u = p[m], i[m], t[m]; f = s.way[w]; h = hair(q, f); c = ramp(.30 + .42 * u + .30 * h + .22 * (rnd(w) - .5), dark, col, col, tip); g = None
            if ember is not None: k = step(.74, 1.0, u + .10 * h) * (rnd(w, 3) > .78); c = lerp(c, ember, k); g = .85 * k
            return (c, g) if g is not None else c
        return Shape(d, paint, lambda m: np.clip(.5 - .5 * hair(p[m], s.way[i[m]]), 0, 1), (0, .86))
class Strips:
    """Many flat strips, each with its own line, breadth and turn: leaves, ribbons. A point looks only at the ones nearest to it."""
    def __init__(s, C, S, H, thick=.006):
        """C lines n x m x 3, S which way each is broad n x m x 3, H half its breadth n x m."""
        from scipy.spatial import cKDTree
        s.C, s.H, s.th = np.asarray(C, float), np.asarray(H, float), thick; s.n, s.m = s.C.shape[:2]; T = unit(np.gradient(s.C, axis=1)); S = np.asarray(S, float); s.S = unit(S - (S * T).sum(-1, keepdims=True) * T); s.tree = cKDTree(s.C.reshape(-1, 3))
    def at(s, p, k=7):
        """Distance, how far along (0..1), how far across (-1..1), which strip."""
        _, j = s.tree.query(p, k=k); best = np.full(len(p), 9.); al = np.zeros(len(p)); ac = np.zeros(len(p)); who = np.zeros(len(p), int); seen = set()
        for c in range(k):
            i, m = np.divmod(j[:, c], s.m)
            for a in (np.maximum(m - 1, 0), np.minimum(m, s.m - 2)):
                A, B = s.C[i, a], s.C[i, a + 1]; e = B - A; t = np.clip(((p - A) * e).sum(1) / (e * e).sum(1), 0, 1); q = p - A - t[:, None] * e; S = s.S[i, a] * (1 - t[:, None]) + s.S[i, a + 1] * t[:, None]; N = unit(np.cross(S, e)); v = (q * S).sum(1); w = (q * N).sum(1); h = s.H[i, a] * (1 - t) + s.H[i, a + 1] * t; o = np.sqrt(np.maximum((q * q).sum(1) - v * v - w * w, 0)); x, y = np.abs(v) - h, np.abs(w) - s.th
                d = np.sqrt(np.maximum(x, 0)**2 + np.maximum(y, 0)**2 + o * o) + np.minimum(np.maximum(x, y), 0) - .0025; f = d < best; best = np.where(f, d, best); al = np.where(f, (a + t) / (s.m - 1), al); ac = np.where(f, v / np.maximum(h, 1e-4), ac); who = np.where(f, i, who)
        return best, al, ac, who
def leaves(roots, ways, ups, lens, wide, lift=.22, droop=.20, seed=0, thick=.0055, m=8):
    """Strips in the shape of leaves: each grows out of the skin and bends over along it."""
    n = len(roots); r = np.random.default_rng(seed); up = unit(np.asarray(ups, float)); w = np.asarray(ways, float); w = unit(w - .8 * (w * up).sum(1, keepdims=True) * up); L = np.asarray(lens)[:, None, None]; t = np.linspace(0, 1, m)[None, :, None]; side = unit(np.cross(w, up)); sw = r.uniform(-.16, .16, (n, 1, 1))
    C = roots[:, None] + w[:, None] * L * t + up[:, None] * L * (lift * np.sin(t * np.pi * .62) - droop * t * t) + side[:, None] * L * sw * t * t; S = np.repeat(side[:, None], m, 1) + up[:, None] * r.uniform(-.35, .35, (n, 1, 1)); T = t[0, :, 0]; H = np.asarray(wide)[:, None] * np.interp(T, [0, .12, .34, .60, .82, 1.0], [.22, .62, 1., .86, .50, .07])[None]; return Strips(C, S, H, thick)
def leafy(K, p, cols, rib, turned=None, share=.12, glow=None):
    """The skin of such leaves: each its own shade, a paler rib and veins; `share` of them already turned another colour."""
    d, t, v, i = K.at(p); vein = np.abs(((t * 9 - np.abs(v) * 1.5 + 9) % 1) - .5)
    def paint(m):
        u = rnd(i[m], 2); c = ramp(np.clip(.10 + .62 * u + .26 * t[m] + .10 * bumps(p[m], 9), 0, 1), *cols)
        if turned is not None: c = lerp(c, np.asarray(turned, float) * (.8 + .4 * u)[:, None], (rnd(i[m], 5) < share) * (.55 + .45 * t[m]))
        return lerp(c, rib, np.maximum(1 - step(.04, .12, np.abs(v[m])), .30 * (1 - step(.05, .16, vein[m]))))
    return Shape(d, paint, lambda m: np.maximum((1 - step(.02, .16, np.abs(np.abs(v[m]) - .10))) * .55, .4 * (1 - step(.0, .14, vein[m]))), (0, .62))
class Vines:
    """Many round strands at once (tendrils, curls, cords): each a line of points with a radius along it."""
    def __init__(s, curves, radii, n=10):
        C, R, T, W = [], [], [], []
        for i, (c, r) in enumerate(zip(curves, radii)): q = curve(c, n); C.append(q); R.append(thick(len(q), *np.atleast_1d(r))); T.append(np.linspace(0, 1, len(q))); W.append(np.full(len(q), i))
        s.C, s.R, s.T, s.W = np.concatenate(C), np.concatenate(R), np.concatenate(T), np.concatenate(W); s.n = len(curves); s.tree = cKDTree(s.C); s.last = np.r_[s.W[1:] != s.W[:-1], True]
        s.D = unit(np.concatenate([np.gradient(c, axis=0) for c in C]))
    def at(s, p, k=5):
        """Distance to the nearest strand, how far along it (0 to 1), which one, and its direction there."""
        e, i = s.tree.query(p, k=k); d = np.full(len(p), 9.); t = np.zeros(len(p)); w = np.zeros(len(p), int); g = np.zeros((len(p), 3))
        for j in range(k):
            a = i[:, j]; a = np.where(s.last[a], a - 1, a); A, E = s.C[a], s.C[a + 1] - s.C[a]; u = np.clip(((p - A) * E).sum(1) / np.maximum((E * E).sum(1), 1e-9), 0, 1); x = np.linalg.norm(p - A - u[:, None] * E, axis=1) - (s.R[a] * (1 - u) + s.R[a + 1] * u); m = x < d; d = np.where(m, x, d); t = np.where(m, s.T[a] + u * (s.T[a + 1] - s.T[a]), t); w = np.where(m, s.W[a], w); g[m] = s.D[a[m]]
        return d, t, w, g
class Tube:
    """A long body along a line, with a back: for each point how far outside it, how far along, and the way round from the back."""
    def __init__(s, pts, rad, back, n=10):
        """pts, how thick at each, and which way the back faces there."""
        from scipy.spatial import cKDTree
        C = curve(pts, n); u = np.linspace(0, 1, len(C)); v = np.linspace(0, 1, len(pts)); s.C, s.u = C, u; s.T = unit(np.gradient(C, axis=0)); s.R = np.interp(u, np.linspace(0, 1, len(rad)), rad); D = np.stack([np.interp(u, v, np.asarray(back, float)[:, k]) for k in range(3)], 1); s.D = unit(D - (D * s.T).sum(1, keepdims=True) * s.T); s.B = np.cross(s.T, s.D); s.tree = cKDTree(C); L = np.linalg.norm(np.diff(C, axis=0), axis=1); s.s = np.r_[0, np.cumsum(L)]; s.v = np.r_[0, np.cumsum(L / ((s.R[1:] + s.R[:-1]) / 2))]   # v: how far along, counted in the body's own thickness
    def at(s, p):
        """Distance, 0..1 along, angle from the back (-pi..pi), length along in thicknesses."""
        _, j = s.tree.query(p); best = np.full(len(p), 9.); al = np.zeros(len(p)); an = np.zeros(len(p)); v = np.zeros(len(p)); m = len(s.C) - 1
        for i in (np.maximum(j - 1, 0), np.minimum(j, m - 1)):
            A = s.C[i]; e = s.C[i + 1] - A; t = np.clip(((p - A) * e).sum(1) / (e * e).sum(1), 0, 1); w = p - A - t[:, None] * e; t1 = t[:, None]; D = s.D[i] * (1 - t1) + s.D[i + 1] * t1; B = s.B[i] * (1 - t1) + s.B[i + 1] * t1; d = np.linalg.norm(w, axis=1) - s.R[i] * (1 - t) - s.R[i + 1] * t; f = d < best; best = np.where(f, d, best); al = np.where(f, (i + t) / m, al); an = np.where(f, np.arctan2((w * B).sum(1), (w * D).sum(1)), an); v = np.where(f, s.v[i] * (1 - t) + s.v[i + 1] * t, v)
        return best, al, an, v
    def on(s, t, a, out=0.):
        """The spot at `t` along and `a` round, `out` off the skin; the way out of it, and the way along."""
        k = lambda M: np.stack([np.interp(t, s.u, M[:, c]) for c in range(3)], -1); n = unit(k(s.D) * np.cos(a)[..., None] + k(s.B) * np.sin(a)[..., None]); return k(s.C) + n * (np.interp(t, s.u, s.R) + out)[..., None], n, unit(k(s.T))
def scales(u, v, wide=.60):
    """Scales laid like leaves, tips towards greater v, each row half a step over from the last: which one shows at each point, how far
    along it (0..1), how far across (-1..1) and how far from its edge."""
    r0 = np.floor(v); O = []
    for k in (1, 0): r = r0 - k; y = (v - r) / 2; x = (u - .5 * (r % 2)) % 1 - .5; c = np.floor(u - .5 * (r % 2)); w = wide * np.interp(y, [0, .30, .55, .80, .94, 1.], [.70, .96, .92, .56, .24, .0]); O.append((c * 7.13 + r * 131.7, y, x / np.maximum(w, 1e-3), w - np.abs(x)))
    f = O[0][3] > 0; return [np.where(f, a, b) for a, b in zip(*O)]
def spaced(q, r):
    """Points no nearer to each other than r."""
    from scipy.spatial import cKDTree
    t = cKDTree(q); out = np.ones(len(q), bool)
    for i, near in enumerate(t.query_ball_point(q, r)):
        if out[i]: k = [j for j in near if j > i]; out[k] = False
    return out
def onto(sdf, p, n=8):
    """Points brought onto a skin; also the way out of it there."""
    p = np.array(p, float); e = .004
    for _ in range(n):
        g = np.stack([sdf(p + o) - sdf(p - o) for o in np.eye(3) * e], 1) / (2 * e); p -= (sdf(p) / np.maximum((g * g).sum(1), .2))[:, None] * g
    return p, unit(np.stack([sdf(p + o) - sdf(p - o) for o in np.eye(3) * e], 1))

def scatter(sdf, lo, hi, n, seed):
    """n spots strewn over a skin inside a box; the way out of it at each."""
    g = np.random.default_rng(seed); q, w = onto(sdf, g.uniform(lo, hi, (n, 3))); ok = np.abs(sdf(q)) < .01; return q[ok], w[ok], g
def tufts(name, sdf, keep, way, lens, rads, n, seed, box, gap, room, faces, bone, cols, cell=.0100, curl=.30):
    """Locks of hair standing on a skin, wherever keep(q) says; way(q, out) is how they lie."""
    q, w, g = scatter(sdf, *box, n, seed); ok = keep(q); q, w = q[ok], w[ok]; ok = spaced(q, gap); q, w = q[ok], w[ok]; f = way(q, w) + g.normal(0, .12, q.shape); K = Locks(q - w * .010, f, lens(q) * g.uniform(.72, 1.22, len(q)), g.uniform(*rads, len(q)), curl, w, seed)
    return forge(name, lambda p: [K.shape(p, *(cols(K, p) if callable(cols) else cols))], *room, cell, faces, bone, detail=.85, wear=(0, .06))
def rope(p, C, R=.034, turns=150, n=3):
    """A cord laid of n strands: its distance, and where the strands are."""
    d, t = chain(p, C, np.full(len(C), R)); i = np.clip((t * (len(C) - 1)).astype(int), 0, len(C) - 2); T = unit(C[i + 1] - C[i]); w = p - C[i]; w = w - (w * T).sum(1, keepdims=True) * T; U = unit(np.cross(T, [0, .3, 1.])); a = np.arctan2((w * np.cross(T, U)).sum(1), (w * U).sum(1)); tw = np.sin(n * a + t * turns); return d - .19 * R * tw, tw
def seat(sdf, at, way, deep):
    """Where an eye sits: on the skin near `at`, sunk by `deep`, looking `way`. Its middle and its own axes (y up, z out)."""
    n = unit(np.asarray(way, float)); o = onto(sdf, [at])[0][0] - n * deep; into, M = frame(o, n); return o, into, M
def iris(q, r, cols, slit=(1., 1.), pup=.36, dark=(12, 8, 10), glow=1.1):
    """An eye seen from the front: rings of colour from the middle out, a pupil as wide and as high as `slit` says."""
    def f(k): a = np.hypot(q[k, 0], q[k, 1]) / r; pu = np.hypot(q[k, 0] / slit[0], q[k, 1] / slit[1]) / r < pup; return np.where(pu[:, None], dark, ramp(np.clip(a * 1.1, 0, 1), *cols)), np.where(pu, 0, glow * (1 - step(.66, 1.02, a)))
    return f
def lids(q, r, up, low, slant=.4, thick=.010, bow=0.):
    """Eyelids round a ball of radius r: open between `low` below its middle and `up` above it, the upper lid falling by `slant` towards the nose."""
    le = np.linalg.norm(q, axis=1); a, b = q[:, 0], q[:, 1]; gap = np.maximum(b - up - slant * a + bow * a * a, -low - b + .25 * np.abs(a) + bow * a * a); return np.maximum(np.maximum(np.abs(le - r - .005) - thick, -gap), -q[:, 2] - .010)
def leg(q, L, R, n=7): return limb(q, L, R, n)
def paws(q, at, w=.07, h=.05, l=.10, n=4, out=.35, claw=.018):
    """A foot of n toes under `at`, pointing forward: the foot, and its blunt nails."""
    o = q - np.asarray(at, float); d = ellipsoid(o, (0, h * .9, 0), (w, h, l * .8)); c = np.full(len(q), 9.)
    for i in range(n): x = (i - (n - 1) / 2) / max((n - 1) / 2, 1); e = np.array([x * w * .82, h * .62, l * (.86 - .22 * x * x)]); d = melt(d, ellipsoid(o, e, (w * 1.15 / n + .008, h * .62, l * .42)), .012); T = unit(np.array([x * out, -.30, 1.])); c = np.minimum(c, chain(o, np.array([e + T * l * .28, e + T * (l * .30 + claw * 1.7)]), np.array([claw * .72, claw * .52]))[0])
    return np.maximum(d, -o[:, 1]), np.maximum(c, -o[:, 1])
def grasp(p, o, ax, r, R=.036, n=4, gap=.072, open_=None):
    """Fingers closed round a shaft of radius r that runs through o along ax; they part on the side `open_` points to."""
    ax = unit(np.asarray(ax, float)); q = p - np.asarray(o, float); h = q @ ax; w = q - h[:, None] * ax; m = np.linalg.norm(w, axis=1); d = np.full(len(p), 9.)
    for i in range(n): d = np.minimum(d, np.hypot(m - r - R * .8, h - (i - (n - 1) / 2) * gap) - R * (1 - .10 * abs(i - (n - 1) / 2)))
    if open_ is not None: d = np.maximum(d, (w @ unit(np.asarray(open_, float))) - (r + R) * .62)
    return d
def links(p, c, gap=.098, long=.032, wide=.034, r=.0145):
    """A chain of round links along the line c, every other one turned a quarter."""
    d = np.full(len(p), 9.); s = np.r_[0, np.cumsum(np.linalg.norm(np.diff(c, axis=0), axis=1))]; n = max(int(s[-1] / gap), 1); T = unit(np.gradient(c, axis=0))
    for i in range(n + 1):
        u = i * s[-1] / n; o = np.array([np.interp(u, s, c[:, k]) for k in range(3)]); t = unit(np.array([np.interp(u, s, T[:, k]) for k in range(3)])); w = np.linalg.norm(p - o, axis=1) < long + wide + 5 * r
        if not w.any(): continue
        b = unit(np.cross(t, [.3, .2, 1.])); e = np.cross(t, b) if i % 2 else b; q = p[w] - o; x = q @ e; y = q @ np.cross(t, e); d[w] = np.minimum(d[w], np.hypot(np.hypot(np.maximum(np.abs(q @ t) - long, 0), x) - wide, y) - r)
    return d
def spun(r, y, prof): """Something turned on a lathe: its outline as (radius, height) points."""; return poly(r, y, prof)


# ---- the skeleton
class Bones:
    """bones: {name: (parent or None for the body, pivot, swing)}; 'body' is the root, at the origin."""
    def __init__(s, bones): s.b = dict(body=(None, (0, 0, 0), None)) | {n: (up or 'body', at, k) for n, (up, at, k) in bones.items()}; s.names = list(s.b)
    def weigh(s, bone, V):
        """Four bones and their shares for each vertex."""
        W = np.zeros((len(V), len(s.names)))
        if callable(bone):
            for k, w in bone(V).items(): W[:, s.names.index(k)] = w
            W[:, 0] = np.maximum(1 - W.sum(1), 0); W /= W.sum(1, keepdims=True)
        else: W[:, s.names.index(bone)] = 1
        j = np.argsort(-W, 1)[:, :4]; w = np.take_along_axis(W, j, 1); w = np.round(w / w.sum(1, keepdims=True) * 255).astype(int); w[:, 0] += 255 - w.sum(1); return np.where(w > 0, j, 0).astype(np.uint8), w.astype(np.uint8)


J_STRIDE = dict(POSITION=8, NORMAL=4, TEXCOORD_0=4, JOINTS_0=4, WEIGHTS_0=4)
def write_monster(path, parts, meshes, pics, bones, height=2., ink=.0042, inkcol=(.007, .0048, .0116), flames=(), quality=90, drawn=None, extras=None, fine=(1, .75)):
    """The game's monster file: one skin on a skeleton, an ink outline round it, and places where live fire burns
    (flames: bone, spot, height, width). drawn: a face's moving features (tools/brawlers/person.py): (picture, [(name,
    bone, points, normals, uv, faces)]). extras: what the game should know of it. fine: how large the pictures of what it
    is made of and of its relief are, next to the one of its colours."""
    from PIL import Image
    import fast_simplification
    by = {p.node: p for p in parts}; V = []; N = []; U = []; F = []; J4 = []; W4 = []; o = 0; IV = []; IF = []; IJ = []; IW = []; IC = []; io_ = 0
    for name, (v, n, u, f) in meshes.items():
        j, w = bones.weigh(by[name].bone, v); V.append(v); N.append(n); U.append(u); F.append(f + o); J4.append(j); W4.append(w); o += len(v)
        # the outline: the part's own shape, welded and lighter, pushed out a little and turned inside out
        if getattr(by[name], 'ink', 1) == 0: continue
        _, first, inv = np.unique(np.round(v, 6), axis=0, return_index=True, return_inverse=True); a = v[first]; g = inv.reshape(-1)[f]; g = g[(g[:, 0] != g[:, 1]) & (g[:, 1] != g[:, 2]) & (g[:, 0] != g[:, 2])]
        if len(g) > 900 and not getattr(by[name], 'whole', False): a, g = fast_simplification.simplify(a.astype(np.float32), g.astype(np.int32), target_reduction=.62); a = a.astype(float)
        nn = np.zeros_like(a); fn = np.cross(a[g[:, 1]] - a[g[:, 0]], a[g[:, 2]] - a[g[:, 0]])
        for c in range(3): np.add.at(nn, g[:, c], fn)
        k = getattr(by[name], 'ink', 1); k = k(a)[:, None] if callable(k) else k; g = g[(k[g][:, :, 0] > .05).any(1)] if np.ndim(k) else g; a = a + unit(nn) * ink * height * k; j, w = bones.weigh(by[name].bone, a); IV.append(a); IF.append(g[:, ::-1] + io_); IJ.append(j); IW.append(w); io_ += len(a)
        if drawn:   # each thing is outlined in a deep shade of its own colour
            c = (by[name].paint(v[first] if len(a) == len(first) else a - unit(nn) * ink * height * k)[0] / 255)**2.2; IC.append(np.c_[np.clip(c**1.35 * [.085, .060, .075], .004, 1), np.ones(len(a))])
    V, N, U, F, J4, W4 = map(np.concatenate, (V, N, U, F, J4, W4)); IV, IF, IJ, IW = map(np.concatenate, (IV, IF, IJ, IW))
    both = np.vstack([V, IV]); lo, hi = both.min(0), both.max(0); mid = (lo + hi) / 2; k = float((hi - lo).max() / 2) * 1.0002   # nothing may round past the end of the scale
    blob = bytearray(); views = []; acc = []; J = dict(asset=dict(version='2.0'), extensionsUsed=['KHR_mesh_quantization', 'KHR_materials_unlit'] + ['EXT_texture_webp'] * bool(drawn), extensionsRequired=['KHR_mesh_quantization'] + ['EXT_texture_webp'] * bool(drawn), nodes=[], meshes=[], materials=[], textures=[], images=[], samplers=[dict(magFilter=9729, minFilter=9987, wrapS=33071, wrapT=33071)])
    def view(b, target=None, stride=None):
        while len(blob) % 4: blob.append(0)
        v = dict(buffer=0, byteOffset=len(blob), byteLength=len(b)); target and v.update(target=target); stride and v.update(byteStride=stride); blob.extend(b); views.append(v); return len(views) - 1
    def image(a, q, s=1.):
        im = Image.fromarray(a); im = im.resize((int(im.width * s), int(im.height * s)), Image.LANCZOS) if s != 1 else im; o = BytesIO(); im.save(o, *(('WEBP',) if drawn else ('JPEG',)), quality=q, **(dict(method=5) if drawn else dict(subsampling=0 if q > 88 else 2))); J['images'].append(dict(mimeType='image/webp' if drawn else 'image/jpeg', bufferView=view(o.getvalue()))); n = len(J['images']) - 1; J['textures'].append(dict(sampler=0, **(dict(extensions=dict(EXT_texture_webp=dict(source=n))) if drawn else dict(source=n)))); return dict(index=len(J['textures']) - 1)
    def array(a, comp, kind, target=34962, stride=None, norm=False, **x): acc.append(dict(bufferView=view(a.tobytes(), target, stride), componentType=comp, count=len(a), type=kind, **(dict(normalized=True) if norm else {}), **x)); return len(acc) - 1
    def quant(v): return np.round((v - mid) / k * 32767).astype(np.int16)
    def pos(v): q = np.zeros((len(v), 4), np.int16); q[:, :3] = quant(v); return array(q, 5122, 'VEC3', stride=8, norm=True, min=q[:, :3].min(0).tolist(), max=q[:, :3].max(0).tolist())
    def index(f, n): big = n >= 65535; a = f.astype(np.uint32 if big else np.uint16).ravel(); return array(a, 5125 if big else 5123, 'SCALAR', 34963)
    mr = image(pics['surface'], 90 if drawn else 80, fine[0] if drawn else .5) if 'surface' in pics else None
    J['materials'].append(dict(name='skin', pbrMetallicRoughness=dict(baseColorTexture=image(pics['base'], quality), **(dict(metallicRoughnessTexture=mr) if mr else dict(metallicFactor=0, roughnessFactor=.7))), **(dict(normalTexture=image(pics['relief'], 86, 1 if FAST else fine[1])) if 'relief' in pics else {}), emissiveTexture=image(pics['glow'], 82, .5), emissiveFactor=[1, 1, 1]))
    J['materials'].append(dict(name='ink', pbrMetallicRoughness=dict(baseColorFactor=[1, 1, 1, 1] if drawn else [*inkcol, 1], metallicFactor=0, roughnessFactor=.9), extensions=dict(KHR_materials_unlit={})))
    nb = np.zeros((len(N), 4), np.int8); nb[:, :3] = np.round(N * 127); uv = np.round(np.clip(U, 0, 1) * 65535).astype(np.uint16)
    A = dict(POSITION=pos(V), NORMAL=array(nb, 5120, 'VEC3', stride=4, norm=True), TEXCOORD_0=array(uv, 5123, 'VEC2', stride=4, norm=True), JOINTS_0=array(J4, 5121, 'VEC4', stride=4), WEIGHTS_0=array(W4, 5121, 'VEC4', stride=4, norm=True))
    # drawn in a few runs of parts, each small enough for short indices
    runs = [[0, 0]]; sizes = [len(v) for v, *_ in meshes.values()]
    for n in sizes:
        if runs[-1][1] - runs[-1][0] + n > 65535: runs.append([runs[-1][1]] * 2)
        runs[-1][1] += n
    prims = []
    for a, b in (r for r in runs if r[1] > r[0]):
        f = F[(F[:, 0] >= a) & (F[:, 0] < b)] - a; at = {}
        for what, i in A.items():
            q = dict(acc[i]); q.update(byteOffset=a * J_STRIDE[what], count=b - a)
            if what == 'POSITION': r = quant(V[a:b]); q.update(min=r.min(0).tolist(), max=r.max(0).tolist())
            acc.append(q); at[what] = len(acc) - 1
        prims.append(dict(attributes=at, indices=index(f, b - a), material=0))
    J['meshes'].append(dict(name='skin', primitives=prims))
    J['meshes'].append(dict(name='ink', primitives=[dict(attributes=dict(POSITION=pos(IV), JOINTS_0=array(IJ, 5121, 'VEC4', stride=4), WEIGHTS_0=array(IW, 5121, 'VEC4', stride=4, norm=True), **(dict(COLOR_0=array(np.round(np.concatenate(IC) * 255).astype(np.uint8), 5121, 'VEC4', stride=4, norm=True)) if drawn else {})), indices=index(IF, len(IV)), material=1)]))
    at = {n: np.asarray(p, float) for n, (_, p, _) in bones.b.items()}; ibm = []
    for n, (up, p, swing) in bones.b.items():
        J['nodes'].append(dict(name=n, translation=(at[n] - (at[up] if up else 0)).tolist(), **(dict(extras=dict(swing=swing)) if swing is not None else {}))); M = np.eye(4) * k; M[3, 3] = 1; M[:3, 3] = mid - at[n]; ibm.append(M.T.astype(np.float32).ravel())
    if extras: J['nodes'][0]['extras'] = extras
    for i, (n, (up, _, _)) in enumerate(bones.b.items()):
        if up: J['nodes'][bones.names.index(up)].setdefault('children', []).append(i)
    for i, (n, spot, h, w) in enumerate(flames): J['nodes'].append(dict(name=f'fx_flame_{n}_{i}', translation=(np.asarray(spot, float) - at[n]).tolist(), extras=dict(flame=dict(height=h, width=w)))); J['nodes'][bones.names.index(n)].setdefault('children', []).append(len(J['nodes']) - 1)
    if drawn:
        pic, plates = drawn; o = BytesIO(); Image.fromarray(pic).save(o, 'PNG', optimize=True); J['images'].append(dict(mimeType='image/png', bufferView=view(o.getvalue()))); J['textures'].append(dict(sampler=0, source=len(J['images']) - 1)); J['materials'].append(dict(name='face', alphaMode='BLEND', pbrMetallicRoughness=dict(baseColorTexture=dict(index=len(J['textures']) - 1), metallicFactor=0, roughnessFactor=1)))
        for n, bone, q, nn, uv, f in plates:
            q = (q - at[bone]).astype(np.float32); J['meshes'].append(dict(name=n, primitives=[dict(attributes=dict(POSITION=array(q, 5126, 'VEC3', min=q.min(0).tolist(), max=q.max(0).tolist()), NORMAL=array(nn.astype(np.float32), 5126, 'VEC3'), TEXCOORD_0=array(uv.astype(np.float32), 5126, 'VEC2')), indices=index(f, len(q)), material=len(J['materials']) - 1)])); J['nodes'].append(dict(name=n, mesh=len(J['meshes']) - 1)); J['nodes'][bones.names.index(bone)].setdefault('children', []).append(len(J['nodes']) - 1)
    acc.append(dict(bufferView=view(np.concatenate(ibm).tobytes()), componentType=5126, count=len(ibm), type='MAT4')); J['skins'] = [dict(joints=list(range(len(bones.names))), inverseBindMatrices=len(acc) - 1, skeleton=0)]
    s0 = len(J['nodes']); J['nodes'] += [dict(name='skin', mesh=0, skin=0), dict(name='ink', mesh=1, skin=0), dict(name='monster', children=[0, s0, s0 + 1])]
    J.update(scenes=[dict(nodes=[s0 + 2])], scene=0, accessors=acc, bufferViews=views)
    while len(blob) % 4: blob.append(0)
    J['buffers'] = [dict(byteLength=len(blob))]; j = json.dumps(J, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4)
    with open(path, 'wb') as fh: fh.write(struct.pack('<4sII', b'glTF', 2, 28 + len(j) + len(blob)) + struct.pack('<I4s', len(j), b'JSON') + j + struct.pack('<I4s', len(blob), b'BIN\0') + bytes(blob))
    print(path, (28 + len(j) + len(blob)) // 1000, 'KB', len(F), 'faces +', len(IF), 'ink'); return path


def fitted(parts):
    """Each part's box measured rather than guessed: where its skin really is, and a little more."""
    from kit import pieces, run as many
    def room(k):
        q = parts[k]; lo, hi = np.array(q.lo) - .25, np.array(q.hi) + .25; h = .034; ax = [np.arange(lo[i], hi[i] + h, h) for i in range(3)]; g = np.stack(np.meshgrid(*ax, indexing='ij'), -1).reshape(-1, 3); m = g[pieces(q.sdf, g) < h]; return m.min(0) - h * .6, m.max(0) + h * .6
    for q, (lo, hi) in zip(parts, many(room, len(parts))): q.lo, q.hi = tuple(lo), tuple(hi)
def run(parts, bones, flames=(), height=2., faces=118000):
    """python3 tools/monsters/<name>.py out.glb [picture size] [part,part...]: only some parts, for a closer look"""
    out = sys.argv[1]; size = int(sys.argv[2]) if len(sys.argv) > 2 else 2048; P = parts(); total = sum(p.faces for p in P)
    if len(sys.argv) > 3: P = [p for p in P if any(p.name.startswith(k) for k in sys.argv[3].split(','))]
    for p in P: p.faces = int(p.faces * (faces * .55 if FAST else faces) / total); p.cell *= 1.25 if FAST else 1
    fitted(P); r = np.random.default_rng(0)
    for p in P: q = r.uniform(p.lo, p.hi, (400, 3)); p.sdf(q), p.paint(q), p.lines(q), p.surface(q)   # a slip in any skin shows here, not minutes later
    meshes, pics = build(P, size); write_monster(out, P, meshes, pics, bones, height, flames=flames)
