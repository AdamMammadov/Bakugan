"""
Balls drawn in code: a kit for making a Bakugan's ball (closed and open) out of shapes, with no other tool.

A ball is a list of Parts. Each part is one solid given by its signed distance (`sdf`, below zero inside) and its paint
(`paint`, colour and glow at a point), so it is always closed: nothing to seal. Parts may run into each other. The ball
body is a part too: plates laid on a sphere (Sheet, in plates.py). build() meshes every part, thins the mesh, unwraps
all parts of a form onto one picture, paints that picture from the parts themselves (colour, worn edges, shaded gaps,
fine relief as a normal map, glow) and write() packs the forms into the game's ball file.

Needs: numpy scipy scikit-image fast-simplification xatlas pillow
"""
import json, os, struct
from dataclasses import dataclass, field
from io import BytesIO
from multiprocessing import get_context
import numpy as np

SIZE = 60000
FAST = 'FAST' in os.environ   # rough and quick, for looking at a design while it is being drawn
PLAIN = [False]   # only the shape is wanted: the skins need not work their colours out
NOW = []   # the parts being built (the helper processes read them from here)


def unit(v): return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-9)
def step(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)
def turn(a, b, t): return a * np.cos(t) + b * np.sin(t), -a * np.sin(t) + b * np.cos(t)


# ---- solids (p: n x 3) and flat shapes
def sphere(p, c, r): return np.linalg.norm(p - np.asarray(c), axis=1) - r
def ellipsoid(p, c, r):
    r = np.asarray(r, float); q = p - np.asarray(c); k0 = np.linalg.norm(q / r, axis=1); k1 = np.linalg.norm(q / (r * r), axis=1)
    return k0 * (k0 - 1) / np.maximum(k1, 1e-6)
def box(p, c, h, r=0.02):
    q = np.abs(p - np.asarray(c)) - np.asarray(h) + r
    return np.linalg.norm(np.maximum(q, 0), axis=1) + np.minimum(q.max(1), 0) - r
def box2(x, y, w, h, r=0.0):
    a = np.abs(x) - w + r; b = np.abs(y) - h + r
    return np.hypot(np.maximum(a, 0), np.maximum(b, 0)) + np.minimum(np.maximum(a, b), 0) - r
def chain(p, pts, rad):
    """A tube through `pts`, as thick at each as `rad` says; also how far along it each point is (0 to 1)."""
    pts = np.asarray(pts, float); best = np.full(len(p), 1e9); at = np.zeros(len(p)); n = len(pts) - 1
    for i in range(n):
        a, b = pts[i], pts[i + 1]; ab = b - a; t = np.clip(((p - a) @ ab) / (ab @ ab), 0, 1)
        d = np.linalg.norm(p - a - t[:, None] * ab, axis=1) - (rad[i] * (1 - t) + rad[i + 1] * t)
        m = d < best; best = np.where(m, d, best); at = np.where(m, (i + t) / n, at)
    return best, at
def curve(pts, n=9):
    """A smooth line through a few points (Catmull-Rom)."""
    P = np.asarray(pts, float); P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); out = []
    for i in range(1, len(P) - 2):
        for t in np.linspace(0, 1, n, endpoint=False):
            a, b, c, d = P[i - 1:i + 3]; out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t**2 + (3 * b - a - 3 * c + d) * t**3))
    return np.vstack([out, P[-2]])
def poly(x, y, pts):
    d = np.full(x.shape, 1e9); s = np.ones(x.shape); n = len(pts)
    for i in range(n):
        ax, ay = pts[i]; bx, by = pts[i - 1]; ex, ey = bx - ax, by - ay; wx, wy = x - ax, y - ay
        t = np.clip((wx * ex + wy * ey) / (ex * ex + ey * ey), 0, 1); d = np.minimum(d, (wx - ex * t)**2 + (wy - ey * t)**2)
        c1 = y >= ay; c2 = y < by; c3 = ex * wy > ey * wx; s = np.where((c1 & c2 & c3) | (~c1 & ~c2 & ~c3), -s, s)
    return s * np.sqrt(d)
def slab(d2, z, half, r=0.008):
    """A flat shape given thickness, its edges rounded."""
    a = d2 + r; b = np.abs(z) - half + r
    return np.hypot(np.maximum(a, 0), np.maximum(b, 0)) + np.minimum(np.maximum(a, b), 0) - r
