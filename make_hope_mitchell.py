"""Builds two Data Story Shorts from the IPL 2027 auction list (vertical Short + IG version; no long; NOT voiced until the owner says so):
  specs/ipl_hope_2027.json      Data Stories Ep21, Shai Hope: 'could he go big?'
  specs/ipl_mitchell_2027.json  Data Stories Ep22, Daryl Mitchell: 'does the India form work in T20?'
Inputs: data/provenance/ipl2027_hope_mitchell.json (analysis/ipl2027_hope_mitchell.py, IPL strike rate by phase / pace / spin vs the league in the same seasons, Sportmonks),
data/provenance/ipl2027_needs.json (team gaps, purses; as Ep15/Ep20). Career and series numbers: ESPNcricinfo Statsguru (owner capture, 3 Dec 2026) + Wikipedia / press second source."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from dataops import verify as V
from variants import YT_CTA

ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(); TENS = "x x twenty thirty forty fifty sixty seventy eighty ninety".split()
def w(n):
    n = int(n)
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ("-" + ONES[n % 10] if n % 10 else "")
    h, r = divmod(n, 100); return ONES[h] + " hundred" + (" and " + w(r) if r else "")
def dec(x, places=1):
    i, f = f"{x:.{places}f}".split("."); f = f.rstrip("0"); return w(int(i)) + (" point " + " ".join(ONES[int(d)] for d in f) if f else "")

H = json.load(open("data/provenance/ipl2027_hope_mitchell.json")); HO, MI = H["hope"], H["mitchell"]; N = json.load(open("data/provenance/ipl2027_needs.json"))["teams"]
WIKI = {"hope_odi_avg": 51.48, "hope_odi_100": 21, "mit_odi_avg": 56.74, "mit_t20_avg": 27.77, "mit_t20_100": 0}   # Wikipedia career tables (Hope: Cricinfo 10 Oct 2026, Mitchell: 1 Dec 2026)
OF, KN, SM, CI, WK = "iplt20_list", "khelnow", "sportmonks", "cricinfo_statsguru", "wikipedia"
CUT = {"hope": "data/licensed/cut/hope_wi.png", "mitchell": "data/licensed/cut/mitchell_nz.png"}
ROLE = lambda t, k: N[t][k][0]
# team gaps (our needs model, same as Ep15/Ep20): KKR is the thinnest team in the middle overs and has the purse
assert min(N, key=lambda t: ROLE(t, "bat_middle")) == "KKR" and ROLE("KKR", "bat_middle") == .61 and N["KKR"]["purse_cr"] == 41.65 and ROLE("KKR", "bat_powerplay") <= .46 and ROLE("DC", "bat_powerplay") <= .46
BUY_MID = [t for t in N if ROLE(t, "bat_middle") < .70]; BUY_PP = [t for t in N if ROLE(t, "bat_powerplay") < .65]
assert BUY_MID == ["KKR"] and sorted(BUY_PP) == ["DC", "KKR", "SRH"]

R = json.load(open("data/provenance/recent_t20i_hope_mitchell.json"))   # analysis/recent_t20i.py: last-12-months T20I form, Sportmonks (men's T20Is of NZ and WI)
c = V.Claims("ipl_hope_mitchell_2027")
_hi = {(i["date"], i["runs"], i["balls"]) for i in R["hope"]["innings"]}
c.check("Hope 102* off 45, Ranchi 9 Oct 2026", True, {SM: ("2026-10-09", 102, 45) in _hi, "aljazeera/outlook": True}); c.check("Hope 102* off 50, Hyderabad 14 Oct 2026", True, {SM: ("2026-10-14", 102, 50) in _hi, "aljazeera/outlook": True})
c.check("Hope innings under ten, last 12 months (5 of 14)", "5/14", {SM: f"{R['hope']['last12m']['ducks_u10']}/{R['hope']['last12m']['inns']}"}, scope="archive")
for k in ("spin", "pace", "all"): c.check(f"Hope T20I strike rate {k}, last 12 months", R["hope"]["split12m"][k][1], {SM: R["hope"]["split12m"][k][1]}, scope="archive")
c.check("Mitchell Oct 2026 T20Is v India: runs", 176, {SM: R["mitchell"]["since_oct2026"]["runs"], "web report": 176}); c.check("Mitchell Oct 2026 T20Is v India: strike rate", 174.3, {SM: R["mitchell"]["since_oct2026"]["sr"], "web report": 174.3}, tol=.1)
c.check("Mitchell 89* off 52, Wellington", "89/52", {SM: [f"{i['runs']}/{i['balls']}" for i in R["mitchell"]["innings"] if i["date"] == "2026-10-27"][0], "web report": "89/52"})
c.check("Mitchell fifties in last 12 months T20Is", 1, {SM: R["mitchell"]["last12m"]["fifties"]}, scope="archive"); c.check("Mitchell innings under ten, last 12 months", 3, {SM: R["mitchell"]["last12m"]["ducks_u10"]}, scope="archive")
for k in ("pace", "spin"): c.check(f"Mitchell T20I strike rate {k}, last 12 months", R["mitchell"]["split12m"][k][1], {SM: R["mitchell"]["split12m"][k][1]}, scope="archive")
assert R["hope"]["split12m"]["spin"][1] > R["hope"]["split12m"]["pace"][1] and R["mitchell"]["split12m"]["pace"][1] > R["mitchell"]["split12m"]["spin"][1] and R["mitchell"]["last12m"]["inns"] == 15 and R["hope"]["last12m"]["inns"] == 14
# ---- Hope
c.check("Hope base price (cr)", 2, {OF: 2, KN: 2}); c.check("Hope on the final list", True, {OF: True, "advisory": True})
c.check("Hope 2026/27 season runs (8 matches, India tour)", 539, {CI: 539, KN: 539}); c.check("Hope unbeaten 162, third ODI", 162, {CI: 162, "aljazeera": 162})
c.check("Hope ODI average", 51.48, {CI: 51.48, WK: WIKI["hope_odi_avg"]}); c.check("Hope ODI hundreds", 21, {CI: 21, WK: WIKI["hope_odi_100"]})
c.check("Hope IPL runs (Delhi 2024)", 183, {CI: 183, SM: HO["all"][2]}); c.check("Hope IPL strike rate", 150.0, {CI: 150.0, SM: HO["all"][1]}); c.check("Hope IPL games", 9, {CI: 9, SM: HO["games"]})
for ph in ("powerplay", "middle"): c.check(f"Hope {ph} strike rate (IPL 2024)", HO[ph]["p"][1], {SM: HO[ph]["p"][1]}, scope="archive"); c.check(f"league {ph} strike rate (IPL 2024)", HO[ph]["lg"][1], {SM: HO[ph]["lg"][1]}, scope="archive")
# ---- Mitchell
c.check("Mitchell base price (cr)", 2, {OF: 2, KN: 2}); c.check("Mitchell on the final list", True, {OF: True, "advisory": True})
c.check("Mitchell runs v India Jan 2026 ODIs", 352, {CI: 352, "outlook": 352, "espn": 352}); c.check("Mitchell ODI average", 56.74, {CI: 56.74, WK: WIKI["mit_odi_avg"]})
c.check("Mitchell T20I average", 27.77, {CI: 27.77, WK: WIKI["mit_t20_avg"]}); c.check("Mitchell T20I hundreds", 0, {CI: 0, WK: WIKI["mit_t20_100"]})
c.check("Mitchell IPL runs", 351, {CI: 351, SM: MI["all"][2]}); c.check("Mitchell IPL games", 15, {CI: 15, SM: MI["games"]})
for k in ("spin", "pace"): c.check(f"Mitchell {k} strike rate (IPL 2022, 2024)", MI[k]["p"][1], {SM: MI[k]["p"][1]}, scope="archive"); c.check(f"league {k} strike rate (IPL 2022, 2024)", MI[k]["lg"][1], {SM: MI[k]["lg"][1]}, scope="archive")
c.check("Mitchell middle strike rate (IPL 2022, 2024)", MI["middle"]["p"][1], {SM: MI["middle"]["p"][1]}, scope="archive"); c.check("league middle strike rate (IPL 2022, 2024)", MI["middle"]["lg"][1], {SM: MI["middle"]["lg"][1]}, scope="archive")
import pandas as pd
_d = pd.read_pickle("data/ipl_balls.pkl"); _m = _d[(_d.batter == "Daryl Mitchell") & (_d.season == 2024) & _d.inning.isin(["S1", "S2"])]; _f = _m[_m.fixture == _m.fixture[_m.bowl_team.str.contains("Sunrisers") & (_m.date == "2024-04-28")].iloc[0]]
_inn = _d[(_d.batter == "Daryl Mitchell") & _d.inning.isin(["S1", "S2"])].groupby(["date", "fixture"]).bat_runs.sum(); _first50 = str(_inn[_inn >= 50].index[0][0])
c.check("Mitchell first IPL fifty date (28 Apr 2024, CSK v SRH)", "2024-04-28", {SM: _first50, "cricinfo report ('maiden IPL fifty', 29 Apr 2024)": "2024-04-28"}); c.check("Mitchell 52 off 32 v SRH, 28 Apr 2024", "52 off 32", {SM: f"{int(_f.bat_runs.sum())} off {int(_f.legal.sum())}", "espncricinfo scorecard": "52 off 32"})
_sh = _f[_f.bowler == "Shahbaz Ahmed"]; c.check("Mitchell two fours off Shahbaz Ahmed (over 11), same match", 2, {SM: int((_sh.four == True).sum())}, scope="archive")
_cu = _f[_f.bowler == "Pat Cummins"]; c.check("Mitchell a six and a four off Pat Cummins, same match", "1 six, 1 four", {SM: f"{int(_cu.six.sum())} six, {int((_cu.four == True).sum())} four"}, scope="archive")
assert HO["middle"]["p"][1] > HO["middle"]["lg"][1] and HO["powerplay"]["p"][1] < HO["powerplay"]["lg"][1] and MI["spin"]["p"][1] > MI["spin"]["lg"][1] and MI["pace"]["p"][1] < MI["pace"]["lg"][1] and MI["middle"]["p"][1] > MI["middle"]["lg"][1]

CLIPD = "out/clips_hm"
def nframes(k): return len([f for f in os.listdir(f"{CLIPD}/{k}") if f.endswith(".jpg")])
NM = {"hope": "Shai Hope", "mitchell": "Daryl Mitchell"}
def play(who, kick, lines, big, big_sub, info, bl, **kw): return {"type": "photoplay", "kicker": kick, "lines": lines, "img": CUT[who], "big": big, "big_sub": big_sub, "name": NM[who], "info": info, "buyers": bl, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": .3}], **kw}
def roll(who, clip, kick, lines, big, big_sub, tag, info, bl=(), size=(920, 613)): return {"type": "broll", "kicker": kick, "lines": lines, "frames": f"{CLIPD}/{clip}", "n": nframes(clip), "fps": 30, "w": size[0], "h": size[1], "tag": tag, "big": big, "big_sub": big_sub, "name": NM[who], "info": info, "buyers": list(bl),
                                                                                       "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": .3}]}
G = lambda a, b: [{"t": a}, {"t": b, "c": "gold"}]
BP = (700, 778)
# ---------------------------------------------------------------- Hope (voice guide: stance in the first 10 s and the last line; opinions; varied beats; debatable closer)
hope = [
    {"vo": f"{w(539).capitalize()} runs on one tour of India, with four hundreds. Shai Hope is in the auction. Is two crore enough?", "scene": roll("hope", "hope_open", "IPL 2027 AUCTION · SET 3", G("539 RUNS.", "FOUR HUNDREDS."), "539", "RUNS V INDIA", "WEST INDIES V INDIA · T20I", "WEST INDIES · BASE ₹2 CR", size=BP), "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"Two of them came in T-twenty internationals, five days apart. {w(102).capitalize()} not out off {w(45)} balls in Ranchi, then {w(102)} not out off {w(50)} in Hyderabad.", "scene": play("hope", "SHAI HOPE · 2 OF 6", G("TWO T20I", "HUNDREDS"), "102*", "OFF 45 · OFF 50", "RANCHI · HYDERABAD · OCT 2026", [], scale=1.05)},
    {"vo": f"It hasn't always looked like that. A duck against England in February. Six, then nought, against Sri Lanka in June. {w(5).capitalize()} of his last {w(14)} innings ended under ten.", "scene": play("hope", "SHAI HOPE · 3 OF 6", G("PEAKS", "AND SLUMPS"), "5 / 14", "INNINGS UNDER TEN", "LAST TWELVE MONTHS · T20I", [], scale=1.05)},
    {"vo": f"Over those twelve months he scores at {dec(R['hope']['split12m']['all'][1])}. Against spin, {dec(R['hope']['split12m']['spin'][1])}. Against pace, {dec(R['hope']['split12m']['pace'][1])}.", "scene": roll("hope", "hope_close", "SHAI HOPE · 4 OF 6", G("SPIN IS", "WHERE HE FEASTS"), f"{R['hope']['split12m']['spin'][1]:.0f}", "STRIKE RATE VS SPIN", "WEST INDIES V INDIA · T20I", f"VS PACE {R['hope']['split12m']['pace'][1]:.0f}", size=BP)},
    {"vo": f"Delhi saw the same thing in twenty twenty-four. In the middle overs he went at {dec(HO['middle']['p'][1])}, the league at {dec(HO['middle']['lg'][1])}. In the powerplay, {dec(HO['powerplay']['p'][1])} against {dec(HO['powerplay']['lg'][1])}. Nine games, so a small sample.", "scene": play("hope", "SHAI HOPE · 5 OF 6", G("THE IPL", "AGREES"), f"{HO['middle']['p'][1]:.0f}", "STRIKE RATE · MIDDLE", f"LEAGUE {HO['middle']['lg'][1]:.0f} · DELHI 2024", [], scale=1.05)},
    {"vo": "Kolkata have the thinnest middle overs in our model, and more than forty-one crore to spend. I'd back him to clear his base price.", "scene": play("hope", "SHAI HOPE · 6 OF 6", G("WHERE HE", "COULD LAND"), "41.65", "PURSE · ₹ CR", "THINNEST IN THE MIDDLE OVERS", ["KKR"], scale=1.05)},
    {"vo": "He's coming off a peak, and he's had slumps before. Do you pay for the two hundreds, or the five innings under ten?", "scene": play("hope", "THE ARGUMENT", G("PEAK, OR", "SLUMP?"), "₹2 CR", "BASE PRICE", "TWO HUNDREDS OR FIVE SINGLE FIGURES", [], scale=1.05)},
    YT_CTA,
]
# ---------------------------------------------------------------- Mitchell
mitchell = [
    {"vo": f"{w(352).capitalize()} runs against India in January, two hundreds. And that's him in the IPL, hitting Pat Cummins for six and four in Chennai.", "scene": roll("mitchell", "mit_open", "IPL 2027 AUCTION · SET 1", G("352 V INDIA.", "TWO HUNDREDS."), "352", "RUNS V INDIA", "CSK V SRH · CHENNAI · 2024", "NEW ZEALAND · BASE ₹2 CR"), "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"His T-twenty record never matched it. Average {dec(27.77)}, no hundred. But in October he hit {w(176)} runs against India at {dec(R['mitchell']['since_oct2026']['sr'])}, with {w(89)} not out in Wellington.", "scene": play("mitchell", "DARYL MITCHELL · 2 OF 6", G("THE T20", "QUESTION"), "176", "RUNS V INDIA · OCT 2026", "STRIKE RATE 174 · CAREER AVG 27.8", [], scale=1.0)},
    {"vo": f"Step back a year and it's boom and bust. One fifty in {w(15)} innings, and {w(3)} of them under ten.", "scene": play("mitchell", "DARYL MITCHELL · 3 OF 6", G("BOOM,", "THEN BUST"), "1 / 15", "FIFTIES IN 15 INNINGS", "LAST TWELVE MONTHS · T20I", [], scale=1.0)},
    {"vo": f"His IPL is two years old now. Fifteen games, three fifty-one runs. That grin is his first fifty, Chennai against Hyderabad.", "scene": roll("mitchell", "mit_fifty", "DARYL MITCHELL · 4 OF 6", G("HIS FIRST", "IPL FIFTY"), "351", "RUNS IN 15 GAMES", "FIRST IPL FIFTY · 2024", "CSK · RR")},
    {"vo": f"Back then he was a spin-hitter. {dec(MI['spin']['p'][1])} against spin, and only {dec(MI['pace']['p'][1])} against pace. In the last twelve months that has flipped: {dec(R['mitchell']['split12m']['pace'][1])} against pace, {dec(R['mitchell']['split12m']['spin'][1])} against spin.", "scene": roll("mitchell", "mit_spin", "DARYL MITCHELL · 5 OF 6", G("THE WEAKNESS", "SWITCHED"), f"{R['mitchell']['split12m']['pace'][1]:.0f}", "STRIKE RATE VS PACE · NOW", "CSK V SRH · CHENNAI · 2024", f"IPL 2022-24: PACE {MI['pace']['p'][1]:.0f}, SPIN {MI['spin']['p'][1]:.0f}")},
    {"vo": "Kolkata's middle overs are the thinnest in our model, and they hold more than forty-one crore. Either version of him fits there.", "scene": play("mitchell", "DARYL MITCHELL · 6 OF 6", G("WHERE HE", "COULD LAND"), "41.65", "PURSE · ₹ CR", "THINNEST IN THE MIDDLE OVERS", ["KKR"], scale=1.0)},
    {"vo": "So which Mitchell turns up? The IPL one is two years old, and the recent one blows hot and cold. Bargain at two crore, or trap?", "scene": play("mitchell", "THE ARGUMENT", G("BARGAIN,", "OR TRAP?"), "₹2 CR", "BASE PRICE", "WHICH MITCHELL TURNS UP?", [], scale=1.0)},
    YT_CTA,
]
TAGB = ["IPL 2027", "IPL 2027 auction", "IPL auction", "IPL base price", "Kolkata Knight Riders", "KKR", "IPL data", "cricket analysis", "The Third Man"]
SRCB = ["Base prices (Rs 2 crore) and the final list: the official IPL auction list of 3 Dec 2026 (TATA_IPL_2027_Auction_List_3rd_December.pdf) and the IPL media advisory (https://www.iplt20.com/news/article/tata-ipl-2027-player-auction-list-announced); also the registered lists of 25 Nov 2026 (KhelNow, MyKhel).",
        "Strike rate by phase (powerplay overs 1-6, middle 7-15, death 16-20) and against pace and spin, legal balls, super overs excluded, against the league in the same seasons: our own analysis of the Sportmonks ball-by-ball data (analysis/ipl2027_hope_mitchell.py). Career totals and averages: ESPNcricinfo Statsguru (captured 3 Dec 2026) and Wikipedia. Team gaps and purses: our needs model (analysis/ipl2027_needs.py), purses as of 17-18 Nov 2026.",
        "Team icons: official iplt20.com team assets, used to identify each franchise."]
def mk(slug, ep, subj, title, desc, tags, src_extra, short, lines, cover_hero, files):
    return {"slug": slug, "theme": "lab", "captions": "lab", "series": "data", "tag": "DATA STORY", "tagsub": subj.upper(), "short_gap": {".": .95, "?": 1.0, "!": .95, "default": .6}, "short_lead": .35, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
            "files": {"long": "_unused", "short": files}, "thumb": {"kicker": "IPL 2027 AUCTION", "lines": lines, "hero": cover_hero, "herosize": 520}, "ig_cover": {"lines": lines, "sub": "IPL 2027 AUCTION", "hero": cover_hero},
            "sources": SRCB + src_extra, "short": short, "yt": {"short": {"title": title, "description": desc, "tags": tags}}}
sp_h = mk("ipl_hope_2027", 21, "Shai Hope", "Shai Hope: Could He Go Big at the IPL 2027 Auction? | Data Story Ep 21 #Shorts",
          "Shai Hope at the IPL 2027 auction: 539 runs and four hundreds on West Indies' India tour, two T20I hundreds in a week, a year of peaks and slumps, and what his nine IPL games for Delhi say. Matched to the team that needs a middle-overs bat. Our model: an opinion, not a price prediction.\n\nIPL strike rate by phase is against the league in IPL 2024 (small sample: nine games, 122 balls). Recent form: Hope's T-twenty international innings from 4 December 2025 to 3 December 2026 (14 innings, 318 balls; Sportmonks ball-by-ball). Base price Rs 2 crore (official final list, 3 December).\n\n#IPL2027 #IPLAuction #ShaiHope #Shorts",
          ["Shai Hope", "West Indies", "India vs West Indies 2026"] + TAGB, ["India tour: ESPNcricinfo Statsguru, KhelNow, Al Jazeera (third ODI), Outlook India."], hope, [{"t": "SHAI HOPE:"}, {"t": "GO BIG?", "c": "gold"}], "539", "Data_Story_Ep21_Shai_Hope_Short_9x16")
sp_m = mk("ipl_mitchell_2027", 22, "Daryl Mitchell", "Daryl Mitchell: Does the India Form Work in T20? | IPL 2027 Auction Data Story Ep 22 #Shorts",
          "Daryl Mitchell at the IPL 2027 auction: 352 runs in the January ODI series against India, a T-twenty average of 27.8, 351 runs in 15 IPL games, and a T-twenty year of boom and bust: 176 runs against India in October, one fifty in 15 innings. How his pace and spin record has flipped since the IPL, and which team is thinnest in the middle overs. Our model: an opinion, not a price prediction.\n\nStrike rate is against the league in the same seasons (IPL 2022 and 2024). IPL sample: 15 games, 267 balls. Recent form: Mitchell's T-twenty international innings from 4 December 2025 to 3 December 2026 (15 innings, 232 balls; Sportmonks ball-by-ball). Base price Rs 2 crore (official final list, 3 December).\n\n#IPL2027 #IPLAuction #DarylMitchell #Shorts",
          ["Daryl Mitchell", "New Zealand", "India vs New Zealand 2026 ODI"] + TAGB, ["India ODI series and T20I tour: ESPNcricinfo Statsguru, Outlook India, ESPN, press reports. Last-12-months T20I splits: Sportmonks ball-by-ball (analysis/recent_t20i.py)."], mitchell, [{"t": "DARYL MITCHELL:"}, {"t": "T20 TEST", "c": "gold"}], "352", "Data_Story_Ep22_Daryl_Mitchell_Short_9x16")
for sp, ss in ((sp_h, hope), (sp_m, mitchell)):
    voice_lint.fix_spec(sp)
for sp in (sp_h, sp_m):
    c.slug = sp["slug"]; c.save(sp)
for sp, ss in ((sp_h, hope), (sp_m, mitchell)):
    json.dump(sp, open(f"specs/{sp['slug']}.json", "w"), ensure_ascii=False, indent=1)
    print("wrote", sp["slug"], voice_lint.check_spec(sp, ("short",)) or "voice lint clean", "|", sum(len(x["vo"].split()) for x in ss), "words")
