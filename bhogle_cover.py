"""IG cover for the Bhogle reel in the channel's usual 'avatar' cover theme (navy base, series pill, hook, number sticker, logo; grid-safe band), with the owner-cleared cut-out in place of the illustrated player (same method as rohit_cover.py).   python3 bhogle_cover.py"""
import numpy as np, skia
from PIL import Image
import covers as C, engine as E, gfx
from covers import _navy, _pill, _hook, paint, text
W, H = 1080, 1920; SLUG = "bhogle_never_played"
spec = {"slug": SLUG, "thumb": {"lines": [{"t": "NEVER PLAYED"}, {"t": "FOR INDIA", "c": "gold"}], "hero": "40+", "sub": "HARSHA BHOGLE"}}
C.PILL_OVERRIDE[SLUG] = {"pill": "THE VOICE"} if isinstance(next(iter(C.PILL_OVERRIDE.values()), ""), dict) else "THE VOICE"
th, inf, sid, acc, arr, sf, c = C._base(spec, W, H)
_navy(c, W, H, acc, 1160); _pill(c, W, inf, sid, acc); y_ = _hook(c, W, th, acc, 460, 175)
text(c, th["sub"], W / 2, y_ + 60, 52, "bebas", (255, 255, 255), 0.9, "c", track=6); sf.flushAndSubmit()
im = Image.fromarray(arr[:, :, :3]).convert("RGBA")
p = Image.open("data/licensed/cut/bhogle_studio.png").convert("RGBA"); p = p.crop(p.getbbox()); hh = 760; k = hh / p.height; p = p.resize((int(p.width * k), hh), Image.LANCZOS)
al = np.asarray(p.split()[3]).astype(float); al *= np.clip((hh - np.arange(hh)) / 120, 0, 1)[:, None]; p.putalpha(Image.fromarray(al.astype("uint8")))
im.alpha_composite(p, ((W - p.width) // 2 - 70, 860))
arr2 = np.zeros((H, W, 4), np.uint8); sf2 = skia.Surface(arr2); c2 = sf2.getCanvas()
cx, cy, r = 850, 1250, 150; c2.drawCircle(cx, cy, r + 14, paint((0, 0, 0), .35, blur=24)); c2.drawCircle(cx, cy, r, paint(acc, 1)); c2.drawCircle(cx, cy, r - 14, paint(acc, 1, stroke=5))
z = E.fit("40+", 2 * r - 60, 250, "bebas"); text(c2, "40+", cx, cy + z * .34, z, "bebas", C.NAVY, 1, "c"); gfx.logo_lockup(c2, W / 2, 1592, 72, 1, "c"); sf2.flushAndSubmit()
im.alpha_composite(Image.fromarray(arr2)); out = im.convert("RGB")
D = f"deliver/{SLUG}/Channel_Ep04_Harsha_Bhogle_The_Man_Who_Never_Played_for_India_Short_9x16"
out.save(D + "_IG_cover.jpg", quality=93); out.save(D + "_cover.jpg", quality=93)
out.resize((360, 640)).save("/tmp/claude-0/-home-user-thethirdman/0e6d8023-8d7b-5fe3-9abc-6751d93064e2/scratchpad/gg/cov3.png"); print("ok")