def melt(a, b, k):
    h = np.clip(.5 + .5 * (b - a) / k, 0, 1); return b * (1 - h) + a * h - k * h * (1 - h)


def mix(shapes):
    """A part made of several shapes run together. shapes(p) lists (distance, colour, glow); each paints its own skin."""
    def sdf(p):
        PLAIN[0] = True
        try: return np.min([s[0] for s in shapes(p)], 0)
        finally: PLAIN[0] = False
    def paint(p):
        S = shapes(p); k = np.argmin([s[0] for s in S], 0); c = np.empty((len(p), 3)); g = np.zeros((len(p), 3))
        for i, s in enumerate(S):
            m = k == i
            if not m.any(): continue
            col = np.asarray(s[1], float); c[m] = col[m] if col.ndim > 1 else col; gl = s[2] if len(s) > 2 else 0
            if np.ndim(gl) == 2: g[m] = np.asarray(gl)[m]
            elif np.ndim(gl): g[m] = c[m] * np.asarray(gl)[m][:, None]
            elif gl: g[m] = c[m] * gl
        return c, g
    return sdf, paint


@dataclass
class Part:
    name: str
    sdf: object                      # p -> distance
    paint: object                    # p -> (colour, glow)
    lo: tuple = (-1, -1, -1)
    hi: tuple = (1, 1, 1)
    cell: float = 0.012              # mesh detail
    faces: int = 2000
    lines: object = None             # p -> 0..1, how deep in an engraved line a point is
    mesh: object = None              # its own way of being meshed (the ball body)
    round: bool = False              # one smooth skin (the ball body): its corners are shaded from the picture alone
    relief: object = None            # its own shading of gaps (the ball body): (p, n) -> 0..1
    node: str = ''                   # the moving piece it belongs to
    prepare: object = None           # work to be done once before the rest: prepare(run), run(f, n) gives [f(0) ... f(n-1)]
    surface: object = None           # how metallic and how rough it is, where its form mixes hide and metal: (metal, rough) or p -> n x 2
    detail: float = 1                # how much finer its share of the picture is than the others' (a face)
    wear: tuple = None               # its own (scratches, stone grain) instead of SCRATCH and STONE


def pieces(f, p, *a):
    """f over many points, a block at a time (keeps the memory small and the work in the cache)."""
    if len(p) <= SIZE: return f(p, *a)
    r = [f(p[i:i + SIZE], *(x[i:i + SIZE] for x in a)) for i in range(0, len(p), SIZE)]
    return tuple(np.concatenate(k) for k in zip(*r)) if isinstance(r[0], tuple) else np.concatenate(r)


def share(k): return NOW[0](k)
def run(f, n):
    """f(0) to f(n - 1), worked out by the helper processes."""
    was = NOW[:]; NOW[:] = [f]
    with get_context('fork').Pool(4) as po: r = po.map(share, range(n), chunksize=1)
    NOW[:] = was; return r


