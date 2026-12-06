"""Collect candidate action photos per player from Wikimedia Commons (owner rights confirmed 5 Dec 2026): up to 6 per player, saved in data/licensed/in/cands/<slug>/<n>.jpg
(700px wide), source + licence in data/licensed/sources.json. Then `python3 fetch_action.py --sheet <slug>...` or --sheets builds contact sheets in /tmp/ccw/sheets.
python3 fetch_action.py "Nitish Rana" ...   |   python3 fetch_action.py --file /tmp/ccw/targets.json"""
import sys, os, json, re, time, requests
R = os.path.dirname(os.path.abspath(__file__)); D = f"{R}/data/licensed/in/cands"; SRC = f"{R}/data/licensed/sources.json"; os.makedirs(D, exist_ok=True)
UA = {"User-Agent": "thethirdman-bot/1.0 (cricket video channel)"}; src = json.load(open(SRC)) if os.path.exists(SRC) else {}
def get(url, **kw):
    for i in range(8):
        r = requests.get(url, headers=UA, timeout=90, **kw)
        if r.status_code != 429: return r
        time.sleep(min(60, int(r.headers.get("Retry-After", 5 + 6 * i))))
    return r
def slug(n): return re.sub(r"[^a-z0-9]+", "_", n.lower()).strip("_")
def cands(name):
    last = re.sub(r"[^a-z]", "", name.split()[-1].lower()); time.sleep(1.2)
    q = get("https://commons.wikimedia.org/w/api.php", params=dict(action="query", format="json", generator="search", gsrsearch=name, gsrnamespace=6, gsrlimit=20, prop="imageinfo", iiprop="url|size|extmetadata", iiurlwidth=700)).json()
    out = []
    for pg in (q.get("query", {}).get("pages", {}) or {}).values():
        ii = pg["imageinfo"][0]; t = pg["title"]
        if not re.search(r"\.jpe?g$", t, re.I) or ii["width"] < 700 or last not in re.sub(r"[^a-z]", "", t.lower()): continue
        lic = (ii.get("extmetadata", {}).get("LicenseShortName", {}) or {}).get("value", ""); out.append((ii["width"] * ii["height"], ii.get("thumburl") or ii["url"], t, ii["descriptionurl"], lic))
    return sorted(out, reverse=True)[:6]
def run(names):
    for n in names:
        s = slug(n); od = f"{D}/{s}"
        if os.path.isdir(od) and os.listdir(od): print("have", n); continue
        try: cs = cands(n)
        except Exception as e: print("ERR", n, e); continue
        if not cs: print("NONE", n); continue
        os.makedirs(od, exist_ok=True)
        for i, (_, u, t, page, lic) in enumerate(cs):
            time.sleep(1.0); r = get(u)
            if r.status_code == 200: open(f"{od}/{i}.jpg", "wb").write(r.content); src[f"cands/{s}/{i}.jpg"] = {"player": n, "url": page, "image": t, "licence": lic}
        print("OK", n, len(cs), flush=True); json.dump(src, open(SRC, "w"), indent=1, ensure_ascii=False)
if __name__ == "__main__":
    a = sys.argv[1:]
    if a and a[0] == "--file": run(json.load(open(a[1])))
    else: run(a)
