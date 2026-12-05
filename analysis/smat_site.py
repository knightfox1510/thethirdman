"""Syed Mushtaq Ali Trophy 2026 leaderboards from smat.com.in (batting: most-runs; bowling: most-wickets, best-economy) -> data/provenance/smat2026_site.json. Second source next to the owner's Cricinfo paste (smat2026_mi_candidates.json)."""
import re, json, html, os, requests
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); UA = {"User-Agent": "Mozilla/5.0"}
def table(path):
    h = requests.get(f"https://smat.com.in/stats/{path}/", headers=UA, timeout=60).text
    heads = [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<th[^>]*>(.*?)</th>", h[h.find("<table"):], re.S)]
    rows = []
    for tr in re.findall(r"<tr data-sps-item.*?</tr>", h, re.S):
        name = html.unescape(re.search(r'class="sps-plink"[^>]*>([^<]+)<', tr).group(1)).strip(); team = re.search(r"</small>|<small>.*?([A-Z]{2,4})</small>", tr, re.S)
        tm = re.findall(r"([A-Z]{2,4})</small>", tr); cells = [html.unescape(re.sub(r"<[^>]+>", "", c)).strip() for c in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
        rows.append({"player": name, "team": tm[0] if tm else "", "cells": cells})
    return heads, rows
out = {"source": "smat.com.in stats pages (fetched 5 Dec 2026)"}
for key, path in (("bat", "most-runs"), ("bowl", "most-wickets"), ("econ", "best-economy"), ("sr", "strike-rate")):
    heads, rows = table(path); out[key] = {"heads": heads, "rows": rows}; print(key, heads, len(rows), rows[0]["player"] if rows else "")
json.dump(out, open(f"{R}/data/provenance/smat2026_site.json", "w"), indent=1, ensure_ascii=False)
