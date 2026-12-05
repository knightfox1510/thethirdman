"""Bulk-fetch every official IPL-site headshot (owner: fetch all for reuse, 5 Dec 2026). Reads data/licensed/ipl_players_index.json (sitemap URLs),
writes data/licensed/in/ipl_all/<slug>_ipl.png + sources.json entries. Skips players with no headshot (placeholder). Resumable."""
import os, re, json, html, hashlib, urllib.parse, requests
from concurrent.futures import ThreadPoolExecutor
R = os.path.dirname(os.path.abspath(__file__)); OUT = f"{R}/data/licensed/in/ipl_all"; os.makedirs(OUT, exist_ok=True)
SRC = f"{R}/data/licensed/sources.json"; UA = {"User-Agent": "Mozilla/5.0"}
URLS = json.load(open(f"{R}/data/licensed/ipl_players_index.json")); src = json.load(open(SRC)) if os.path.exists(SRC) else {}
FB = hashlib.md5(requests.get('https://www.iplt20.com/api/team-assets', params={'pathname': 'player/0/0/0.png', 'brand': 'ipl', 'fallback': 'fallback-player-men'}, headers=UA, timeout=60).content).hexdigest()
def one(u):
    sl = u.rsplit("/", 1)[1]; fn = f"{sl.replace('-', '_')}_ipl.png"; fp = f"{OUT}/{fn}"
    if os.path.exists(fp): return u, "have", fn
    for _ in range(3):
        try:
            r = requests.get(u, headers=UA, timeout=60)
            if r.status_code != 200: continue
            path = None
            for m in re.finditer(r"<img[^>]*>", r.text):
                t = html.unescape(m.group(0))
                if "squad-card" in t or "team-assets" not in t: continue
                mm = re.search(r"pathname%3D(player%252F[^%&]*%252F[^%&]*%252F[^%&]*\.png)", t)
                if mm: path = urllib.parse.unquote(urllib.parse.unquote(mm.group(1))); break
            if not path: return u, "none", fn
            g = requests.get("https://www.iplt20.com/api/team-assets", params={"pathname": path, "brand": "ipl"}, headers=UA, timeout=90)
            if g.status_code != 200 or g.content[:4] != b"\x89PNG" or hashlib.md5(g.content).hexdigest() == FB: return u, "none", fn
            open(fp, "wb").write(g.content); return u, "ok", fn
        except Exception as e: err = e
    return u, "fail", fn
res = {}
with ThreadPoolExecutor(6) as ex:
    for i, (u, st, fn) in enumerate(ex.map(one, URLS)):
        res[st] = res.get(st, 0) + 1
        if st == "ok": src["ipl_all/" + fn] = {"player": u.rsplit("/", 1)[1], "url": u, "note": "IPL site headshot (bulk), rights confirmed by owner 5 Dec 2026"}
        if i % 50 == 0: print(i, res, flush=True); json.dump(src, open(SRC, "w"), indent=1, ensure_ascii=False)
json.dump(src, open(SRC, "w"), indent=1, ensure_ascii=False); print("DONE", res)
