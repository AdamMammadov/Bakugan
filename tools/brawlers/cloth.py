"""
Real cloth. A garment is cut from the shape it should have, a little too long and a little too wide, laid on the body and
let fall (cloth.c): where it has too much length it folds by itself, as cloth does. The folds are then a shape like any
other of the kit. Every point of the cloth remembers where it lay when it was flat, so what is sewn or printed on it
(stripes, seams, patches) bends with the folds.
"""
import ctypes, hashlib, os, subprocess, tempfile
import numpy as np
from scipy.ndimage import label, map_coordinates
from scipy.spatial import cKDTree

HERE = os.path.dirname(os.path.abspath(__file__)); KEEP = os.path.join(tempfile.gettempdir(), 'brawler-cloth')
def unit(v): return v / np.maximum(np.linalg.norm(v, axis=-1, keepdims=True), 1e-12)
def drape_():
    src = open(os.path.join(HERE, 'cloth.c'), 'rb').read(); so = os.path.join(KEEP, hashlib.md5(src).hexdigest()[:12] + '.so'); os.makedirs(KEEP, exist_ok=True)
    if not os.path.exists(so): subprocess.run(['gcc', '-O3', '-march=native', '-ffast-math', '-shared', '-fPIC', '-o', so, os.path.join(HERE, 'cloth.c'), '-lm'], check=True)
    return ctypes.CDLL(so).drape
def lattice(f, lo, hi, cell):
    n = np.ceil((np.asarray(hi) - lo) / cell).astype(int) + 1; ax = [lo[k] + np.arange(n[k]) * cell for k in range(3)]; P = np.stack(np.meshgrid(*ax, indexing='ij'), -1).reshape(-1, 3)
    return np.concatenate([f(P[i:i + 60000]) for i in range(0, len(P), 60000)]).reshape(n).astype(np.float32)
def around(V, F):
    """Each point's normal."""
    fn = np.cross(V[F[:, 1]] - V[F[:, 0]], V[F[:, 2]] - V[F[:, 0]]); n = np.zeros_like(V)
    for c in range(3): np.add.at(n, F[:, c], fn)
    return unit(n)


class Garment:
    """The fallen cloth: call it for the distance to it; rest(p): where the cloth near p lay when it was flat; open(p): how
    open to the light it lies there, 0 (the bottom of a fold) to 1."""
    def __init__(s, V, F, flat, cell=.0025, band=.011):
        s.V, s.F, s.flat, s.N = V, F, flat, around(V, F); s.tree = cKDTree(V); pad = .03; s.lo = V.min(0) - pad; s.cell = cell
        s.n = np.ceil((V.max(0) + pad - s.lo) / cell).astype(int) + 1; c4 = cell * 4; cn = np.ceil(s.n / 4).astype(int) + 2; q = np.stack(np.meshgrid(*[s.lo[k] + np.arange(cn[k]) * c4 for k in range(3)], indexing='ij'), -1).reshape(-1, 3)
        d, i = s.tree.query(q, workers=4); far = (d * np.sign(((q - V[i]) * s.N[i]).sum(1) + 1e-9)).reshape(cn).astype(np.float32)
        # the cloth's nearest point may lie in a crease and look the wrong way: what hangs together far from the cloth is all outside, or all inside
        lab, k = label(np.abs(far) > c4 * 1.5); rim = np.zeros(far.shape, bool); rim[[0, -1]] = rim[:, [0, -1]] = rim[:, :, [0, -1]] = True
        for j in np.unique(lab[rim]):
            m = lab == j
            if j and (far[m] > 0).mean() > .5: far[m] = np.abs(far[m])
        g = np.stack(np.meshgrid(*[np.arange(k) for k in s.n], indexing='ij'), -1).reshape(-1, 3); D = map_coordinates(far, (g / 4).T, order=1, mode='nearest'); near = np.flatnonzero(np.abs(D) < band + c4 * .9)
        D[near] = s.exact(s.lo + g[near] * cell); s.D = D.reshape(s.n)
        # how deep each point lies under the cloth round it
        t = s.tree.query(V, k=90, workers=4)[1]; same = ((s.N[t] * s.N[:, None]).sum(-1) > -.2)[..., None]; mean = (V[t] * same).sum(1) / same.sum(1); s.deep = ((mean - V) * s.N).sum(1); s.deep = s.deep[t[:, :7]].mean(1)
    def exact(s, p):
        d, i = s.tree.query(p, k=8, workers=4); n0 = s.N[i[:, 0]]; h = s.cell * 1.5; w = np.exp(-(d**2 - d[:, :1]**2) / h**2) * np.clip((s.N[i] * n0[:, None]).sum(-1), 0, 1); w = w / np.maximum(w.sum(1, keepdims=True), 1e-9)
        v = (((p[:, None] - s.V[i]) * s.N[i]).sum(-1) * w).sum(1); return np.where(d[:, 0] > .012, np.sign(v) * np.maximum(d[:, 0], np.abs(v)), v)
    def __call__(s, p): return map_coordinates(s.D, ((p - s.lo) / s.cell).T, order=1, mode='nearest')
    def near(s, p):
        d, i = s.tree.query(p, k=5); w = 1 / (d + 1e-4)**2; return i, w / w.sum(1, keepdims=True)
    def rest(s, p): i, w = s.near(p); return p + ((s.flat[i] - s.V[i]) * w[..., None]).sum(1)
    def open(s, p, at=.0010, by=.0060): i, w = s.near(p); return 1 - np.clip(((s.deep[i] * w).sum(1) - at) / by, 0, 1)