def solid(k, tries=0):
    part = NOW[k]
    import fast_simplification
    from skimage.measure import marching_cubes
    if part.mesh: V, F = part.mesh()
    else:
        lo, hi = np.array(part.lo, float), np.array(part.hi, float); dim = np.ceil((hi - lo) / part.cell).astype(int) + 1
        ax = [lo[k] + np.arange(dim[k]) * part.cell for k in range(3)]
        # first the middle of each block of 6 x 6 x 6 points; only the blocks the surface may pass through are worked out
        B = 6; n = -(-dim // B); mid = np.stack(np.meshgrid(*[lo[k] + (np.arange(n[k]) * B + (B - 1) / 2) * part.cell for k in range(3)], indexing='ij'), -1).reshape(-1, 3)
        far = pieces(part.sdf, mid); D = np.empty((len(mid), B**3), np.float32); D[:] = far[:, None]; near = np.flatnonzero(np.abs(far) < B * .87 * part.cell * 1.7)
        off = (np.stack(np.meshgrid(*[np.arange(B)] * 3, indexing='ij'), -1).reshape(-1, 3) - (B - 1) / 2) * part.cell
        for i in range(0, len(near), SIZE // B**3): m = near[i:i + SIZE // B**3]; D[m] = part.sdf((mid[m][:, None] + off).reshape(-1, 3)).reshape(-1, B**3)
        D = D.reshape(*n, B, B, B).transpose(0, 3, 1, 4, 2, 5).reshape(n * B)[:dim[0], :dim[1], :dim[2]]
        out = [(i, e) for i in range(3) for e in (0, -1) if np.take(D, e, i).min() <= 0]
        if out:             # nothing may run out of its box, the solid would be open there: a bigger box is taken
            if tries > 5: raise ValueError(f'{part.name}: runs out of its box at {out}')
            for i, e in out: (hi if e else lo)[i] += (1 if e else -1) * max(16 * part.cell, .12 * (part.hi[i] - part.lo[i]))
            part.lo, part.hi = tuple(lo), tuple(hi); print(f'   {part.name}: a bigger box, {out}', flush=True); return solid(k, tries + 1)
        V, F, _, _ = marching_cubes(D, 0, spacing=(part.cell,) * 3); V = V + lo; F = F[:, ::-1]
    if len(F) > part.faces: V, F = fast_simplification.simplify(V.astype(np.float32), F.astype(np.int32), target_count=part.faces, agg=4)
    V = V.astype(float); F = F.astype(int); a, b, c = V[F[:, 0]], V[F[:, 1]], V[F[:, 2]]
    if np.einsum('ij,ij->', a, np.cross(b, c)) < 0: F = F[:, ::-1]
    e = np.sort(np.r_[F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]], 1); _, n = np.unique(e, axis=0, return_counts=True)
    return V, F, int((n == 1).sum())


def normals(V, F, sharp=60):
    """Corner normals: neighbouring faces share one unless the edge between them is sharper than `sharp` degrees."""
    fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); un = unit(fn); out = np.empty((len(F), 3, 3)); cs = np.cos(np.radians(sharp))
    order = np.argsort(F.ravel(), kind='stable'); vs = F.ravel()[order]; st = np.r_[0, np.flatnonzero(np.diff(vs)) + 1, len(vs)]
    for i, j in zip(st[:-1], st[1:]):
        k = order[i:j]; f = k // 3; same = un[f] @ un[f].T > cs; out[f, k % 3] = same @ fn[f]
    return unit(out)


SCRATCH = [.17]  # how strongly scratches show (none on feathers)
STONE = [0.]     # how much everything is cut from coarse stone: grain of light and dark, little pits (0: none)
def speck(p, f, k=0):
    """Noise as coarse stone has it, not in waves: -1 to 1, its grains 1/f across."""
    q = p * f + 57.3 * (k + 1); i = np.floor(q).astype(np.int64); t = q - i; t = t * t * (3 - 2 * t); out = 0
    for c in range(8):
        o = np.array([c & 1, c >> 1 & 1, c >> 2 & 1]); j = i + o; h = (j[:, 0] * 73856093 ^ j[:, 1] * 19349663 ^ j[:, 2] * 83492791 ^ k * 2654435) & 0x7fffffff; h = (h ^ h >> 13) * 1274126177 & 0x7fffffff; out = out + ((h ^ h >> 16) & 0xffff) / 32767.5 * np.prod(np.where(o, t, 1 - t), 1)
    return out - 1
