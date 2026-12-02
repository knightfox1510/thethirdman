"""Instagram cover for the Bhogle reel, drawn with the reel's own Newsprint scene and chrome (same paper, rules, stamp, halftone photo, brand tag).   python3 bhogle_cover.py"""
import json, os, sys, numpy as np, skia
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import engine as E, gfx
from PIL import Image
spec = json.load(open("specs/bhogle_never_played.json"))
E.apply_theme("retro"); g = E.setup("short")
arr = np.zeros((g.H, g.W, 4), np.uint8); sf = skia.Surface(arr); c = sf.getCanvas()
gfx.background(c, 0)
sc = {"type": "archive", "kicker": "A PROFILE · HARSHA BHOGLE", "img": "data/licensed/cut/bhogle_studio_ht.jpg", "crop": (110, 0, 726, 656), "stamp": "PROFILE",
      "lines": [{"t": "NEVER PLAYED"}, {"t": "FOR INDIA.", "c": "gold"}], "sub": "The voice of Indian cricket."}
E.SCENES["archive"](c, g, 9.0, 12.0, sc)
E.chrome(c, g, spec, 0, 100, False)
sf.flushAndSubmit()
out = "deliver/bhogle_never_played/Channel_Ep04_Harsha_Bhogle_The_Man_Who_Never_Played_for_India_Short_9x16_IG_cover.jpg"
Image.fromarray(arr[..., :3][..., ::-1] if False else arr[..., [2, 1, 0]]).save(out, quality=92) if False else Image.fromarray(arr).convert("RGB").save(out, quality=92)
Image.open(out).resize((360, 640)).save("/tmp/claude-0/-home-user-thethirdman/0e6d8023-8d7b-5fe3-9abc-6751d93064e2/scratchpad/gg/cov2.png")
