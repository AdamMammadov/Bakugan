"""Pieces the balls share: limbs, wings, horns, molten and scaled skins, and running a design from the command line."""
import sys
import numpy as np
from kit import Part, box, box2, build, chain, curve, ellipsoid, melt, mix, poly, slab, sphere, step, turn, unit, write
from kit import PLAIN
from plates import Grain, body, bumps, feather, peel, rope

GRAIN = {}
SAME = np.array([1, 1, 1.])
def grain(size, seed=1):
    if (size, seed) not in GRAIN: GRAIN[size, seed] = Grain(size, seed)
    return GRAIN[size, seed]
def molten(p, base, hot, size=.26, w=.013, seed=3, power=.55, patch=-.62):
    """Dark armour with glowing cracks that come and go: its colour and glow."""
    if PLAIN[0]: return np.zeros((len(p), 3)), np.zeros(len(p))
    d, i = grain(size, seed).at(p * SAME); here = step(patch, patch + .5, bumps(np.abs(p) + 3.1, 3.2)); k = 1 - step(.35, 1, d / (w * here + 1e-4)); h = np.sin(i * 12.9898) * 43758.5453; h = h - np.floor(h)
    c = np.asarray(base, float) * (.85 + .35 * h)[:, None]; return c * (1 - k[:, None]) + np.clip(np.asarray(hot, float) + 24 * (k > .85)[:, None], 0, 255) * k[:, None], k * power
def scaly(p, col, size=.06, seed=5, dark=.45):
    if PLAIN[0]: return np.zeros((len(p), 3))
    d, i = grain(size, seed).at(p); h = np.sin(i * 12.9898) * 43758.5453; h = h - np.floor(h); return np.asarray(col, float) * ((.84 + .30 * h) * (1 - dark * (1 - step(size * .03, size * .16, d))))[:, None]
def furrow(size=.06, seed=5): return lambda p: 1 - step(size * .02, size * .14, grain(size, seed).at(p)[0])
def ramp(t, *cols):
    """Colours along t (0 to 1)."""
    if PLAIN[0]: return np.zeros((len(t), 3))
    C = np.asarray(cols, float); x = np.clip(t, 0, 1) * (len(C) - 1); return np.stack([np.interp(x, np.arange(len(C)), C[:, k]) for k in range(3)], 1)
def thick(n, *r): return np.interp(np.linspace(0, 1, n), np.linspace(0, 1, len(r)), r)
def limb(q, pts, rad, n=9): c = curve(pts, n); return chain(q, c, thick(len(c), *rad))
def horn(q, pts, rad, col, rings=9, tip=None):
    """A curved horn with rings near its root."""
    d, t = limb(q, pts, rad); c = ramp(t, np.asarray(col) * .72, col, np.asarray(col) * 1.08 if tip is None else tip); m = (np.abs((t * rings) % 1 - .5) < .10) & (t < .72); c[m] *= .55; return d, c
def fold(p): return p * [-1, 1, 1]
def mirror(f): return lambda p: f(fold(p))

def batwing(p, root, wrist, tips, inner, skin, bone, lean=.34, thickness=.012, bones=(.052, .040, .012), sag=.10, knuckle=None, scallop=.24, vein=None):
    """A wing of skin on a jointed arm, drawn in its own flat plane (u out, v up) and leant back with distance."""
    x, y, z = (p - root).T; u, v = x, y; w = z + lean * np.maximum(x, 0); W = np.asarray(wrist, float); T = [np.asarray(t, float) for t in tips]; out = [(0, .04), tuple(W)]; n = len(p)
    for i, t in enumerate(T):
        out.append(tuple(t))
        e = T[i + 1] if i + 1 < len(T) else np.asarray(inner, float); mid = (t + e) / 2; pull = W if i + 1 < len(T) else np.array([0, 0.])
        for k in (.2, .4, .6, .8): q = t * (1 - k) + e * k; out.append(tuple(q + (pull - q) * scallop * 4 * k * (1 - k)))
    out.append(tuple(inner)); d = poly(u, v, out); r = np.hypot(u - W[0], v - W[1]); a = np.arctan2(v - W[1], u - W[0]); near = np.full(n, 9.); rib = np.full(n, 9.); at = np.zeros(n)
    for t in T:
        g = np.r_[W, 0]; h = np.r_[t, 0]; m = (g + h) / 2 + np.r_[(t - W)[1], -(t - W)[0], 0] * -.06; L, s = limb(np.c_[u, v, w * .92], [g, m, h], bones[1:]); at = np.where(L < rib, s, at); rib = np.minimum(rib, L); near = np.minimum(near, limb(np.c_[u, v, 0 * u], [g, m, h], (0, 0))[0])
    billow = sag * np.clip(near / .22, 0, 1)**.8 * np.clip(r / .5, 0, 1); arm, ta = limb(np.c_[u, v, w], [(0, 0, 0), (W[0] * .45, W[1] * .62 + .03, .02), (W[0], W[1], 0)], (bones[0] * 1.5, bones[0], bones[0] * 1.1))
    c, g = skin(u, v, near, r, a, w); res = [(slab(d, w + billow, thickness, .005) * .8, c, g), (rib, *bone(p, at)), (arm, *bone(p, ta))]
    if knuckle is not None: res.append((sphere(np.c_[u, v, w], (W[0], W[1], 0), bones[0] * 1.35), knuckle))
    return res

