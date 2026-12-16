"""Backdrops for the IPL-vs-PSL Short (1080x1920 jpgs in data/licensed/ref/psl_bg): navy base, IPL-blue glow left, PSL-green glow right, faint league marks, optional cut-out hero."""
import numpy as np
from PIL import Image, ImageFilter
W, H = 1080, 1920; L = "data/licensed/"; OUT = L + "ref/psl_bg/"
def glow(cx, cy, r, col, a):
    y, x = np.mgrid[0:H, 0:W]; d = np.sqrt((x - cx) ** 2 + (y - cy) ** 2) / r; m = np.clip(1 - d, 0, 1) ** 1.8 * a
    return m[..., None] * np.array(col, float)
def base(left=(40, 90, 230), right=(20, 190, 110), la=.75, ra=.75):
    img = np.zeros((H, W, 3), float); img += np.array((8, 14, 36), float)
    t = np.linspace(0, 1, H)[:, None, None]; img += t * np.array((6, 10, 28), float) * .0
    img += glow(120, 1000, 1100, left, la * .55) + glow(980, 1100, 1100, right, ra * .55) + glow(540, 380, 900, (70, 90, 180), .25)
    y, x = np.mgrid[0:H, 0:W]
    for k, (x0, col) in enumerate(((180, left), (900, right))):
        d = np.abs((x - x0) - (y - 0) * (.35 if k == 0 else -.35)); img += np.clip(1 - d / 160, 0, 1)[..., None] * np.array(col, float) * .10 * np.clip(1 - y / 1500, 0, 1)[..., None]
    return img
def finish(img, name):
    y = np.linspace(0, 1, H)[:, None, None]; img = img * (1 - .45 * np.clip((y - .75) / .25, 0, 1)); img *= (1 - .25 * np.clip((.12 - y) / .12, 0, 1))
    Image.fromarray(np.clip(img, 0, 255).astype("uint8")).save(OUT + name + ".jpg", quality=93)
def paste(img, path, cx, cy, w, alpha=1.0, fade_bottom=0):
    im = Image.open(path).convert("RGBA"); h = int(im.height * w / im.width); im = im.resize((w, h), Image.LANCZOS)
    a = np.array(im.split()[3], float) / 255 * alpha
    if fade_bottom: a *= np.clip(np.linspace(1, 0, h)[:, None] * (h / fade_bottom), 0, 1)
    x0, y0 = int(cx - w / 2), int(cy - h / 2); rgb = np.array(im.convert("RGB"), float)
    ys, xs = max(0, y0), max(0, x0); ye, xe = min(H, y0 + h), min(W, x0 + w)
    sub = (slice(ys - y0, ye - y0), slice(xs - x0, xe - x0)); aa = a[sub][..., None]
    img[ys:ye, xs:xe] = img[ys:ye, xs:xe] * (1 - aa) + rgb[sub] * aa
def logo_disc(img, path, cx, cy, d, a):
    paste(img, path, cx, cy, d, a)
# hero: Marsh between his two leagues
im = base(); paste(im, L + "logos/LSG_light.png", 190, 760, 330, .22); paste(im, L + "logos/psl/Hyderabad_Kingsmen.png", 900, 700, 360, .28)
paste(im, L + "cut/mitch_marsh_ipl.png", 540, 1290, 900, 1.0, fade_bottom=420); finish(im, "hero")
# plain variants
im = base(); paste(im, L + "logos/psl/Pakistan_Super_League.png", 880, 1560, 440, .13); finish(im, "plain")
im = base(left=(20, 190, 110), right=(40, 90, 230), la=.5, ra=.5); finish(im, "plain2")
# close: both leagues
im = base(); paste(im, L + "logos/psl/Pakistan_Super_League.png", 820, 1100, 520, .22); finish(im, "close")
print("ok")
