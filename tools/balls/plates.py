"""
The body of a ball: armour plates laid on a sphere. A design is a function design(sheet, x, y, z) that lays plates with
Sheet.put, engraves seams with Sheet.line and sets stones with Sheet.gem; body() makes it a Part for kit.build.
Angles are in radians on the ball; +z is its front, +y up.
"""
import numpy as np
from kit import FAST, Part, chain, curve, step, unit


class Sheet:
    def __init__(s, n, tone, floor, col, rim):
        s.tone = tone; s.n = n; s.h = np.full(n, float(floor)); s.rim = np.asarray(rim, float)
        if tone: s.c = np.tile(np.asarray(col, float), (n, 1)); s.g = np.zeros((n, 3))
    def put(s, d, top, col=None, bev=.022, low=.03, glow=None, extra=0., mask=None):
        """A plate over what is there (d below zero inside it): its edge rounded, a dark gap with sloping walls round it."""
        if mask is not None: d = np.where(mask, d, 1e3)
        low = min(low, max(.006, top - .040)); foot = np.minimum(s.h, max(.026, top - low - .012)); t = d / (.011 + .26 * np.maximum(top - low - foot, 0)); gap = (d > 0) & (t < 1)   # (the higher the step, the gentler its wall)
        s.h = np.where(gap, foot + (top - low - foot) * (1 - step(0, 1, t)), s.h)
        m = d <= 0; k = np.sqrt(np.clip(1 - (1 - np.clip(-d / bev, 0, 1))**2, 0, 1)); s.h = np.where(m, top - low * (1 - k) + extra, s.h)
        if s.tone:
            col = np.asarray(col, float); s.c[gap] = (col[gap] if col.ndim > 1 else col) * .30; s.g[gap] = 0
            s.c[m] = col[m] if col.ndim > 1 else col; s.g[m] = 0 if glow is None else glow
    def line(s, d, w=.0065, deep=.014, mask=True):
        k = (1 - step(w * .35, w, np.abs(d))) * mask; s.h = s.h - deep * k
        if s.tone: s.c *= (1 - .60 * k)[:, None]
    def dye(s, m, col, glow=None):
        if s.tone: s.c[m] = col; s.g[m] = 0 if glow is None else glow
    def vein(s, d, w, col, power=.6, deep=.012, mask=True):
        """A glowing seam (molten rock, a tide line) along d = 0, bright in the middle."""
        k = (1 - step(w * .4, w, np.abs(d))) * mask; s.h = s.h - deep * k
        if s.tone:
            col = np.asarray(col, float); q = k[:, None]; hot = np.clip(col + 30 * (1 - step(0, w * .5, np.abs(d)))[:, None], 0, 255); s.c = s.c * (1 - q) + hot * q; s.g = np.maximum(s.g * (1 - q), hot * power * q)
    def tube(s, d, r, top, col, glow=None, mask=None, high=.8):
        """A rounded limb lying on the ball: d is the distance from its middle line, r its half width."""
        s.put(d - r, top, col, bev=.012, low=.012, glow=glow, extra=np.sqrt(np.clip(1 - (d / np.maximum(r, 1e-4))**2, 0, 1)) * r * high, mask=mask)
    def scales(s, u, v, w, l, top, col, mask, bev=.018, tip=.026, lean=0., alt=None, glow=0., point=.5):
        """Overlapping scales or feathers growing down v, w wide and l apart; each lies over the one below it."""
        row0 = np.floor(v / l).astype(int); done = np.zeros(s.n, bool)
        for k in (2, 1, 0, -1):  # (the highest row first: it covers the others)
            r = row0 + k; off = (r % 2) * .5; i = np.floor(u / w + off); x = (u / w + off - i - .5) * w; t = ((r + 1) * l - v) / l   # t: 0 at its root, about 2.1 at its tip
            half = w * .56 * np.sqrt(np.clip(1 - np.clip((t - .7) / 1.45, 0, 1)**(2 - point), 0, 1)); d = np.maximum(np.abs(x) - half, (t - 2.15) * l); m = mask & ~done & (d <= 0) & (t >= 0)
            if not m.any(): continue
            e = np.clip(-d / bev, 0, 1); hh = top - .020 * (1 - np.sqrt(1 - (1 - e)**2)) + tip * np.clip(t / 2.15, 0, 1); rib = 1 - step(.002, .007, np.abs(x)); s.h = np.where(m, hh - .006 * rib * (t < 1.9), s.h)
            if s.tone:
                h = np.sin(i * 12.9898 + r * 78.233) * 43758.5453; h = h - np.floor(h); c = np.asarray(col, float) * (.80 + .34 * h)[:, None]
                if alt is not None: c = np.where((h > .80)[:, None], np.asarray(alt, float), c)
                c = c * (1 - .45 * rib - .35 * (1 - step(0, .35, e)))[:, None] * (.78 + .30 * np.clip(t / 2.15, 0, 1))[:, None]; s.c[m] = c[m]; s.g[m] = c[m] * glow
            done |= m
    def rocks(s, p, grain, top, col, mask, bev=.05, low=.05, rough=.012, seam=None, power=.9, gap=.010):
        """Broken plates fitted together, each a little higher or lower than the next; the seams may glow."""
        d, i = grain.at(p, True); h = np.sin(i * 12.9898) * 43758.5453; h = h - np.floor(h); e = np.clip((d - gap) / bev, 0, 1); t = top + .022 * (h - .5)
        s.h = np.where(mask, np.maximum(t - low * (1 - np.sqrt(1 - (1 - e)**2)), t - low - .012) + rough * bumps(p, 11) * e, s.h)
        if s.tone:
            c = np.asarray(col, float) * (.82 + .36 * h + .10 * bumps(p, 17))[:, None]; q = (1 - step(gap * .3, gap * 1.3, d))[:, None]
            c = c * (1 - q) + (np.asarray(col) * .25 if seam is None else np.asarray(seam, float)) * q; s.c = np.where(mask[:, None], c, s.c); s.g = np.where(mask[:, None], 0 if seam is None else np.asarray(seam, float) * q * power, s.g)
    def crystal(s, N, at, r, high, top, col, tip, power=.35, spin=0., lean=(0, 0), sides=6):
        """A cut crystal standing on the ball at the direction `at`, its point leaning towards `lean`."""
        o = unit(np.asarray(at, float)); a = unit(np.cross([0, 1., 0] if abs(o[1]) < .95 else [0, 0, 1.], o)); b = np.cross(o, a); u, v = N @ a, N @ b; k = np.arange(sides) * 2 * np.pi / sides + spin
        f = np.stack([(u * np.cos(t) + v * np.sin(t)) / (r * (1 + lean[0] * np.cos(t) + lean[1] * np.sin(t))) for t in k]); m = N @ o > .5; e = np.where(m, f.max(0), 9.); side = f.argmax(0); c = 0; g = None; d = (e - 1) * r * .87
        if s.tone: q = np.array([.72, 1.0, 1.22, .95, 1.10, .82, 1.15, .9])[side % 8]; t = np.clip(1 - e, 0, 1)[:, None]; c = np.clip((np.asarray(col, float) * (1 - t) + np.asarray(tip, float) * t) * q[:, None], 0, 255); g = (c * power)[d <= 0]
        s.put(d, top, c, bev=.004, low=.004, glow=g, extra=high * np.clip((1 - e) / .82, 0, 1))
    def gem(s, x, y, r, top, col, rim=None, rimw=.03, power=.8):
        q = np.hypot(x, y); s.put(q - r - rimw, top, s.rim if rim is None else rim, bev=.02)
        dome = np.sqrt(np.clip(1 - (q / r)**2, 0, 1)) * r * .42; c = 0; g = None
        if s.tone: k = np.clip(.62 + .5 * dome / (r * .42) + .25 * np.clip((y - x) / r, -1, 1), .4, 1.2)[:, None]; c = np.clip(col * k, 0, 255); m = q <= r; g = (col * power * np.clip(k, 0, 1))[m]
        s.put(q - r, top - .008, c, bev=.004, low=.004, glow=g, extra=dome)


