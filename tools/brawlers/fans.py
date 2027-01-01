"""fans.cjs's cells laid out into one picture: the first brawler's row at the bottom; what is see-through takes the colour
beside it, so no dark rim creeps in when the picture is shrunk."""
import sys
import numpy as np
from PIL import Image
from scipy.ndimage import distance_transform_edt
d, n, w, out = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4]
W = np.zeros((n * w * 2, 10 * w, 4), np.uint8)
for r in range(n):
    for i in range(10):
        a = np.asarray(Image.open(f'{d}/{r}-{i}.png').convert('RGBa').resize((w, 2 * w), Image.LANCZOS).convert('RGBA')); y = (n - 1 - r) * w * 2; W[y:y + 2 * w, i * w:(i + 1) * w] = a
j = distance_transform_edt(W[..., 3] < 24, return_distances=False, return_indices=True); W[..., :3] = W[..., :3][tuple(j)]
Image.fromarray(W).save(out, quality=82, method=6, exact=True, alpha_quality=90); print(out, W.shape)
