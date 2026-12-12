"""Builds specs/ipl_rr_auction_2027.json: Data Stories Ep32, 'Rajasthan Royals IPL 2027 auction preview' (vertical Short + IG version). Same look and structure as make_lsg_auction.py.
Inputs: data/provenance/rr_auction.json (analysis/team_auction.py RR ...), ipl2027_needs.json, data/ipl2027/pool.json. Retentions/purse/slots: press lists (5 Dec 2026); sets/base prices: official IPL list of 3 Dec 2026."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from dataops import verify as V
from variants import YT_CTA
from make_mi_auction_helpers import w, dec, hund

M = json.load(open("data/provenance/rr_auction.json")); ND = json.load(open("data/provenance/ipl2027_needs.json"))["teams"]
B, BA, BW, PL = M["bowl"], M["bat"], M["bat_who"], M["players"]
rows_ = json.load(open("data/ipl2027/pool.json")); POOL = {r["name"]: r for r in (rows_ if isinstance(rows_, list) else rows_["pool"])}
c = V.Claims("ipl_rr_auction_2027"); SM, OF = "sportmonks", "iplt20_list"
c.check("RR purse (cr)", 27.05, {"businesstoday": 27.05, "sundayguardian": 27.05}); c.check("RR open places", 6, {"businesstoday": 6, "arith": 25 - 19}); c.check("RR open overseas places", 3, {"squad_list": 3, "arith": 8 - 5}); c.check("RR retained", 19, {"squad_list": 19, "arith": 25 - 6})
for ph in ("powerplay", "middle", "death"):
    c.check(f"RR bowling rank {ph} IPL 2026", B[ph]["rank"], {SM: B[ph]["rank"]}, scope="archive"); c.check(f"RR batting rank {ph}", BA[ph]["rank"], {SM: BA[ph]["rank"]}, scope="archive")
c.check("RR powerplay run rate 2026", BA["powerplay"]["mi"], {SM: BA["powerplay"]["mi"]}, scope="archive"); c.check("RR middle-overs economy 2026", B["middle"]["mi"], {SM: B["middle"]["mi"]}, scope="archive")
c.check("share of RR death balls bowled by departed bowlers (%)", M["who"]["death"]["gone_pct"], {SM: M["who"]["death"]["gone_pct"]}, scope="archive")
c.check("RR vs pace strike rate", M["vs_pace"]["mi"], {SM: M["vs_pace"]["mi"]}, scope="archive"); c.check("RR vs pace rank", M["vs_pace"]["rank"], {SM: M["vs_pace"]["rank"]}, scope="archive"); c.check("RR vs spin strike rate", M["vs_spin"]["mi"], {SM: M["vs_spin"]["mi"]}, scope="archive")
VS = [x for x in BW["powerplay"]["rows"] if x["n"] == "Vaibhav Suryavanshi"][0]; c.check("Vaibhav Suryavanshi powerplay strike rate 2026", VS["e"], {SM: VS["e"]}, scope="archive"); c.check("Vaibhav Suryavanshi powerplay balls 2026", VS["b"], {SM: VS["b"]}, scope="archive")
for n, k in (("Maheesh Theekshana", "middle"), ("Matheesha Pathirana", "middle"), ("Wanindu Hasaranga", "middle"), ("Avesh Khan", "death"), ("Trent Boult", "powerplay"), ("Deepak Chahar", "powerplay"), ("Jaydev Unadkat", "death"), ("Umesh Yadav", "powerplay")):
    c.check(f"{n} IPL {k} economy 2024-26", PL[n][k][1], {SM: PL[n][k][1]}, scope="archive")
for k in ("powerplay", "middle", "death"): c.check(f"league {k} economy 2024-26", M["league_econ_2024_26"][k], {SM: M["league_econ_2024_26"][k]}, scope="archive")
for n in ("Maheesh Theekshana", "Matheesha Pathirana", "Wanindu Hasaranga", "Avesh Khan", "Trent Boult", "Deepak Chahar", "Jaydev Unadkat", "Umesh Yadav"):
    r = POOL[n]; c.check(f"{n} base price (lakh)", r["base_lakh"], {OF: r["base_lakh"]}, scope="archive"); c.check(f"{n} auction set", r["set"], {OF: r["set"]}, scope="archive")
c.check("Hasaranga IPL matches in 2026", POOL["Wanindu Hasaranga"]["m26"], {OF: POOL["Wanindu Hasaranga"]["m26"]}, scope="archive")
assert B["powerplay"]["rank"] == 7 and B["middle"]["rank"] == 8 and B["death"]["rank"] == 5 and BA["powerplay"]["rank"] == 1 and BA["middle"]["rank"] == 4 and BA["death"]["rank"] == 7 and M["vs_pace"]["rank"] == 1
CUT = "data/licensed/cut/"
def rows(ph):
    return [{"s": x["n"].split()[-1].upper(), "b": x["b"], "e": x["e"], "gone": x["gone"]} for x in M["who"][ph]["rows"][:6]]
RET = [("PARAG", "RP", "BATTER", 0, "riyan_parag"), ("JAISWAL", "YJ", "BATTER", 0, "yashasvi_jaiswal"), ("VAIBHAV", "VS", "BATTER", 0, "vaibhav_sooryavanshi"), ("JADEJA", "RJ", "ALL-ROUND", 0, "ravindra_jadeja"), ("JUREL", "DJ", "KEEPER", 0, "dhruv_jurel"),
       ("ARCHER", "JA", "BOWLER", 1, "jofra_archer"), ("PERALA", "AP", "BATTER", 0, "aman_rao"), ("BRIJESH", "BS", "BOWLER", 0, "brijesh_sharma"), ("BURGER", "NB", "BOWLER", 1, "nandre_burger"), ("SHANAKA", "DS", "ALL-ROUND", 1, "dasun_shanaka"),
       ("FERREIRA", "DF", "BATTER", 1, "donovan_ferreira"), ("PRETORIUS", "LP", "KEEPER", 1, "lhuan_dre_pretorius"), ("BISHNOI", "RB", "BOWLER", 0, "ravi_bishnoi"), ("SANDEEP", "SS", "BOWLER", 0, "sandeep_sharma"), ("DUBEY", "SD", "BATTER", 0, "shubham_dubey"),
       ("SUSHANT", "SM", "BOWLER", 0, "sushant_mishra"), ("PUNJA", "YP", "BOWLER", 0, "yash_punja"), ("SHAMI", "MS", "BOWLER", 0, "mohammed_shami"), ("SIDDHARTH", "MS", "BOWLER", 0, "manimaran_siddharth")]
assert len(RET) == 19 and sum(r[3] for r in RET) == 5
ret = [dict({"n": n, "i": i, "r": r, "o": o}, **({"img": CUT + f + "_ipl.png"} if f else {})) for n, i, r, o, f in RET]
short = [
    {"vo": f"Rajasthan have {dec(27.05)} crore, {w(6)} places to fill, and three overseas spots. Their powerplay batting was the best in the league. But their middle-overs bowling was eighth of ten.",
     "scene": {"type": "ap_purse", "backdrop": "dusk", "kicker": "THE PURSE", "from": 0, "to": 27.05, "sub": "BEST POWERPLAY BATTING IN THE LEAGUE", "chips": [["6", "PLACES TO FILL"], ["3", "OVERSEAS SPOTS"]], "lines": [{"t": "WHO BOWLS"}, {"t": "THE MIDDLE?", "c": "gold"}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 1.4}]},
    {"vo": f"{w(19).capitalize()} players are kept. {w(6).capitalize()} places are open, and three can go to overseas players.",
     "scene": {"type": "ap_slots", "retained": ret, "open": 6, "overseas_open": 3}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": "Here is the split. With the bat, first in the powerplay, fourth in the middle overs, seventh at the death. With the ball, seventh in the powerplay, eighth in the middle, fifth at the death.",
     "scene": {"type": "ap_phase", "lines": [{"t": "BEST POWERPLAY,"}, {"t": "WEAK MIDDLE", "c": "gold"}], "ov": ["1-6", "7-15", "16-20"],
               "bowl": {k: {"mi": B[k]["mi"], "rank": B[k]["rank"], "lg": B[k]["lg"]} for k in B}, "bat": {k: {"mi": BA[k]["mi"], "rank": BA[k]["rank"], "lg": B[k]["lg"]} for k in BA}}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"And the death bowling just lost a man. Deshpande bowled {w(round(M['who']['death']['gone_pct']))} percent of Rajasthan's death balls. He is gone.",
     "scene": {"type": "ap_who", "lines": [{"t": "A DEATH BOWLER"}, {"t": "IS GONE", "c": "gold"}], "pct": M["who"]["death"]["gone_pct"], "word": "BALLS BOWLED", "unit": "ECONOMY UNDER EACH NAME", "of_line": "OF RR'S DEATH BALLS", "by_line": "WERE BOWLED BY A MAN",
               "bars": [{"label": "POWERPLAY · IPL 2026", "balls": M["who"]["powerplay"]["balls"], "rows": rows("powerplay")}, {"label": "DEATH OVERS · IPL 2026", "balls": M["who"]["death"]["balls"], "rows": rows("death")}],
               "gone_names": "DESHPANDE", "arsh": f"DEATH ECONOMY {B['death']['mi']:.2f} · 5TH OF 10"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 5.5}]},
    {"vo": f"Two myths. They cannot bat in the powerplay? No. A run rate of {dec(BA['powerplay']['mi'])}, first in the league. Vaibhav Suryavanshi alone scored at {hund(VS['e'])}. And the middle-overs bowling is the weak spot? Yes. Economy {dec(B['middle']['mi'])}, eighth of ten.",
     "scene": {"type": "ap_myth", "lines": [{"t": "TWO MYTHS"}, {"t": "TESTED", "c": "gold"}], "myths": [
         {"kind": "bars", "claim": "THEY CAN'T BAT IN THE POWERPLAY", "stamp": "BUSTED", "rows": [{"n": "PP", "v": BA["powerplay"]["mi"], "lg": B["powerplay"]["lg"]}, {"n": "MIDDLE", "v": BA["middle"]["mi"], "lg": B["middle"]["lg"]}], "foot": f"RUNS PER OVER · IPL 2026 · TICK = LEAGUE ({B['powerplay']['lg']:.2f} PP, {B['middle']['lg']:.2f} MIDDLE)"},
         {"kind": "bars", "claim": "THE MIDDLE-OVERS BOWLING IS WEAK", "stamp": "CONFIRMED", "scol": "amber", "rows": [{"n": "MIDDLE", "v": B["middle"]["mi"], "lg": B["middle"]["lg"]}, {"n": "PP", "v": B["powerplay"]["mi"], "lg": B["powerplay"]["lg"]}], "foot": "ECONOMY · IPL 2026 · TICK = LEAGUE · MIDDLE 8TH OF 10"}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.2}, {"kind": "stamp", "at": 7.0}]},
    {"vo": f"So, the shopping list. Middle-overs bowlers. Theekshana, {dec(PL['Maheesh Theekshana']['middle'][1])}. Pathirana, {dec(PL['Matheesha Pathirana']['middle'][1])}. And a death bowler: Avesh Khan, {dec(PL['Avesh Khan']['death'][1])}.",
     "scene": {"type": "ap_cards", "lines": [{"t": "THE"}, {"t": "SHOPPING LIST", "c": "gold"}], "cards": [
         {"img": CUT + "theekshana_sl.png", "sc": 1.0, "name": "THEEKSHANA", "tag": "SRI LANKA · SPIN · SET 5", "v": PL["Maheesh Theekshana"]["middle"][1], "vl": f"IPL MIDDLE-OVERS ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['middle']:.2f}", "price": "BASE ₹1 CR", "note": f"{PL['Maheesh Theekshana']['middle'][0]} BALLS · {PL['Maheesh Theekshana']['middle'][2]} WICKETS"},
         {"img": CUT + "pathirana_sl.png", "name": "PATHIRANA", "tag": "SRI LANKA · PACE · SET 4", "v": PL["Matheesha Pathirana"]["middle"][1], "vl": f"IPL MIDDLE-OVERS ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['middle']:.2f}", "price": "BASE ₹2 CR", "note": f"{PL['Matheesha Pathirana']['middle'][0]} BALLS · {PL['Matheesha Pathirana']['middle'][2]} WICKETS", "sc": 1.0},
         {"img": CUT + "avesh_khan_ipl.png", "name": "AVESH KHAN", "tag": "INDIA · DEATH BOWLER · SET 4", "v": PL["Avesh Khan"]["death"][1], "vl": f"IPL DEATH ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['death']:.2f}", "price": "BASE ₹2 CR", "note": f"{PL['Avesh Khan']['death'][2]} WICKETS · {PL['Avesh Khan']['death'][0]} BALLS", "sc": 1.0}], "foot": "BASE PRICES FROM THE OFFICIAL LIST"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 3.0}]},
    {"vo": "Money is fine. Twenty-seven crore for six places, and three overseas spots. The spin fix leaves more than seventeen crore. The pace replacement leaves more than twelve. The cheap fix leaves more than twenty-two.",
     "scene": {"type": "ap_split", "lines": [{"t": "ONE PURSE,"}, {"t": "THREE PLANS", "c": "gold"}], "purse": 27.05, "foot": "ILLUSTRATIVE PRICES · NOT PREDICTIONS · THREE OVERSEAS PLACES", "scenarios": [
         {"name": "THE SPIN FIX", "sub": "THEEKSHANA + HASARANGA", "seg": [{"l": "THEEKSHANA", "cr": 4.0, "col": (120, 220, 170)}, {"l": "HASARANGA", "cr": 6.0, "col": (255, 180, 90)}], "slots": 4},
         {"name": "THE PACE REPLACEMENT", "sub": "AVESH + PATHIRANA", "seg": [{"l": "AVESH", "cr": 7.0, "col": (255, 180, 90)}, {"l": "PATHIRANA", "cr": 8.0}], "slots": 4},
         {"name": "THE CHEAP FIX", "sub": "THEEKSHANA + UNADKAT", "seg": [{"l": "THEEKSHANA", "cr": 3.0, "col": (120, 220, 170)}, {"l": "UNADKAT", "cr": 1.5, "col": (255, 180, 90)}], "slots": 4}]}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"Two long shots. Boult, {dec(PL['Trent Boult']['powerplay'][1])} an over in the powerplay. And Deepak Chahar, {dec(PL['Deepak Chahar']['powerplay'][1])}. Rajasthan's powerplay bowling was seventh.",
     "scene": {"type": "ap_cards", "lines": [{"t": "THE"}, {"t": "LONG SHOTS", "c": "gold"}], "cards": [
         {"img": CUT + "boult_mi_tight.png", "name": "BOULT", "tag": "NEW ZEALAND · NEW BALL · SET 4", "v": PL["Trent Boult"]["powerplay"][1], "vl": f"IPL POWERPLAY ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['powerplay']:.2f}", "price": "BASE ₹2 CR", "note": f"{PL['Trent Boult']['powerplay'][2]} WICKETS · {PL['Trent Boult']['powerplay'][0]} BALLS", "sc": 1.0},
         {"img": CUT + "chahar_mi.png", "name": "DEEPAK CHAHAR", "tag": "INDIA · NEW BALL · SET 4", "v": PL["Deepak Chahar"]["powerplay"][1], "vl": f"IPL POWERPLAY ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['powerplay']:.2f}", "price": "BASE ₹2 CR", "note": f"{PL['Deepak Chahar']['powerplay'][2]} WICKETS · {PL['Deepak Chahar']['powerplay'][0]} BALLS", "sc": 1.0}], "foot": "BIG PRICES"}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"Two cheap bets. Umesh Yadav, {dec(PL['Umesh Yadav']['powerplay'][1])} in the powerplay, base one crore. And Jaydev Unadkat, {dec(PL['Jaydev Unadkat']['death'][1])} at the death.",
     "scene": {"type": "ap_cards", "lines": [{"t": "TWO CHEAP"}, {"t": "BETS", "c": "gold"}], "cards": [
         {"img": CUT + "umesh_yadav_gt.png", "sc": 1.0, "name": "UMESH YADAV", "tag": "INDIA · NEW BALL · SET 19", "v": PL["Umesh Yadav"]["powerplay"][1], "vl": f"IPL POWERPLAY ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['powerplay']:.2f}", "price": "BASE ₹1 CR", "note": f"{PL['Umesh Yadav']['powerplay'][0]} BALLS · {PL['Umesh Yadav']['powerplay'][2]} WICKETS"},
         {"img": CUT + "jaydev_unadkat_lsg.png", "sc": 1.0, "name": "JAYDEV UNADKAT", "tag": "INDIA · LEFT-ARM PACE · SET 4", "v": PL["Jaydev Unadkat"]["death"][1], "vl": f"IPL DEATH ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['death']:.2f}", "price": "BASE ₹1 CR", "note": f"{PL['Jaydev Unadkat']['death'][2]} WICKETS · {PL['Jaydev Unadkat']['death'][0]} BALLS"}], "foot": "SMALL SAMPLES"}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": "Order matters. Hasaranga is set two. The pace bowlers all come in set four. Theekshana is set five. Umesh, set nineteen.",
     "scene": {"type": "ap_sets", "lines": [{"t": "WHEN THEY"}, {"t": "COME UP", "c": "gold"}], "foot": "39 SETS · AUCTION IN GOA · 16 DECEMBER", "sets": [
         {"n": 2, "label": "ALL-ROUNDERS", "who": "HASARANGA"}, {"n": 4, "label": "CAPPED PACE", "who": "AVESH · PATHIRANA · BOULT · CHAHAR"}, {"n": 4, "label": "ALSO SET FOUR", "who": "UNADKAT"}, {"n": 5, "label": "CAPPED SPIN", "who": "THEEKSHANA"}, {"n": 19, "label": "CAPPED PACE", "who": "UMESH"}]}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"The wild card is Hasaranga. Two crore base, set two, and not one IPL match last season. {dec(PL['Wanindu Hasaranga']['middle'][1])} in the middle overs, almost exactly the league average. Rajasthan have three overseas places. Is he the answer?",
     "scene": {"type": "ap_wild", "img": CUT + "hasaranga_rr.png", "name": "HASARANGA", "sc": 1.0, "chips": ["BASE ₹2 CR", "SET 2", "0 IPL MATCHES IN 2026"], "foot": "RR: 5 OVERSEAS KEPT · 3 PLACES LEFT",
               "purses": [{"t": "LSG", "cr": 47.45}, {"t": "KKR", "cr": 41.65}, {"t": "RR", "cr": 27.05, "me": True}, {"t": "PBKS", "cr": 18.6}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.2}]},
    {"vo": "So Rajasthan's list, in order. A middle-overs bowler. A death bowler. And a plan that fits. Do you agree? Tell us in the comments.",
     "scene": {"type": "ap_verdict", "lines": [{"t": "RR'S AUCTION"}, {"t": "IN ONE LIST", "c": "gold"}], "items": [{"t": "A MIDDLE-OVERS BOWLER", "s": "THEEKSHANA · PATHIRANA"}, {"t": "A DEATH BOWLER", "s": "AVESH · UNADKAT"}, {"t": "A PLAN THAT FITS", "s": "THE SPIN FIX, 17 CRORE LEFT"}], "ask": "WHO WOULD YOU BUY?"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.5}]},
    YT_CTA,
]
SRC = ["Retentions and purse (Rs 27.05 crore) and 6 open places: BusinessToday and Sunday Guardian (Nov-Dec 2026); the squad list is from the franchise retention announcements; overseas places counted from the 8-overseas cap.",
       "Auction sets, base prices and IPL match counts: the official IPL auction list of 3 Dec 2026 (282 players, 39 sets, Goa, 16 Dec 2026), with base prices also in the KhelNow and MyKhel lists.",
       "Rajasthan's 2026 bowling and batting by phase (powerplay overs 1-6, middle 7-15, death 16-20), who bowled those balls, strike rate against spin and pace, and strike rates and economies for IPL 2024-26: our own analysis of the Sportmonks ball-by-ball data (analysis/team_auction.py); legal balls, super overs excluded, ranks among the ten teams. Small samples apply.",
       "Prices in the split scenarios are illustrative, not predictions. Purses of Lucknow, Kolkata and Punjab: BusinessToday and Sunday Guardian."]
TAGS = ["Rajasthan Royals", "RR", "IPL 2027", "IPL 2027 auction", "IPL auction", "RR auction", "RR auction preview", "Vaibhav Suryavanshi", "Maheesh Theekshana", "Matheesha Pathirana", "Avesh Khan", "Wanindu Hasaranga", "IPL data", "cricket analysis", "The Third Man"]
DSC = ("Rajasthan Royals IPL 2027 auction preview: Rs 27.05 crore, six places, three overseas spots. The best powerplay batting in the league, the eighth-best middle-overs bowling, and a death bowler has left. Who bowls the middle overs, and the shopping list: Theekshana, Pathirana and Avesh Khan, with Boult and Deepak Chahar as long shots.\n\n"
       "Phase economies and strike rates are our analysis (IPL 2026, and 2024-26 for players). Small samples apply. Prices in the plans are illustrative.\n\nSources:\n" + "\n".join("- " + s for s in SRC) + "\n\n#RR #IPL2027 #IPLAuction #RajasthanRoyals #Cricket")
_sc = [b for b in short if "scene" in b]
for _i, _b in enumerate(_sc):
    _b["scene"].setdefault("backdrop", "night"); _b["scene"]["pill"] = "RR AUCTION PREVIEW"; _b["scene"]["team"] = "RR"
    _b["scene"]["look"] = "v2"; _b["scene"]["step"] = [_i, len(_sc)]   # city look (owner, 12 Dec 2026)
spec = {"slug": "ipl_rr_auction_2027", "theme": "lab", "captions": "lab", "series": "data", "tag": "DATA STORY", "tagsub": "RR AUCTION PREVIEW",
        "short_gap": {".": .95, "?": 1.0, "!": .95, "default": .6}, "short_lead": .35, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
        "files": {"long": "_unused", "short": "x"}, "thumb": {"kicker": "IPL 2027 AUCTION", "lines": [{"t": "WHO BOWLS"}, {"t": "THE MIDDLE?", "c": "gold"}], "hero": "27.05", "herosize": 400},
        "ig_cover": {"lines": [{"t": "WHO BOWLS"}, {"t": "THE MIDDLE?", "c": "gold"}], "sub": "IPL 2027 AUCTION", "hero": "27.05"}, "sources": SRC, "short": short,
        "yt": {"short": {"title": "Rajasthan Royals: Who Bowls the Middle Overs at the IPL 2027 Auction? | Data Story Ep 32 #Shorts", "description": DSC, "tags": TAGS}}}
c.save(spec); voice_lint.fix_spec(spec)
json.dump(spec, open("specs/ipl_rr_auction_2027.json", "w"), ensure_ascii=False, indent=1)
print("wrote specs/ipl_rr_auction_2027.json", voice_lint.check_spec(spec, ("short",)) or "voice lint clean", "|", sum(len(x["vo"].split()) for x in short), "words")
