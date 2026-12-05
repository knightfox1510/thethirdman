"""Fetch player photos (owner rights confirmed 5 Dec 2026): Wikipedia lead image, else Wikimedia Commons search. Saves to data/licensed/in/<slug>_<src>.<ext>, records data/licensed/sources.json.
python3 fetch_photos.py "Avesh Khan" "Umesh Yadav" ..."""
import sys, os, json, re, urllib.parse, requests
R = os.path.dirname(os.path.abspath(__file__)); IN = f"{R}/data/licensed/in"; SRC = f"{R}/data/licensed/sources.json"
UA = {"User-Agent": "thethirdman-bot/1.0 (cricket video channel)"}
src = json.load(open(SRC)) if os.path.exists(SRC) else {}
import time
def _get(url, **kw):
    for i in range(8):
        r = requests.get(url, headers=UA, timeout=90, **kw)
        if r.status_code != 429: return r
        time.sleep(min(60, int(r.headers.get("Retry-After", 5 + 6 * i))))
    return r
def api(**p):
    p.update(format="json"); time.sleep(1.2); return _get("https://en.wikipedia.org/w/api.php", params=p).json()
def commons(**p):
    p.update(format="json"); time.sleep(1.2); return _get("https://commons.wikimedia.org/w/api.php", params=p).json()
def slug(n): return re.sub(r"[^a-z0-9]+", "_", n.lower()).strip("_")
def find(name):
    r = api(action="query", list="search", srsearch=f"{name} cricketer", srlimit=3)["query"]["search"]
    for h in r:
        t = h["title"]; q = api(action="query", prop="pageimages", piprop="original", titles=t, redirects=1)["query"]["pages"]
        for pg in q.values():
            if "original" in pg and re.search(r"\.(jpe?g|png)$", pg["original"]["source"], re.I): return pg["original"]["source"], "wikipedia:" + pg["title"]
    q = commons(action="query", generator="search", gsrsearch=f"{name} cricketer", gsrnamespace=6, gsrlimit=8, prop="imageinfo", iiprop="url|size")
    best = None
    for pg in (q.get("query", {}).get("pages", {}) or {}).values():
        ii = pg["imageinfo"][0]; t = pg["title"]
        if re.search(r"\.(jpe?g|png)$", t, re.I) and ii["width"] >= 600 and name.split()[-1].lower() in t.lower():
            if not best or ii["width"] * ii["height"] > best[2]: best = (ii["url"], "commons:" + t, ii["width"] * ii["height"])
    return (best[0], best[1]) if best else (None, None)
for name in sys.argv[1:]:
    url, why = find(name)
    if not url: print("MISSING", name); continue
    ext = url.split("?")[0].rsplit(".", 1)[-1].lower(); fn = f"{slug(name)}_web.{ext}"; time.sleep(1.5); r = _get(url)
    if r.status_code != 200: print("FAIL", name, r.status_code); continue
    open(f"{IN}/{fn}", "wb").write(r.content); src[fn] = {"player": name, "url": url, "from": why}; print("OK", name, fn, len(r.content) // 1024, "KB", why)
json.dump(src, open(SRC, "w"), indent=1, ensure_ascii=False)