def fan(p, root, e1, e2, angs, lens, skin, ray, half=.010, rib=.016, scallop=.16, curl=0., bow=0.):
    """A webbed fin: rays from `root` in the plane of e1 and e2 at `angs`, `lens` long, skin between them, its edge scooped."""
    e1 = unit(np.asarray(e1, float)); n = unit(np.cross(e1, e2)); e2 = np.cross(n, e1); q = p - root; u, v, w = q @ e1, q @ e2, q @ n; r = np.maximum(np.hypot(u, v), 1e-6); w = w - curl * r**2 - bow * r; t = np.arctan2(v, u); A = np.asarray(angs, float); L = np.asarray(lens, float)
    k = np.clip(np.searchsorted(A, t) - 1, 0, len(A) - 2); f = np.clip((t - A[k]) / (A[k + 1] - A[k]), 0, 1); R = L[k] * (1 - f) + L[k + 1] * f; R = R * (1 - scallop * np.sin(np.pi * f)**.7); near = np.min([np.where(np.cos(t - a) > 0, np.abs(np.sin(t - a)), 1) * r for a in A], 0)
    d = np.maximum.reduce([(r - R) * .8, (A[0] - t) * r - .008, (t - A[-1]) * r - .008]); bump = rib * np.sqrt(np.clip(1 - (near / (rib * 1.6))**2, 0, 1)) * np.clip(1.15 - r / R, .25, 1); c, g = skin(r / R, f, near); m = near < rib * 1.25; c = np.array(c); c[m] = ray; g = np.where(m, 0, g)
    return slab(d, w, half + bump, .005) * .8, c, g

def toes(q, col, tip, n=3, spread=.42, size=1.):
    """A broad foot on the ground (q: from the ankle down to the sole at y = 0, forward along z): rounded toes, blunt ends."""
    x, y, z = (q / size).T; res = [(ellipsoid(np.c_[x, y, z], (0, .075, .02), (.150, .110, .170)) * size, col)]
    for i in range(n):
        a = (i - (n - 1) / 2) * spread; u, w = turn(z, x, a); d = ellipsoid(np.c_[w, y, u], (0, .060, .175), (.066, .072, .150)); c = np.tile(np.asarray(col, float), (len(q), 1)) if np.ndim(col) == 1 else np.array(col); nail = u > .235; c[nail] = tip; c[np.abs(u - .235) < .007] = np.asarray(tip) * .4; res.append((d * size, c))
    return [(np.maximum(d, -q[:, 1]), c) for d, c in res]

def shard(p, base, along, r, L, col, tip, sides=6, spin=0., power=.35):
    """A cut crystal from `base` pointing `along`: a prism narrowing to a point; its colour changes from face to face."""
    k = unit(np.asarray(along, float)); a = unit(np.cross(k, [0, 1., 0] if abs(k[1]) < .9 else [1., 0, 0])); b = np.cross(k, a); q = p - np.asarray(base); w = q @ k; u, v = q @ a, q @ b; t = np.arange(sides) * 2 * np.pi / sides + spin; f = np.stack([u * np.cos(i) + v * np.sin(i) for i in t]); side = f.argmax(0); e = f.max(0)
    d = np.maximum(np.maximum(e - r, (e - r) * .87 + (w - L * .58) * r / (L * .42) * .87), -w - .02); c = 0 * p
    if not PLAIN[0]: s = np.clip(w / L, 0, 1)[:, None]**1.6 * .85; c = np.clip((np.asarray(col, float) * (1 - s) + np.asarray(tip, float) * s) * np.array([.62, .92, 1.18, .80, 1.06, .72, 1.12, .86])[(side + 3 * (w > L * .58)) % 8][:, None], 0, 255)
    return d, c, power

def P(name, shapes, lo, hi, cell, n, node, lines=None): s, c = mix(shapes); return Part(name, s, c, lo, hi, cell, n, node=node, lines=lines)

def run(closed_parts, open_parts, moves, lift, metal=.15, rough=.42):
    """python3 tools/balls/<design>.py out.glb [picture size] [closed|open|both]"""
    out = sys.argv[1]; size = int(sys.argv[2]) if len(sys.argv) > 2 else 2048; which = sys.argv[3] if len(sys.argv) > 3 else 'both'; scale = .5 / .965; forms = []
    if which != 'open': m, p = build(closed_parts(), size); forms.append(('ball_closed', dict(closedSwap=True), m, p, {}))
    if which != 'closed': m, p = build(open_parts(), size); forms.append(('ball_open', dict(openSwap=True, _lift=lift), m, p, moves))
    print(out, write(out, forms, scale, rough=rough, metal=metal) // 1000, 'KB')
