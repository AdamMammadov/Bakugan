"""
The body of a ball: armour plates laid on a sphere. A design is a function design(sheet, x, y, z) that lays plates with
Sheet.put, engraves seams with Sheet.line and sets stones with Sheet.gem; body() makes it a Part for kit.build.
Angles are in radians on the ball; +z is its front, +y up.
"""
import numpy as np
from kit import Part, unit, step


class Sheet:
    def __init__(s, n, tone, floor, col, rim):
        s.tone = tone; s.n = n; s.h = np.full(n, float(floor)); s.rim = np.asarray(rim, float)
        if tone: s.c = np.tile(np.asarray(col, float), (n, 1)); s.g = np.zeros((n, 3))
    def put(s, d, top, col=None, bev=.022, low=.03, glow=None, extra=0., mask=None):
        """A plate over what is there (d below zero inside it): its edge rounded, a dark gap with sloping walls round it."""
        if mask is not None: d = np.where(mask, d, 1e3)
        low = min(low, max(.006, top - .040)); t = d / .013; gap = (d > 0) & (t < 1); foot = np.minimum(s.h, max(.026, top - low - .012))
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
    def gem(s, x, y, r, top, col, rim=None, rimw=.03, power=.8):
        q = np.hypot(x, y); s.put(q - r - rimw, top, s.rim if rim is None else rim, bev=.02)
        dome = np.sqrt(np.clip(1 - (q / r)**2, 0, 1)) * r * .42; c = 0; g = None
        if s.tone: k = np.clip(.62 + .5 * dome / (r * .42) + .25 * np.clip((y - x) / r, -1, 1), .4, 1.2)[:, None]; c = np.clip(col * k, 0, 255); m = q <= r; g = (col * power * np.clip(k, 0, 1))[m]
        s.put(q - r, top - .008, c, bev=.004, low=.004, glow=g, extra=dome)


def feather(x, y, L, w, bend):
    """A long plate from the origin along +x: outline, how far along it (0 to 1) and across it (-1 to 1) a point is."""
    t = x / L; yy = y - bend * x * x; half = w * np.clip(step(-.12, .22, t), 0, 1) * np.sqrt(np.clip(1 - np.clip((t - .45) / .55, 0, 1)**1.7, 0, 1))
    return np.maximum(np.abs(yy) - half, np.maximum(-x - .02, x - L)), t, yy / np.maximum(half, 1e-4)


def body(name, design, radius, faces, node='', grid=230, floor=.038, col=(27, 26, 34), rim=(200, 202, 214)):
    def lay(p, tone):
        N = unit(p); s = Sheet(len(p), tone, floor, col, rim); design(s, *N.T); return s
    def rise(p):
        out = np.empty(len(p))
        for i in range(0, len(p), 60000): out[i:i + 60000] = lay(p[i:i + 60000], False).h
        return out
    def sdf(p): return np.linalg.norm(p, axis=1) - radius - rise(p)
    def paint(p): s = lay(p, True); return s.c, s.g
    def relief(p, n):
        """How deep in a gap a point is: the plates round it that stand higher."""
        N = unit(p); a = unit(np.cross(N, np.where(np.abs(N[:, 1:2]) < .9, [[0, 1., 0]], [[1., 0, 0]]))); b = np.cross(N, a); h = rise(N); o = 0
        for k in range(6):
            d = np.cos(k * np.pi / 3 + .3) * a + np.sin(k * np.pi / 3 + .3) * b
            for r in (.02, .05): o = o + np.clip((rise(N + r * d) - h) / r, 0, 1.5) / 12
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
    R = radius + .30
    return Part(name, sdf, paint, (-R, -R, -R), (R, R, R), faces=faces, mesh=mesh, relief=relief, node=node, round=True)
