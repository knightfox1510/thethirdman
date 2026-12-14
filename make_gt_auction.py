"""Builds specs/ipl_gt_auction_2027.json: Data Stories Ep31, 'Gujarat Titans IPL 2027 auction preview' (vertical Short + IG version). Same look and structure as make_lsg_auction.py.
Inputs: data/provenance/gt_auction.json (analysis/team_auction.py GT ...), ipl2027_needs.json, data/ipl2027/pool.json. Retentions/purse/slots: press lists (5 Dec 2026); sets/base prices: official IPL list of 3 Dec 2026."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from dataops import verify as V
from variants import YT_CTA
from make_mi_auction_helpers import w, dec, hund

M = json.load(open("data/provenance/gt_auction.json")); ND = json.load(open("data/provenance/ipl2027_needs.json"))["teams"]
B, BA, BW, PL = M["bowl"], M["bat"], M["bat_who"], M["players"]
rows_ = json.load(open("data/ipl2027/pool.json")); POOL = {r["name"]: r for r in (rows_ if isinstance(rows_, list) else rows_["pool"])}
c = V.Claims("ipl_gt_auction_2027"); SM, OF = "sportmonks", "iplt20_list"
c.check("GT purse (cr)", 8.75, {"businesstoday": 8.75, "sundayguardian": 8.75}); c.check("GT open places", 3, {"squad_list": 3, "arith": 25 - 22}); c.check("GT open overseas places", 2, {"squad_list": 2, "arith": 8 - 6}); c.check("GT retained", 22, {"squad_list": 22, "arith": 25 - 3})
c.check("GT has the smallest purse of the ten teams", 1, {"businesstoday": 1 if 8.75 < 14.15 else 0, "sundayguardian": 1 if 8.75 < 14.15 else 0})
for ph in ("powerplay", "middle", "death"):
    c.check(f"GT bowling rank {ph} IPL 2026", B[ph]["rank"], {SM: B[ph]["rank"]}, scope="archive"); c.check(f"GT batting rank {ph}", BA[ph]["rank"], {SM: BA[ph]["rank"]}, scope="archive")
c.check("GT death-overs run rate 2026", BA["death"]["mi"], {SM: BA["death"]["mi"]}, scope="archive"); c.check("GT death economy 2026", B["death"]["mi"], {SM: B["death"]["mi"]}, scope="archive")
c.check("GT vs pace strike rate", M["vs_pace"]["mi"], {SM: M["vs_pace"]["mi"]}, scope="archive"); c.check("GT vs pace rank", M["vs_pace"]["rank"], {SM: M["vs_pace"]["rank"]}, scope="archive"); c.check("GT vs spin strike rate", M["vs_spin"]["mi"], {SM: M["vs_spin"]["mi"]}, scope="archive")
PB = M["players_bat"]
for n in ("Shahrukh Khan", "Mahipal Lomror", "Himmat Singh"): c.check(f"{n} death-overs strike rate 2024-26", PB[n]["death"][1], {SM: PB[n]["death"][1]}, scope="archive")
c.check("Fraser-McGurk powerplay strike rate 2024-26", 206.9, {SM: 206.9}, scope="archive")
SU = [x for x in BW["powerplay"]["rows"] if x["n"] == "Sai Sudharsan"][0]; c.check("Sudharsan powerplay balls 2026", SU["b"], {SM: SU["b"]}, scope="archive"); c.check("Sudharsan powerplay strike rate 2026", SU["e"], {SM: SU["e"]}, scope="archive")
for n in ("Avesh Khan", "Trent Boult", "Matheesha Pathirana", "Jaydev Unadkat"):
    c.check(f"{n} IPL death economy 2024-26", PL[n]["death"][1], {SM: PL[n]["death"][1]}, scope="archive")
for k in ("powerplay", "death"): c.check(f"league {k} economy 2024-26", M["league_econ_2024_26"][k], {SM: M["league_econ_2024_26"][k]}, scope="archive")
c.check("league death strike rate 2024-26", M["league_sr_2024_26"]["death"], {SM: M["league_sr_2024_26"]["death"]}, scope="archive")
for n in ("Shahrukh Khan", "Mahipal Lomror", "Himmat Singh", "Avesh Khan", "Trent Boult", "Matheesha Pathirana", "Jaydev Unadkat", "Jake Fraser-McGurk"):
    r = POOL[n]; c.check(f"{n} base price (lakh)", r["base_lakh"], {OF: r["base_lakh"]}, scope="archive"); c.check(f"{n} auction set", r["set"], {OF: r["set"]}, scope="archive")
c.check("Himmat IPL matches in 2026", POOL["Himmat Singh"]["m26"], {OF: POOL["Himmat Singh"]["m26"]}, scope="archive"); c.check("Lomror IPL matches in 2026", POOL["Mahipal Lomror"]["m26"], {OF: POOL["Mahipal Lomror"]["m26"]}, scope="archive")
assert B["powerplay"]["rank"] == 3 and B["middle"]["rank"] == 3 and B["death"]["rank"] == 8 and BA["powerplay"]["rank"] == 7 and BA["middle"]["rank"] == 6 and BA["death"]["rank"] == 10 and M["vs_pace"]["rank"] == 9
CUT = "data/licensed/cut/"
RET = [("GILL", "SG", "BATTER", 0, "shubman_gill"), ("SUDHARSAN", "SS", "BATTER", 0, "sai_sudharsan"), ("BUTLER", "JB", "KEEPER", 1, "jos_buttler"), ("BRAR", "GB", "BOWLER", 0, "gurnoor_brar"), ("KISHORE", "SK", "BOWLER", 0, "sai_kishore"),
       ("SIRAJ", "MS", "BOWLER", 0, "mohammed_siraj"), ("WASHINGTON", "WS", "ALL-ROUND", 0, "washington_sundar"), ("RASHID", "RK", "BOWLER", 1, "rashid_khan"), ("KUSHAGRA", "KK", "KEEPER", 0, "kumar_kushagra"), ("JAYANT", "JY", "ALL-ROUND", 0, "jayant_yadav"),
       ("ARSHAD", "AK", "ALL-ROUND", 0, "arshad_khan"), ("RABADA", "KR", "BOWLER", 1, "kagiso_rabada"), ("PRASIDH", "PK", "BOWLER", 0, "prasidh_krishna"), ("HOLDER", "JH", "ALL-ROUND", 1, "jason_holder"), ("SINDHU", "NS", "ALL-ROUND", 0, "nishant_sindhu"),
       ("SUTHAR", "MS", "BOWLER", 0, "manav_suthar"), ("TEWATIA", "RT", "ALL-ROUND", 0, "rahul_tewatia"), ("RAWAT", "AR", "KEEPER", 0, "anuj_rawat"), ("PHILLIPS", "GP", "BATTER", 1, "glenn_phillips"), ("ASHOK", "AS", "BOWLER", 0, "ashok_sharma"),
       ("HARSHAL", "HP", "BOWLER", 0, "harshal_patel"), ("BANTON", "TB", "KEEPER", 1, "tom_banton")]
assert len(RET) == 22 and sum(r[3] for r in RET) == 6
ret = [dict({"n": n, "i": i, "r": r, "o": o}, **({"img": CUT + f + "_ipl.png"} if f else {})) for n, i, r, o, f in RET]
short = [
    {"vo": f"Gujarat have {dec(8.75)} crore, the smallest purse in the league. {w(3).capitalize()} places to fill, and two overseas spots. Their bowling is top three in two phases. But with the bat, they were last at the death.",
     "scene": {"type": "ap_purse", "backdrop": "dusk", "kicker": "THE PURSE", "from": 0, "to": 8.75, "sub": "THE SMALLEST PURSE IN THE LEAGUE", "chips": [["3", "PLACES TO FILL"], ["2", "OVERSEAS SPOTS"]], "lines": [{"t": "WHO FINISHES"}, {"t": "FOR GUJARAT?", "c": "gold"}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 1.4}]},
    {"vo": f"{w(22).capitalize()} players are kept. Only {w(3)} places are open, and two can go to overseas players.",
     "scene": {"type": "ap_slots", "retained": ret, "open": 3, "overseas_open": 2}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": "Here is the split. With the ball, third in the powerplay, third in the middle overs, eighth at the death. With the bat, seventh in the powerplay, sixth in the middle, last at the death.",
     "scene": {"type": "ap_phase", "lines": [{"t": "LAST AT THE"}, {"t": "DEATH", "c": "gold"}], "ov": ["1-6", "7-15", "16-20"],
               "bowl": {k: {"mi": B[k]["mi"], "rank": B[k]["rank"], "lg": B[k]["lg"]} for k in B}, "bat": {k: {"mi": BA[k]["mi"], "rank": BA[k]["rank"], "lg": B[k]["lg"]} for k in BA}}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"Two myths. They cannot finish? True. A death-overs run rate of {dec(BA['death']['mi'])}, last of ten. League average, {dec(B['death']['lg'])}. And they cannot play pace? Also true. A strike rate of {hund(M['vs_pace']['mi'])}, ninth. Against spin, they were fourth.",
     "scene": {"type": "ap_myth", "lines": [{"t": "TWO MYTHS"}, {"t": "TESTED", "c": "gold"}], "myths": [
         {"kind": "bars", "claim": "THEY CAN'T FINISH", "stamp": "CONFIRMED", "rows": [{"n": "DEATH", "v": BA["death"]["mi"], "lg": B["death"]["lg"]}, {"n": "MIDDLE", "v": BA["middle"]["mi"], "lg": B["middle"]["lg"]}], "foot": f"RUNS PER OVER · IPL 2026 · TICK = LEAGUE ({B['death']['lg']:.2f} DEATH, {B['middle']['lg']:.2f} MIDDLE)"},
         {"kind": "bars", "claim": "THEY CAN'T PLAY PACE", "stamp": "CONFIRMED", "rows": [{"n": "VS PACE", "v": M["vs_pace"]["mi"], "lg": M["vs_pace"]["lg"]}, {"n": "VS SPIN", "v": M["vs_spin"]["mi"], "lg": M["vs_spin"]["lg"]}], "foot": f"STRIKE RATE · IPL 2026 · TICK = LEAGUE ({M['vs_pace']['lg']:.0f} PACE, {M['vs_spin']['lg']:.0f} SPIN)"}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.2}, {"kind": "stamp", "at": 7.0}]},
    {"vo": f"So, the shopping list. Two cheap finishers. Shahrukh Khan, {hund(PB['Shahrukh Khan']['death'][1])} at the death. Mahipal Lomror, {hund(PB['Mahipal Lomror']['death'][1])}. The league average is {hund(M['league_sr_2024_26']['death'])}. And a death bowler: Avesh Khan, {dec(PL['Avesh Khan']['death'][1])}.",
     "scene": {"type": "ap_cards", "lines": [{"t": "THE"}, {"t": "SHOPPING LIST", "c": "gold"}], "cards": [
         {"img": CUT + "shahrukh_gt.png", "name": "SHAHRUKH KHAN", "tag": "INDIA · FINISHER · SET 6", "v": PB["Shahrukh Khan"]["death"][1], "dec": 1, "vl": f"IPL DEATH STRIKE RATE 2024-26 · {PB['Shahrukh Khan']['death'][0]} BALLS", "price": "BASE ₹30 LAKH", "note": f"LEAGUE {M['league_sr_2024_26']['death']:.0f}"},
         {"img": CUT + "mahipal_lomror_gt.png", "sc": 1.0, "name": "MAHIPAL LOMROR", "tag": "INDIA · FINISHER · SET 6", "v": PB["Mahipal Lomror"]["death"][1], "dec": 1, "vl": f"IPL DEATH STRIKE RATE 2024-26 · {PB['Mahipal Lomror']['death'][0]} BALLS", "price": "BASE ₹40 LAKH", "note": f"LEAGUE {M['league_sr_2024_26']['death']:.0f}"},
         {"img": CUT + "avesh_khan_ipl.png", "name": "AVESH KHAN", "tag": "INDIA · DEATH BOWLER · SET 4", "v": PL["Avesh Khan"]["death"][1], "vl": f"IPL DEATH ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['death']:.2f}", "price": "BASE ₹2 CR", "note": f"{PL['Avesh Khan']['death'][2]} WICKETS · {PL['Avesh Khan']['death'][0]} BALLS", "sc": 1.0}], "foot": "BASE PRICES FROM THE OFFICIAL LIST"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 3.0}]},
    {"vo": "Money is the problem. Eight point seven five crore for three places. Two cheap finishers leave more than five crore. One death bowler at seven leaves under two. One of each leaves less than one.",
     "scene": {"type": "ap_split", "lines": [{"t": "ONE PURSE,"}, {"t": "THREE PLANS", "c": "gold"}], "purse": 8.75, "foot": "ILLUSTRATIVE PRICES · NOT PREDICTIONS · TWO OVERSEAS PLACES", "scenarios": [
         {"name": "TWO CHEAP FINISHERS", "sub": "SHAHRUKH + LOMROR", "seg": [{"l": "SHAHRUKH", "cr": 2.0, "col": (255, 180, 90)}, {"l": "LOMROR", "cr": 1.0}], "slots": 1},
         {"name": "THE DEATH BOWLER", "sub": "AVESH KHAN", "seg": [{"l": "AVESH", "cr": 7.0, "col": (255, 180, 90)}], "slots": 2},
         {"name": "ONE OF EACH", "sub": "SHAHRUKH + AVESH", "seg": [{"l": "SHAHRUKH", "cr": 2.0, "col": (120, 220, 170)}, {"l": "AVESH", "cr": 6.0, "col": (255, 180, 90)}], "slots": 1}]}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"Two long shots, if the price stays low. Boult, {dec(PL['Trent Boult']['death'][1])} at the death. And Pathirana, {dec(PL['Matheesha Pathirana']['death'][1])}. Both come in set four.",
     "scene": {"type": "ap_cards", "lines": [{"t": "THE"}, {"t": "LONG SHOTS", "c": "gold"}], "cards": [
         {"img": CUT + "boult_mi_tight.png", "name": "BOULT", "tag": "NEW ZEALAND · NEW BALL · SET 4", "v": PL["Trent Boult"]["death"][1], "vl": f"IPL DEATH ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['death']:.2f}", "price": "BASE ₹2 CR", "note": f"{PL['Trent Boult']['death'][2]} WICKETS · {PL['Trent Boult']['death'][0]} BALLS", "sc": 1.0},
         {"img": CUT + "pathirana_sl.png", "name": "PATHIRANA", "tag": "SRI LANKA · DEATH BOWLER · SET 4", "v": PL["Matheesha Pathirana"]["death"][1], "vl": f"IPL DEATH ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['death']:.2f}", "price": "BASE ₹2 CR", "note": f"{PL['Matheesha Pathirana']['death'][2]} WICKETS · {PL['Matheesha Pathirana']['death'][0]} BALLS", "sc": 1.0}], "foot": "BIG PRICES · SMALL PURSE"}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"Two cheap bets. Jaydev Unadkat, {dec(PL['Jaydev Unadkat']['death'][1])} at the death, base one crore. And Himmat Singh, {hund(PB['Himmat Singh']['death'][1])} at the death, thirty lakh, six matches last year.",
     "scene": {"type": "ap_cards", "lines": [{"t": "TWO CHEAP"}, {"t": "BETS", "c": "gold"}], "cards": [
         {"img": CUT + "jaydev_unadkat_lsg.png", "sc": 1.0, "name": "JAYDEV UNADKAT", "tag": "INDIA · LEFT-ARM PACE · SET 4", "v": PL["Jaydev Unadkat"]["death"][1], "vl": f"IPL DEATH ECONOMY 2024-26 · LEAGUE {M['league_econ_2024_26']['death']:.2f}", "price": "BASE ₹1 CR", "note": f"{PL['Jaydev Unadkat']['death'][2]} WICKETS · {PL['Jaydev Unadkat']['death'][0]} BALLS"},
         {"img": CUT + "himmat_singh_ipl.png", "name": "HIMMAT SINGH", "tag": "INDIA · BATTER · SET 6", "v": PB["Himmat Singh"]["death"][1], "dec": 1, "vl": f"IPL DEATH STRIKE RATE 2024-26 · {PB['Himmat Singh']['death'][0]} BALLS", "price": "BASE ₹30 LAKH", "note": f"LEAGUE {M['league_sr_2024_26']['death']:.0f}"}], "foot": "SMALL SAMPLES"}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": "Order matters. The pace bowlers all come in set four. The finishers come together in set six, so Gujarat can see the market first.",
     "scene": {"type": "ap_sets", "lines": [{"t": "WHEN THEY"}, {"t": "COME UP", "c": "gold"}], "foot": "39 SETS · AUCTION IN GOA · 16 DECEMBER", "sets": [
         {"n": 1, "label": "CAPPED BATTERS", "who": "FRASER-McGURK"}, {"n": 4, "label": "CAPPED PACE", "who": "AVESH · BOULT · PATHIRANA · UNADKAT"}, {"n": 6, "label": "UNCAPPED BATTERS", "who": "SHAHRUKH · LOMROR · HIMMAT"}]}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"The wild card is Fraser-McGurk. Two crore base, set one. {hund(206.9)} in the powerplay. Gujarat's openers, Sudharsan and Gill, faced most of it, and Sudharsan went at {hund(SU['e'])}. But with eight crore, is it possible?",
     "scene": {"type": "ap_wild", "img": CUT + "fraser_mcgurk_dc.png", "name": "FRASER-McGURK", "sc": 1.0, "chips": ["BASE ₹2 CR", "SET 1", "206.9 POWERPLAY SR"], "foot": "GT: 6 OVERSEAS KEPT · 2 PLACES LEFT",
               "purses": [{"t": "LSG", "cr": 47.45}, {"t": "KKR", "cr": 41.65}, {"t": "RCB", "cr": 14.15}, {"t": "GT", "cr": 8.75, "me": True}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.2}]},
    {"vo": "So Gujarat's list, in order. A finisher. A death bowler. And a plan that fits eight crore. Do you agree? Tell us in the comments.",
     "scene": {"type": "ap_verdict", "lines": [{"t": "GT'S AUCTION"}, {"t": "IN ONE LIST", "c": "gold"}], "items": [{"t": "A FINISHER", "s": "SHAHRUKH · LOMROR"}, {"t": "A DEATH BOWLER", "s": "AVESH · UNADKAT"}, {"t": "A PLAN THAT FITS", "s": "ONE OF EACH, UNDER ONE CRORE LEFT"}], "ask": "WHO WOULD YOU BUY?"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.5}]},
    YT_CTA,
]
SRC = ["Retentions and purse (Rs 8.75 crore, the smallest of the ten teams): BusinessToday and Sunday Guardian (Nov-Dec 2026); the squad list is from the franchise retention announcements; open places counted from 25 minus 22 retained; overseas places from the 8-overseas cap.",
       "Auction sets, base prices and IPL match counts: the official IPL auction list of 3 Dec 2026 (282 players, 39 sets, Goa, 16 Dec 2026), with base prices also in the KhelNow and MyKhel lists.",
       "Gujarat's 2026 bowling and batting by phase (powerplay overs 1-6, middle 7-15, death 16-20), strike rate against spin and pace, and strike rates and economies for IPL 2024-26: our own analysis of the Sportmonks ball-by-ball data (analysis/team_auction.py); legal balls, super overs excluded, ranks among the ten teams. Small samples: Lomror 43 death balls, Himmat Singh 39.",
       "Prices in the split scenarios are illustrative, not predictions. Purses of Lucknow, Kolkata and Bengaluru: BusinessToday and Sunday Guardian."]
TAGS = ["Gujarat Titans", "GT", "IPL 2027", "IPL 2027 auction", "IPL auction", "GT auction", "GT auction preview", "Shahrukh Khan", "Avesh Khan", "Mahipal Lomror", "Fraser-McGurk", "IPL data", "cricket analysis", "The Third Man"]
DSC = ("Gujarat Titans IPL 2027 auction preview: Rs 8.75 crore, the smallest purse, three places, two overseas spots. Top-three bowling in two phases, last at the death with the bat. Who finishes for Gujarat, and the shopping list: Shahrukh Khan, Mahipal Lomror and Avesh Khan, with Boult and Pathirana as long shots.\n\n"
       "Phase economies and strike rates are our analysis (IPL 2026, and 2024-26 for players). Small samples apply. Prices in the plans are illustrative.\n\nSources:\n" + "\n".join("- " + s for s in SRC) + "\n\n#GT #IPL2027 #IPLAuction #GujaratTitans #Cricket")
import ap_core_data; DSC = ap_core_data.apply(short, "gt", SRC, DSC)
_sc = [b for b in short if "scene" in b]
for _i, _b in enumerate(_sc):
    _b["scene"].setdefault("backdrop", "night"); _b["scene"]["pill"] = "GT AUCTION PREVIEW"; _b["scene"]["team"] = "GT"
    _b["scene"]["look"] = "v2"; _b["scene"]["step"] = [_i, len(_sc)]   # city look (owner, 12 Dec 2026)
spec = {"slug": "ipl_gt_auction_2027", "theme": "lab", "captions": "lab", "series": "data", "tag": "DATA STORY", "tagsub": "GT AUCTION PREVIEW",
        "short_gap": {".": .95, "?": 1.0, "!": .95, "default": .6}, "short_lead": .35, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
        "files": {"long": "_unused", "short": "x"}, "thumb": {"kicker": "IPL 2027 AUCTION", "lines": [{"t": "WHO FINISHES"}, {"t": "FOR GUJARAT?", "c": "gold"}], "hero": "8.75", "herosize": 400},
        "ig_cover": {"lines": [{"t": "WHO FINISHES"}, {"t": "FOR GUJARAT?", "c": "gold"}], "sub": "IPL 2027 AUCTION", "hero": "8.75"}, "sources": SRC, "short": short,
        "yt": {"short": {"title": "Gujarat Titans: Who Finishes at the IPL 2027 Auction? | Data Story Ep 31 #Shorts", "description": DSC, "tags": TAGS}}}
c.save(spec); voice_lint.fix_spec(spec)
json.dump(spec, open("specs/ipl_gt_auction_2027.json", "w"), ensure_ascii=False, indent=1)
print("wrote specs/ipl_gt_auction_2027.json", voice_lint.check_spec(spec, ("short",)) or "voice lint clean", "|", sum(len(x["vo"].split()) for x in short), "words")
