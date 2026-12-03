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

c = V.Claims("ipl_hope_mitchell_2027")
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
    {"vo": f"{w(539).capitalize()} runs on one tour of India, with four hundreds. Shai Hope is in the auction. Would you pay two crore for that?", "scene": roll("hope", "hope_open", "IPL 2027 AUCTION · SET 3", G("539 RUNS.", "FOUR HUNDREDS."), "539", "RUNS V INDIA", "WEST INDIES V INDIA · T20I", "WEST INDIES · BASE ₹2 CR", size=BP), "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"The one I keep replaying: {w(162)} not out in the third ODI, a record chase against India.", "scene": play("hope", "SHAI HOPE · 2 OF 6", G("THE KNOCK I", "KEEP REPLAYING"), "162*", "THIRD ODI", "WEST INDIES · KEEPER", [], scale=1.05)},
    {"vo": f"Go back further and it holds up. {w(21).capitalize()} ODI hundreds, an average of {dec(51.48)}.", "scene": play("hope", "SHAI HOPE · 3 OF 6", G("IT GOES BACK", "FURTHER"), "51.5", "ODI AVERAGE", "21 ODI HUNDREDS", [], scale=1.05)},
    {"vo": f"The IPL is where I hesitate. Nine games for Delhi, twenty twenty-four. In the middle overs, he went at {dec(HO['middle']['p'][1])}. The league went at {dec(HO['middle']['lg'][1])}.", "scene": play("hope", "SHAI HOPE · 4 OF 6", G("NINE IPL GAMES.", "ONE SEASON."), f"{HO['middle']['p'][1]:.1f}", "STRIKE RATE · MIDDLE", "DELHI · IPL 2024", [], scale=1.05)},
    {"vo": f"With the new ball, it's {dec(HO['powerplay']['p'][1])} against {dec(HO['powerplay']['lg'][1])}. So I'd use him in the middle overs and leave the opening to someone else.", "scene": roll("hope", "hope_close", "SHAI HOPE · 5 OF 6", G("NEW BALL,", "DIFFERENT STORY"), f"{HO['powerplay']['p'][1]:.1f}", "STRIKE RATE · PP", "WEST INDIES V INDIA · T20I", "DELHI · IPL 2024", size=BP)},
    {"vo": "Kolkata have the thinnest middle overs in our model, and more than forty-one crore to spend. I'd back him to clear his base price.", "scene": play("hope", "SHAI HOPE · 6 OF 6", G("WHERE HE", "COULD LAND"), "41.65", "PURSE · ₹ CR", "THINNEST IN THE MIDDLE OVERS", ["KKR"], scale=1.05)},
    {"vo": "That's our read, and nine IPL games is a small sample. So what counts for more: one India tour, or nine games in Delhi colours?", "scene": play("hope", "THE ARGUMENT", G("WHICH COUNTS", "MORE?"), "9", "IPL GAMES", "ONE INDIA TOUR OR NINE IPL GAMES", [], scale=1.05)},
    YT_CTA,
]
# ---------------------------------------------------------------- Mitchell
mitchell = [
    {"vo": f"{w(352).capitalize()} runs against India in January, two hundreds. And that's him in the IPL, hitting Pat Cummins for six and four in Chennai.", "scene": roll("mitchell", "mit_open", "IPL 2027 AUCTION · SET 1", G("352 V INDIA.", "TWO HUNDREDS."), "352", "RUNS V INDIA", "CSK V SRH · CHENNAI · 2024", "NEW ZEALAND · BASE ₹2 CR"), "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"So why am I not sold? In T-twenty internationals, he averages {dec(27.77)}, with no hundred. In ODIs, fifty-six point seven.", "scene": play("mitchell", "DARYL MITCHELL · 2 OF 6", G("WHY I'M NOT", "SOLD YET"), "27.8", "T20I AVERAGE", "VS 56.7 IN ODIS", [], scale=1.0)},
    {"vo": "His IPL: fifteen games, three fifty-one runs, an average of twenty-seven. That grin is his first IPL fifty, Chennai against Hyderabad.", "scene": roll("mitchell", "mit_fifty", "DARYL MITCHELL · 3 OF 6", G("HIS FIRST", "IPL FIFTY"), "351", "RUNS IN 15 GAMES", "FIRST IPL FIFTY · 2024", "CSK · RR")},
    {"vo": f"Pace is where it goes wrong. {dec(MI['pace']['p'][1])}, against a league {dec(MI['pace']['lg'][1])}.", "scene": play("mitchell", "DARYL MITCHELL · 4 OF 6", G("PACE IS", "THE ISSUE"), f"{MI['pace']['p'][1]:.1f}", "STRIKE RATE VS PACE", f"LEAGUE {MI['pace']['lg'][1]:.1f}", [], scale=1.0)},
    {"vo": f"Spin is a different story. Those two fours are off शाहबाज़ अहमद. {dec(MI['spin']['p'][1])}, against the league's {dec(MI['spin']['lg'][1])}.", "scene": roll("mitchell", "mit_spin", "DARYL MITCHELL · 5 OF 6", G("SPIN IS A", "DIFFERENT STORY"), f"{MI['spin']['p'][1]:.1f}", "STRIKE RATE VS SPIN", "CSK V SRH · CHENNAI · 2024", f"LEAGUE {MI['spin']['lg'][1]:.1f}")},
    {"vo": "Kolkata's middle overs are the thinnest in our model, and they hold more than forty-one crore. A spin-hitter at two crore fits.", "scene": play("mitchell", "DARYL MITCHELL · 6 OF 6", G("WHERE HE", "COULD LAND"), "41.65", "PURSE · ₹ CR", "THINNEST IN THE MIDDLE OVERS", ["KKR"], scale=1.0)},
    {"vo": "That's our read, from fifteen IPL games. Two crore for a man who struggles against pace in T-twenty: bargain, or trap?", "scene": play("mitchell", "THE ARGUMENT", G("BARGAIN,", "OR TRAP?"), "₹2 CR", "BASE PRICE", "STRUGGLES AGAINST PACE IN T20", [], scale=1.0)},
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
          "Shai Hope at the IPL 2027 auction: 539 runs and four hundreds on West Indies' India tour, 162 not out in a record chase, and what his nine IPL games for Delhi say. Matched to the team that needs a middle-overs bat. Our model: an opinion, not a price prediction.\n\nStrike rate is by phase against the league in IPL 2024. Small sample: nine games, 122 balls. Base price Rs 2 crore (official final list, 3 December).\n\n#IPL2027 #IPLAuction #ShaiHope #Shorts",
          ["Shai Hope", "West Indies", "India vs West Indies 2026"] + TAGB, ["India tour: ESPNcricinfo Statsguru, KhelNow, Al Jazeera (third ODI), Outlook India."], hope, [{"t": "SHAI HOPE:"}, {"t": "GO BIG?", "c": "gold"}], "539", "Data_Story_Ep21_Shai_Hope_Short_9x16")
sp_m = mk("ipl_mitchell_2027", 22, "Daryl Mitchell", "Daryl Mitchell: Does the India Form Work in T20? | IPL 2027 Auction Data Story Ep 22 #Shorts",
          "Daryl Mitchell at the IPL 2027 auction: 352 runs in the January ODI series against India, but a T-twenty average of 27.8 and 351 runs in 15 IPL games. Why he is a spin-hunter, and which team is thinnest in the middle overs. Our model: an opinion, not a price prediction.\n\nStrike rate is against the league in the same seasons (IPL 2022 and 2024). Small sample: 15 games, 267 balls. Base price Rs 2 crore (official final list, 3 December).\n\n#IPL2027 #IPLAuction #DarylMitchell #Shorts",
          ["Daryl Mitchell", "New Zealand", "India vs New Zealand 2026 ODI"] + TAGB, ["India series: ESPNcricinfo Statsguru, Outlook India, ESPN."], mitchell, [{"t": "DARYL MITCHELL:"}, {"t": "T20 TEST", "c": "gold"}], "352", "Data_Story_Ep22_Daryl_Mitchell_Short_9x16")
for sp, ss in ((sp_h, hope), (sp_m, mitchell)):
    voice_lint.fix_spec(sp)
for sp in (sp_h, sp_m):
    c.slug = sp["slug"]; c.save(sp)
for sp, ss in ((sp_h, hope), (sp_m, mitchell)):
    json.dump(sp, open(f"specs/{sp['slug']}.json", "w"), ensure_ascii=False, indent=1)
    print("wrote", sp["slug"], voice_lint.check_spec(sp, ("short",)) or "voice lint clean", "|", sum(len(x["vo"].split()) for x in ss), "words")
