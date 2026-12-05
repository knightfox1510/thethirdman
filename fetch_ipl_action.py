"""Candidate ACTION photos from the IPL site: each player's /news tab lists article photos (match reports etc.) as 4000px+ images on images.ctfassets.net.
python3 fetch_ipl_action.py "Avesh Khan" ...  -> data/licensed/in/cand/<slug>_<n>.jpg (1600px), data/licensed/sources.json; make_sheet.py shows them."""
import sys, os, re, json, html as _h, requests, urllib.parse
R = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, R)
UA = {"User-Agent": "Mozilla/5.0"}; CAND = f"{R}/data/licensed/in/cand"; os.makedirs(CAND, exist_ok=True)
SRC = f"{R}/data/licensed/sources.json"; src = json.load(open(SRC)) if os.path.exists(SRC) else {}
URLS = json.load(open(f"{R}/data/licensed/ipl_players_index.json"))
def slug(n): return re.sub(r"[^a-z0-9]+", "-", n.lower()).strip("-")
def page(name):
    s = slug(name); c = [u for u in URLS if re.fullmatch(s + r"(-\d+)?", u.rsplit("/", 1)[1])]; return c[0] if c else None
N = int(os.environ.get("NCAND", 5))
for name in sys.argv[1:]:
    u = page(name)
    if not u: print("no IPL page:", name); continue
    t = requests.get(u + "/news", headers=UA, timeout=60).text; seen = []
    for m in re.finditer(r"<img[^>]*>", t):
        tag = _h.unescape(m.group(0)); mm = re.search(r"url=(https%3A%2F%2Fimages\.ctfassets\.net[^&\"]+)", tag)
        if not mm: continue
        o = urllib.parse.unquote(mm.group(1))
        if o not in seen and "Logo" not in tag and not re.search(r"alt=\"(IPL Logo|Android|iOS)\"", tag): seen.append(o)
    k = 0
    for o in seen[:N]:
        r = requests.get(o + "?w=1600&q=85", headers=UA, timeout=90)
        if r.status_code != 200: continue
        k += 1; fn = f"{slug(name).replace('-', '_')}_{k}.jpg"; open(f"{CAND}/{fn}", "wb").write(r.content); src["cand/" + fn] = {"player": name, "url": o, "article_list": u + "/news", "from": "iplt20.com news photo"}
    print(name, len(seen), "images on the news tab,", k, "saved")
json.dump(src, open(SRC, "w"), indent=1, ensure_ascii=False)
