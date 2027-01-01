"""
People drawn in code in the manner of animation, with the monsters' kit (tools/monsters/creature.py): flat colours, crisp
shadows, big drawn eyes, hair in broad pointed locks, an ink outline. What a person needs on top of the kit is here: the
head, the eyes, hair, hands, cloth, and the skeleton the game moves (src/three/brawlerRig.ts).

A head is drawn in its own space: y from -.9 (chin) to 1 (crown), x to its left, z forward. The measures of a face are
numbers in a Face and an Eye, so no two people need look alike.
"""
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'monsters'))
from creature import *


def cut(a, b, k):
    """a with b taken out of it, the edge rounded by k."""
    return -melt(-a, b, k)
def cel(name, shapes, lo, hi, cell, faces, bone, even=None, ink=1, clear=False, **k):
    """A part painted like animation. even(p, n): normals to light it by instead of its own (a face takes no lumpy
    shadows). ink: how thick its outline is, against the rest (0: none; or one for each point). clear: no shadows of its own in the gaps."""
    q = forge(name, shapes, lo, hi, cell, faces, bone, wear='cel', **k); q.even = even; q.ink = ink; q.clear = clear; return q
def bake(parts, bones, height, faces):
    """python3 tools/brawlers/<name>.py out.glb [picture size] [part,part...]"""
    out = sys.argv[1]; size = int(sys.argv[2]) if len(sys.argv) > 2 else 2048; P = parts(); total = sum(p.faces for p in P if not p.mesh)
    if len(sys.argv) > 3: P = [p for p in P if any(p.name.startswith(k) for k in sys.argv[3].split(','))]
    for p in P: p.faces = p.faces if p.mesh else int(p.faces * (faces * .6 if FAST else faces) / total); p.cell *= 1.2 if FAST else 1
    fitted(P); meshes, pics = build(P, size); by = {p.name: p for p in P}
    for n, (v, nn, u, f) in meshes.items():
        if by[n].even: meshes[n] = (v, by[n].even(v, nn), u, f)
    flat = np.full((16, 16, 3), 127, np.uint8); flat[:, :, 2] = 255; pics = dict(base=pics['base'], relief=flat, glow=pics['glow']); write_monster(out, P, meshes, pics, bones, height, ink=.00195, inkcol=(.010, .006, .012), quality=93)


class Face:
    """The measures of a head (in head space)."""
    wide, cheek, jaw, jaw_y, chin, chin_r, nose, nose_out, ear = .74, .625, .40, -.36, -.84, .080, -.36, .745, .19
    def __init__(s, **k):
        for a, b in k.items(): setattr(s, a, b)
    def skin(s, q):
        m = fold(q); d = ellipsoid(m, (0, .22, -.10), (s.wide, .76, .82)); d = melt(d, ellipsoid(m, (0, -.16, .10), (s.cheek, .60, .575)), .14)
        d = melt(d, limb(m, [(s.jaw + .03, s.jaw_y + .10, .04), (s.jaw - .04, s.jaw_y - .10, .16), (.17, s.chin + .13, .36), (0, s.chin, .43)], (.15, .15, .12, s.chin_r))[0], .15); d = melt(d, limb(m, [(0, -.46, .44), (0, -.64, .425), (0, s.chin + .01, .425)], (.13, .11, s.chin_r), 5)[0], .12)
        n = limb(m, [(0, s.nose + .20, .620), (0, s.nose + .04, s.nose_out - .050), (0, s.nose, s.nose_out - .040)], (.018, .024, .030), 5)[0]; return melt(d, n, .045)
    def ears(s, q):
        m = fold(q); u = m - np.array([s.cheek + .045, -.20, -.10]); a = .42; x, z = u[:, 0] * np.cos(a) - u[:, 2] * np.sin(a), u[:, 0] * np.sin(a) + u[:, 2] * np.cos(a); y = u[:, 1]; z = z + .25 * y
        o = (np.hypot(z / .105, np.where(y > 0, y / s.ear, y / (s.ear * 1.05))) - 1) * .10 + .10 * np.clip(-y, 0, 1) * (z < 0); plate = np.maximum(np.abs(x - .02) - .028, o); return cut(plate, ellipsoid(np.c_[x, y, z], (.07, .01, .005), (.05, s.ear * .66, .062)), .012)


