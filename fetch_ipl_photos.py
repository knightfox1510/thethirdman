"""Fetch official IPL-site headshots (owner rights confirmed 5 Dec 2026). iplt20.com player pages are /players/<uuid>/<slug> (sitemap: /sitemaps/players-0.xml); the page's headshot is /api/team-assets?pathname=player/...png (1024px RGBA).
python3 fetch_ipl_photos.py "Avesh Khan" "Umesh Yadav" ...  -> data/licensed/in/<slug>_ipl.png, data/licensed/sources.json"""
import sys, os, re, json, urllib.parse, requests
R = os.path.dirname(os.path.abspath(__file__)); IN = f"{R}/data/licensed/in"; SRC = f"{R}/data/licensed/sources.json"; UA = {"User-Agent": "Mozilla/5.0"}
src = json.load(open(SRC)) if os.path.exists(SRC) else {}
IDX = f"{R}/data/licensed/ipl_players_index.json"
if not os.path.exists(IDX):
    x = requests.get("https://www.iplt20.com/sitemaps/players-0.xml", headers=UA, timeout=60).text
    urls = sorted({u for u in re.findall(r"<loc>([^<]+)</loc>", x) if re.search(r"/players/[0-9a-f-]{36}/[^/]+$", u)}); json.dump(urls, open(IDX, "w"))
URLS = json.load(open(IDX))
def slug(n): return re.sub(r"[^a-z0-9]+", "-", n.lower()).strip("-")
def candidates(name):
    s = slug(name); out = [u for u in URLS if re.fullmatch(s + r"(-\d+)?", u.rsplit("/", 1)[1])]
    if not out:   # allow different first-name spelling: same last name + same first initial
        parts = s.split("-"); out = [u for u in URLS if u.rsplit("/", 1)[1].split("-")[-1].isdigit() is False and u.rsplit("/", 1)[1].split("-")[-1] == parts[-1] and u.rsplit("/", 1)[1][0] == parts[0][0]]
    return out
import html as _h
args = [a for a in sys.argv[1:]]
import hashlib
FB = hashlib.md5(requests.get('https://www.iplt20.com/api/team-assets', params={'pathname': 'player/0/0/0.png', 'brand': 'ipl', 'fallback': 'fallback-player-men'}, headers=UA, timeout=60).content).hexdigest()
for name in args:
    c = candidates(name)
    if not c: print("NOT FOUND on IPL site:", name); continue
    if len(c) > 1: print("  (several matches for", name, ":", [u.rsplit('/', 1)[1] for u in c], "- using", c[0].rsplit('/', 1)[1] + ")")
    url = c[0]; r = requests.get(url, headers=UA, timeout=60)
    if r.status_code != 200: print("PAGE FAIL", name, r.status_code); continue
    path = None
    for m in re.finditer(r"<img[^>]*>", r.text):
        t = _h.unescape(m.group(0))
        if "squad-card" in t or "team-assets" not in t: continue
        mm = re.search(r"pathname%3D(player%252F[0-9%A-F]+\.png)", t) or re.search(r"pathname%3D(player%252F[^%&]*%252F[^%&]*%252F[^%&]*\.png)", t)
        if mm: path = urllib.parse.unquote(urllib.parse.unquote(mm.group(1))); break
    if not path: print("NO HEADSHOT (placeholder) for", name, url); continue
    r = requests.get("https://www.iplt20.com/api/team-assets", params={"pathname": path, "brand": "ipl"}, headers=UA, timeout=90)
    if r.status_code != 200 or r.content[:4] != b"\x89PNG": print("NO IPL HEADSHOT (svg placeholder):", name); continue
    if hashlib.md5(r.content).hexdigest() == FB: print("PLACEHOLDER only for", name, url); continue
    fn = f"{slug(name).replace('-', '_')}_ipl.png"; open(f"{IN}/{fn}", "wb").write(r.content); src[fn] = {"player": name, "url": url, "image": "https://www.iplt20.com/api/team-assets?pathname=" + path, "from": "iplt20.com"}
    print("OK", name, fn, len(r.content) // 1024, "KB", path)
json.dump(src, open(SRC, "w"), indent=1, ensure_ascii=False)