def worn(p, n, stone=None):
    """What use does to a thing: uneven tone, grime, fine scratches. Gives the tone, how scratched, and a push for the normal."""
    w = lambda f, a, b, c: np.sin(p[:, 0] * f + a + 1.7 * np.sin(p[:, 1] * f * .63 + b)) * np.sin(p[:, 1] * f * 1.07 + b + 1.5 * np.sin(p[:, 2] * f * .71 + c)) + np.sin(p[:, 2] * f * .93 + c + 1.3 * np.sin(p[:, 0] * f * .81 + a))
    big, mid, fine = w(4.3, .4, 1.9, 3.1) / 2, w(13., 2.2, .7, 5.3) / 2, w(47., 1.1, 4.2, 2.6) / 2; tone = 1 + .055 * big + .045 * mid + .030 * fine; grime = step(.25, .9, big * .5 + mid * .6) * .10; scr = np.zeros(len(p))
    for k, (dx, dy, dz) in enumerate(((.8, .55, .24), (-.35, .87, .34), (.20, -.42, .88), (.66, -.30, -.69))):  # long thin strokes, here and there
        a = p[:, 0] * dx + p[:, 1] * dy + p[:, 2] * dz; b = p[:, 0] * dy - p[:, 1] * dx + p[:, 2] * .3; s = np.abs((a * 9.7 + .35 * np.sin(b * 2.1 + k)) % 1 - .5) * 2; here = step(.72, .95, np.sin(b * 6.3 + 5.1 * np.floor(a * 9.7 + .35 * np.sin(b * 2.1 + k)) + k * 2)); scr = np.maximum(scr, (1 - step(.010, .045, s)) * here)
    push = np.stack([mid * .5 + fine, w(43., 3.3, .2, 1.4) / 2, w(39., 5., 2.4, .3) / 2], 1) * .035
    k = STONE[0] if stone is None else stone
    if k:
        a, b, c = speck(p, 9), speck(p, 30, 1), speck(p, 72, 2); pit = step(.30, .62, .6 * speck(p, 44, 3) + .5 * b)
        tone = tone * (1 + k * (.20 * a + .17 * b + .20 * c)) * (1 - .34 * k * pit); push = push + k * (.10 * np.stack([speck(p, 60, 4), speck(p, 60, 5), speck(p, 60, 6)], 1) + .09 * np.stack([speck(p, 24, 7), speck(p, 24, 8), speck(p, 24, 9)], 1))
    return tone * (1 - grime), scr, push


def shade(a):
    """One block of the picture: where on which part, painted."""
    pid, P, N, du, dv, others = a; parts = NOW; n = len(P); C = np.zeros((n, 3)); G = np.zeros((n, 3)); NN = np.empty((n, 3)); SF = np.full((n, 3), (.5, .5, 1.)) if any(q.surface is not None for q in parts) else None; e = .0042
    for k in np.unique(pid):
        m = np.flatnonzero(pid == k); part = parts[k]; p = P[m]; nn = N[m]; ln = part.lines
        f = (lambda q: part.sdf(q) + .0075 * ln(q)) if ln else part.sdf
        # the paint, taken at four spots of each texel, so its edges come out clean
        c = g = 0
        spots = ((0, 0),) if FAST else ((-.25, -.12), (.12, -.25), (.25, .12), (-.12, .25))
        for i, j in spots: ci, gi = part.paint(p + i * du[m] + j * dv[m]); c = c + ci**2 / len(spots); g = g + gi / len(spots)
        c = np.sqrt(c); d0 = f(p); g3 = np.empty((len(p), 3)); lap = 0
        for ax in range(3):
            o = np.zeros(3); o[ax] = e; u, v = f(p + o), f(p - o); g3[:, ax] = u - v; lap = lap + u + v
        bend = (lap / 6 - d0) / e; fine = unit(g3); flat = .62 if part.wear == 'cel' else .55 if part.round else .25; fine = unit(fine + np.maximum(0, flat - (fine * nn).sum(1))[:, None] * nn)
        occ = 0
        for h, w in ((.035, .30), (.09, .40), (.18, .30)):
            q = p + nn * h; d = np.full(len(p), h)
            for j in others[k]:
                o = parts[j]; near = ((q > np.array(o.lo) - h) & (q < np.array(o.hi) + h)).all(1)
                if near.any(): d[near] = np.minimum(d[near], o.sdf(q[near]))
            occ = occ + w * np.clip(1 - d / h, 0, 1)
        gap = part.relief(p, nn) if part.relief else np.clip(-bend * 1.4, 0, .6)
        line = ln(p) if ln else 0
        light = np.clip(1 - .80 * occ, .25, 1) * np.clip(1 - gap, .22, 1) * (1 - .55 * line)
        if part.wear == 'cel':   # drawn like animation: clean colours and lines; where it lies in shade is kept apart, for the game to tone
            if getattr(part, 'clear', False): occ, gap = 0 * occ, 0 * gap   # (a face draws its own shadows)
            kind = part.surface(p); key = np.array([-.30, .78, .55]); clear = getattr(part, 'clear', False); fold_ = np.clip((nn - fine) @ key * .8 - .10, 0, 1) if not clear else 0
            dark = np.clip(1 - np.clip(1 - .80 * occ, .25, 1) * np.clip(1 - gap, .22, 1) + fold_, 0, 1)
            C[m] = c * (1 - .80 * np.clip(line, 0, 1) * np.ones(len(p)))[:, None]; G[m] = g; NN[m] = nn if clear and not getattr(part, 'raised', False) else unit(nn + .55 * fine) if clear else fine; SF[m, 0] = kind[:, 0]; SF[m, 1] = np.minimum(kind[:, 1], 1 - dark)
            if kind.shape[1] > 2: SF[m, 2] = kind[:, 2]
            continue
        edge = (np.clip((bend - .10) * 1.1, 0, .30) * np.clip(((fine * nn).sum(1) - .55) * 3, 0, 1))[:, None]
        scratch, stone = part.wear or (SCRATCH[0], None); tone, scr, push = worn(p, nn, stone); lit = np.clip(g.max(1) / 60, 0, 1); wave = 1 + (tone - 1) * (1 - lit); scr = (scr * (1 - lit) * scratch)[:, None]; fine = unit(fine + push * (1 - lit)[:, None])
        c = c * (light * wave)[:, None]; c = c + (255 - c) * edge * .55; C[m] = c + (np.clip(c * 1.5 + 34, 0, 255) - c) * scr; G[m] = g * np.clip(light + .15, 0, 1)[:, None]; NN[m] = fine
        if SF is not None and part.surface is not None: SF[m, :2] = part.surface(p) if callable(part.surface) else part.surface
    return C, G, NN, SF


