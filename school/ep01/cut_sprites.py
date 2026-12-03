"""Cuts the character sheets (flat grey background) into transparent PNG sprites.
Usage: python3 cut_sprites.py <uploads_dir>"""
import sys, os
import numpy as np
from PIL import Image, ImageFilter
from scipy import ndimage as nd

U = sys.argv[1]
OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'sprites')
SHEETS = {  # file: (prefix, names left->right)
    'a28767c9-image.jpg': ['bully_leader', 'bully_queen', 'bully_sidekick', 'bully_enforcer'],
    '45fb2b66-image.jpg': ['mia_annoyed', 'mia_happy', 'mia_nervous', 'mia_shocked'],
    '659a5d82-image.jpg': ['jun_annoyed', 'jun_happy', 'jun_nervous', 'jun_shocked'],
    'd6fb80d7-image.jpg': ['bea_annoyed', 'bea_happy', 'bea_nervous', 'bea_shocked'],
    'a57fddd1-image.jpg': ['kyle_annoyed', 'kyle_happy', 'kyle_nervous', 'kyle_shocked'],
}
for f, names in SHEETS.items():
    im = np.asarray(Image.open(os.path.join(U, f)).convert('RGB')).astype(int)
    H, W, _ = im.shape
    bg = np.median(im[5:40, 5:40].reshape(-1, 3), 0)
    sat = im.max(2) - im.min(2); lum = im.mean(2)
    # background + floor shadows: neutral greys
    cand = (sat < 24) & (lum > 95) & (lum < 236)
    lab, n = nd.label(cand)
    edge = set(np.unique(np.concatenate([lab[0], lab[-1], lab[:, 0], lab[:, -1]]))) - {0}
    bgm = np.isin(lab, list(edge))
    # enclosed holes of the exact sheet grey
    hole = (np.abs(im - bg).max(2) < 9) & ~bgm
    hl, hn = nd.label(hole); sizes = nd.sum(hole, hl, range(1, hn + 1))
    bgm |= np.isin(hl, [i + 1 for i, s in enumerate(sizes) if s > 600])
    fg = ~bgm
    fg[: int(H * .075)] = False          # title
    fg[int(H * .925):] = False           # labels
    fg = nd.binary_opening(fg, iterations=2)
    lab, n = nd.label(fg)
    sizes = nd.sum(fg, lab, range(1, n + 1))
    big = sorted([i + 1 for i, s in enumerate(sizes) if s > 30000], key=lambda i: nd.center_of_mass(lab == i)[1])
    # merge any medium pieces into the nearest big one (by x)
    cx = {i: nd.center_of_mass(lab == i)[1] for i in big}
    assign = np.zeros_like(lab)
    for i, s in enumerate(sizes):
        if s < 1500: continue
        ys_ = np.where(lab == i + 1)[0]
        if ys_.max() < H * .12 and (i + 1) not in big: continue   # pieces of the title
        c = nd.center_of_mass(lab == i + 1)[1]
        j = min(big, key=lambda b: abs(cx[b] - c)); assign[lab == i + 1] = j
    print(f, 'figures', len(big))
    for name, b in zip(names, big):
        m = assign == b
        ys, xs = np.where(m); y0, y1, x0, x1 = ys.min(), ys.max(), xs.min(), xs.max()
        a = Image.fromarray((m[y0:y1 + 1, x0:x1 + 1] * 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(.8))
        rgb = Image.fromarray(im[y0:y1 + 1, x0:x1 + 1].astype(np.uint8))
        rgb.putalpha(a)
        rgb.save(os.path.join(OUT, name + '.png'))
        print(' ', name, rgb.size, 'foot y', y1)
