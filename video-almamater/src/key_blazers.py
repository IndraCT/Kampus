"""Cut the front blazer out of each faculty mockup (gray background -> transparent)."""
import sys
from collections import deque
from PIL import Image, ImageFilter
import numpy as np

def key(path, out, box):
    im = Image.open(path).convert("RGB").crop(box)
    a = np.asarray(im).astype(int)
    h, w, _ = a.shape
    bg = np.array([207, 207, 207])
    near = (np.abs(a - bg).sum(axis=2) < 40)
    mask = np.zeros((h, w), bool)
    q = deque()
    for x in range(w):
        for y in (0, h - 1):
            if near[y, x]: q.append((y, x))
    for y in range(h):
        for x in (0, w - 1):
            if near[y, x]: q.append((y, x))
    while q:
        y, x = q.popleft()
        if mask[y, x] or not near[y, x]: continue
        mask[y, x] = True
        if y > 0: q.append((y - 1, x))
        if y < h - 1: q.append((y + 1, x))
        if x > 0: q.append((y, x - 1))
        if x < w - 1: q.append((y, x + 1))
    # keep only the blazer: grow from a seed inside the jacket body
    fg = ~mask
    keep = np.zeros((h, w), bool)
    q = deque([(340, 300)])
    while q:
        y, x = q.popleft()
        if keep[y, x] or not fg[y, x]: continue
        keep[y, x] = True
        if y > 0: q.append((y - 1, x))
        if y < h - 1: q.append((y + 1, x))
        if x > 0: q.append((y, x - 1))
        if x < w - 1: q.append((y, x + 1))
    alpha = Image.fromarray((keep * 255).astype("uint8")).filter(ImageFilter.GaussianBlur(0.8))
    rgba = im.convert("RGBA"); rgba.putalpha(alpha)
    bb = alpha.point(lambda v: 255 if v > 20 else 0).getbbox()
    rgba.crop(bb).save(out)
    print(out, rgba.crop(bb).size)

for fac in ["fvok", "fik", "feb"]:
    key(f"assets/mockup-{fac}.jpg", f"assets/blazer-{fac}.png", (20, 60, 650, 660))
