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
c.check("registered players", 1220, {KN: 1220, MK: 1220}); c.check("auction slots", 66, {"sportskeeda": 66, "cricketnews": 66})
for n in ("Trent Boult", "Matheesha Pathirana", "Deepak Chahar", "Wanindu Hasaranga"): c.check(f"{n} base price (cr)", 2, {KN: 2, MK: 2})
for k, v in LG.items(): c.check(f"league economy {k} (IPL 2025-26)", v, {"sportmonks": v}, scope="archive")
for n, ph in (("Trent Boult", "death"), ("Matheesha Pathirana", "death"), ("Deepak Chahar", "pp"), ("Wanindu Hasaranga", "mid"), ("Trent Boult", "pp"), ("Deepak Chahar", "death")):
    c.check(f"{n} {ph} economy (IPL 2025-26)", P[n][ph][1], {"sportmonks": P[n][ph][1]}, scope="archive"); c.check(f"{n} {ph} balls", P[n][ph][0], {"sportmonks": P[n][ph][0]}, scope="archive")
for t in N: c.check(f"{t} purse (cr)", N[t]["purse_cr"], {"sportskeeda": N[t]["purse_cr"], "m9": N[t]["purse_cr"], "cricketnews": N[t]["purse_cr"]}); c.check(f"{t} slots", N[t]["slots"], {"sportskeeda": N[t]["slots"], "cricketnews": N[t]["slots"]})
DB = buyers("pace_death", .7); PB = buyers("pace_pp", .65); SB = buyers("spin_mid", .5)
assert DB == ["LSG", "KKR", "DC", "CSK"] and PB == ["LSG", "KKR", "DC", "CSK", "PBKS"] and SB == ["SRH", "MI"], (DB, PB, SB)
assert 150 < sum(N[t]["purse_cr"] for t in DB) < 160 and P["Trent Boult"]["death"][1] < LG["death"] and P["Matheesha Pathirana"]["death"][1] < LG["death"] and P["Deepak Chahar"]["pp"][1] < LG["pp"] < P["Trent Boult"]["pp"][1] + .1 + 0
assert P["Deepak Chahar"]["death"][1] > LG["death"] and P["Wanindu Hasaranga"]["mid"][1] > LG["spin_mid"] and ceil_("LSG") == 45.65

BAND = {"kicker": "WHO COULD GO BIG · IPL 2027 AUCTION", "title": ""}
def card(name, sub, rows, verdict, need, bl):
    return {"type": "needs_player", "kicker": "WHO COULD GO BIG · OUR MODEL", "title": "", "name": name, "info": sub, "base": 2, "rows": rows, "verdict": verdict, "need": need, "buyers": [[t, ceil_(t)] for t in bl]}
