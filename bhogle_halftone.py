"""Newsprint treatment for the Bhogle photos: greyscale, strong contrast, 45-degree halftone dots, warm paper tint -> data/licensed/cut/bhogle_<name>_ht.jpg"""
import numpy as np
from PIL import Image, ImageOps
def ht(src, dst, cell=6, mix=.58):
    im = Image.open(src).convert("L"); im = ImageOps.autocontrast(im, cutoff=1)
    a = np.asarray(im, np.float32) / 255.0; a = np.clip((a - .5) * 1.35 + .5, 0, 1)
    h, w = a.shape; yy, xx = np.mgrid[0:h, 0:w].astype(np.float32); th = np.deg2rad(45)
    u = (xx * np.cos(th) + yy * np.sin(th)) / cell; v = (-xx * np.sin(th) + yy * np.cos(th)) / cell
    d = np.hypot(u - np.round(u), v - np.round(v)); r = np.sqrt(1 - a) * .72      # dark areas -> bigger dots
    dots = np.where(d < r, 0.0, 1.0).astype(np.float32)
    g = mix * dots + (1 - mix) * a
    paper = np.array([238, 230, 210], np.float32); ink = np.array([34, 28, 22], np.float32)
    out = ink + (paper - ink) * g[..., None]
    Image.fromarray(np.clip(out, 0, 255).astype(np.uint8)).save(dst, quality=90)
if __name__ == "__main__":
    for n in ("studio", "autograph", "pressbox", "radio"):
        ht(f"data/licensed/in/bhogle_{n}.jpg", f"data/licensed/cut/bhogle_{n}_ht.jpg", cell=6 if n != "radio" else 4)
