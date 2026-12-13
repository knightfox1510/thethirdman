"""Second pass for national-kit photos (owner, 13 Dec 2026): images used on each player's English Wikipedia article + Wikidata P18, filtered and scored like fetch_national.py.
    python3 fetch_national_wiki.py India players_india.txt     (appends candidates to data/licensed/national_index.json, files <slug>_w<k>.jpg)"""
import sys, os, re, json, time, html
import fetch_national as F
def wp(**p):
    p.update(format="json"); time.sleep(2.0); return F.get("https://en.wikipedia.org/w/api.php", params=p).json()
def titles_for(name):
    r = wp(action="query", list="search", srsearch=f"{name} cricketer", srlimit=2)["query"]["search"]
    out = []
    for h in r[:1]:
        q = wp(action="query", titles=h["title"], prop="images|pageprops", imlimit=60, ppprop="wikibase_item", redirects=1)["query"]["pages"]
        for pg in q.values():
            out += [i["title"] for i in pg.get("images", []) if re.search(r"\.(jpe?g|png)$", i["title"], re.I)]
            qid = (pg.get("pageprops") or {}).get("wikibase_item")
            if qid:
                time.sleep(1.5); c = F.get(f"https://www.wikidata.org/w/api.php", params=dict(action="wbgetclaims", entity=qid, property="P18", format="json")).json()
                out += ["File:" + x["mainsnak"]["datavalue"]["value"] for x in c.get("claims", {}).get("P18", []) if "datavalue" in x["mainsnak"]]
    return list(dict.fromkeys(out))
def main():
    country, lst = sys.argv[1], sys.argv[2]; N = 4
    names = [l.strip() for l in open(lst) if l.strip()]; idx = json.load(open(F.IDX)) if os.path.exists(F.IDX) else {}
    os.makedirs(f"{F.BASE}/{country.replace(' ', '_')}", exist_ok=True)
    for n in names:
        rec0 = idx.get(n, {"country": country, "cands": []})
        if rec0.get("wiki_done"): continue
        try:
            ts = [t for t in titles_for(n) if not re.search(r"(logo|flag|icon|signature|commons-logo|map)", t, re.I)][:40]
            pages = []
            for i in range(0, len(ts), 20):
                q = F.commons(action="query", titles="|".join(ts[i:i + 20]), **F.PROPS); pages += list((q.get("query", {}).get("pages", {}) or {}).values())
        except Exception as e: print("ERR", n, e); continue
        have = {c["title"] for c in rec0["cands"]}
        sc = sorted(((F.score(p, n, country), p) for p in pages if "imageinfo" in p and p["title"] not in have and F.score(p, n, country) is not None), key=lambda x: -x[0])[:N]
        for k, (s, pg) in enumerate(sc):
            ii = pg["imageinfo"][0]; u = ii.get("thumburl") or ii["url"]; fn = f"{F.BASE}/{country.replace(' ', '_')}/{F.slug(n)}_w{k}.jpg"; time.sleep(2.0); r = F.get(u)
            if r.status_code != 200: continue
            open(fn, "wb").write(r.content); m = ii.get("extmetadata", {}); g = lambda key: html.unescape(re.sub(r"<[^>]+>", "", (m.get(key) or {}).get("value", "")))
            rec0["cands"].append({"file": fn.replace(F.R + "/", ""), "score": s, "page": ii.get("descriptionurl"), "title": pg["title"], "license": g("LicenseShortName"), "author": g("Artist")[:120], "w": ii["width"], "h": ii["height"], "via": "wikipedia/wikidata"})
        rec0["wiki_done"] = True; idx = json.load(open(F.IDX)) if os.path.exists(F.IDX) else idx; idx[n] = rec0; json.dump(idx, open(F.IDX, "w"), indent=1, ensure_ascii=False)
        print(n, len(sc), [x[0] for x in sc], flush=True)
main()