def unfold(V, F, own, balls, size, detail=None):
    """
    Where each corner lies on the picture. The ball body is laid out as the six sides of a cube round it (big pieces, so
    its fine lines stay clean); every other part is cut and packed by xatlas. Alone, the body fills the picture; with
    other parts it takes the upper half.
    """
    import xatlas
    n = len(F); ball = np.isin(own, balls); rest = np.flatnonzero(~ball); U = np.zeros((n, 3, 2)); W = H = size; top = 0
    if ball.any():
        f = np.flatnonzero(ball); D = unit(V[F[f]]); c = unit(D.sum(1)); ax = np.abs(c).argmax(1); r = np.arange(len(f)); sg = np.sign(c[r, ax])
        a, b = (ax + 1) % 3, (ax + 2) % 3; w = D[r, :, ax] * sg[:, None]; uv = np.stack([np.arctan2(D[r, :, a] * sg[:, None], w), np.arctan2(D[r, :, b], w)], -1) * 4 / np.pi
        m = np.abs(uv).max() + .015; cols = 3 if not len(rest) else 4; t = size // cols; top = t * 2; side = ax * 2 + (sg < 0)
        U[f] = ((uv / m + 1) / 2 + np.stack([side % cols, side // cols], -1)[:, None]) * t
    if len(rest):
        if detail is not None: V = V.copy(); V[F[rest].ravel()] *= np.repeat(detail[own[rest]], 3)[:, None]
        vs, g = np.unique(F[rest], return_inverse=True); g = g.reshape(-1, 3); a = V[F[rest]]; area = np.linalg.norm(np.cross(a[:, 1] - a[:, 0], a[:, 2] - a[:, 0]), axis=1).sum() / 2; tex = np.sqrt((.52 if FAST else .66) * size * size / area)
        for _ in range(1 if detail is not None else 0):  # many small pieces: packed on a free sheet, which is then fitted to the picture
            at = xatlas.Atlas(); at.add_mesh(V[vs].astype(np.float32), g.astype(np.uint32)); co = xatlas.ChartOptions(); co.max_iterations = 1 if FAST else 2; co.max_cost = 8; co.normal_deviation_weight = 1
            pk = xatlas.PackOptions(); pk.resolution = 0; pk.padding = 4 * size // 2048; pk.bilinear = True; pk.texels_per_unit = np.sqrt(.40 * size * size / area); at.generate(co, pk)
            vm, AF, UV = at[0]; big = max(at.width, at.height); U[rest] = UV[AF] * [at.width, at.height] * (size / big); print('   ', at.chart_count, 'pieces at', round(pk.texels_per_unit * size / big), 'dots a unit')
            return U.reshape(-1, 2) / size, np.arange(3 * n).reshape(-1, 3), size, size
        for _ in range(12):  # as fine as fits on one square
            at = xatlas.Atlas(); at.add_mesh(V[vs].astype(np.float32), g.astype(np.uint32)); co = xatlas.ChartOptions(); co.max_iterations = 1 if FAST else 2; co.max_cost = 8; co.normal_deviation_weight = 1
            pk = xatlas.PackOptions(); pk.resolution = size; pk.padding = max(2, 6 * size // 2048); pk.bilinear = True; pk.texels_per_unit = tex; at.generate(co, pk)
            if at.atlas_count == 1: break
            tex *= .95
        vm, AF, UV = at[0]; U[rest] = UV[AF] * [at.width, at.height] + [0, top]; H = top + size
        print('   ', at.chart_count, 'pieces at', round(tex), 'dots a unit, picture', W, 'x', H)
    else: H = top
    return U.reshape(-1, 2) / [W, H], np.arange(3 * n).reshape(-1, 3), W, H


def build(parts, size=2048, pool=4, report=True):
    """All parts of one form as one mesh with one picture. Returns the meshes by node, and the pictures."""
    from scipy import ndimage
    for p in parts:
        if p.prepare: p.prepare(run)
    NOW[:] = parts
    with get_context('fork').Pool(pool) as po:
        S = po.map(solid, range(len(parts)), chunksize=1); V = []; F = []; own = []; o = 0
        for k, (v, f, op) in enumerate(S):
            if op: print('  OPEN EDGES', parts[k].name, op)
            V.append(v); F.append(f + o); own.append(np.full(len(f), k)); o += len(v)
        V = np.vstack(V); F = np.vstack(F); own = np.concatenate(own); CN = normals(V, F)
        for k, p in enumerate(parts):
            if p.round: CN[own == k] = unit(V[F[own == k]])
        if report: print('  ', len(F), 'faces in', len(parts), 'parts')
        UV, AF, TW, TH = unfold(V, F, own, [k for k, p in enumerate(parts) if p.round], size, np.array([p.detail for p in parts]) if any(p.detail != 1 for p in parts) else None)
        X = UV[AF] * [TW, TH] - .5; fid = np.full((TH, TW), -1, np.int32); bar = np.zeros((TH, TW, 3), np.float32)
        lo = np.maximum(np.floor(X.min(1)).astype(int), 0); hi = np.minimum(np.ceil(X.max(1)).astype(int), [TW - 1, TH - 1])
        for i in range(len(AF)):
            (x0, y0), (x1, y1) = lo[i], hi[i]; gx = np.arange(x0, x1 + 1); gy = np.arange(y0, y1 + 1)[:, None]; (ax, ay), (bx, by), (cx, cy) = X[i]
            det = (by - cy) * (ax - cx) + (cx - bx) * (ay - cy)
            if abs(det) < 1e-9: continue
            l0 = ((by - cy) * (gx - cx) + (cx - bx) * (gy - cy)) / det; l1 = ((cy - ay) * (gx - cx) + (ax - cx) * (gy - cy)) / det; l2 = 1 - l0 - l1
            m = (l0 >= -.02) & (l1 >= -.02) & (l2 >= -.02)
            if m.any():
                yy, xx = np.nonzero(m); fid[yy + y0, xx + x0] = i; bar[yy + y0, xx + x0] = np.stack([l0[m], l1[m], l2[m]], -1)
        ry, rx = np.nonzero(fid >= 0); f = fid[ry, rx]; b = bar[ry, rx].astype(float)
        P = np.einsum('ij,ijk->ik', b, V[F[f]]); N = unit(np.einsum('ij,ijk->ik', b, CN[f]))
        # points sit on the thinned mesh: moved onto the part itself
        others = [[j for j, q in enumerate(parts) if j != k and all(np.array(q.lo) - .2 < np.array(p.hi)) and all(np.array(q.hi) + .2 > np.array(p.lo))] for k, p in enumerate(parts)]
        e1 = V[F[:, 1]] - V[F[:, 0]]; e2 = V[F[:, 2]] - V[F[:, 0]]; q = UV[AF]; d1 = q[:, 1] - q[:, 0]; d2 = q[:, 2] - q[:, 0]
        r = d1[:, 0] * d2[:, 1] - d1[:, 1] * d2[:, 0]; r = np.where(np.abs(r) < 1e-12, 1e-12, r)[:, None]
        Tn = (e1 * d2[:, 1:2] - e2 * d1[:, 1:2]) / r; Bn = (e2 * d1[:, :1] - e1 * d2[:, :1]) / r
        lim = .03; du = Tn[f] / TW; dv = Bn[f] / TH; du *= np.minimum(1, lim / np.maximum(np.linalg.norm(du, axis=1), 1e-9))[:, None]; dv *= np.minimum(1, lim / np.maximum(np.linalg.norm(dv, axis=1), 1e-9))[:, None]
        pid = own[f]; od = np.argsort(pid, kind='stable'); cut = np.array_split(od, max(1, len(od) // SIZE))
        R = po.map(shade, [(pid[c], P[c], N[c], du[c], dv[c], others) for c in cut], chunksize=1)
    C = np.empty((len(P), 3)); G = np.empty_like(C); NN = np.empty_like(C)
    for c, (x, y, z, _) in zip(cut, R): C[c], G[c], NN[c] = x, y, z
    SF = None
    if R[0][3] is not None:
        SF = np.empty((len(P), 3))
        for c, r_ in zip(cut, R): SF[c] = r_[3]
    # the relief as the game reads it: against each face's own directions on the picture
    t = unit(Tn[f] - N * (Tn[f] * N).sum(1, keepdims=True)); bb = unit(Bn[f] - N * (Bn[f] * N).sum(1, keepdims=True))
    rel = np.stack([(NN * t).sum(1), -(NN * bb).sum(1), np.maximum((NN * N).sum(1), .2)], -1); rel = unit(rel)
    idx = ndimage.distance_transform_edt(fid < 0, return_distances=False, return_indices=True)
    def pic(v, bg):
        a = np.zeros((TH, TW, 3), np.float32) + bg; a[ry, rx] = v; return np.clip(a[idx[0], idx[1]], 0, 255).astype(np.uint8)
    out = {}
    for name in dict.fromkeys(p.node for p in parts):
        sel = np.flatnonzero(np.isin(own, [k for k, p in enumerate(parts) if p.node == name]))
        key = np.c_[F[sel].ravel(), np.round(UV[AF[sel].ravel()] * 65535).astype(int), np.round(CN[sel].reshape(-1, 3) * 60).astype(int)]; _, first, inv = np.unique(key, axis=0, return_index=True, return_inverse=True)
        out[name] = (V[F[sel].ravel()][first], CN[sel].reshape(-1, 3)[first], UV[AF[sel].ravel()][first], inv.reshape(-1, 3))
    pics = dict(base=pic(C, 0), relief=pic(rel * 127.5 + 127.5, 0), glow=pic(G, 0))
    if SF is not None: pics['surface'] = pic(SF[:, ::-1] * 255, 0)
    return out, pics


def write(path, forms, scale, rough=.42, metal=.15, quality=88):
    """
    The game's ball file. forms: [(name, extras, meshes, pictures, moves)]. moves says where each moving piece is when
    open (at), where it is folded (fold) and how it turns (turn: axis, angle when folded). extras `_lift`: how far the
    whole open form rises, so it stands on its legs where the closed ball lay.
    """
    from PIL import Image
    blob = bytearray(); views = []; acc = []; J = dict(asset=dict(version='2.0'), extensionsUsed=['KHR_mesh_quantization'], extensionsRequired=['KHR_mesh_quantization'],
        nodes=[], meshes=[], materials=[], textures=[], images=[], samplers=[dict(magFilter=9729, minFilter=9987, wrapS=33071, wrapT=33071)])
    def view(b, target=None, stride=None):
        while len(blob) % 4: blob.append(0)
        v = dict(buffer=0, byteOffset=len(blob), byteLength=len(b)); target and v.update(target=target); stride and v.update(byteStride=stride); blob.extend(b); views.append(v); return len(views) - 1
    def image(a, q):
        o = BytesIO(); Image.fromarray(a).save(o, 'JPEG', quality=q, subsampling=0 if q > 88 else 2); J['images'].append(dict(mimeType='image/jpeg', bufferView=view(o.getvalue())))
        J['textures'].append(dict(sampler=0, source=len(J['images']) - 1)); return len(J['textures']) - 1
    roots = []
    for name, extras, meshes, pics, places in forms:
        small = lambda a, k: np.asarray(Image.fromarray(a).resize((int(a.shape[1] * k), int(a.shape[0] * k)), Image.LANCZOS))
        skin = dict(metallicRoughnessTexture=dict(index=image(small(pics['surface'], .5), 80)), metallicFactor=1, roughnessFactor=1) if 'surface' in pics else dict(metallicFactor=metal, roughnessFactor=rough)
        J['materials'].append(dict(name=name, pbrMetallicRoughness=dict(baseColorTexture=dict(index=image(pics['base'], quality)), **skin),
            normalTexture=dict(index=image(small(pics['relief'], .75), 84)), emissiveTexture=dict(index=image(small(pics['glow'], .5), 82)), emissiveFactor=[1, 1, 1]))
        kids = []
        for node, (V, N, U, F) in meshes.items():
            mv = places.get(node); up = np.array([0, extras.get('_lift', 0), 0.]); mv = mv or (dict(at=(0, 0, 0)) if up.any() else None); at = np.asarray(mv['at'] if mv else (0, 0, 0), float); V = (V - at) * scale; put = at; ex = {}
            if mv:  # folded away when the open form appears (half way), in its place when the ball is fully open
                fold = np.asarray(mv.get('fold', at), float); put = 2 * fold - at - up; ex['openPos'] = [round(float(x), 5) for x in 2 * (at + up - fold) * scale]
                if 'turn' in mv:
                    ax, ang = mv['turn']; i, j = [(1, 2), (2, 0), (0, 1)][ax]; c, sn = np.cos(2 * ang), np.sin(2 * ang); R = np.eye(3); R[i, i] = R[j, j] = c; R[i, j] = -sn; R[j, i] = sn
                    V = V @ R.T; N = N @ R.T; ex['openRot'] = [0., 0., 0.]; ex['openRot'][ax] = round(-2 * float(ang), 5)
            mid = (V.max(0) + V.min(0)) / 2; k = float((V.max(0) - V.min(0)).max() / 2)
            q = np.zeros((len(V), 4), np.int16); q[:, :3] = np.round((V - mid) / k * 32767); nb = np.zeros((len(V), 4), np.int8); nb[:, :3] = np.round(N * 127)
            uv = np.round(np.clip(U, 0, 1) * 65535).astype(np.uint16); a0 = len(acc)
            acc += [dict(bufferView=view(q.tobytes(), 34962, 8), componentType=5122, normalized=True, count=len(V), type='VEC3', min=q[:, :3].min(0).tolist(), max=q[:, :3].max(0).tolist()),
                    dict(bufferView=view(nb.tobytes(), 34962, 4), componentType=5120, normalized=True, count=len(V), type='VEC3'),
                    dict(bufferView=view(uv.tobytes(), 34962, 4), componentType=5123, normalized=True, count=len(V), type='VEC2'),
                    dict(bufferView=view(F.astype(np.uint16 if len(V) < 65535 else np.uint32).tobytes(), 34963), componentType=5123 if len(V) < 65535 else 5125, count=F.size, type='SCALAR')]
            J['meshes'].append(dict(primitives=[dict(attributes=dict(POSITION=a0, NORMAL=a0 + 1, TEXCOORD_0=a0 + 2), indices=a0 + 3, material=len(J['materials']) - 1)]))
            J['nodes'].append(dict(name=f'{name}-{node}-mesh', mesh=len(J['meshes']) - 1, translation=mid.tolist(), scale=[k] * 3)); mi = len(J['nodes']) - 1
            J['nodes'].append(dict(name=f'{name}-{node}', children=[mi], translation=(put * scale).tolist(), extras=ex))
            kids.append(len(J['nodes']) - 1)
        J['nodes'].append(dict(name=name, children=kids, extras={a: b for a, b in extras.items() if a[0] != '_'}, translation=[float(x) for x in extras.get('_at', (0, 0, 0))])); roots.append(len(J['nodes']) - 1)
    J.update(scenes=[dict(nodes=roots)], scene=0, accessors=acc, bufferViews=views)
    while len(blob) % 4: blob.append(0)
    J['buffers'] = [dict(byteLength=len(blob))]; j = json.dumps(J, separators=(',', ':')).encode(); j += b' ' * (-len(j) % 4)
    with open(path, 'wb') as fh: fh.write(struct.pack('<4sII', b'glTF', 2, 28 + len(j) + len(blob)) + struct.pack('<I4s', len(j), b'JSON') + j + struct.pack('<I4s', len(blob), b'BIN\0') + bytes(blob))
    return 28 + len(j) + len(blob)