class Eye:
    """A drawn eye, seen from the front: u outwards from its middle, v up. The lash line, the white, the iris, its lights."""
    at = (.305, -.155); cols = ((120, 40, 14), (232, 120, 24), (255, 214, 96)); white = (250, 246, 242); lash = (30, 20, 26)
    top = [(-.175, -.035), (-.130, .070), (-.030, .122), (.085, .112), (.165, .045)]      # under edge of the upper lash, inner to outer corner
    low = [(-.175, -.035), (-.120, -.112), (.000, -.146), (.105, -.120), (.165, .045)]     # the lower edge of the eye
    lash_w = (.016, .040, .052, .050, .034); wing = (.235, .088); iris = (.005, -.006, .102, .132); gaze = 0.
    def __init__(s, **k):
        for a, b in k.items(): setattr(s, a, b)
        T, L = curve(s.top, 7), curve(s.low, 7); W = thick(len(T), *s.lash_w); N = unit(np.c_[-np.gradient(T[:, 1]), np.gradient(T[:, 0])]); up = T + N * W[:, None]; s.hole = np.vstack([T, L[::-1][1:-1]]); s.line = np.vstack([T, [s.wing], up[::-1]]); s.T, s.L = T, L
    def outline(s, u, v):
        """The whole drawing's edge: inside is below zero."""
        seg = chain(np.c_[u, v, 0 * u], np.c_[s.L[7:-3], np.zeros(len(s.L) - 10)], np.interp(np.linspace(0, 1, len(s.L) - 10), [0, .35, .8, 1], [.003, .006, .013, .010]))[0]; return np.minimum.reduce([poly(u, v, s.hole), poly(u, v, s.line), seg])
    def colour(s, u, v, side):
        inn = poly(u, v, s.hole); cx, cy, rx, ry = s.iris; x = (u - cx - s.gaze * side); y = v - cy; a = np.hypot(x / rx, y / ry); t = np.clip(.5 + y / ry * .5, 0, 1); dark, mid, pale = [np.asarray(c, float) for c in s.cols]
        C = np.tile(np.asarray(s.white, float), (len(u), 1)); topd = np.interp(u, s.T[:, 0], s.T[:, 1]) - v; C = lerp(C, (196, 184, 204), 1 - step(.026, .032, topd))                               # the lash's shadow on the white
        I = lerp(lerp(pale, mid, step(.20, .44, t)), dark, step(.50, .80, t)); ray = np.abs(np.sin(np.arctan2(y, x) * 9)); I = lerp(I, pale, (1 - step(.58, .70, np.hypot(x / rx / .74, (y / ry + .46) / .46))) * .75)   # bright below, like light through amber
        I = lerp(I, dark * .55, step(.84, .91, a)); I = lerp(I, (26, 12, 16), 1 - step(.96, 1.06, np.hypot(x / (rx * .40), y / (ry * .46)))); C = lerp(C, I, 1 - step(.985, 1.03, a)); g = np.zeros((len(u), 3))
        for hx, hy, hr, hk in ((-.34 * side, .42, .27, 1.3), (.36 * side, -.40, .13, 1.)): h = 1 - step(.9, 1.05, np.hypot((x / rx - hx), (y / ry - hy) / hk) / hr); C = lerp(C, (255, 255, 255), h); g += h[:, None] * 60.
        k = step(-.001, .002, inn) ; C = lerp(C, s.lash, k); return C, g * (1 - k)[:, None] + C * .12 * (1 - k)[:, None]


