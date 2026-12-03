"""Storyboard for specs/<slug>.json (usage: python3 storyboard_reel.py ipl_hope_2027 "Shai Hope") in the FINAL format: every frame is the real engine scene (1080x1920) at its end state; timings are estimated from word counts (no narration generated).
python3 storyboard_big_bids.py  ->  docs/storyboards/{SL}_storyboard.html (self-contained)"""
import json, os, sys, io, base64, copy, re
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np, skia
import engine as E
from PIL import Image
R = os.path.dirname(os.path.abspath(__file__)); SL, TTL = sys.argv[1], sys.argv[2]; spec = json.load(open(f"{R}/specs/{SL}.json")); slug = SL + "_sb"; spec["slug"] = slug
base = f"{R}/out/{slug}/short"; os.makedirs(f"{base}/vo", exist_ok=True)
meta = []
for sc in spec["short"]:
    t = 0.0; ws = []
    for w in sc["vo"].split():
        d = .19 + .05 * min(len(w), 9) * .6; ws.append({"w": w, "s": round(t, 3), "e": round(t + d, 3)}); t += d + (.28 if w[-1] in ".?!:;" else .1 if w[-1] == "," else .02)
    meta.append({"hash": "sb", "dur": round(t, 3), "words": ws})
json.dump(meta, open(f"{base}/vo/meta.json", "w"))
E.apply_theme(E.theme_for(spec, "short")); spec["_intro"] = E.pick_intro(spec); g = E.setup("short"); scenes = spec["short"]
m, lead, durs, starts, total = E.plan(spec, "short", base)
cards = []
for i, sc in enumerate(scenes):
    arr = np.zeros((g.H, g.W, 4), np.uint8); sf = skia.Surface(arr); c = sf.getCanvas(); lt = durs[i] * (.92 if i < len(scenes) - 1 else .6)
    grps = E.cap_groups(m[i]["words"], E.CAPW.get(spec.get("captions"), 16))
    E.draw(c, g, spec, scenes, i, lt, durs[i], starts[i] + lt, total, 0, lead[i], grps, m[i]["words"]); sf.flushAndSubmit()
    im = Image.fromarray(arr[..., :3].copy()).resize((405, 720)); b = io.BytesIO(); im.save(b, "JPEG", quality=84)
    cards.append((i, starts[i], durs[i], sc, base64.b64encode(b.getvalue()).decode()))
rows = ""
for i, st, du, sc, b64 in cards:
    s = sc["scene"]; sfx = ", ".join(f'{e["kind"]}' for e in s.get("sfx", [])) or "-"
    rows += f'<div class="card"><img src="data:image/jpeg;base64,{b64}"><div class="meta"><div class="n">Beat {i+1} · {int(st//60)}:{int(st%60):02d}–{int((st+du)//60)}:{int((st+du)%60):02d} · {du:.0f}s</div><div class="t">{s.get("type")}</div><p class="vo">{sc["vo"]}</p><div class="s">sfx: {sfx}</div></div></div>'
html = f'''<!doctype html><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>{TTL} storyboard</title>
<style>body{{font:15px/1.45 system-ui,sans-serif;background:#f4f2ea;color:#16181d;margin:0;padding:24px 16px}}h1{{margin:0 0 4px;font-size:24px}}.sub{{color:#666;margin:0 0 20px}}.grid{{display:grid;grid-template-columns:repeat(auto-fill,minmax(420px,1fr));gap:18px}}.card{{display:flex;gap:14px;background:#fff;border:1px solid #ddd;border-radius:12px;padding:12px}}.card img{{width:200px;height:auto;border-radius:8px;border:1px solid #ddd;align-self:flex-start}}.n{{font:600 12px monospace;color:#c8322d}}.t{{font:12px monospace;color:#888;margin-bottom:6px}}.vo{{margin:0 0 8px}}.s{{font:12px monospace;color:#888}}</style>
<h1>IPL 2027 auction: {TTL}</h1><p class="sub">Storyboard in final format: real engine frames (end state of each beat), 1080x1920. Estimated runtime {int(total//60)}:{int(total%60):02d}. Nothing is voiced or rendered yet. Our model, an opinion, not a price.</p><div class="grid">{rows}</div>'''
os.makedirs(f"{R}/docs/storyboards", exist_ok=True); open(f"{R}/docs/storyboards/{SL}_storyboard.html", "w").write(html)
print("beats", len(cards), "est total", round(total, 1), "s")