def sew(shape, body, lo, hi, cell=.0060, axis=(0, 1., 0), long=.05, wide=.04, hold=None, stiff=.25, span=3., off=.0015, grip=.35, weight=2.5, thick=.0045, steps=170, rounds=10, uneven=.25, seed=1, fine=.0025, quiet=False):
    """shape, body: p -> distance, the cloth as it was cut and what is under it. axis: which way it is long (or p -> directions);
    long, wide: how much too long and too wide it is (numbers or of p). hold(p): where it is sewn fast. stiff, span: how much it
    minds bending, and over how many threads. uneven: how irregular it is."""
    from skimage.measure import marching_cubes
    lo, hi = np.asarray(lo, float), np.asarray(hi, float); D = lattice(shape, lo, hi, cell); B = lattice(body, lo, hi, cell); V, F, _, _ = marching_cubes(D, 0, spacing=(cell,) * 3); V = V.astype(float) + lo; F = F[:, ::-1].astype(int)
    if np.einsum('ij,ij->', V[F[:, 0]], np.cross(V[F[:, 1]], V[F[:, 2]])) < 0: F = F[:, ::-1]
    def cut(p): return map_coordinates(D, ((p - lo) / cell).T, order=1, mode='nearest')
    def grad(p, e=.003): return np.stack([cut(p + o) - cut(p - o) for o in np.eye(3) * e], 1) / (2 * e)
    E = np.unique(np.sort(np.r_[F[:, [0, 1]], F[:, [1, 2]], F[:, [2, 0]]], 1), axis=0); n = len(V); deg = np.bincount(E.ravel(), minlength=n)
    for _ in range(14):   # the points spread evenly over the cloth
        m = np.zeros_like(V)
        for c in range(3): m[:, c] = np.bincount(E[:, 0], V[E[:, 1], c], n) + np.bincount(E[:, 1], V[E[:, 0], c], n)
        V = V + .6 * (m / deg[:, None] - V); g = grad(V); V = V - (cut(V) / np.maximum((g * g).sum(1), .2))[:, None] * g
    flat = V.copy(); r = np.random.default_rng(seed); t = cKDTree(V); d, i = t.query(V, k=40); far = []
    for q in range(40): a = np.flatnonzero((d[:, q] > (span - .45) * cell) & (d[:, q] < (span + .45) * cell)); far.append(np.c_[a, i[a, q]])
    far = np.unique(np.sort(np.vstack(far), 1), axis=0); far = far[r.random(len(far)) < 7 * n / 2 / max(len(far), 1)]
    allE = np.vstack([E, far]); bend = np.r_[np.zeros(len(E), bool), np.ones(len(far), bool)]; mid = (V[allE[:, 0]] + V[allE[:, 1]]) / 2; e = V[allE[:, 0]] - V[allE[:, 1]]; L = np.linalg.norm(e, axis=1); u = e / L[:, None]; A = axis(mid) if callable(axis) else np.asarray(axis, float)[None]; c2 = (u * A).sum(1)**2
    val = lambda f: f(mid) if callable(f) else np.full(len(mid), float(f)); k = np.array([[23, 11, 17.], [-13, 19, 29], [37, -31, 7]]) * (1 + .1 * seed); rough = np.sin(mid @ k.T + seed * np.array([1., 2.3, 4.1])).sum(1) / 3
    more = val(long) * c2 + val(wide) * (1 - c2); L1 = L * (1 + more * (1 + uneven * 2 * rough)); w = np.ones(n) if hold is None else 1. - hold(V).astype(float); K = np.where(bend, stiff, 1.)
    # what each point hangs from: the nearest of the held points above
    from scipy.sparse import csr_matrix; from scipy.sparse.csgraph import dijkstra
    one = ~bend; top = np.flatnonzero((w == 0) & (V[:, 1] > np.median(V[:, 1]))); up, reach = np.full(n, -1, np.int32), np.full(n, 9.)
    if len(top): dd, _, src = dijkstra(csr_matrix((L1[one], allE[one].T), (n, n)), False, top, return_predecessors=True, min_only=True); ok = np.isfinite(dd) & (w > 0); up[ok], reach[ok] = src[ok], dd[ok] * .965
    od = np.argsort(-(mid * np.array([.02, 1, .03])).sum(1)); allE, L, L1, K, bend = allE[od].astype(np.int32), L[od], L1[od], K[od].astype(float), bend[od].astype(np.uint8)
    key = hashlib.md5(b''.join(np.ascontiguousarray(a).tobytes() for a in (V, allE, L1, K, B, w, reach)) + repr((off, grip, weight, thick, steps, rounds, fine)).encode() + open(os.path.join(HERE, 'cloth.c'), 'rb').read()).hexdigest()[:16]; f = os.path.join(KEEP, key + '.npy')
    if os.path.exists(f): X = np.load(f)
    else:
        X = V + around(V, F) * (r.random((n, 1)) - .5) * .002 * w[:, None]; X = np.ascontiguousarray(X); P = ctypes.c_void_p; a = lambda q: q.ctypes.data_as(P); D_ = ctypes.c_double; B = np.ascontiguousarray(B); gn = np.array(B.shape, np.int32)
        drape_()(ctypes.c_int(n), a(X), a(np.ascontiguousarray(w)), ctypes.c_int(len(allE)), a(np.ascontiguousarray(allE)), a(L), a(L1), a(K), a(bend), a(up), a(reach), a(B), a(gn), a(lo), D_(cell), D_(off), D_(grip), D_(weight), D_(thick), ctypes.c_int(steps), ctypes.c_int(rounds)); os.makedirs(KEEP, exist_ok=True); np.save(f, X)
    if not quiet: print(f'   cloth: {n} points, moved {np.linalg.norm(X - flat, axis=1).mean() * 1000:.1f} mm on average, {np.linalg.norm(X - flat, axis=1).max() * 1000:.0f} at most', flush=True)
    return Garment(X, F, flat, fine)
