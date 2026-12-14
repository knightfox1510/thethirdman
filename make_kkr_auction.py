"""Builds specs/ipl_kkr_auction_2027.json: Data Stories Ep26, 'Kolkata Knight Riders IPL 2027 auction preview' (vertical Short + IG version). Same look and structure as make_lsg_auction.py.
Inputs: data/provenance/kkr_auction.json (analysis/team_auction.py KKR ...), ipl2027_needs.json, data/ipl2027/pool.json. Retentions/purse/slots: press lists (5 Dec 2026); sets/base prices: official IPL list of 3 Dec 2026."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from dataops import verify as V
from variants import YT_CTA
from make_mi_auction_helpers import w, dec, hund

M = json.load(open("data/provenance/kkr_auction.json")); ND = json.load(open("data/provenance/ipl2027_needs.json"))["teams"]
B, BA, BW, PL = M["bowl"], M["bat"], M["bat_who"], M["players"]
rows_ = json.load(open("data/ipl2027/pool.json")); POOL = {r["name"]: r for r in (rows_ if isinstance(rows_, list) else rows_["pool"])}
c = V.Claims("ipl_kkr_auction_2027"); SM, OF, CN = "sportmonks", "iplt20_list", "cricketnews"
c.check("KKR purse (cr)", 41.65, {"sportskeeda": 41.65, "m9": 41.65, CN: 41.65}); c.check("KKR open places", 8, {"squad_list": 8, "arith": 25 - 17}); c.check("KKR open overseas places", 3, {"squad_list": 3, "press": 3}); c.check("KKR retained", 17, {"squad_list": 17, "press": 17})
for ph in ("powerplay", "middle", "death"):
    c.check(f"KKR bowling rank {ph} IPL 2026", B[ph]["rank"], {SM: B[ph]["rank"]}, scope="archive"); c.check(f"KKR batting rank {ph}", BA[ph]["rank"], {SM: BA[ph]["rank"]}, scope="archive")
c.check("share of KKR powerplay balls faced by departed batters (%)", BW["powerplay"]["gone_pct"], {SM: BW["powerplay"]["gone_pct"]}, scope="archive")
c.check("KKR vs pace strike rate", M["vs_pace"]["mi"], {SM: M["vs_pace"]["mi"]}, scope="archive"); c.check("KKR vs pace rank", M["vs_pace"]["rank"], {SM: M["vs_pace"]["rank"]}, scope="archive"); c.check("KKR vs spin strike rate", M["vs_spin"]["mi"], {SM: M["vs_spin"]["mi"]}, scope="archive")
PB = {"Jake Fraser-McGurk": (206.9, 144, 184.2), "Pathum Nissanka": (169.1, 139, 178.9), "Abishek Porel": (150.4, 248, 160.0), "Karun Nair": (159.7, 72, 166.3), "Nitish Rana": (130.2, 129, 148.6)}
for n, (pp, b, vp) in PB.items(): c.check(f"{n} powerplay strike rate 2024-26", pp, {SM: pp}, scope="archive"); c.check(f"{n} strike rate vs pace 2024-26", vp, {SM: vp}, scope="archive")
c.check("Rana middle-overs strike rate 2024-26", 160.5, {SM: 160.5}, scope="archive"); c.check("league pace strike rate 2024-26", 157.2, {SM: 157.2}, scope="archive")
c.check("Boult IPL powerplay economy 2024-26", PL["Trent Boult"]["powerplay"][1], {SM: PL["Trent Boult"]["powerplay"][1]}, scope="archive"); c.check("league powerplay economy 2024-26", M["league_econ_2024_26"]["powerplay"], {SM: M["league_econ_2024_26"]["powerplay"]}, scope="archive")
c.check("Pathirana IPL death economy 2024-26", PL["Matheesha Pathirana"]["death"][1], {SM: PL["Matheesha Pathirana"]["death"][1]}, scope="archive"); c.check("league death economy 2024-26", M["league_econ_2024_26"]["death"], {SM: M["league_econ_2024_26"]["death"]}, scope="archive")
for n in ("Jake Fraser-McGurk", "Pathum Nissanka", "Abishek Porel", "Karun Nair", "Nitish Rana", "Trent Boult", "Matheesha Pathirana", "Ben Stokes"):
    r = POOL[n]; c.check(f"{n} base price (lakh)", r["base_lakh"], {OF: r["base_lakh"]}, scope="archive"); c.check(f"{n} auction set", r["set"], {OF: r["set"]}, scope="archive")
c.check("Pathirana IPL matches in 2026", POOL["Matheesha Pathirana"]["m26"], {OF: POOL["Matheesha Pathirana"]["m26"]}, scope="archive"); c.check("Boult IPL matches in 2026", POOL["Trent Boult"]["m26"], {OF: POOL["Trent Boult"]["m26"]}, scope="archive")
c.check("Stokes IPL matches", 45, {OF: 45, "press": 45}); c.check("Stokes last IPL season", 2023, {SM: 2023, "press": 2023})
assert B["middle"]["rank"] == 1 and B["death"]["rank"] == 2 and B["powerplay"]["rank"] == 6 and BA["powerplay"]["rank"] == 9 and M["vs_pace"]["rank"] == 10 and abs(M["vs_spin"]["mi"] - M["vs_spin"]["lg"]) < 1
assert PB["Jake Fraser-McGurk"][0] > PB["Pathum Nissanka"][0] > PB["Karun Nair"][0] > PB["Abishek Porel"][0]
CUT = "data/licensed/cut/"
def rows(ph):
    nm = {"Ajinkya Rahane": "RAHANE", "Finn Allen": "ALLEN", "Angkrish Raghuvanshi": "ANGKRISH", "Cameron Green": "GREEN", "Manish Pandey": "PANDEY", "Tim Seifert": "SEIFERT", "Sunil Narine": "NARINE", "Rovman Powell": "POWELL", "Rinku Singh": "RINKU", "Ramandeep Singh": "RAMANDEEP", "Tejasvi Dahiya": "DAHIYA", "Anukul Roy": "ANUKUL"}
    return [{"s": nm[x["n"]], "b": x["b"], "e": x["e"], "gone": x["gone"]} for x in BW[ph]["rows"]]
RET = [("ANGKRISH", "AR", "BATTER", 0, "angkrish_raghuvanshi"), ("ANUKUL", "AR", "ALL-ROUND", 0, "anukul_roy"), ("GREEN", "CG", "ALL-ROUND", 1, "cameron_green"), ("ALLEN", "FA", "BATTER", 1, "finn_allen"), ("HARSHIT", "HR", "BOWLER", 0, "harshit_rana_kkr"),
       ("TYAGI", "KT", "BOWLER", 0, "kartik_tyagi"), ("PANDEY", "MP", "BATTER", 0, "manish_pandey"), ("SOLANKI", "PS", "BOWLER", 0, "prashant_solanki"), ("RAMANDEEP", "RS", "ALL-ROUND", 0, "ramandeep_singh"), ("RINKU", "RS", "BATTER", 0, "rinku_singh"),
       ("POWELL", "RP", "BATTER", 1, "rovman_powell"), ("RANJAN", "SR", "ALL-ROUND", 0, "sarthak_ranjan"), ("DUBEY", "SD", "BOWLER", 0, "saurabh_dubey"), ("NARINE", "SN", "ALL-ROUND", 1, "sunil_narine"), ("SEIFERT", "TS", "KEEPER", 1, "tim_seifert"),
       ("ARORA", "VA", "BOWLER", 0, "vaibhav_arora"), ("VARUN", "VC", "BOWLER", 0, "varun_chakravarthy")]
assert len(RET) == 17 and sum(r[3] for r in RET) == 5
ret = [{"n": n, "i": i, "r": r, "o": o, **({"img": CUT + f + "_ipl.png"} if f else {})} for n, i, r, o, f in RET]
bq = lambda k: f"{B[k]['mi']:.2f}"
short = [
    {"vo": f"Kolkata have the second biggest purse in the auction. {dec(41.65)} crore. {w(8).capitalize()} places to fill. But their bowling was not the problem. So where does it hurt?",
     "scene": {"type": "ap_purse", "backdrop": "dusk", "kicker": "THE PURSE", "from": 0, "to": 41.65, "sub": "SECOND BIGGEST OF ALL", "chips": [["8", "PLACES TO FILL"], ["3", "OVERSEAS SPOTS"]], "lines": [{"t": "WHERE DOES"}, {"t": "IT HURT?", "c": "gold"}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 1.4}]},
    {"vo": f"{w(17).capitalize()} players are kept. {w(8).capitalize()} places are open, and three can go to overseas players.",
     "scene": {"type": "ap_slots", "retained": ret, "open": 8, "overseas_open": 3}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": "Look at the split. With the ball, Kolkata were first in the middle overs and second at the death. With the bat, ninth in the powerplay, and eighth in the middle.",
     "scene": {"type": "ap_phase", "lines": [{"t": "GREAT BALL,"}, {"t": "WEAK START", "c": "gold"}], "ov": ["1-6", "7-15", "16-20"],
               "bowl": {k: {"mi": B[k]["mi"], "rank": B[k]["rank"], "lg": B[k]["lg"]} for k in B}, "bat": {k: {"mi": BA[k]["mi"], "rank": BA[k]["rank"], "lg": B[k]["lg"]} for k in BA}}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"And the opener has gone. Rahane faced {w(BW['powerplay']['rows'][0]['b'])} powerplay balls last year. That is {w(round(BW['powerplay']['gone_pct']))} percent of Kolkata's powerplay, gone.",
     "scene": {"type": "ap_who", "lines": [{"t": "THE OPENER"}, {"t": "IS GONE", "c": "gold"}], "pct": BW["powerplay"]["gone_pct"], "word": "BALLS FACED", "unit": "STRIKE RATE UNDER EACH NAME", "of_line": "OF KKR'S POWERPLAY BALLS", "by_line": "WERE FACED BY MEN",
               "bars": [{"label": "POWERPLAY · IPL 2026", "balls": BW["powerplay"]["balls"], "rows": rows("powerplay")}, {"label": "MIDDLE OVERS · IPL 2026", "balls": BW["middle"]["balls"], "rows": rows("middle")}],
               "gone_names": "RAHANE", "arsh": f"POWERPLAY RUN RATE {BA['powerplay']['mi']:.2f} · 9TH OF 10"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 5.5}]},
    {"vo": f"Two myths. The bowling needs repair? Mostly not. Economy {dec(B['middle']['mi'])} in the middle overs, league {dec(B['middle']['lg'])}. {dec(B['death']['mi'])} at the death, league {dec(B['death']['lg'])}. And they cannot hit pace? True. They scored at {hund(M['vs_pace']['mi'])} against it, the lowest of all ten teams. League average, {hund(M['vs_pace']['lg'])}. Against spin, level with the league.",
     "scene": {"type": "ap_myth", "lines": [{"t": "TWO MYTHS"}, {"t": "TESTED", "c": "gold"}], "myths": [
         {"kind": "bars", "claim": "THE BOWLING NEEDS REPAIR", "stamp": "NOT REALLY", "scol": "amber", "rows": [{"n": "MIDDLE", "v": B["middle"]["mi"], "lg": B["middle"]["lg"]}, {"n": "DEATH", "v": B["death"]["mi"], "lg": B["death"]["lg"]}], "foot": "ECONOMY · IPL 2026 · TICK = LEAGUE · LOWER IS BETTER"},
         {"kind": "bars", "claim": "THEY CAN'T HIT PACE", "stamp": "CONFIRMED", "rows": [{"n": "VS PACE", "v": M["vs_pace"]["mi"], "lg": M["vs_pace"]["lg"]}, {"n": "VS SPIN", "v": M["vs_spin"]["mi"], "lg": M["vs_spin"]["lg"]}], "foot": f"STRIKE RATE · IPL 2026 · TICK = LEAGUE ({M['vs_pace']['lg']:.0f} PACE, {M['vs_spin']['lg']:.0f} SPIN)"}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.2}, {"kind": "stamp", "at": 7.0}]},
    {"vo": f"So, the shopping list. An opener: Fraser-McGurk, strike rate {hund(206.9)} in the powerplay. A steadier one: Nissanka, {hund(169.1)}. And a cheap keeper: Porel, {hund(150.4)}.",
     "scene": {"type": "ap_cards", "lines": [{"t": "THE"}, {"t": "SHOPPING LIST", "c": "gold"}], "cards": [
         {"img": CUT + "fraser_mcgurk_dc.png", "sc": 1.0, "name": "FRASER-McGURK", "tag": "AUSTRALIA · OPENER · SET 1", "v": 206.9, "dec": 1, "vl": "IPL POWERPLAY STRIKE RATE 2024-26 · 144 BALLS", "price": "BASE ₹2 CR", "note": "VS PACE 184 · LEAGUE 157"},
         {"img": CUT + "nissanka_sl.png", "name": "NISSANKA", "tag": "SRI LANKA · OPENER · SET 1", "v": 169.1, "dec": 1, "vl": "IPL POWERPLAY STRIKE RATE 2024-26 · 139 BALLS", "price": "BASE ₹75 LAKH", "note": "VS PACE 179 · 10 MATCHES IN 2026", "sc": 1.0},
         {"img": CUT + "porel_dc.png", "ini": "AP", "full": True, "name": "ABISHEK POREL", "tag": "INDIA · KEEPER · LEFT-HANDER · SET 8", "v": 150.4, "dec": 1, "vl": "IPL POWERPLAY STRIKE RATE 2024-26 · 248 BALLS", "price": "BASE ₹40 LAKH", "note": "UNCAPPED · VS PACE 160"}], "foot": "BASE PRICES FROM THE OFFICIAL LIST"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 3.0}]},
    {"vo": "Money is not the problem. Two openers and a keeper take a small slice of the purse. A new-ball bowler on top uses all three overseas places. And a Stokes bid leaves no room for the second opener.",
     "scene": {"type": "ap_split", "lines": [{"t": "ONE PURSE,"}, {"t": "THREE PLANS", "c": "gold"}], "purse": 41.65, "foot": "ILLUSTRATIVE PRICES · NOT PREDICTIONS · THREE OVERSEAS PLACES", "scenarios": [
         {"name": "THE OPENER PLAN", "sub": "FRASER-McGURK + NISSANKA + POREL", "seg": [{"l": "FRASER-McGURK", "cr": 7.0}, {"l": "NISSANKA", "cr": 4.0, "col": (120, 220, 170)}, {"l": "POREL", "cr": 1.5, "col": (240, 190, 70)}], "slots": 5},
         {"name": "THE NEW-BALL ADD-ON", "sub": "OPENER + NISSANKA + BOULT", "seg": [{"l": "FRASER-McGURK", "cr": 7.0}, {"l": "NISSANKA", "cr": 4.0, "col": (120, 220, 170)}, {"l": "BOULT", "cr": 7.0, "col": (255, 180, 90)}], "slots": 5, "flag": "NO OVERSEAS LEFT"},
         {"name": "THE STOKES ROUTE", "sub": "IF STOKES GOES FOR ₹10 CR", "seg": [{"l": "STOKES", "cr": 10.0, "col": (255, 130, 140)}, {"l": "FRASER-McGURK", "cr": 7.0}, {"l": "BOULT", "cr": 7.0, "col": (255, 180, 90)}], "slots": 5, "flag": "NO OVERSEAS LEFT"}]}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"Two long shots. Boult, {dec(PL['Trent Boult']['powerplay'][1])} in the powerplay, league {dec(M['league_econ_2024_26']['powerplay'])}, but five IPL matches last year. And Pathirana, their own release, {dec(PL['Matheesha Pathirana']['death'][1])} at the death, one match.",
     "scene": {"type": "ap_cards", "lines": [{"t": "THE"}, {"t": "LONG SHOTS", "c": "gold"}], "cards": [
         {"img": CUT + "boult_mi_tight.png", "name": "BOULT", "tag": "NEW ZEALAND · NEW BALL · SET 4", "v": PL["Trent Boult"]["powerplay"][1], "vl": f"IPL POWERPLAY ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['powerplay']:.2f}", "price": "BASE ₹2 CR", "note": "5 IPL MATCHES IN 2026", "sc": 1.0},
         {"img": CUT + "pathirana_sl.png", "name": "PATHIRANA", "tag": "SRI LANKA · DEATH BOWLER · SET 4", "v": PL["Matheesha Pathirana"]["death"][1], "vl": f"IPL DEATH ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['death']:.2f}", "price": "BASE ₹2 CR", "note": "1 IPL MATCH IN 2026 · KKR RELEASE", "sc": 1.0}], "foot": "SMALL SAMPLES IN 2026 · PREVIOUS SEASONS SHOWN"}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"Two cheap bets. Karun Nair, seventy-five lakh, {hund(166.3)} against pace. And Nitish Rana, fifty lakh, {hund(160.5)} in the middle overs.",
     "scene": {"type": "ap_cards", "lines": [{"t": "TWO CHEAP"}, {"t": "BETS", "c": "gold"}], "cards": [
         {"img": CUT + "karun_nair_ipl.png", "name": "KARUN NAIR", "tag": "INDIA · BATTER · SET 1", "v": 166.3, "dec": 1, "vl": "STRIKE RATE VS PACE · IPL 2024-26 · 86 BALLS", "price": "BASE ₹75 LAKH", "note": "2 IPL MATCHES IN 2026"},
         {"img": CUT + "rana_kkr.png", "name": "NITISH RANA", "tag": "INDIA · LEFT-HANDER · SET 6", "v": 160.5, "dec": 1, "vl": "MIDDLE-OVERS STRIKE RATE · IPL 2024-26 · 172 BALLS", "price": "BASE ₹50 LAKH", "note": "UNCAPPED · 9 IPL MATCHES IN 2026"}], "foot": "SMALL SAMPLES"}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": "Order matters. The openers all come in set one, first thing. Pace is set four. Rana is set six. Porel, set eight.",
     "scene": {"type": "ap_sets", "lines": [{"t": "WHEN THEY"}, {"t": "COME UP", "c": "gold"}], "foot": "39 SETS · AUCTION IN GOA · 16 DECEMBER", "sets": [
         {"n": 1, "label": "CAPPED BATTERS", "who": "FRASER-McGURK · NISSANKA · KARUN"}, {"n": 2, "label": "ALL-ROUNDERS", "who": "STOKES"}, {"n": 4, "label": "CAPPED PACE", "who": "BOULT · PATHIRANA"},
         {"n": 6, "label": "UNCAPPED BATTERS", "who": "RANA"}, {"n": 8, "label": "UNCAPPED KEEPERS", "who": "POREL"}]}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"The wild card is Ben Stokes. Two crore base, forty-five IPL games, none since twenty twenty-three. Kolkata hold five overseas players, and three places are left. Would he open?",
     "scene": {"type": "ap_wild", "img": CUT + "stokes_ball.png", "name": "BEN STOKES", "sc": 1.0, "chips": ["BASE ₹2 CR", "45 IPL GAMES", "LAST IPL: 2023"], "foot": "KKR: 5 OVERSEAS KEPT · 3 PLACES LEFT",
               "purses": [{"t": "LSG", "cr": 47.45}, {"t": "KKR", "cr": 41.65, "me": True}, {"t": "SRH", "cr": ND["SRH"]["purse_cr"]}, {"t": "MI", "cr": 30.25}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.2}]},
    {"vo": "So Kolkata's list, in order. An opener. A steady second. A keeper. Do you agree? Tell us in the comments.",
     "scene": {"type": "ap_verdict", "lines": [{"t": "KKR'S AUCTION"}, {"t": "IN ONE LIST", "c": "gold"}], "items": [{"t": "A POWERPLAY OPENER", "s": "FRASER-McGURK · NISSANKA"}, {"t": "A PACE-HITTER", "s": "KARUN NAIR · RANA"}, {"t": "A KEEPER", "s": "POREL"}], "ask": "WHO WOULD YOU BUY?"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.5}]},
    YT_CTA,
]
SRC = ["Retentions, purse (Rs 41.65 crore, second biggest), 8 open places and 3 overseas places: press retention lists (Nov-Dec 2026); purse also agrees across Sportskeeda, M9 and cricketnews.com.",
       "Auction sets, base prices, IPL match counts and uncapped status: the official IPL auction list of 3 Dec 2026 (282 players, 39 sets, Goa, 16 Dec 2026), with base prices also in the KhelNow and MyKhel lists and cricketnews.com.",
       "Kolkata's 2026 bowling and batting by phase (powerplay overs 1-6, middle 7-15, death 16-20), who faced those balls, strike rate against pace and spin, and strike rates and economies for IPL 2024-26: our own analysis of the Sportmonks ball-by-ball data (analysis/team_auction.py); legal balls, super overs excluded, ranks among the ten teams. Small samples: Fraser-McGurk 144 powerplay balls, Karun Nair 86 balls against pace.",
       "Prices in the split scenarios are illustrative, not predictions. Purses of Lucknow, Hyderabad and Mumbai: our needs model (analysis/ipl2027_needs.py). Stokes last played an IPL season in 2023 (our data; Outlook India, 24 Nov 2026)."]
TAGS = ["Kolkata Knight Riders", "KKR", "IPL 2027", "IPL 2027 auction", "IPL auction", "KKR auction", "KKR auction preview", "Jake Fraser-McGurk", "Pathum Nissanka", "Abishek Porel", "Karun Nair", "Nitish Rana", "Trent Boult", "Ben Stokes", "IPL data", "cricket analysis", "The Third Man"]
DSC = ("Kolkata Knight Riders IPL 2027 auction preview: Rs 41.65 crore, eight places, three overseas spots. The best middle-overs bowling in the league in 2026, second at the death, but ninth in the batting powerplay and the worst against pace. Who left, what they can afford, and the shopping list: Fraser-McGurk, Nissanka, Porel, plus Boult and Pathirana as long shots.\n\n"
       "Phase economies and strike rates are our analysis (IPL 2026, and 2024-26 for players). Small samples: Fraser-McGurk 144 powerplay balls, Pathirana one IPL match in 2026. Prices in the plans are illustrative.\n\nSources:\n" + "\n".join("- " + s for s in SRC) + "\n\n#KKR #IPL2027 #IPLAuction #KolkataKnightRiders #Cricket")
import ap_core_data; DSC = ap_core_data.apply(short, "kkr", SRC, DSC)
_sc = [b for b in short if "scene" in b]
for _i, _b in enumerate(_sc):
    _b["scene"].setdefault("backdrop", "night"); _b["scene"]["pill"] = "KKR AUCTION PREVIEW"; _b["scene"]["team"] = "KKR"
    _b["scene"]["look"] = "v2"; _b["scene"]["step"] = [_i, len(_sc)]   # city look (owner, 12 Dec 2026)
spec = {"slug": "ipl_kkr_auction_2027", "theme": "lab", "captions": "lab", "series": "data", "tag": "DATA STORY", "tagsub": "KKR AUCTION PREVIEW",
        "short_gap": {".": .95, "?": 1.0, "!": .95, "default": .6}, "short_lead": .35, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
        "files": {"long": "_unused", "short": "x"}, "thumb": {"kicker": "IPL 2027 AUCTION", "lines": [{"t": "WHERE DOES"}, {"t": "KKR HURT?", "c": "gold"}], "hero": "41.65", "herosize": 400},
        "ig_cover": {"lines": [{"t": "WHERE DOES"}, {"t": "KKR HURT?", "c": "gold"}], "sub": "IPL 2027 AUCTION", "hero": "41.65"}, "sources": SRC, "short": short,
        "yt": {"short": {"title": "Kolkata Knight Riders: Where Does the IPL 2027 Auction Hurt? | Data Story Ep 26 #Shorts", "description": DSC, "tags": TAGS}}}
c.save(spec); voice_lint.fix_spec(spec)
json.dump(spec, open("specs/ipl_kkr_auction_2027.json", "w"), ensure_ascii=False, indent=1)
print("wrote specs/ipl_kkr_auction_2027.json", voice_lint.check_spec(spec, ("short",)) or "voice lint clean", "|", sum(len(x["vo"].split()) for x in short), "words")
