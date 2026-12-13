"""Gather candidate player photos in NATIONAL-team kit (owner, 13 Dec 2026): Wikimedia Commons (player category, else search), scored for national-kit clues
(categories / descriptions naming the national team, ODI/T20I/Test, World Cup, Asia Cup, Champions Trophy) and against franchise-kit clues (IPL, franchises).
Saves up to N candidates per player to data/licensed/in/national/<country>/<slug>_<k>.jpg (1000px) and records licence/author/source page in data/licensed/national_index.json.
    python3 fetch_national.py India players_india.txt     # one player name per line
The ICC and BCCI sites block automated requests (403 / security checkpoint), so they are not used; the owner can hand over pictures from there in chat."""
import sys, os, re, json, time, html, requests
R = os.path.dirname(os.path.abspath(__file__)); BASE = f"{R}/data/licensed/in/national"; IDX = f"{R}/data/licensed/national_index.json"
UA = {"User-Agent": "thethirdman-bot/1.0 (cricket video channel; contact via channel)"}
NAT = {"India": ["india national cricket team", "india at the", "team india", "indian cricket team", "india vs", "india v "], "Sri Lanka": ["sri lanka national cricket team", "sri lanka at the", "sri lanka vs", "sri lanka v ", "sri lankan cricket team"]}
FORMAT = ["odi", "t20i", "test", "world cup", "asia cup", "champions trophy", "twenty20", "one day international", "icc"]
FRAN = ["indian premier league", "ipl", "mumbai indians", "chennai super kings", "royal challengers", "kolkata knight", "delhi capitals", "punjab kings", "rajasthan royals", "sunrisers", "gujarat titans", "lucknow super", "deccan chargers", "pune warriors", "rising pune", "kings xi", "gujarat lions"]
def slug(n): return re.sub(r"[^a-z0-9]+", "_", n.lower()).strip("_")
def get(url, **kw):
    for i in range(8):
        try: r = requests.get(url, headers=UA, timeout=90, **kw)
        except Exception: time.sleep(5); continue
        if r.status_code != 429: return r
        time.sleep(min(60, int(r.headers.get("Retry-After", 5 + 6 * i))))
    return r
def commons(**p):
    p.update(format="json"); time.sleep(2.5); return get("https://commons.wikimedia.org/w/api.php", params=p).json()
PROPS = dict(prop="imageinfo", iiprop="url|size|extmetadata", iiurlwidth=1000)
def cands(name):
    out = {}
    q = commons(action="query", generator="categorymembers", gcmtitle=f"Category:{name}", gcmtype="file", gcmlimit=60, **PROPS)
    for pg in (q.get("query", {}).get("pages", {}) or {}).values(): out[pg["title"]] = pg
    if len(out) < 6:
        q = commons(action="query", generator="search", gsrsearch=f'"{name}" cricket', gsrnamespace=6, gsrlimit=30, **PROPS)
        for pg in (q.get("query", {}).get("pages", {}) or {}).values(): out.setdefault(pg["title"], pg)
    return list(out.values())
def txt(pg):
    m = pg["imageinfo"][0].get("extmetadata", {}); g = lambda k: html.unescape(re.sub(r"<[^>]+>", " ", (m.get(k) or {}).get("value", "")))
    return pg["title"] + " " + g("ImageDescription") + " " + g("Categories").replace("|", " ")
def score(pg, name, country):
    ii = pg["imageinfo"][0]; t = txt(pg).lower(); last = name.split()[-1].lower()
    if not re.search(r"\.(jpe?g|png)$", pg["title"], re.I) or ii["width"] < 500 or last not in t: return None
    s = 0
    s += 3 * any(k in t for k in NAT.get(country, [country.lower() + " national", country.lower() + " at the"]))
    s += 1 * any(k in t for k in FORMAT)
    s -= 3 * any(k in t for k in FRAN)
    s += 1 if ii["height"] >= ii["width"] * 0.9 else 0
    s += 1 if ii["width"] >= 1200 else 0
    return s
def main():
    country, lst = sys.argv[1], sys.argv[2]; N = int(sys.argv[3]) if len(sys.argv) > 3 else 4
    names = [l.strip() for l in open(lst) if l.strip()]; idx = json.load(open(IDX)) if os.path.exists(IDX) else {}
    os.makedirs(f"{BASE}/{country.replace(' ', '_')}", exist_ok=True)
    for n in names:
        if n in idx and idx[n].get("country") == country: continue
        try: cs = cands(n)
        except Exception as e: print("ERR", n, e); continue
        sc = sorted(((score(p, n, country), p) for p in cs if score(p, n, country) is not None), key=lambda x: -x[0])[:N]
        rec = []
        for k, (s, pg) in enumerate(sc):
            ii = pg["imageinfo"][0]; u = ii.get("thumburl") or ii["url"]; fn = f"{BASE}/{country.replace(' ', '_')}/{slug(n)}_{k}.jpg"
            time.sleep(2.0); r = get(u)
            if r.status_code != 200: continue
            open(fn, "wb").write(r.content); m = ii.get("extmetadata", {}); g = lambda key: html.unescape(re.sub(r"<[^>]+>", "", (m.get(key) or {}).get("value", "")))
            rec.append({"file": fn.replace(R + "/", ""), "score": s, "page": ii.get("descriptionurl"), "title": pg["title"], "license": g("LicenseShortName"), "author": g("Artist")[:120], "w": ii["width"], "h": ii["height"]})
        idx[n] = {"country": country, "cands": rec}; json.dump(idx, open(IDX, "w"), indent=1, ensure_ascii=False)
        print(n, len(rec), [r["score"] for r in rec], flush=True)
if __name__ == "__main__": main()
