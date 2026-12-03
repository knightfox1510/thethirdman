"""Builds specs/ipl_big_bids_2027.json: Data Stories Ep20, 'Who could go big at the IPL 2027 auction' (vertical Short + IG version; no long).
Inputs: data/provenance/ipl2027_big_bids.json (analysis/ipl2027_big_bids.py: pace/spin economy by phase, IPL 2025-26, our Sportmonks ball-by-ball, vs league) and
data/provenance/ipl2027_needs.json (purses, slots, role capacity: the same verified figures as Ep15). Base prices and the 1,220 registered: KhelNow and MyKhel lists of 25 Nov 2026."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from dataops import verify as V
from variants import YT_CTA

BB = json.load(open("data/provenance/ipl2027_big_bids.json")); ND = json.load(open("data/provenance/ipl2027_needs.json")); N = ND["teams"]; LG = BB["league"]; P = BB["players"]
ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(); TENS = "x x twenty thirty forty fifty sixty seventy eighty ninety".split()
def w(n):
    n = int(n)
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ("-" + ONES[n % 10] if n % 10 else "")
    h, r = divmod(n, 100); return ONES[h] + " hundred" + (" and " + w(r) if r else "")
def dec(x, places=2):
    i, f = f"{x:.{places}f}".split("."); f = f.rstrip("0"); return w(int(i)) + (" point " + " ".join(ONES[int(d)] for d in f) if f else "")
def ceil_(t): return round(N[t]["purse_cr"] - 0.30 * (N[t]["slots"] - 1), 2)
def buyers(role, lim): return sorted([t for t in N if N[t][role][0] < lim], key=lambda t: -ceil_(t))

# ------------------------------------------------------------------ claims
c = V.Claims("ipl_big_bids_2027"); KN, MK = "khelnow", "mykhel"
OF, AD = "iplt20_list", "iplt20_advisory"
c.check("players on the final auction list", 282, {OF: 282, AD: 282}); c.check("auction slots", 66, {"sportskeeda": 66, "cricketnews": 66})
for n in ("Trent Boult", "Matheesha Pathirana", "Deepak Chahar", "Wanindu Hasaranga"): c.check(f"{n} base price (cr)", 2, {KN: 2, OF: 2})
for k, v in LG.items(): c.check(f"league economy {k} (IPL 2025-26)", v, {"sportmonks": v}, scope="archive")
for n, ph in (("Trent Boult", "death"), ("Matheesha Pathirana", "death"), ("Deepak Chahar", "pp"), ("Wanindu Hasaranga", "mid"), ("Trent Boult", "pp"), ("Deepak Chahar", "death")):
    c.check(f"{n} {ph} economy (IPL 2025-26)", P[n][ph][1], {"sportmonks": P[n][ph][1]}, scope="archive"); c.check(f"{n} {ph} balls", P[n][ph][0], {"sportmonks": P[n][ph][0]}, scope="archive")
for t in N: c.check(f"{t} purse (cr)", N[t]["purse_cr"], {"sportskeeda": N[t]["purse_cr"], "m9": N[t]["purse_cr"], "cricketnews": N[t]["purse_cr"]}); c.check(f"{t} slots", N[t]["slots"], {"sportskeeda": N[t]["slots"], "cricketnews": N[t]["slots"]})
DB = buyers("pace_death", .7); PB = buyers("pace_pp", .65); SB = buyers("spin_mid", .5)
assert DB == ["LSG", "KKR", "DC", "CSK"] and PB == ["LSG", "KKR", "DC", "CSK", "PBKS"] and SB == ["SRH", "MI"], (DB, PB, SB)
assert 150 < sum(N[t]["purse_cr"] for t in DB) < 160 and P["Trent Boult"]["death"][1] < LG["death"] and P["Matheesha Pathirana"]["death"][1] < LG["death"] and P["Deepak Chahar"]["pp"][1] < LG["pp"] < P["Trent Boult"]["pp"][1] + .1 + 0
assert P["Deepak Chahar"]["death"][1] > LG["death"] and P["Wanindu Hasaranga"]["mid"][1] > LG["spin_mid"] and ceil_("LSG") == 45.65

CUT = {"Trent Boult": "data/licensed/cut/boult_mi.png", "Matheesha Pathirana": "data/licensed/cut/pathirana_sl.png", "Deepak Chahar": "data/licensed/cut/chahar_mi.png", "Wanindu Hasaranga": "data/licensed/cut/hasaranga_rr.png",
       "Ben Stokes": "data/licensed/cut/stokes_ball.png", "Shahrukh Khan": "data/licensed/cut/shahrukh_gt.png", "Pathum Nissanka": "data/licensed/cut/nissanka_sl.png", "Nitish Rana": "data/licensed/cut/rana_kkr.png", "Shimron Hetmyer": "data/licensed/cut/hetmyer_wi.png"}
BO, PA, CH, HA = "Trent Boult", "Matheesha Pathirana", "Deepak Chahar", "Wanindu Hasaranga"; SK, SH, NI, RA, HE = "Ben Stokes", "Shahrukh Khan", "Pathum Nissanka", "Nitish Rana", "Shimron Hetmyer"
B = BB["bat"]; BL = B["league"]; BP = B["players"]
# batter claims: our model (one source, labelled) + the two-source facts
c.check("Stokes base price (cr)", 2, {KN: 2, OF: 2}); c.check("Hetmyer base price (cr)", 2, {KN: 2, OF: 2})
c.check("Stokes last IPL season", BP[SK]["last_season"], {"sportmonks": BP[SK]["last_season"], "press (Outlook, 24 Nov 2026: last played April 2023)": 2023})
for k, v in BL.items(): c.check(f"league batting strike rate {k} (IPL 2025-26)", v, {"sportmonks": v}, scope="archive")
for n, ph in ((SH, "death"), (NI, "pp"), (RA, "mid"), (HE, "death")):
    for k in (1, 0): c.check(f"{n} {ph} {'strike rate' if k else 'balls'} (IPL 2025-26)", BP[n][ph][k], {"sportmonks": BP[n][ph][k]}, scope="archive")
BD = buyers("bat_death", .70); BPP = buyers("bat_powerplay", .65); BM = buyers("bat_middle", .70); RICH = sorted(N, key=lambda t: -ceil_(t))[:4]
assert BD == ["KKR", "CSK"] and BPP == ["KKR", "SRH", "DC"] and BM == ["KKR"] and RICH == ["LSG", "KKR", "SRH", "DC"], (BD, BPP, BM, RICH)
assert BP[SH]["death"][1] > BL["death"] and BP[NI]["pp"][1] > BL["powerplay"] and BP[RA]["mid"][1] > BL["middle"] and BP[HE]["death"][1] < BL["death"] and BP[SK]["last_season"] == 2023 and BP[SK]["all"][0] == 0
def play(n, kick, lines, big, big_sub, info, bl, **kw): return {"type": "photoplay", "kicker": kick, "lines": lines, "img": CUT[n], "big": big, "big_sub": big_sub, "name": n, "info": info, "buyers": bl, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": .3}], **kw}
K = lambda i: f"WHO GOES BIG · {i} OF 9"
short = [
    {"vo": f"Sixty-six slots. {w(282).capitalize()} players. Nine names could draw the biggest bids at the IPL auction. Let's go.", "scene": {"type": "photoquad", "kicker": "IPL 2027 AUCTION · GOA · 16 DEC", "lines": [{"t": "WHO GOES"}, {"t": "BIG?", "c": "gold"}], "foot": "66 SLOTS · 282 PLAYERS · OUR MODEL",
      "items": [{"img": CUT[n], "name": nm, "scale": sc} for n, nm, sc in ((BO, "BOULT", 1), (PA, "PATHIRANA", 1), (CH, "CHAHAR", 1.05), (HA, "HASARANGA", 1), (SK, "STOKES", 1), (SH, "SHAHRUKH", 1), (NI, "NISSANKA", 1), (RA, "RANA", 1), (HE, "HETMYER", 1))]}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"Trent Boult. At the death, he gives away {dec(P[BO]['death'][1])} an over. The league gives {dec(LG['death'])}. Four teams are desperate for exactly that, and Lucknow could pay up to forty-five crore.",
     "scene": play(BO, K(1), [{"t": "THE DEATH"}, {"t": "OVER FIX", "c": "gold"}], f"{P[BO]['death'][1]:.2f}", "AT THE DEATH", "NEW ZEALAND · BASE ₹2 CR", DB, scale=.92, dx=-25)},
    {"vo": f"Matheesha Pathirana. A death-over specialist. {dec(P[PA]['death'][1])} an over, against the league's {dec(LG['death'])}. Same four buyers, and if Boult goes, he is the next call.",
     "scene": play(PA, K(2), [{"t": "THE NEXT"}, {"t": "CALL", "c": "gold"}], f"{P[PA]['death'][1]:.2f}", "AT THE DEATH", "SRI LANKA · BASE ₹2 CR", DB, scale=.95)},
    {"vo": f"Deepak Chahar. Indian, so no overseas slot needed. With the new ball, {dec(P[CH]['pp'][1])} an over, against the league's {dec(LG['pp'])}. At the death, the risk: {dec(P[CH]['death'][1])}. Five teams want a new-ball bowler.",
     "scene": play(CH, K(3), [{"t": "THE NEW-BALL"}, {"t": "MAN", "c": "gold"}], f"{P[CH]['pp'][1]:.2f}", "IN THE POWERPLAY", "INDIA · BASE ₹2 CR", PB, scale=.95)},
    {"vo": "Wanindu Hasaranga. Not a bargain, a scarcity. Only Mumbai and Hyderabad are short of spin, and that is what makes him pricey.",
     "scene": play(HA, K(4), [{"t": "SCARCE,"}, {"t": "NOT CHEAP", "c": "gold"}], "2", "TEAMS NEED SPIN", "SRI LANKA · BASE ₹2 CR", SB, scale=.92)},
    {"vo": "Ben Stokes. The wild card. He has not played an IPL season since twenty twenty-three, so there is no recent form to judge him by. Base price, two crore. The four biggest purses can all afford a gamble.",
     "scene": play(SK, K(5), [{"t": "THE WILD"}, {"t": "CARD", "c": "gold"}], "2023", "LAST IPL SEASON", "ENGLAND · BASE ₹2 CR", RICH, scale=.9, buyers_label="BIGGEST PURSES")},
    {"vo": f"Shahrukh Khan. An Indian finisher. At the death, he strikes at {dec(BP[SH]['death'][1], 1)}, against the league's {dec(BL['death'], 1)}. Kolkata and Chennai are both thin with the bat at the death.",
     "scene": play(SH, K(6), [{"t": "THE"}, {"t": "FINISHER", "c": "gold"}], f"{BP[SH]['death'][1]:.1f}", "STRIKE RATE · DEATH", "INDIA · FINISHER", BD, scale=.95)},
    {"vo": f"Pathum Nissanka. An opener. In the powerplay, he strikes at {dec(BP[NI]['pp'][1], 1)}, against the league's {dec(BL['powerplay'], 1)}. Delhi, Kolkata and Hyderabad are all short of openers.",
     "scene": play(NI, K(7), [{"t": "THE OPENER"}, {"t": "FIX", "c": "gold"}], f"{BP[NI]['pp'][1]:.1f}", "STRIKE RATE · PP", "SRI LANKA · OPENER", BPP, scale=.95)},
    {"vo": f"Nitish Rana. The middle-order fix. In the middle overs, he strikes at {dec(BP[RA]['mid'][1], 1)}, against the league's {dec(BL['middle'], 1)}. Kolkata are the one team thin there.",
     "scene": play(RA, K(8), [{"t": "THE MIDDLE-"}, {"t": "ORDER FIX", "c": "gold"}], f"{BP[RA]['mid'][1]:.1f}", "STRIKE RATE · MIDDLE", "INDIA · MIDDLE ORDER", BM, scale=.95)},
    {"vo": f"Shimron Hetmyer. The big name, with a quiet number. At the death, he strikes at {dec(BP[HE]['death'][1], 1)}, below the league's {dec(BL['death'], 1)}. If he goes big, it is scarcity, not form.",
     "scene": play(HE, K(9), [{"t": "BIG NAME,"}, {"t": "QUIET NUMBER", "c": "gold"}], f"{BP[HE]['death'][1]:.1f}", "STRIKE RATE · DEATH", "WEST INDIES · BASE ₹2 CR", BD, scale=.95)},
    {"vo": "That is our model, an opinion, not a price. The final list is not out yet, so names can still drop. Who goes first on the sixteenth of December? Tell us in the comments.", "scene": {"type": "lab_big_text", "kicker": "BEFORE YOU QUOTE THIS", "lines": ["Our model.", "[Not a price.]", "Final list still to come."]}},
    YT_CTA,
]
SRC = ["Base prices (Rs 2 crore for Boult, Pathirana, Chahar, Hasaranga, Stokes, Hetmyer) and the 282 players on the final list (208 Indian, 74 overseas; 66 slots, 25 for overseas): the official IPL auction list of 3 Dec 2026 (TATA_IPL_2027_Auction_List_3rd_December.pdf) and the IPL media advisory (https://www.iplt20.com/news/article/tata-ipl-2027-player-auction-list-announced). Rs 2 crore also in the registered lists published on 25 Nov 2026 by KhelNow (https://khelnow.com/cricket/ipl-2027-auction-players-2-crore-price-202611) and MyKhel (https://www.mykhel.com/cricket/ipl-2027-auction-ben-stokes-to-deepak-chahar-full-list-of-rs-2-crore-base-price-players-registered-460025.html). All nine names are on the final list: Boult, Pathirana, Chahar, Hasaranga, Stokes, Hetmyer at Rs 2 crore, Nissanka Rs 75 lakh, Nitish Rana (uncapped) Rs 50 lakh, Shahrukh Khan (uncapped) Rs 30 lakh.",
       "Ben Stokes last played an IPL season in 2023: the Sportmonks cache has no balls from him after that year, and the Outlook India report of 24 Nov 2026 (https://www.outlookindia.com/sports/cricket/ben-stokes-enters-ipl-2027-auction-after-two-years) puts his last IPL appearance in April 2023; he registered at Rs 2 crore (KhelNow, MyKhel lists).",
       "Batting: strike rate by phase (powerplay overs 1-6, middle 7-15, death 16-20) for IPL 2025 and 2026, legal balls, super overs excluded, against the league average in the same phase: our own analysis of the Sportmonks ball-by-ball data. Small samples: Shahrukh Khan 51 death balls, Nissanka 139 powerplay balls (all 2026), Rana 152 middle-over balls, Hetmyer 119 death balls. Team gaps from our needs model.",
       "Economy by phase (runs per over, legal balls; powerplay = overs 1-6, death = overs 16-20, pace and spin by bowling style) for IPL 2025 and 2026, super overs excluded, against the league average in the same phase: our own analysis of the Sportmonks ball-by-ball data (analysis/ipl2027_big_bids.py). Small samples (Pathirana 143 death balls, Hasaranga 216 middle-over balls, all 2025).",
       "Purses, slots and the role gaps (capacity index under 0.70 at the death, 0.65 in the powerplay, 0.50 in spin): our needs model (analysis/ipl2027_needs.py); purses as of 17-18 Nov 2026 agree across Sportskeeda, M9 and cricketnews.com (https://www.cricketnews.com/en/cricket/news/ipl-2027-mini-auction-remaining-purse-budget/c9b5bc94e78e3e790531ef50). 'Most a team can pay' = purse minus Rs 30 lakh for each other open slot: our arithmetic.",
       "Team icons: official iplt20.com team assets, used to identify each franchise."]
TAGS = ["IPL 2027", "IPL 2027 auction", "IPL auction", "IPL mini auction 2026", "Trent Boult", "Matheesha Pathirana", "Deepak Chahar", "Wanindu Hasaranga", "Ben Stokes", "Shahrukh Khan", "Pathum Nissanka", "Nitish Rana", "Shimron Hetmyer", "IPL base price", "IPL auction targets", "IPL data", "cricket analysis", "The Third Man"]
DS = ("Who could go big at the IPL 2027 auction? Trent Boult, Matheesha Pathirana, Deepak Chahar, Wanindu Hasaranga, Ben Stokes, Shahrukh Khan, Pathum Nissanka, Nitish Rana and Shimron Hetmyer, matched to the teams that need them and the purse they hold. Our model from IPL 2025-26 ball-by-ball data: an opinion, not a price prediction.\n\n"
      "Economy is runs per over by phase against the league average. Names and base prices are from the official final list of 3 December (282 players, auction in Goa on 16 December). Small samples: Pathirana 143 death balls, Hasaranga 216 middle-over balls, Shahrukh Khan 51 death balls. Ben Stokes has no IPL numbers since 2023.\n\n#IPL2027 #IPLAuction #Shorts")
spec = {"slug": "ipl_big_bids_2027", "theme": "lab", "captions": "lab", "series": "data", "tag": "DATA STORY", "tagsub": "WHO COULD GO BIG",
        "short_gap": {".": .95, "?": 1.0, "!": .95, "default": .6}, "short_lead": .35, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
        "files": {"long": "_unused", "short": "x"}, "thumb": {"kicker": "IPL 2027 AUCTION", "lines": [{"t": "WHO COULD"}, {"t": "GO BIG?", "c": "gold"}], "hero": "66", "herosize": 520},
        "ig_cover": {"lines": [{"t": "WHO COULD"}, {"t": "GO BIG?", "c": "gold"}], "sub": "IPL 2027 AUCTION", "hero": "66"}, "sources": SRC, "short": short,
        "yt": {"short": {"title": "IPL 2027 Auction: 9 Players Who Could Go Big | Data Story Ep 20 #Shorts", "description": DS, "tags": TAGS}}}
c.save(spec); voice_lint.fix_spec(spec)
json.dump(spec, open("specs/ipl_big_bids_2027.json", "w"), ensure_ascii=False, indent=1)
print("wrote specs/ipl_big_bids_2027.json", voice_lint.check_spec(spec, ("short",)) or "voice lint clean", "|", sum(len(x["vo"].split()) for x in short), "words")
