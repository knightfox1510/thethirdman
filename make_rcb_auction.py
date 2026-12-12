"""Builds specs/ipl_rcb_auction_2027.json: Data Stories Ep33, 'Royal Challengers Bengaluru IPL 2027 auction preview' (vertical Short + IG version). Same look and structure as make_lsg_auction.py.
Inputs: data/provenance/rcb_auction.json (analysis/team_auction.py RCB ...), ipl2027_needs.json, data/ipl2027/pool.json. Retentions/purse/slots: press lists (5 Dec 2026); sets/base prices: official IPL list of 3 Dec 2026."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from dataops import verify as V
from variants import YT_CTA
from make_mi_auction_helpers import w, dec, hund

M = json.load(open("data/provenance/rcb_auction.json")); ND = json.load(open("data/provenance/ipl2027_needs.json"))["teams"]
B, BA, BW, PL = M["bowl"], M["bat"], M["bat_who"], M["players"]
rows_ = json.load(open("data/ipl2027/pool.json")); POOL = {r["name"]: r for r in (rows_ if isinstance(rows_, list) else rows_["pool"])}
c = V.Claims("ipl_rcb_auction_2027"); SM, OF = "sportmonks", "iplt20_list"
c.check("RCB purse (cr)", 14.15, {"businesstoday": 14.15, "sundayguardian": 14.15}); c.check("RCB open places", 5, {"businesstoday": 5, "arith": 25 - 20}); c.check("RCB open overseas places", 1, {"squad_list": 1, "arith": 8 - 7}); c.check("RCB retained", 20, {"squad_list": 20, "arith": 25 - 5})
for ph in ("powerplay", "middle", "death"):
    c.check(f"RCB bowling rank {ph} IPL 2026", B[ph]["rank"], {SM: B[ph]["rank"]}, scope="archive"); c.check(f"RCB batting rank {ph}", BA[ph]["rank"], {SM: BA[ph]["rank"]}, scope="archive")
c.check("RCB middle-overs economy 2026", B["middle"]["mi"], {SM: B["middle"]["mi"]}, scope="archive"); c.check("league middle-overs economy 2026", B["middle"]["lg"], {SM: B["middle"]["lg"]}, scope="archive")
c.check("RCB death run rate 2026", BA["death"]["mi"], {SM: BA["death"]["mi"]}, scope="archive")
c.check("share of RCB powerplay balls faced by departed batters (%)", BW["powerplay"]["gone_pct"], {SM: BW["powerplay"]["gone_pct"]}, scope="archive")
c.check("RCB vs spin strike rate", M["vs_spin"]["mi"], {SM: M["vs_spin"]["mi"]}, scope="archive"); c.check("RCB vs spin rank", M["vs_spin"]["rank"], {SM: M["vs_spin"]["rank"]}, scope="archive"); c.check("RCB vs pace strike rate", M["vs_pace"]["mi"], {SM: M["vs_pace"]["mi"]}, scope="archive")
for n, k in (("Maheesh Theekshana", "middle"), ("Matheesha Pathirana", "middle"), ("Wanindu Hasaranga", "middle"), ("Jaydev Unadkat", "middle"), ("Umesh Yadav", "powerplay"), ("Avesh Khan", "middle")):
    c.check(f"{n} IPL {k} economy 2024-26", PL[n][k][1], {SM: PL[n][k][1]}, scope="archive")
c.check("league middle economy 2024-26", M["league_econ_2024_26"]["middle"], {SM: M["league_econ_2024_26"]["middle"]}, scope="archive")
for n in ("Maheesh Theekshana", "Matheesha Pathirana", "Wanindu Hasaranga", "Jaydev Unadkat", "Umesh Yadav", "Avesh Khan"):
    r = POOL[n]; c.check(f"{n} base price (lakh)", r["base_lakh"], {OF: r["base_lakh"]}, scope="archive"); c.check(f"{n} auction set", r["set"], {OF: r["set"]}, scope="archive")
c.check("Hasaranga IPL matches in 2026", POOL["Wanindu Hasaranga"]["m26"], {OF: POOL["Wanindu Hasaranga"]["m26"]}, scope="archive")
BE = [x for x in BW["powerplay"]["rows"] if x["n"] == "Jacob Bethell"][0]
assert B["powerplay"]["rank"] == 2 and B["middle"]["rank"] == 4 and B["death"]["rank"] == 4 and BA["powerplay"]["rank"] == 4 and BA["middle"]["rank"] == 2 and BA["death"]["rank"] == 2 and M["vs_spin"]["rank"] == 3
CUT = "data/licensed/cut/"
def rows(ph):
    return [{"s": x["n"].split()[-1].upper(), "b": x["b"], "e": x["e"], "gone": x["gone"]} for x in BW[ph]["rows"][:6]]
RET = [("ABHINANDAN", "AS", "BOWLER", 0, "abhinandan_singh"), ("KANISHK", "KC", "BATTER", 0, "kanishk_chouhan"), ("SUYASH", "SS", "BOWLER", 0, "suyash_sharma"), ("BHUVNESHWAR", "BK", "BOWLER", 0, "bhuvneshwar_kumar"), ("KRUNAL", "KP", "ALL-ROUND", 0, "krunal_pandya"),
       ("DAVID", "TD", "BATTER", 1, "tim_david"), ("PADIKKAL", "DP", "BATTER", 0, "devdutt_padikkal"), ("THUSHARA", "NT", "BOWLER", 1, "nuwan_thushara"), ("VENKATESH", "VI", "ALL-ROUND", 0, "venkatesh_iyer"), ("DUFFY", "JD", "BOWLER", 1, "jacob_duffy"),
       ("SALT", "PS", "KEEPER", 1, "phil_salt"), ("OSTWAL", "VO", "BOWLER", 0, "vicky_ostwal"), ("JITESH", "JS", "KEEPER", 0, "jitesh_sharma"), ("PATIDAR", "RP", "BATTER", 0, "rajat_patidar"), ("KOHLI", "VK", "BATTER", 0, "virat_kohli"),
       ("COX", "JC", "KEEPER", 1, "jordan_cox"), ("RASIKH", "RD", "BOWLER", 0, "rasikh_dar"), ("DAYAL", "YD", "BOWLER", 0, "yash_dayal"), ("HAZLEWOOD", "JH", "BOWLER", 1, "josh_hazlewood"), ("SHEPHERD", "RS", "ALL-ROUND", 1, "romario_shepherd")]
assert len(RET) == 20 and sum(r[3] for r in RET) == 7
ret = [dict({"n": n, "i": i, "r": r, "o": o}, **({"img": CUT + f + "_ipl.png"} if f else {})) for n, i, r, o, f in RET]
short = [
    {"vo": f"Bengaluru have {dec(14.15)} crore, {w(5)} places to fill, and just one overseas spot. They were top four in all six phases, batting and bowling. So what is missing?",
     "scene": {"type": "ap_purse", "backdrop": "dusk", "kicker": "THE PURSE", "from": 0, "to": 14.15, "sub": "ONE OVERSEAS SPOT", "chips": [["5", "PLACES TO FILL"], ["1", "OVERSEAS SPOT"]], "lines": [{"t": "WHAT IS RCB"}, {"t": "MISSING?", "c": "gold"}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 1.4}]},
    {"vo": f"{w(20).capitalize()} players are kept. Only {w(5)} places are open, and just one can go to an overseas player.",
     "scene": {"type": "ap_slots", "retained": ret, "open": 5, "overseas_open": 1}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": "Here is the split. With the ball, second in the powerplay, fourth in the middle overs, fourth at the death. With the bat, fourth in the powerplay, second in the middle, second at the death.",
     "scene": {"type": "ap_phase", "lines": [{"t": "TOP FOUR"}, {"t": "EVERYWHERE", "c": "gold"}], "ov": ["1-6", "7-15", "16-20"],
               "bowl": {k: {"mi": B[k]["mi"], "rank": B[k]["rank"], "lg": B[k]["lg"]} for k in B}, "bat": {k: {"mi": BA[k]["mi"], "rank": BA[k]["rank"], "lg": B[k]["lg"]} for k in BA}}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"Only one batter left. Bethell faced {w(round(BW['powerplay']['gone_pct']))} percent of Bengaluru's powerplay balls, at {hund(BE['e'])}. Kohli and Padikkal, both above one seventy, are still there.",
     "scene": {"type": "ap_who", "lines": [{"t": "ONLY ONE"}, {"t": "BATTER LEFT", "c": "gold"}], "pct": BW["powerplay"]["gone_pct"], "word": "BALLS FACED", "unit": "STRIKE RATE UNDER EACH NAME", "of_line": "OF RCB'S POWERPLAY BALLS", "by_line": "WERE FACED BY A MAN",
               "bars": [{"label": "POWERPLAY · IPL 2026", "balls": BW["powerplay"]["balls"], "rows": rows("powerplay")}, {"label": "MIDDLE OVERS · IPL 2026", "balls": BW["middle"]["balls"], "rows": rows("middle")}],
               "gone_names": "BETHELL", "arsh": f"POWERPLAY RUN RATE {BA['powerplay']['mi']:.2f} · 4TH OF 10"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 5.5}]},
    {"vo": f"Two myths. They need a big bat? No. Second in the middle overs, second at the death. And the middle-overs bowling is elite? Only average. Economy {dec(B['middle']['mi'])}, the league average is {dec(B['middle']['lg'])}.",
     "scene": {"type": "ap_myth", "lines": [{"t": "TWO MYTHS"}, {"t": "TESTED", "c": "gold"}], "myths": [
         {"kind": "bars", "claim": "THEY NEED A BIG BAT", "stamp": "BUSTED", "rows": [{"n": "DEATH", "v": BA["death"]["mi"], "lg": B["death"]["lg"]}, {"n": "MIDDLE", "v": BA["middle"]["mi"], "lg": B["middle"]["lg"]}], "foot": f"RUNS PER OVER · IPL 2026 · TICK = LEAGUE ({B['death']['lg']:.2f} DEATH, {B['middle']['lg']:.2f} MIDDLE)"},
         {"kind": "bars", "claim": "THE MIDDLE-OVERS BOWLING IS ELITE", "stamp": "JUST AVERAGE", "scol": "amber", "rows": [{"n": "MIDDLE", "v": B["middle"]["mi"], "lg": B["middle"]["lg"]}, {"n": "PP", "v": B["powerplay"]["mi"], "lg": B["powerplay"]["lg"]}], "foot": "ECONOMY · IPL 2026 · TICK = LEAGUE · MIDDLE 4TH OF 10"}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.2}, {"kind": "stamp", "at": 7.0}]},
    {"vo": f"So, the shopping list. One overseas spin spot: Theekshana, {dec(PL['Maheesh Theekshana']['middle'][1])} in the middle overs. Or Pathirana, {dec(PL['Matheesha Pathirana']['middle'][1])}. And a cheap Indian option: Jaydev Unadkat, {dec(PL['Jaydev Unadkat']['middle'][1])}.",
     "scene": {"type": "ap_cards", "lines": [{"t": "THE"}, {"t": "SHOPPING LIST", "c": "gold"}], "cards": [
         {"img": CUT + "theekshana_sl.png", "sc": 1.0, "name": "THEEKSHANA", "tag": "SRI LANKA · SPIN · SET 5", "v": PL["Maheesh Theekshana"]["middle"][1], "vl": f"IPL MIDDLE-OVERS ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['middle']:.2f}", "price": "BASE ₹1 CR", "note": f"{PL['Maheesh Theekshana']['middle'][0]} BALLS · {PL['Maheesh Theekshana']['middle'][2]} WICKETS"},
         {"img": CUT + "pathirana_sl.png", "name": "PATHIRANA", "tag": "SRI LANKA · PACE · SET 4", "v": PL["Matheesha Pathirana"]["middle"][1], "vl": f"IPL MIDDLE-OVERS ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['middle']:.2f}", "price": "BASE ₹2 CR", "note": f"{PL['Matheesha Pathirana']['middle'][0]} BALLS · {PL['Matheesha Pathirana']['middle'][2]} WICKETS", "sc": 1.0},
         {"img": CUT + "jaydev_unadkat_lsg.png", "sc": 1.0, "name": "JAYDEV UNADKAT", "tag": "INDIA · LEFT-ARM PACE · SET 4", "v": PL["Jaydev Unadkat"]["middle"][1], "vl": f"IPL MIDDLE-OVERS ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['middle']:.2f}", "price": "BASE ₹1 CR", "note": f"{PL['Jaydev Unadkat']['middle'][2]} WICKETS · {PL['Jaydev Unadkat']['middle'][0]} BALLS"}], "foot": "BASE PRICES FROM THE OFFICIAL LIST"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 3.0}]},
    {"vo": "Money is tight, and so is the squad. Fourteen crore for five places, and only one overseas spot. The spin spot leaves more than eight crore. The pace spot leaves about six. The all-Indian route leaves more than eleven.",
     "scene": {"type": "ap_split", "lines": [{"t": "ONE PURSE,"}, {"t": "THREE PLANS", "c": "gold"}], "purse": 14.15, "foot": "ILLUSTRATIVE PRICES · NOT PREDICTIONS · ONE OVERSEAS PLACE", "scenarios": [
         {"name": "THE SPIN SPOT", "sub": "THEEKSHANA + UNADKAT", "seg": [{"l": "THEEKSHANA", "cr": 4.0, "col": (120, 220, 170)}, {"l": "UNADKAT", "cr": 1.5, "col": (255, 180, 90)}], "slots": 3, "flag": "NO OVERSEAS LEFT"},
         {"name": "THE PACE SPOT", "sub": "PATHIRANA", "seg": [{"l": "PATHIRANA", "cr": 8.0}], "slots": 4, "flag": "NO OVERSEAS LEFT"},
         {"name": "THE ALL-INDIAN ROUTE", "sub": "UMESH + UNADKAT", "seg": [{"l": "UMESH", "cr": 1.5, "col": (255, 180, 90)}, {"l": "UNADKAT", "cr": 1.5}], "slots": 3}]}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"One cheap bet beyond that. Umesh Yadav, {dec(PL['Umesh Yadav']['powerplay'][1])} in the powerplay, base one crore. Bengaluru's powerplay bowling was already second, so he would be depth.",
     "scene": {"type": "ap_cards", "lines": [{"t": "THE CHEAP"}, {"t": "BET", "c": "gold"}], "cards": [
         {"img": CUT + "umesh_yadav_gt.png", "sc": 1.0, "name": "UMESH YADAV", "tag": "INDIA · NEW BALL · SET 19", "v": PL["Umesh Yadav"]["powerplay"][1], "vl": f"IPL POWERPLAY ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['powerplay']:.2f}", "price": "BASE ₹1 CR", "note": f"{PL['Umesh Yadav']['powerplay'][0]} BALLS · {PL['Umesh Yadav']['powerplay'][2]} WICKETS"}], "foot": "SMALL SAMPLE"}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": "Order matters. Hasaranga is set two. The pace bowlers all come in set four. Theekshana is set five. Umesh, set nineteen.",
     "scene": {"type": "ap_sets", "lines": [{"t": "WHEN THEY"}, {"t": "COME UP", "c": "gold"}], "foot": "39 SETS · AUCTION IN GOA · 16 DECEMBER", "sets": [
         {"n": 2, "label": "ALL-ROUNDERS", "who": "HASARANGA"}, {"n": 4, "label": "CAPPED PACE", "who": "PATHIRANA · UNADKAT"}, {"n": 5, "label": "CAPPED SPIN", "who": "THEEKSHANA"}, {"n": 19, "label": "CAPPED PACE", "who": "UMESH"}]}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"The wild card is Hasaranga, an old Bengaluru man. Two crore base, set two, and not one IPL match last season. {dec(PL['Wanindu Hasaranga']['middle'][1])} in the middle overs, the league average. With one overseas spot, is he the answer?",
     "scene": {"type": "ap_wild", "img": CUT + "hasaranga_rr.png", "name": "HASARANGA", "sc": 1.0, "chips": ["BASE ₹2 CR", "SET 2", "0 IPL MATCHES IN 2026"], "foot": "RCB: 7 OVERSEAS KEPT · 1 PLACE LEFT",
               "purses": [{"t": "LSG", "cr": 47.45}, {"t": "KKR", "cr": 41.65}, {"t": "RCB", "cr": 14.15, "me": True}, {"t": "GT", "cr": 8.75}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.2}]},
    {"vo": "So Bengaluru's list, in order. A spin spot. A cheap Indian option. And one overseas choice. Do you agree? Tell us in the comments.",
     "scene": {"type": "ap_verdict", "lines": [{"t": "RCB'S AUCTION"}, {"t": "IN ONE LIST", "c": "gold"}], "items": [{"t": "A SPIN SPOT", "s": "THEEKSHANA · HASARANGA"}, {"t": "A CHEAP INDIAN OPTION", "s": "UNADKAT · UMESH"}, {"t": "ONE OVERSEAS CHOICE", "s": "SPIN OR PACE, NOT BOTH"}], "ask": "WHO WOULD YOU BUY?"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.5}]},
    YT_CTA,
]
SRC = ["Retentions and purse (Rs 14.15 crore) and 5 open places: BusinessToday and Sunday Guardian (Nov-Dec 2026); the squad list is from the franchise retention announcements; overseas places counted from the 8-overseas cap.",
       "Auction sets, base prices and IPL match counts: the official IPL auction list of 3 Dec 2026 (282 players, 39 sets, Goa, 16 Dec 2026), with base prices also in the KhelNow and MyKhel lists.",
       "Bengaluru's 2026 bowling and batting by phase (powerplay overs 1-6, middle 7-15, death 16-20), who faced those balls, strike rate against spin and pace, and strike rates and economies for IPL 2024-26: our own analysis of the Sportmonks ball-by-ball data (analysis/team_auction.py); legal balls, super overs excluded, ranks among the ten teams. Small samples apply.",
       "Prices in the split scenarios are illustrative, not predictions. Purses of Lucknow, Kolkata and Gujarat: BusinessToday and Sunday Guardian."]
TAGS = ["Royal Challengers Bengaluru", "RCB", "IPL 2027", "IPL 2027 auction", "IPL auction", "RCB auction", "RCB auction preview", "Maheesh Theekshana", "Matheesha Pathirana", "Jaydev Unadkat", "Wanindu Hasaranga", "IPL data", "cricket analysis", "The Third Man"]
DSC = ("Royal Challengers Bengaluru IPL 2027 auction preview: Rs 14.15 crore, five places, one overseas spot. Top four in all six phases, so what is missing? The shopping list: Theekshana, Pathirana and Jaydev Unadkat, with Umesh Yadav as a cheap bet and Hasaranga as the wild card.\n\n"
       "Phase economies and strike rates are our analysis (IPL 2026, and 2024-26 for players). Small samples apply. Prices in the plans are illustrative.\n\nSources:\n" + "\n".join("- " + s for s in SRC) + "\n\n#RCB #IPL2027 #IPLAuction #RCBvsAll #Cricket")
_sc = [b for b in short if "scene" in b]
for _i, _b in enumerate(_sc):
    _b["scene"].setdefault("backdrop", "night"); _b["scene"]["pill"] = "RCB AUCTION PREVIEW"; _b["scene"]["team"] = "RCB"
    _b["scene"]["look"] = "v2"; _b["scene"]["step"] = [_i, len(_sc)]   # city look (owner, 12 Dec 2026)
spec = {"slug": "ipl_rcb_auction_2027", "theme": "lab", "captions": "lab", "series": "data", "tag": "DATA STORY", "tagsub": "RCB AUCTION PREVIEW",
        "short_gap": {".": .95, "?": 1.0, "!": .95, "default": .6}, "short_lead": .35, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
        "files": {"long": "_unused", "short": "x"}, "thumb": {"kicker": "IPL 2027 AUCTION", "lines": [{"t": "WHAT IS RCB"}, {"t": "MISSING?", "c": "gold"}], "hero": "14.15", "herosize": 400},
        "ig_cover": {"lines": [{"t": "WHAT IS RCB"}, {"t": "MISSING?", "c": "gold"}], "sub": "IPL 2027 AUCTION", "hero": "14.15"}, "sources": SRC, "short": short,
        "yt": {"short": {"title": "Royal Challengers Bengaluru: What Is Missing at the IPL 2027 Auction? | Data Story Ep 33 #Shorts", "description": DSC, "tags": TAGS}}}
c.save(spec); voice_lint.fix_spec(spec)
json.dump(spec, open("specs/ipl_rcb_auction_2027.json", "w"), ensure_ascii=False, indent=1)
print("wrote specs/ipl_rcb_auction_2027.json", voice_lint.check_spec(spec, ("short",)) or "voice lint clean", "|", sum(len(x["vo"].split()) for x in short), "words")