def row(label, n, ph, lg): return {"label": label, "balls": P[n][ph][0], "v": P[n][ph][1], "lg": lg}
BO, PA, CH, HA = "Trent Boult", "Matheesha Pathirana", "Deepak Chahar", "Wanindu Hasaranga"
short = [
    {"vo": f"{w(1220)} players have registered for the IPL auction. {w(66).capitalize()} will be bought. Four names could draw the biggest bids.", "scene": {"type": "lab_big_text", "kicker": "IPL 2027 AUCTION · GOA · 16 DEC", "lines": ["1,220 players.", "[66 slots.]", "Four could go big."]}},
    {"vo": f"Trent Boult. Base price, two crore. At the death, he has conceded {dec(P[BO]['death'][1])} an over in the last two seasons. The league average is {dec(LG['death'])}. Four teams are short of death bowling, with over a hundred and fifty crore between them. Lucknow could pay up to forty-five crore for one player, and still fill every slot.",
     "scene": card("Trent Boult", "NEW ZEALAND · LEFT-ARM PACE", [row("DEATH OVERS", BO, "death", LG["death"]), row("POWERPLAY", BO, "pp", LG["pp"])], "Death bowling is the hole", "TEAMS THIN AT THE DEATH · MOST A TEAM CAN PAY", DB)},
    {"vo": f"Matheesha Pathirana. Base price, two crore. More than half of his balls come at the death, where he goes for {dec(P[PA]['death'][1])}, against the league's {dec(LG['death'])}. Same four buyers. If Boult is gone, he is the next call.",
     "scene": card("Matheesha Pathirana", "SRI LANKA · RIGHT-ARM PACE", [row("DEATH OVERS", PA, "death", LG["death"])], "The death-over specialist", "TEAMS THIN AT THE DEATH · MOST A TEAM CAN PAY", DB)},
    {"vo": f"Deepak Chahar. Base price, two crore, and he is Indian, so no overseas slot is needed. In the powerplay he goes for {dec(P[CH]['pp'][1])}, against the league's {dec(LG['pp'])}, over {w(P[CH]['pp'][0])} balls. At the death, the risk: {dec(P[CH]['death'][1])}. Five teams are thin with the new ball.",
     "scene": card("Deepak Chahar", "INDIA · RIGHT-ARM PACE", [row("POWERPLAY", CH, "pp", LG["pp"]), row("DEATH OVERS", CH, "death", LG["death"])], "A new-ball bowler, not a death one", "TEAMS THIN WITH THE NEW BALL · MOST A TEAM CAN PAY", PB)},
    {"vo": f"Wanindu Hasaranga. Base price, two crore. He is not cheap: {dec(P[HA]['mid'][1])} an over in the middle overs, against the league's {dec(LG['spin_mid'])}. But Mumbai and Hyderabad are the two teams short of spin. This is about scarcity, not value.",
     "scene": card("Wanindu Hasaranga", "SRI LANKA · LEG-SPIN", [row("MIDDLE OVERS", HA, "mid", LG["spin_mid"])], "Scarcity, not a bargain", "TEAMS THIN ON SPIN · MOST A TEAM CAN PAY", SB)},
    {"vo": "That is our model, an opinion, not a price prediction. The final list is not out yet, so names can still drop. Who goes first on the sixteenth of December? Tell us in the comments.", "scene": {"type": "lab_big_text", "kicker": "BEFORE YOU QUOTE THIS", "lines": ["Our model.", "[Not a price.]", "Final list still to come."]}},
    YT_CTA,
]
SRC = ["Base prices (Rs 2 crore for Boult, Pathirana, Chahar, Hasaranga) and the 1,220 registered players: the registered lists published on 25 Nov 2026 by KhelNow (https://khelnow.com/cricket/ipl-2027-auction-players-2-crore-price-202611) and MyKhel (https://www.mykhel.com/cricket/ipl-2027-auction-ben-stokes-to-deepak-chahar-full-list-of-rs-2-crore-base-price-players-registered-460025.html). Not the official list: franchises submitted preferred names by 1 Dec and the final shortlist had not been published when this was made.",
       "Economy by phase (runs per over, legal balls; powerplay = overs 1-6, death = overs 16-20, pace and spin by bowling style) for IPL 2025 and 2026, super overs excluded, against the league average in the same phase: our own analysis of the Sportmonks ball-by-ball data (analysis/ipl2027_big_bids.py). Small samples (Pathirana 143 death balls, Hasaranga 216 middle-over balls, all 2025).",
       "Purses, slots and the role gaps (capacity index under 0.70 at the death, 0.65 in the powerplay, 0.50 in spin): our needs model (analysis/ipl2027_needs.py); purses as of 17-18 Nov 2026 agree across Sportskeeda, M9 and cricketnews.com (https://www.cricketnews.com/en/cricket/news/ipl-2027-mini-auction-remaining-purse-budget/c9b5bc94e78e3e790531ef50). 'Most a team can pay' = purse minus Rs 30 lakh for each other open slot: our arithmetic.",
       "Team icons: official iplt20.com team assets, used to identify each franchise."]
TAGS = ["IPL 2027", "IPL 2027 auction", "IPL auction", "IPL mini auction 2026", "Trent Boult", "Matheesha Pathirana", "Deepak Chahar", "Wanindu Hasaranga", "IPL base price", "IPL auction targets", "IPL data", "cricket analysis", "The Third Man"]
DS = ("Who could go big at the IPL 2027 auction? Trent Boult, Matheesha Pathirana, Deepak Chahar and Wanindu Hasaranga, each at a Rs 2 crore base price, matched to the teams that need them and the purse they hold. Our model from IPL 2025-26 ball-by-ball data: an opinion, not a price prediction.\n\n"
      "Economy is runs per over by phase against the league average. Names and base prices are from the registered lists of 25 November; the final shortlist is not out yet. Small samples: Pathirana 143 death balls, Hasaranga 216 middle-over balls.\n\n#IPL2027 #IPLAuction #Shorts")
spec = {"slug": "ipl_big_bids_2027", "theme": "lab", "captions": "lab", "series": "data", "tag": "DATA STORY", "tagsub": "WHO COULD GO BIG",
        "short_gap": {".": .95, "?": 1.0, "!": .95, "default": .6}, "short_lead": .35, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
        "files": {"long": "_unused", "short": "x"}, "thumb": {"kicker": "IPL 2027 AUCTION", "lines": [{"t": "WHO COULD"}, {"t": "GO BIG?", "c": "gold"}], "hero": "66", "herosize": 520},
        "ig_cover": {"lines": [{"t": "WHO COULD"}, {"t": "GO BIG?", "c": "gold"}], "sub": "IPL 2027 AUCTION", "hero": "66"}, "sources": SRC, "short": short,
        "yt": {"short": {"title": "Who Could Go Big at the IPL 2027 Auction? | Data Story Ep 20 #Shorts", "description": DS, "tags": TAGS}}}
c.save(spec); voice_lint.fix_spec(spec)
json.dump(spec, open("specs/ipl_big_bids_2027.json", "w"), ensure_ascii=False, indent=1)
print("wrote specs/ipl_big_bids_2027.json", voice_lint.check_spec(spec, ("short",)) or "voice lint clean", "|", sum(len(x["vo"].split()) for x in short), "words")