def peel(name, b, region, place, lo, hi, faces, node, inside, cell=.011, deep=.075, extra=None, rim=None):
    """
    A piece cut out of the ball body `b`, so it fits the closed ball exactly and can swing or slide off it. region(q) is
    below zero where it is cut, place(p) brings a point of the open pose back to the closed ball, inside its lining's colour,
    rim (width, height, colour) a smooth frame along the cut.
    """
    from kit import PLAIN
    def shapes(p):
        q = place(p); r = np.linalg.norm(q, axis=1); e = region(q); base = b.radius - deep - r; w = rim[0] if rim else 0; d = np.maximum(np.maximum(b.sdf(q), base), e + w); c = np.tile(np.asarray(inside, float), (len(p), 1)); g = np.zeros((len(p), 3))
        if not PLAIN[0]:
            m = b.sdf(q) > np.maximum(e + w, base) - .004; h, i = Grain.at(b.lining, q) if getattr(b, 'lining', None) else (np.ones(len(p)), 0); c = c * (.55 + .45 * step(0, .02, h))[:, None]
            if m.any(): c[m], g[m] = b.paint(q[m])
        out = [(d, c, g)]
        if rim: out.append((np.maximum(np.maximum(r - b.radius - rim[1], base - .006), np.maximum(e, -e - w - .012)), rim[2]))
        return out + (extra(q) if extra else [])
    from kit import mix
    f, paint = mix(shapes); return Part(name, f, paint, lo, hi, cell, faces, node=node, prepare=b.prepare)


