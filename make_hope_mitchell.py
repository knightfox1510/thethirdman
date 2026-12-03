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
assert HO["middle"]["p"][1] > HO["middle"]["lg"][1] and HO["powerplay"]["p"][1] < HO["powerplay"]["lg"][1] and MI["spin"]["p"][1] > MI["spin"]["lg"][1] and MI["pace"]["p"][1] < MI["pace"]["lg"][1] and MI["middle"]["p"][1] > MI["middle"]["lg"][1]

def play(who, kick, lines, big, big_sub, info, bl, **kw): return {"type": "photoplay", "kicker": kick, "lines": lines, "img": CUT[who], "big": big, "big_sub": big_sub, "name": {"hope": "Shai Hope", "mitchell": "Daryl Mitchell"}[who], "info": info, "buyers": bl,
                                                                   "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": .3}], **kw}
KH = lambda i: f"SHAI HOPE · {i} OF 6"; KM = lambda i: f"DARYL MITCHELL · {i} OF 6"
hope = [
    {"vo": f"{w(539).capitalize()} runs. Eight games. Four hundreds, against India. Shai Hope is in the IPL auction.", "scene": play("hope", "IPL 2027 AUCTION · SET 3", [{"t": "THE KEEPER"}, {"t": "WHO TORE IN", "c": "gold"}], "539", "RUNS V INDIA", "WEST INDIES · BASE ₹2 CR", [], scale=1.05), "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"The peak: {w(162)} not out in the third ODI, a record chase for his side. And a T-twenty hundred on the same tour.", "scene": play("hope", KH(2), [{"t": "RECORD"}, {"t": "CHASE", "c": "gold"}], "162*", "THIRD ODI", "WEST INDIES · BASE ₹2 CR", [], scale=1.05)},
    {"vo": f"This is not a one-series wonder. {w(21).capitalize()} ODI hundreds, and an average of {dec(51.48, 1)}.", "scene": play("hope", KH(3), [{"t": "NOT A FLUKE"}, {"t": "21 HUNDREDS", "c": "gold"}], "51.5", "ODI AVERAGE", "WEST INDIES · KEEPER", [], scale=1.05)},
    {"vo": f"In the IPL, he played nine games for Delhi in twenty twenty-four. In the middle overs, he struck at {dec(HO['middle']['p'][1])}. The league, {dec(HO['middle']['lg'][1])}.", "scene": play("hope", KH(4), [{"t": "THE MIDDLE"}, {"t": "OVERS", "c": "gold"}], f"{HO['middle']['p'][1]:.1f}", "STRIKE RATE · MIDDLE", "DELHI · IPL 2024", [], scale=1.05)},
    {"vo": f"But with the new ball, {dec(HO['powerplay']['p'][1])}, against the league's {dec(HO['powerplay']['lg'][1])}. So he is a middle-overs keeper, not an opener.", "scene": play("hope", KH(5), [{"t": "NOT AN"}, {"t": "OPENER", "c": "gold"}], f"{HO['powerplay']['p'][1]:.1f}", "STRIKE RATE · PP", "DELHI · IPL 2024", [], scale=1.05)},
    {"vo": f"One team is thinnest in the middle overs, and holds more than forty-one crore. Kolkata. His base price is two crore.", "scene": play("hope", KH(6), [{"t": "THE BUYER"}, {"t": "KOLKATA?", "c": "gold"}], "41.65", "PURSE · ₹ CR", "THINNEST IN THE MIDDLE OVERS", ["KKR"], scale=1.05)},
    {"vo": "That is our model, an opinion, not a price. Nine games is a small sample. Does Hope go big on the sixteenth of December? Tell us in the comments.", "scene": {"type": "lab_big_text", "kicker": "BEFORE YOU QUOTE THIS", "lines": ["Our model.", "[Not a price.]", "Nine IPL games."]}},
    YT_CTA,
]
mitchell = [
    {"vo": f"{w(352).capitalize()} runs in three ODIs, against India. Two hundreds. Daryl Mitchell is in the IPL auction.", "scene": play("mitchell", "IPL 2027 AUCTION · SET 1", [{"t": "THE INDIA"}, {"t": "DESTROYER", "c": "gold"}], "352", "RUNS V INDIA", "NEW ZEALAND · BASE ₹2 CR", [], scale=1.0), "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"In ODIs, he averages fifty-six point seven. In T-twenty internationals, {dec(27.77, 1)}, and no hundred. Same man, different game.", "scene": play("mitchell", KM(2), [{"t": "SAME MAN,"}, {"t": "OTHER GAME", "c": "gold"}], "27.8", "T20I AVERAGE", "VS 56.7 IN ODIS", [], scale=1.0)},
    {"vo": "In the IPL, fifteen games. Three hundred and fifty-one runs. An average of twenty-seven. Not what that India series says.", "scene": play("mitchell", KM(3), [{"t": "THE IPL"}, {"t": "REALITY", "c": "gold"}], "351", "RUNS IN 15 GAMES", "CSK · RR", [], scale=1.0)},
    {"vo": f"Against pace, he strikes at {dec(MI['pace']['p'][1])}. The league, {dec(MI['pace']['lg'][1])}. That is the problem.", "scene": play("mitchell", KM(4), [{"t": "AGAINST"}, {"t": "PACE", "c": "gold"}], f"{MI['pace']['p'][1]:.1f}", "STRIKE RATE VS PACE", f"LEAGUE {MI['pace']['lg'][1]:.1f}", [], scale=1.0)},
    {"vo": f"Against spin, {dec(MI['spin']['p'][1])}. The league, {dec(MI['spin']['lg'][1])}. In the middle overs, above the league too. He is a spin-hunter.", "scene": play("mitchell", KM(5), [{"t": "THE SPIN"}, {"t": "HUNTER", "c": "gold"}], f"{MI['spin']['p'][1]:.1f}", "STRIKE RATE VS SPIN", f"LEAGUE {MI['spin']['lg'][1]:.1f}", [], scale=1.0)},
    {"vo": "Kolkata are the thinnest team in the middle overs, and they hold more than forty-one crore. The match is there. The price is two crore.", "scene": play("mitchell", KM(6), [{"t": "THE MIDDLE-"}, {"t": "OVERS FIX", "c": "gold"}], "41.65", "PURSE · ₹ CR", "THINNEST IN THE MIDDLE OVERS", ["KKR"], scale=1.0)},
    {"vo": "That is our model, an opinion, not a price. Fifteen games, two seasons. Does Mitchell go big on the sixteenth of December? Tell us in the comments.", "scene": {"type": "lab_big_text", "kicker": "BEFORE YOU QUOTE THIS", "lines": ["Our model.", "[Not a price.]", "Fifteen IPL games."]}},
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
