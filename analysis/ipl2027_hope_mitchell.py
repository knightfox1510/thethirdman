"""Hope / Mitchell 'could they go big' reels: IPL strike rate by phase and vs pace/spin, against the league in the SAME seasons the player played (our Sportmonks ball-by-ball,
super overs excluded, legal balls). Writes data/provenance/ipl2027_hope_mitchell.json.   python3 analysis/ipl2027_hope_mitchell.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from common import ipl
R = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
df = ipl(); bat = df[(df.legal == 1)].copy(); bat["spin"] = bat.bowl_kind.astype(str).str.contains("spin", case=False, na=False); bat["pace"] = bat.bowl_kind.astype(str).str.contains("pace", case=False, na=False)
def sr(q): return [int(len(q)), round(100 * q.bat_runs.sum() / len(q), 1) if len(q) else None, int(q.bat_runs.sum())]
out = {}
for key, name in (("hope", "Shai Hope"), ("mitchell", "Daryl Mitchell")):
    p = bat[bat.batter == name]; seasons = sorted(map(int, p.season.unique())); lg = bat[bat.season.isin(seasons)]
    games = int(p.fixture.nunique())
    out[key] = {"name": name, "seasons": seasons, "teams": sorted(set(map(str, p.bat_team))), "games": games, "all": sr(p), "fours": int(p.four.sum()), "sixes": int(p.six.sum()),
                "league_all": sr(lg), **{ph: {"p": sr(p[p.phase == ph]), "lg": sr(lg[lg.phase == ph])} for ph in ("powerplay", "middle", "death")},
                "spin": {"p": sr(p[p.spin]), "lg": sr(lg[lg.spin])}, "pace": {"p": sr(p[p.pace]), "lg": sr(lg[lg.pace])}}
json.dump(out, open(f"{R}/data/provenance/ipl2027_hope_mitchell.json", "w"), indent=1)
for k, v in out.items(): print(k, json.dumps(v))