def bumps(p, f):
    """A soft uneven field, about -1 to 1."""
    x, y, z = (p * f).T; return (np.sin(x + 1.7 * np.sin(y * .7 + 1.3)) * np.sin(y + 1.9 * np.sin(z * .8)) + np.sin(z * 1.1 + 1.6 * np.sin(x * .9 + .5))) / 2


class Grain:
    """Space broken into uneven cells: how far a point is from the nearest border, and which cell it is in."""
    def __init__(s, size, seed=1, reach=2.6, bend=.10):
        from scipy.spatial import cKDTree
        r = np.random.default_rng(seed); n = int(np.ceil(reach / size)); g = np.stack(np.meshgrid(*[np.arange(-n, n + 1)] * 3, indexing='ij'), -1).reshape(-1, 3)
        s.S = (g + r.uniform(-.42, .42, g.shape)) * size; s.S = s.S[np.linalg.norm(s.S, axis=1) < reach]; s.tree = cKDTree(s.S); s.size, s.bend = size, bend
    def at(s, p, flat=False):
        """How far each point is from the edge of its cell, and which cell. flat: measured along the ball's surface, so a seam that
        runs nearly level with it does not smear out wide."""
        q = p + s.bend * s.size * np.stack([bumps(p, 2.6 / s.size), bumps(p[:, [1, 2, 0]], 2.3 / s.size), bumps(p[:, [2, 0, 1]], 2.9 / s.size)], 1)
        _, i = s.tree.query(q, k=3); a = s.S[i[:, 0]]; d = np.full(len(p), 9.)
        for k in (1, 2): b = s.S[i[:, k]]; g = unit(b - a); e = (((a + b) / 2 - q) * g).sum(1); d = np.minimum(d, e / np.maximum(np.sqrt(np.clip(1 - (g * unit(p)).sum(1)**2, 0, 1)), .16) if flat else e)
        return np.maximum(d, 0), i[:, 0]
    def dots(s, p, r):
        """Round spots of uneven size strewn about: 1 inside one."""
        d, i = s.tree.query(p); h = np.sin(i * 12.9898) * 43758.5453; h = h - np.floor(h); return 1 - step(.75, 1.05, d / (r * (.45 + .75 * h)))


def rope(N, pts, n=9):
    """A line drawn on the ball through directions `pts`: distance from it, how far along (0 to 1)."""
    return chain(N, unit(curve(pts, n)), np.zeros((len(pts) - 1) * n + 1))


def feather(x, y, L, w, bend):
    """A long plate from the origin along +x: outline, how far along it (0 to 1) and across it (-1 to 1) a point is."""
    t = x / L; yy = y - bend * x * x; half = w * np.clip(step(-.12, .22, t), 0, 1) * np.sqrt(np.clip(1 - np.clip((t - .45) / .55, 0, 1)**1.7, 0, 1))
    return np.maximum(np.abs(yy) - half, np.maximum(-x - .02, x - L)), t, yy / np.maximum(half, 1e-4)


