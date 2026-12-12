"""Builds specs/ipl_pbks_auction_2027.json: Data Stories Ep29, 'Punjab Kings IPL 2027 auction preview' (vertical Short + IG version). Same look and structure as make_lsg_auction.py.
Inputs: data/provenance/pbks_auction.json (analysis/team_auction.py SRH ...), ipl2027_needs.json, data/ipl2027/pool.json. Retentions/purse/slots: press lists (5 Dec 2026); sets/base prices: official IPL list of 3 Dec 2026."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from dataops import verify as V
from variants import YT_CTA
from make_mi_auction_helpers import w, dec, hund

M = json.load(open("data/provenance/pbks_auction.json")); ND = json.load(open("data/provenance/ipl2027_needs.json"))["teams"]
B, BA, BW, PL = M["bowl"], M["bat"], M["bat_who"], M["players"]
rows_ = json.load(open("data/ipl2027/pool.json")); POOL = {r["name"]: r for r in (rows_ if isinstance(rows_, list) else rows_["pool"])}
c = V.Claims("ipl_pbks_auction_2027"); SM, OF = "sportmonks", "iplt20_list"
c.check("PBKS purse (cr)", 18.6, {"businesstoday": 18.6, "sundayguardian": 18.6}); c.check("PBKS open places", 6, {"businesstoday": 6, "arith": 25 - 19}); c.check("PBKS open overseas places", 2, {"squad_list": 2, "arith": 8 - 6}); c.check("PBKS retained", 19, {"devdiscourse": 19, "squad_list": 19})
c.check("Arshdeep Singh left PBKS in the Hardik Pandya trade", 1, {"businesstoday": 1, "squad_list_hardik_at_pbks": 1}); c.check("Lockie Ferguson released by PBKS", 1, {"outlookindia": 1, "mykhel": 1})
for ph in ("powerplay", "middle", "death"):
    c.check(f"PBKS bowling rank {ph} IPL 2026", B[ph]["rank"], {SM: B[ph]["rank"]}, scope="archive"); c.check(f"PBKS batting rank {ph}", BA[ph]["rank"], {SM: BA[ph]["rank"]}, scope="archive")
c.check("share of PBKS powerplay balls bowled by departed bowlers (%)", M["who"]["powerplay"]["gone_pct"], {SM: M["who"]["powerplay"]["gone_pct"]}, scope="archive")
c.check("PBKS death economy 2026", B["death"]["mi"], {SM: B["death"]["mi"]}, scope="archive"); c.check("PBKS vs spin strike rate", M["vs_spin"]["mi"], {SM: M["vs_spin"]["mi"]}, scope="archive"); c.check("PBKS vs spin rank", M["vs_spin"]["rank"], {SM: M["vs_spin"]["rank"]}, scope="archive")
for n, k in (("Deepak Chahar", "powerplay"), ("Trent Boult", "powerplay"), ("Avesh Khan", "death"), ("Matheesha Pathirana", "death"), ("Maheesh Theekshana", "middle"), ("Umesh Yadav", "powerplay"), ("Tushar Deshpande", "powerplay")):
    c.check(f"{n} IPL {k} economy 2024-26", PL[n][k][1], {SM: PL[n][k][1]}, scope="archive")
for k in ("powerplay", "middle", "death"): c.check(f"league {k} economy 2024-26", M["league_econ_2024_26"][k], {SM: M["league_econ_2024_26"][k]}, scope="archive")
for n in ("Trent Boult", "Deepak Chahar", "Avesh Khan", "Matheesha Pathirana", "Maheesh Theekshana", "Wanindu Hasaranga", "Tushar Deshpande", "Umesh Yadav"):
    r = POOL[n]; c.check(f"{n} base price (lakh)", r["base_lakh"], {OF: r["base_lakh"]}, scope="archive"); c.check(f"{n} auction set", r["set"], {OF: r["set"]}, scope="archive")
c.check("Hasaranga IPL matches in 2026", POOL["Wanindu Hasaranga"]["m26"], {OF: POOL["Wanindu Hasaranga"]["m26"]}, scope="archive"); c.check("Pathirana IPL matches in 2026", POOL["Matheesha Pathirana"]["m26"], {OF: POOL["Matheesha Pathirana"]["m26"]}, scope="archive")
assert B["powerplay"]["rank"] == 9 and B["middle"]["rank"] == 6 and B["death"]["rank"] == 10 and BA["powerplay"]["rank"] == 3 and BA["middle"]["rank"] == 3 and BA["death"]["rank"] == 1 and M["vs_spin"]["rank"] == 1
assert 39 < M["who"]["powerplay"]["gone_pct"] < 40 and B["death"]["mi"] - B["death"]["lg"] > 1
CUT = "data/licensed/cut/"
def rows(ph):
    return [{"s": x["n"].split()[-1].upper(), "b": x["b"], "e": x["e"], "gone": x["gone"]} for x in M["who"][ph]["rows"][:6]]
RET = [("SHREYAS", "SI", "BATTER", 0, "shreyas_iyer"), ("JANSEN", "MJ", "ALL-ROUND", 1, "marco_jansen"), ("STOINIS", "MS", "ALL-ROUND", 1, "marcus_stoinis"), ("HARDIK", "HP", "ALL-ROUND", 0, "hardik_pandya"), ("SHASHANK", "SS", "BATTER", 0, "shashank_singh"),
       ("PRABHSIMRAN", "PS", "KEEPER", 0, "prabhsimran_singh"), ("BRAR", "HB", "ALL-ROUND", 0, "harpreet_brar"), ("PRIYANSH", "PA", "BATTER", 0, "priyansh_arya"), ("CHAHAL", "YC", "BOWLER", 0, "yuzvendra_chahal"), ("PANNU", "HP", "BATTER", 0, "harnoor_pannu_pbks"),
       ("OMARZAI", "AO", "ALL-ROUND", 1, "azmatullah_omarzai"), ("YASH", "YT", "BOWLER", 0, "yash_thakur"), ("VYSHAK", "VV", "BOWLER", 0, "vijaykumar_vyshak"), ("VISHNU", "VV", "KEEPER", 0, "vishnu_vinod"), ("DWARSHUIS", "BD", "BOWLER", 1, "ben_dwarshuis"),
       ("CONNOLLY", "CC", "ALL-ROUND", 1, "cooper_connolly"), ("MUSHEER", "MK", "ALL-ROUND", 0, "musheer_khan"), ("BARTLETT", "XB", "BOWLER", 1, "xavier_bartlett"), ("SHEDGE", "SS", "ALL-ROUND", 0, "suryansh_shedge")]
assert len(RET) == 19 and sum(r[3] for r in RET) == 6
ret = [dict({"n": n, "i": i, "r": r, "o": o}, **({"img": CUT + f + "_ipl.png"} if f else {})) for n, i, r, o, f in RET]
short = [
    {"vo": f"Punjab have {dec(18.6)} crore, {w(6)} places to fill, and two overseas spots. Their batting is first at the death. But their new ball just left. And their death bowling was last in the league.",
     "scene": {"type": "ap_purse", "backdrop": "dusk", "kicker": "THE PURSE", "from": 0, "to": 18.6, "sub": "BEST DEATH BATTING IN THE LEAGUE", "chips": [["6", "PLACES TO FILL"], ["2", "OVERSEAS SPOTS"]], "lines": [{"t": "WHO BOWLS"}, {"t": "THE NEW BALL?", "c": "gold"}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 1.4}]},
    {"vo": f"{w(19).capitalize()} players are kept. {w(6).capitalize()} places are open, and two can go to overseas players.",
     "scene": {"type": "ap_slots", "retained": ret, "open": 6, "overseas_open": 2}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": "Here is the split. With the bat, third in the powerplay, third in the middle overs, first at the death. With the ball, ninth in the powerplay, sixth in the middle, last at the death.",
     "scene": {"type": "ap_phase", "lines": [{"t": "LAST AT THE"}, {"t": "DEATH", "c": "gold"}], "ov": ["1-6", "7-15", "16-20"],
               "bowl": {k: {"mi": B[k]["mi"], "rank": B[k]["rank"], "lg": B[k]["lg"]} for k in B}, "bat": {k: {"mi": BA[k]["mi"], "rank": BA[k]["rank"], "lg": B[k]["lg"]} for k in BA}}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"And the new ball just left. Arshdeep and Ferguson bowled {w(round(M['who']['powerplay']['gone_pct']))} percent of Punjab's powerplay balls. Arshdeep went in the Hardik Pandya trade. Ferguson was released.",
     "scene": {"type": "ap_who", "lines": [{"t": "THE NEW BALL"}, {"t": "HAS LEFT", "c": "gold"}], "pct": M["who"]["powerplay"]["gone_pct"], "word": "BALLS BOWLED", "unit": "ECONOMY UNDER EACH NAME", "of_line": "OF PBKS'S POWERPLAY BALLS", "by_line": "WERE BOWLED BY MEN",
               "bars": [{"label": "POWERPLAY · IPL 2026", "balls": M["who"]["powerplay"]["balls"], "rows": rows("powerplay")}, {"label": "DEATH OVERS · IPL 2026", "balls": M["who"]["death"]["balls"], "rows": rows("death")}],
               "gone_names": "ARSHDEEP · FERGUSON", "arsh": f"POWERPLAY ECONOMY {B['powerplay']['mi']:.2f} · 9TH OF 10"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 5.5}]},
    {"vo": f"Two myths. They struggle against spin? No. A strike rate of {hund(M['vs_spin']['mi'])}, the best in the league. League average, {hund(M['vs_spin']['lg'])}. And the death bowling is the problem? Yes. Economy {dec(B['death']['mi'])}, last of ten.",
     "scene": {"type": "ap_myth", "lines": [{"t": "TWO MYTHS"}, {"t": "TESTED", "c": "gold"}], "myths": [
         {"kind": "bars", "claim": "THEY STRUGGLE AGAINST SPIN", "stamp": "BUSTED", "rows": [{"n": "VS SPIN", "v": M["vs_spin"]["mi"], "lg": M["vs_spin"]["lg"]}, {"n": "VS PACE", "v": M["vs_pace"]["mi"], "lg": M["vs_pace"]["lg"]}], "foot": f"STRIKE RATE · IPL 2026 · TICK = LEAGUE ({M['vs_spin']['lg']:.0f} SPIN, {M['vs_pace']['lg']:.0f} PACE)"},
         {"kind": "bars", "claim": "THE DEATH BOWLING IS THE PROBLEM", "stamp": "CONFIRMED", "scol": "amber", "rows": [{"n": "DEATH", "v": B["death"]["mi"], "lg": B["death"]["lg"]}, {"n": "PP", "v": B["powerplay"]["mi"], "lg": B["powerplay"]["lg"]}], "foot": f"ECONOMY · IPL 2026 · TICK = LEAGUE · DEATH 10TH OF 10"}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.2}, {"kind": "stamp", "at": 7.0}]},
    {"vo": f"So, the shopping list. A new-ball bowler: Deepak Chahar, {dec(PL['Deepak Chahar']['powerplay'][1])} an over in the powerplay. And two death bowlers: Avesh Khan, {dec(PL['Avesh Khan']['death'][1])}, and Pathirana, {dec(PL['Matheesha Pathirana']['death'][1])}.",
     "scene": {"type": "ap_cards", "lines": [{"t": "THE"}, {"t": "SHOPPING LIST", "c": "gold"}], "cards": [
         {"img": CUT + "chahar_mi.png", "name": "DEEPAK CHAHAR", "tag": "INDIA · NEW BALL · SET 4", "v": PL["Deepak Chahar"]["powerplay"][1], "vl": f"IPL POWERPLAY ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['powerplay']:.2f}", "price": "BASE ₹2 CR", "note": f"{PL['Deepak Chahar']['powerplay'][2]} WICKETS · {PL['Deepak Chahar']['powerplay'][0]} BALLS", "sc": 1.0},
         {"img": CUT + "avesh_khan_ipl.png", "name": "AVESH KHAN", "tag": "INDIA · DEATH BOWLER · SET 4", "v": PL["Avesh Khan"]["death"][1], "vl": f"IPL DEATH ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['death']:.2f}", "price": "BASE ₹2 CR", "note": f"{PL['Avesh Khan']['death'][2]} WICKETS · {PL['Avesh Khan']['death'][0]} BALLS", "sc": 1.0},
         {"img": CUT + "pathirana_sl.png", "name": "PATHIRANA", "tag": "SRI LANKA · DEATH BOWLER · SET 4", "v": PL["Matheesha Pathirana"]["death"][1], "vl": f"IPL DEATH ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['death']:.2f}", "price": "BASE ₹2 CR", "note": f"{PL['Matheesha Pathirana']['death'][2]} WICKETS · {PL['Matheesha Pathirana']['death'][0]} BALLS", "sc": 1.0}], "foot": "BASE PRICES FROM THE OFFICIAL LIST"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 3.0}]},
    {"vo": "Money is tight. Eighteen point six crore for six places. Two bowlers at eight and seven would leave less than four crore for four more. One big buy leaves more than eleven. The cheap route leaves more than fourteen.",
     "scene": {"type": "ap_split", "lines": [{"t": "ONE PURSE,"}, {"t": "THREE PLANS", "c": "gold"}], "purse": 18.6, "foot": "ILLUSTRATIVE PRICES · NOT PREDICTIONS · TWO OVERSEAS PLACES", "scenarios": [
         {"name": "THE PACE PAIR", "sub": "CHAHAR + AVESH KHAN", "seg": [{"l": "CHAHAR", "cr": 8.0, "col": (255, 180, 90)}, {"l": "AVESH", "cr": 7.0}], "slots": 4},
         {"name": "THE ONE BIG BUY", "sub": "BOULT", "seg": [{"l": "BOULT", "cr": 7.0, "col": (255, 180, 90)}], "slots": 5},
         {"name": "THE CHEAP ROUTE", "sub": "UMESH + DESHPANDE", "seg": [{"l": "UMESH", "cr": 1.5, "col": (255, 180, 90)}, {"l": "DESHPANDE", "cr": 2.5}], "slots": 4}]}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"Two long shots. Boult, {dec(PL['Trent Boult']['powerplay'][1])} an over in the powerplay and {dec(PL['Trent Boult']['death'][1])} at the death. And Theekshana, {dec(PL['Maheesh Theekshana']['middle'][1])} in the middle overs.",
     "scene": {"type": "ap_cards", "lines": [{"t": "THE"}, {"t": "LONG SHOTS", "c": "gold"}], "cards": [
         {"img": CUT + "boult_mi_tight.png", "name": "BOULT", "tag": "NEW ZEALAND · NEW BALL · SET 4", "v": PL["Trent Boult"]["powerplay"][1], "vl": f"IPL POWERPLAY ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['powerplay']:.2f}", "price": "BASE ₹2 CR", "note": f"DEATH {PL['Trent Boult']['death'][1]:.2f} · {PL['Trent Boult']['death'][2]} WICKETS", "sc": 1.0},
         {"img": CUT + "theekshana_sl.png", "sc": 1.0, "name": "THEEKSHANA", "tag": "SRI LANKA · SPIN · SET 5", "v": PL["Maheesh Theekshana"]["middle"][1], "vl": f"IPL MIDDLE-OVERS ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['middle']:.2f}", "price": "BASE ₹1 CR", "note": f"{PL['Maheesh Theekshana']['middle'][0]} BALLS · {PL['Maheesh Theekshana']['middle'][2]} WICKETS"}], "foot": "SMALL SAMPLES · BIG PRICES"}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"Two cheap bets, both a crore. Umesh Yadav, {dec(PL['Umesh Yadav']['powerplay'][1])} in the powerplay. And Tushar Deshpande, {dec(PL['Tushar Deshpande']['powerplay'][1])}, with seven matches last year.",
     "scene": {"type": "ap_cards", "lines": [{"t": "TWO CHEAP"}, {"t": "BETS", "c": "gold"}], "cards": [
         {"img": CUT + "umesh_yadav_gt.png", "sc": 1.0, "name": "UMESH YADAV", "tag": "INDIA · NEW BALL · SET 19", "v": PL["Umesh Yadav"]["powerplay"][1], "vl": f"IPL POWERPLAY ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['powerplay']:.2f}", "price": "BASE ₹1 CR", "note": f"{PL['Umesh Yadav']['powerplay'][0]} BALLS · {PL['Umesh Yadav']['powerplay'][2]} WICKETS"},
         {"img": CUT + "tushar_deshpande_ipl.png", "name": "TUSHAR DESHPANDE", "tag": "INDIA · PACE · SET 4", "v": PL["Tushar Deshpande"]["powerplay"][1], "vl": f"IPL POWERPLAY ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['powerplay']:.2f}", "price": "BASE ₹1 CR", "note": f"{PL['Tushar Deshpande']['powerplay'][0]} BALLS · {PL['Tushar Deshpande']['powerplay'][2]} WICKETS"}], "foot": "SMALL SAMPLES"}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": "Order matters. Hasaranga is set two. The pace bowlers all come in set four. Theekshana is set five. Umesh, set nineteen.",
     "scene": {"type": "ap_sets", "lines": [{"t": "WHEN THEY"}, {"t": "COME UP", "c": "gold"}], "foot": "39 SETS · AUCTION IN GOA · 16 DECEMBER", "sets": [
         {"n": 2, "label": "ALL-ROUNDERS", "who": "HASARANGA"}, {"n": 4, "label": "CAPPED PACE", "who": "CHAHAR · AVESH · BOULT"}, {"n": 4, "label": "ALSO SET FOUR", "who": "PATHIRANA · DESHPANDE"}, {"n": 5, "label": "CAPPED SPIN", "who": "THEEKSHANA"}, {"n": 19, "label": "CAPPED PACE", "who": "UMESH"}]}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": "The wild card is Hasaranga. Two crore base, set two, and not one IPL match last season. Punjab's spin was sixth in the middle overs. But with eighteen crore, can they afford him?",
     "scene": {"type": "ap_wild", "img": CUT + "hasaranga_rr.png", "name": "HASARANGA", "sc": 1.0, "chips": ["BASE ₹2 CR", "SET 2", "0 IPL MATCHES IN 2026"], "foot": "PBKS: 6 OVERSEAS KEPT · 2 PLACES LEFT",
               "purses": [{"t": "LSG", "cr": 47.45}, {"t": "KKR", "cr": 41.65}, {"t": "DC", "cr": 39.5}, {"t": "PBKS", "cr": 18.6, "me": True}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.2}]},
    {"vo": "So Punjab's list, in order. A new-ball bowler. A death bowler. And a plan that fits eighteen crore. Do you agree? Tell us in the comments.",
     "scene": {"type": "ap_verdict", "lines": [{"t": "PBKS'S AUCTION"}, {"t": "IN ONE LIST", "c": "gold"}], "items": [{"t": "A NEW-BALL BOWLER", "s": "CHAHAR · BOULT"}, {"t": "A DEATH BOWLER", "s": "AVESH · PATHIRANA"}, {"t": "A PLAN THAT FITS", "s": "ELEVEN CRORE LEFT, ONE BIG BUY"}], "ask": "WHO WOULD YOU BUY?"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.5}]},
    YT_CTA,
]
SRC = ["Retentions, purse (Rs 18.60 crore), 6 open places, and the Arshdeep Singh for Hardik Pandya trade: BusinessToday, Sunday Guardian, mykhel.com, Outlook India and devdiscourse (Nov-Dec 2026); Lockie Ferguson released per Outlook India and mykhel (one Khel Now piece lists him as retained, so the official list governs); overseas places counted from the 8-overseas cap.",
       "Auction sets, base prices and IPL match counts: the official IPL auction list of 3 Dec 2026 (282 players, 39 sets, Goa, 16 Dec 2026), with base prices also in the KhelNow and MyKhel lists.",
       "Punjab's 2026 bowling and batting by phase (powerplay overs 1-6, middle 7-15, death 16-20), who bowled those balls, strike rate against spin and pace, and economies and strike rates for IPL 2024-26: our own analysis of the Sportmonks ball-by-ball data (analysis/team_auction.py); legal balls, super overs excluded, ranks among the ten teams. Small samples: Pathirana one IPL match in 2026.",
       "Prices in the split scenarios are illustrative, not predictions. Purses of Lucknow, Kolkata and Delhi: our needs model (analysis/ipl2027_needs.py)."]
TAGS = ["Punjab Kings", "PBKS", "IPL 2027", "IPL 2027 auction", "IPL auction", "PBKS auction", "PBKS auction preview", "Arshdeep Singh", "Hardik Pandya", "Deepak Chahar", "Avesh Khan", "Matheesha Pathirana", "Trent Boult", "IPL data", "cricket analysis", "The Third Man"]
DSC = ("Punjab Kings IPL 2027 auction preview: Rs 18.60 crore, six places, two overseas spots. The best death batting in the league, the worst death bowling, and the new ball has left with Arshdeep in the Hardik Pandya trade. Who bowls the new ball, and the shopping list: Deepak Chahar, Avesh Khan and Pathirana, with Boult and Theekshana as long shots.\n\n"
       "Phase economies and strike rates are our analysis (IPL 2026, and 2024-26 for players). Small samples apply. Prices in the plans are illustrative.\n\nSources:\n" + "\n".join("- " + s for s in SRC) + "\n\n#PBKS #IPL2027 #IPLAuction #PunjabKings #Cricket")
_sc = [b for b in short if "scene" in b]
for _i, _b in enumerate(_sc):
    _b["scene"].setdefault("backdrop", "night"); _b["scene"]["pill"] = "PBKS AUCTION PREVIEW"; _b["scene"]["team"] = "PBKS"
    _b["scene"]["look"] = "v2"; _b["scene"]["step"] = [_i, len(_sc)]   # city look (owner, 12 Dec 2026)
spec = {"slug": "ipl_pbks_auction_2027", "theme": "lab", "captions": "lab", "series": "data", "tag": "DATA STORY", "tagsub": "PBKS AUCTION PREVIEW",
        "short_gap": {".": .95, "?": 1.0, "!": .95, "default": .6}, "short_lead": .35, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
        "files": {"long": "_unused", "short": "x"}, "thumb": {"kicker": "IPL 2027 AUCTION", "lines": [{"t": "WHO BOWLS"}, {"t": "THE NEW BALL?", "c": "gold"}], "hero": "18.60", "herosize": 400},
        "ig_cover": {"lines": [{"t": "WHO BOWLS"}, {"t": "THE NEW BALL?", "c": "gold"}], "sub": "IPL 2027 AUCTION", "hero": "18.60"}, "sources": SRC, "short": short,
        "yt": {"short": {"title": "Punjab Kings: Who Bowls the New Ball at the IPL 2027 Auction? | Data Story Ep 29 #Shorts", "description": DSC, "tags": TAGS}}}
c.save(spec); voice_lint.fix_spec(spec)
json.dump(spec, open("specs/ipl_pbks_auction_2027.json", "w"), ensure_ascii=False, indent=1)
print("wrote specs/ipl_pbks_auction_2027.json", voice_lint.check_spec(spec, ("short",)) or "voice lint clean", "|", sum(len(x["vo"].split()) for x in short), "words")
