"""Contact sheets of national-kit photo candidates per country: python3 natsheet.py "Sri Lanka" -> out/national_<country>_<n>.jpg (rows of players, up to 4 candidates, name + score + licence)."""
import sys, json
from PIL import Image, ImageDraw
c = sys.argv[1]; idx = json.load(open("data/licensed/national_index.json")); P = [(n, v["cands"]) for n, v in idx.items() if v["country"] == c]
have = [(n, cs) for n, cs in P if cs]; none = [n for n, cs in P if not cs]
TW, TH = 220, 260; per = 8; pages = [have[i:i + per] for i in range(0, len(have), per)]
for pi, pg in enumerate(pages):
    im = Image.new("RGB", (1000, 40 + len(pg) * (TH + 6)), (24, 26, 32)); d = ImageDraw.Draw(im)
    for r, (n, cs) in enumerate(pg):
        y = 40 + r * (TH + 6); d.text((8, y + 8), n, fill=(255, 255, 255))
        for k, cd in enumerate(sorted(cs, key=lambda x: -x["score"])[:4]):
            try: t = Image.open(cd["file"]).convert("RGB"); t.thumbnail((TW, TH - 28))
            except Exception: continue
            x = 130 + k * (TW + 6); im.paste(t, (x, y)); d.text((x, y + TH - 24), f"s{cd['score']} {cd['license'][:22]}", fill=(200, 200, 120))
    d.text((8, 12), f"{c}: {len(have)} players with candidates, page {pi + 1}/{len(pages)}", fill=(255, 220, 120)); im.save(f"out/national_{c.replace(' ', '_')}_{pi + 1}.jpg", quality=82)
open(f"out/national_{c.replace(' ', '_')}_missing.txt", "w").write("\n".join(none)); print(len(have), "with candidates;", len(none), "none:", ", ".join(none))