def body(name, design, radius, faces, node='', grid=230 if FAST else 400, floor=.038, col=(27, 26, 34), rim=(200, 202, 214)):
    def lay(p, tone):
        N = unit(p); s = Sheet(len(p), tone, floor, col, rim); design(s, *N.T); return s
    # how high the plates stand, worked out once over the ball (the six sides of a cube round it), read from there after
    M = 460 if FAST else 1000; g = np.tan(np.linspace(-1, 1, M) * (1 + 4 / M) * np.pi / 4); high = {}
    def tile(k):
        side, row = divmod(k, 20); ax = side // 2; a, b = np.meshgrid(g[row * M // 20:(row + 1) * M // 20], g, indexing='ij'); D = np.empty((a.size, 3)); D[:, ax] = 1 - 2 * (side % 2); D[:, (ax + 1) % 3] = a.ravel(); D[:, (ax + 2) % 3] = b.ravel()
        return lay(D, False).h.astype(np.float32)
    def prepare(run):  # (softened a little, so no wall is steeper than the mesh can follow)
        if 'map' in high: return
        from scipy.ndimage import gaussian_filter
        high['map'] = np.stack([gaussian_filter(m, .0038 * M / (np.pi / 2), mode='nearest') for m in np.concatenate(run(tile, 120)).reshape(6, M, M)])
    def rise(p):
        ax = np.abs(p).argmax(1); r = np.arange(len(p)); w = p[r, ax]; k = ax * 2 + (w < 0); w = np.abs(w); f = 4 / np.pi / (1 + 4 / M) * (M - 1) / 2; m = high['map']
        u = np.arctan2(p[r, (ax + 1) % 3], w) * f + (M - 1) / 2; v = np.arctan2(p[r, (ax + 2) % 3], w) * f + (M - 1) / 2; i = np.clip(u.astype(int), 0, M - 2); j = np.clip(v.astype(int), 0, M - 2); u -= i; v -= j
        return (m[k, i, j] * (1 - u) + m[k, i + 1, j] * u) * (1 - v) + (m[k, i, j + 1] * (1 - u) + m[k, i + 1, j + 1] * u) * v
    def sdf(p): return np.linalg.norm(p, axis=1) - radius - rise(p)
    def paint(p): s = lay(p, True); return s.c, s.g
    def relief(p, n):
        """How deep in a gap a point is: the plates round it that stand higher."""
        N = unit(p); a = unit(np.cross(N, np.where(np.abs(N[:, 1:2]) < .9, [[0, 1., 0]], [[1., 0, 0]]))); b = np.cross(N, a); h = rise(N); o = 0
        for k in range(4):  # (both ways at once: a plain slope, like a horn's side, is no gap)
            d = np.cos(k * np.pi / 4 + .3) * a + np.sin(k * np.pi / 4 + .3) * b
            for r in (.02, .05): o = o + np.clip((rise(N + r * d) + rise(N - r * d) - 2 * h) / r, 0, 3) / 16
        return np.clip(o * .95, 0, .75)
    def mesh():
        V = []; F = []; o = 0; M = grid; g = np.tan(np.linspace(-1, 1, M + 1) * np.pi / 4)
        for c, u, v in (((0, 0, 1), (1, 0, 0), (0, 1, 0)), ((0, 0, -1), (-1, 0, 0), (0, 1, 0)), ((1, 0, 0), (0, 0, -1), (0, 1, 0)), ((-1, 0, 0), (0, 0, 1), (0, 1, 0)), ((0, 1, 0), (1, 0, 0), (0, 0, -1)), ((0, -1, 0), (1, 0, 0), (0, 0, 1))):
            t, s = np.meshgrid(g, g, indexing='ij'); D = unit(np.array(c, float) + s.reshape(-1, 1) * np.array(u) + t.reshape(-1, 1) * np.array(v))
            V.append(D); i = np.arange((M + 1)**2).reshape(M + 1, M + 1); q = [i[:-1, :-1].ravel(), i[:-1, 1:].ravel(), i[1:, 1:].ravel(), i[1:, :-1].ravel()]
            F.append(np.r_[np.c_[q[0], q[1], q[2]], np.c_[q[0], q[2], q[3]]] + o); o += (M + 1)**2
        V = np.vstack(V); F = np.vstack(F); _, first, inv = np.unique(np.round(V, 7), axis=0, return_index=True, return_inverse=True); V = V[first]; F = inv.reshape(-1)[F]
        # the walls eased over about one step of the mesh, so none falls between two of its points
        a = unit(np.cross(V, np.where(np.abs(V[:, 1:2]) < .9, [[0, 1., 0]], [[1., 0, 0]]))); b = np.cross(V, a); h = rise(V) * 2; r = 1.0 / M
        for k in range(4): h = h + rise(V + r * (np.cos(k * np.pi / 2) * a + np.sin(k * np.pi / 2) * b))
        return V * (radius + h / 6)[:, None], F
    R = radius + .30; made = Part(name, sdf, paint, (-R, -R, -R), (R, R, R), faces=faces, mesh=mesh, relief=relief, node=node, round=True, prepare=prepare); made.radius = radius; return made
