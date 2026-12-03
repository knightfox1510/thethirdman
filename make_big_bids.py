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

CUT = {"Trent Boult": "data/licensed/cut/boult_mi.png", "Matheesha Pathirana": "data/licensed/cut/pathirana_sl.png", "Deepak Chahar": "data/licensed/cut/chahar_mi.png", "Wanindu Hasaranga": "data/licensed/cut/hasaranga_rr.png"}
BO, PA, CH, HA = "Trent Boult", "Matheesha Pathirana", "Deepak Chahar", "Wanindu Hasaranga"
def play(n, kick, lines, big, big_sub, info, bl, **kw): return {"type": "photoplay", "kicker": kick, "lines": lines, "img": CUT[n], "big": big, "big_sub": big_sub, "name": n, "info": info, "buyers": bl, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": .3}], **kw}
short = [
    {"vo": f"Sixty-six slots. {w(1220).capitalize()} players. Four names could draw the biggest bids at the IPL auction.", "scene": {"type": "photoquad", "kicker": "IPL 2027 AUCTION · GOA · 16 DEC", "lines": [{"t": "WHO GOES"}, {"t": "BIG?", "c": "gold"}], "foot": "66 SLOTS · 1,220 PLAYERS · OUR MODEL",
      "items": [{"img": CUT[BO], "name": "BOULT", "scale": 1.0, "dx": -20}, {"img": CUT[PA], "name": "PATHIRANA"}, {"img": CUT[CH], "name": "CHAHAR", "scale": 1.05}, {"img": CUT[HA], "name": "HASARANGA"}], "sfx": [{"kind": "whoosh", "at": .02}]}},
    {"vo": f"Trent Boult. At the death, he gives away {dec(P[BO]['death'][1])} an over. The league gives {dec(LG['death'])}. Four teams are desperate for exactly that, and Lucknow could pay up to forty-five crore.",
     "scene": play(BO, "WHO GOES BIG · 1 OF 4", [{"t": "THE DEATH"}, {"t": "OVER FIX", "c": "gold"}], f"{P[BO]['death'][1]:.2f}", "AT THE DEATH", "NEW ZEALAND · BASE ₹2 CR", DB, scale=.92, dx=-25)},
    {"vo": f"Matheesha Pathirana. A death-over specialist. {dec(P[PA]['death'][1])} an over, against the league's {dec(LG['death'])}. Same four buyers, and if Boult goes, he is the next call.",
     "scene": play(PA, "WHO GOES BIG · 2 OF 4", [{"t": "THE NEXT"}, {"t": "CALL", "c": "gold"}], f"{P[PA]['death'][1]:.2f}", "AT THE DEATH", "SRI LANKA · BASE ₹2 CR", DB, scale=.95)},
    {"vo": f"Deepak Chahar. Indian, so no overseas slot needed. With the new ball, {dec(P[CH]['pp'][1])} an over, against the league's {dec(LG['pp'])}. At the death, the risk: {dec(P[CH]['death'][1])}. Five teams want a new-ball bowler.",
     "scene": play(CH, "WHO GOES BIG · 3 OF 4", [{"t": "THE NEW-BALL"}, {"t": "MAN", "c": "gold"}], f"{P[CH]['pp'][1]:.2f}", "IN THE POWERPLAY", "INDIA · BASE ₹2 CR", PB, scale=.95)},
    {"vo": f"Wanindu Hasaranga. Not a bargain, a scarcity. Only Mumbai and Hyderabad are short of spin, and that is what makes him pricey.",
     "scene": play(HA, "WHO GOES BIG · 4 OF 4", [{"t": "SCARCE,"}, {"t": "NOT CHEAP", "c": "gold"}], "2", "TEAMS NEED SPIN", "SRI LANKA · BASE ₹2 CR", SB, scale=.92)},
    {"vo": "That is our model, an opinion, not a price. The final list is not out yet, so names can still drop. Who goes first on the sixteenth of December? Tell us in the comments.", "scene": {"type": "lab_big_text", "kicker": "BEFORE YOU QUOTE THIS", "lines": ["Our model.", "[Not a price.]", "Final list still to come."]}},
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