class Hair:
    """Locks of hair as animation draws them: broad, a little flat, pointed, each along its own line."""
    def __init__(s, lines, ups, wide, deep=.42, n=9, prof=(.62, .95, 1., .80, .46, .04)):
        """lines: points each lock runs through; ups: which way its flat face looks (one for the whole lock, or one a point); wide: half its breadth."""
        C, S, H, O, W, T = [], [], [], [], [], []
        for i, (l, u, w) in enumerate(zip(lines, ups, wide)):
            c = curve(l, n); t = np.linspace(0, 1, len(c)); d = unit(np.gradient(c, axis=0)); u = np.asarray(u, float); u = np.tile(u, (len(c), 1)) if u.ndim == 1 else np.stack([np.interp(t, np.linspace(0, 1, len(u)), u[:, k]) for k in range(3)], 1); u = unit(u - (u * d).sum(1, keepdims=True) * d)
            C.append(c); O.append(u); S.append(np.cross(d, u)); H.append(w * thick(len(c), *prof)); W.append(np.full(len(c), i)); T.append(t)
        s.C, s.S, s.O, s.H, s.W, s.T = map(np.concatenate, (C, S, O, H, W, T)); s.deep = deep; s.n = len(lines); s.last = np.r_[s.W[1:] != s.W[:-1], True]; s.tree = cKDTree(s.C)
    def at(s, p, k=8):
        """Distance, how far along (0..1), how far across (-1..1), which lock, and how high on its back (-1..1)."""
        _, j = s.tree.query(p, k=k); best = np.full(len(p), 9.); al, ac, hi = np.zeros((3, len(p))); who = np.zeros(len(p), int)
        for c in range(k):
            a = j[:, c]; a = np.where(s.last[a], a - 1, a); A, E = s.C[a], s.C[a + 1] - s.C[a]; t = np.clip(((p - A) * E).sum(1) / np.maximum((E * E).sum(1), 1e-12), 0, 1); q = p - A - t[:, None] * E; h = s.H[a] * (1 - t) + s.H[a + 1] * t; S = s.S[a] * (1 - t[:, None]) + s.S[a + 1] * t[:, None]; O = s.O[a] * (1 - t[:, None]) + s.O[a + 1] * t[:, None]; v, w = (q * S).sum(1), (q * O).sum(1); z2 = np.maximum((q * q).sum(1) - v * v - w * w, 0)
            th = np.maximum(h * s.deep, .0012); w2 = w + .30 * h * (v / np.maximum(h, 1e-5))**2 * 0; m = np.sqrt((v / np.maximum(h, 1e-4))**2 + (w2 / th)**2); d = np.where(m > 1e-6, (m - 1) * np.sqrt(v * v + w2 * w2 + 1e-12) / np.maximum(m, 1e-6), -th); d = np.maximum(d, -th); d = np.sqrt(np.maximum(d, 0)**2 + z2) + np.minimum(d, 0); f = d < best
            best = np.where(f, d, best); al = np.where(f, s.T[a] * (1 - t) + s.T[a + 1] * t, al); ac = np.where(f, v / np.maximum(h, 1e-4), ac); hi = np.where(f, w / th, hi); who = np.where(f, s.W[a], who)
        return best, al, ac, who, hi
    def mesh(s, place, step_=3, round_=10):
        """The locks as skins drawn along their lines, so their points stay sharp. place(q): from head space to the model's."""
        V, F, o = [], [], 0; a = np.arange(round_) / round_ * 2 * np.pi; ca, sa = np.cos(a), np.sin(a) * np.abs(np.sin(a))**.25
        for i in range(s.n):
            k = np.flatnonzero(s.W == i); k = np.r_[k[:-1:step_], k[-1]]; h = s.H[k][:, None, None]; th = np.maximum(h * s.deep, .0012); R = s.C[k][:, None] + s.S[k][:, None] * h * ca[None, :, None] + s.O[k][:, None] * th * sa[None, :, None]; m = len(k); R = R[:-1].reshape(-1, 3); v = np.vstack([R, s.C[k[0]], s.C[k[-1]]]); r = np.arange(round_); n = (r + 1) % round_; f = []
            for j in range(m - 2): b = j * round_; f += [np.c_[b + r, b + n, b + round_ + n], np.c_[b + r, b + round_ + n, b + round_ + r]]
            b = (m - 2) * round_; f += [np.c_[n, r, np.full(round_, len(R))], np.c_[b + r, b + n, np.full(round_, len(R) + 1)]]; f = np.vstack(f); q = place(v); e = q[f]
            if np.einsum('ij,ij->', e[:, 0] - q.mean(0), np.cross(e[:, 1] - e[:, 0], e[:, 2] - e[:, 0])) < 0: f = f[:, ::-1]
            V.append(q); F.append(f + o); o += len(v)
        return np.vstack(V), np.vstack(F)
