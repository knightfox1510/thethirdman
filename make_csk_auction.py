"""Builds specs/ipl_csk_auction_2027.json: Data Stories Ep30, 'Chennai Super Kings IPL 2027 auction preview' (vertical Short + IG version). Same look and structure as make_lsg_auction.py.
Inputs: data/provenance/csk_auction.json (analysis/team_auction.py CSK ...), ipl2027_needs.json, data/ipl2027/pool.json. Retentions/purse/slots: press lists (5 Dec 2026); sets/base prices: official IPL list of 3 Dec 2026."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from dataops import verify as V
from variants import YT_CTA
from make_mi_auction_helpers import w, dec, hund

M = json.load(open("data/provenance/csk_auction.json")); ND = json.load(open("data/provenance/ipl2027_needs.json"))["teams"]
B, BA, BW, PL = M["bowl"], M["bat"], M["bat_who"], M["players"]
rows_ = json.load(open("data/ipl2027/pool.json")); POOL = {r["name"]: r for r in (rows_ if isinstance(rows_, list) else rows_["pool"])}
c = V.Claims("ipl_csk_auction_2027"); SM, OF = "sportmonks", "iplt20_list"
c.check("CSK purse (cr)", 28.05, {"businesstoday": 28.05, "sundayguardian": 28.05}); c.check("CSK open places", 6, {"businesstoday": 6, "arith": 25 - 19}); c.check("CSK open overseas places", 2, {"squad_list": 2, "arith": 8 - 6}); c.check("CSK retained", 19, {"squad_list": 19, "arith": 25 - 6})
for ph in ("powerplay", "middle", "death"):
    c.check(f"CSK bowling rank {ph} IPL 2026", B[ph]["rank"], {SM: B[ph]["rank"]}, scope="archive"); c.check(f"CSK batting rank {ph}", BA[ph]["rank"], {SM: BA[ph]["rank"]}, scope="archive")
c.check("share of CSK powerplay balls bowled by departed bowlers (%)", M["who"]["powerplay"]["gone_pct"], {SM: M["who"]["powerplay"]["gone_pct"]}, scope="archive")
c.check("CSK middle-overs run rate 2026", BA["middle"]["mi"], {SM: BA["middle"]["mi"]}, scope="archive"); c.check("CSK middle-overs bowling economy 2026", B["middle"]["mi"], {SM: B["middle"]["mi"]}, scope="archive")
c.check("CSK vs spin strike rate", M["vs_spin"]["mi"], {SM: M["vs_spin"]["mi"]}, scope="archive"); c.check("CSK vs spin rank", M["vs_spin"]["rank"], {SM: M["vs_spin"]["rank"]}, scope="archive")
PB = M["players_bat"]
for n in ("Karun Nair", "Nitish Rana", "Shahrukh Khan", "Jake Fraser-McGurk", "Shimron Hetmyer"): c.check(f"{n} middle-overs strike rate 2024-26", PB[n]["middle"][1], {SM: PB[n]["middle"][1]}, scope="archive")
c.check("Nissanka powerplay strike rate 2024-26", PB["Pathum Nissanka"]["powerplay"][1], {SM: PB["Pathum Nissanka"]["powerplay"][1]}, scope="archive"); c.check("Hetmyer death strike rate 2024-26", PB["Shimron Hetmyer"]["death"][1], {SM: PB["Shimron Hetmyer"]["death"][1]}, scope="archive")
for n, k in (("Deepak Chahar", "powerplay"), ("Umesh Yadav", "powerplay")):
    c.check(f"{n} IPL {k} economy 2024-26", PL[n][k][1], {SM: PL[n][k][1]}, scope="archive")
for k in ("powerplay", "middle", "death"): c.check(f"league {k} economy 2024-26", M["league_econ_2024_26"][k], {SM: M["league_econ_2024_26"][k]}, scope="archive"); c.check(f"league {k} strike rate 2024-26", M["league_sr_2024_26"][k], {SM: M["league_sr_2024_26"][k]}, scope="archive")
for n in ("Karun Nair", "Nitish Rana", "Shahrukh Khan", "Shimron Hetmyer", "Jake Fraser-McGurk", "Pathum Nissanka", "Deepak Chahar", "Umesh Yadav"):
    r = POOL[n]; c.check(f"{n} base price (lakh)", r["base_lakh"], {OF: r["base_lakh"]}, scope="archive"); c.check(f"{n} auction set", r["set"], {OF: r["set"]}, scope="archive")
c.check("Hetmyer IPL matches in 2026", POOL["Shimron Hetmyer"]["m26"], {OF: POOL["Shimron Hetmyer"]["m26"]}, scope="archive")
assert B["powerplay"]["rank"] == 4 and B["middle"]["rank"] == 2 and B["death"]["rank"] == 6 and BA["powerplay"]["rank"] == 6 and BA["middle"]["rank"] == 9 and BA["death"]["rank"] == 6 and M["vs_spin"]["rank"] == 8
assert 35 < M["who"]["powerplay"]["gone_pct"] < 36
CUT = "data/licensed/cut/"
def rows(ph):
    return [{"s": x["n"].split()[-1].upper(), "b": x["b"], "e": x["e"], "gone": x["gone"]} for x in M["who"][ph]["rows"][:6]]
RET = [("RUTURAJ", "RG", "BATTER", 0, "ruturaj_gaikwad"), ("SAMSON", "SS", "KEEPER", 0, "sanju_samson"), ("KARTIK", "KS", "BATTER", 0, "kartik_sharma"), ("URVIL", "UP", "KEEPER", 0, "urvil_patel"), ("SARFARAZ", "SK", "BATTER", 0, "sarfaraz_khan"),
       ("MHATRE", "AM", "BATTER", 0, "ayush_mhatre"), ("BREVIS", "DB", "BATTER", 1, "dewald_brevis"), ("NOOR", "NA", "BOWLER", 1, "noor_ahmad"), ("HOSEIN", "AH", "BOWLER", 1, "akeal_hosein"), ("MUKESH", "MC", "BOWLER", 0, "mukesh_choudhary"),
       ("OVERTON", "JO", "ALL-ROUND", 1, "jamie_overton"), ("DUBE", "SD", "ALL-ROUND", 0, "shivam_dube"), ("RAMAKRISHNA", "RG", "ALL-ROUND", 0, "ramakrishna_ghosh"), ("GURJAPNEET", "GS", "BOWLER", 0, "gurjapneet_singh"), ("KAMBOJ", "AK", "ALL-ROUND", 0, "anshul_kamboj"),
       ("GOPAL", "SG", "BOWLER", 0, "shreyas_gopal"), ("CHAHAR", "RC", "BOWLER", 0, "rahul_chahar"), ("LIVINGSTONE", "LL", "ALL-ROUND", 1, "liam_livingstone"), ("EDWARDS", "JE", "ALL-ROUND", 1, "jack_edwards_csk")]
BWM_pct = sum(x["b"] for x in BW["middle"]["rows"] if x["n"] in ("Kartik Sharma", "Ruturaj Gaikwad", "Dewald Brevis")) / BW["middle"]["balls"] * 100
c.check("share of CSK middle-overs balls faced by Kartik, Brevis, Gaikwad (%)", round(BWM_pct), {SM: round(BWM_pct)}, scope="archive")
for _r in BW["middle"]["rows"][:4]: c.check(f"CSK {_r['n']} middle-overs strike rate 2026", _r["e"], {SM: _r["e"]}, scope="archive")
assert len(RET) == 19 and sum(r[3] for r in RET) == 6
ret = [dict({"n": n, "i": i, "r": r, "o": o}, **({"img": CUT + f + "_ipl.png"} if f else {})) for n, i, r, o, f in RET]
short = [
    {"vo": f"Chennai have {dec(28.05)} crore, {w(6)} places to fill, and two overseas spots. Their bowling is among the best in the league. But their batting in the middle overs was ninth of ten.",
     "scene": {"type": "ap_purse", "backdrop": "dusk", "kicker": "THE PURSE", "from": 0, "to": 28.05, "sub": "SECOND-BEST MIDDLE-OVERS BOWLING", "chips": [["6", "PLACES TO FILL"], ["2", "OVERSEAS SPOTS"]], "lines": [{"t": "WHO SCORES"}, {"t": "IN THE MIDDLE?", "c": "gold"}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 1.4}]},
    {"vo": f"{w(19).capitalize()} players are kept, with Livingstone and Edwards arriving in the trade for Khaleel and Ellis. {w(6).capitalize()} places are open, and two can go to overseas players.",
     "scene": {"type": "ap_slots", "retained": ret, "open": 6, "overseas_open": 2}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": "Here is the split. With the bat, sixth in the powerplay, ninth in the middle overs, sixth at the death. With the ball, fourth in the powerplay, second in the middle, sixth at the death.",
     "scene": {"type": "ap_phase", "lines": [{"t": "THE MIDDLE OVERS"}, {"t": "STALL", "c": "gold"}], "ov": ["1-6", "7-15", "16-20"],
               "bowl": {k: {"mi": B[k]["mi"], "rank": B[k]["rank"], "lg": B[k]["lg"]} for k in B}, "bat": {k: {"mi": BA[k]["mi"], "rank": BA[k]["rank"], "lg": B[k]["lg"]} for k in BA}}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"Who is behind the middle overs? Three batters faced {w(round(BWM_pct))} percent of those balls. Kartik Sharma, {hund(BW['middle']['rows'][0]['e'])}. Brevis, {hund(BW['middle']['rows'][3]['e'])}. Ruturaj Gaikwad, {hund(BW['middle']['rows'][1]['e'])}. The league average is {hund(M['league_sr_2024_26']['middle'])}.",
     "scene": {"type": "ap_who", "lines": [{"t": "WHO STALLS"}, {"t": "THE MIDDLE", "c": "gold"}], "pct": BWM_pct, "word": "BALLS FACED", "unit": "STRIKE RATE UNDER EACH NAME", "of_line": "OF CSK'S MIDDLE-OVERS BALLS", "by_line": "WERE FACED BY THREE BATTERS", "gone_word": "ALL BELOW LEAGUE",
               "bars": [{"label": "MIDDLE OVERS · IPL 2026", "balls": BW["middle"]["balls"], "rows": [{"s": ("KARTIK" if x["n"] == "Kartik Sharma" else x["n"].split()[-1].upper()), "b": x["b"], "e": x["e"], "gone": x["n"] in ("Kartik Sharma", "Ruturaj Gaikwad", "Dewald Brevis")} for x in BW["middle"]["rows"][:6]]}],
               "gone_names": "KARTIK · BREVIS · RUTURAJ", "arsh": f"LEAGUE MIDDLE-OVERS STRIKE RATE {M['league_sr_2024_26']['middle']:.0f} (2024-26)"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 5.0}]},
    {"vo": f"And the powerplay attack is thinner. Four bowlers who delivered {w(round(M['who']['powerplay']['gone_pct']))} percent of Chennai's powerplay balls have left. Khaleel, Johnson, Henry and Short.",
     "scene": {"type": "ap_who", "lines": [{"t": "THE NEW BALL"}, {"t": "IS THINNER", "c": "gold"}], "pct": M["who"]["powerplay"]["gone_pct"], "word": "BALLS BOWLED", "unit": "ECONOMY UNDER EACH NAME", "of_line": "OF CSK'S POWERPLAY BALLS", "by_line": "WERE BOWLED BY MEN",
               "bars": [{"label": "POWERPLAY · IPL 2026", "balls": M["who"]["powerplay"]["balls"], "rows": rows("powerplay")}, {"label": "DEATH OVERS · IPL 2026", "balls": M["who"]["death"]["balls"], "rows": rows("death")}],
               "gone_names": "KHALEEL · JOHNSON · HENRY · SHORT", "arsh": f"POWERPLAY ECONOMY {B['powerplay']['mi']:.2f} · 4TH OF 10"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 5.5}]},
    {"vo": f"Two myths. They cannot play spin? True. A strike rate of {hund(M['vs_spin']['mi'])}, eighth of ten. League average, {hund(M['vs_spin']['lg'])}. And the bowling is the problem? No. Economy {dec(B['middle']['mi'])} in the middle overs, second in the league.",
     "scene": {"type": "ap_myth", "lines": [{"t": "TWO MYTHS"}, {"t": "TESTED", "c": "gold"}], "myths": [
         {"kind": "bars", "claim": "THEY CAN'T PLAY SPIN", "stamp": "CONFIRMED", "rows": [{"n": "VS SPIN", "v": M["vs_spin"]["mi"], "lg": M["vs_spin"]["lg"]}, {"n": "VS PACE", "v": M["vs_pace"]["mi"], "lg": M["vs_pace"]["lg"]}], "foot": f"STRIKE RATE · IPL 2026 · TICK = LEAGUE ({M['vs_spin']['lg']:.0f} SPIN, {M['vs_pace']['lg']:.0f} PACE)"},
         {"kind": "bars", "claim": "THE BOWLING IS THE PROBLEM", "stamp": "BUSTED", "rows": [{"n": "MIDDLE", "v": B["middle"]["mi"], "lg": B["middle"]["lg"]}, {"n": "PP", "v": B["powerplay"]["mi"], "lg": B["powerplay"]["lg"]}], "foot": "ECONOMY · IPL 2026 · TICK = LEAGUE · MIDDLE 2ND OF 10"}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.2}, {"kind": "stamp", "at": 7.0}]},
    {"vo": f"So, the shopping list. Bowling first. An Indian new-ball bowler. Deepak Chahar, {dec(PL['Deepak Chahar']['powerplay'][1])} an over in the powerplay. Umesh Yadav, {dec(PL['Umesh Yadav']['powerplay'][1])}. The league average is {dec(M['league_econ_2024_26']['powerplay'])}.",
     "scene": {"type": "ap_cards", "lines": [{"t": "THE LIST:"}, {"t": "BOWLING FIRST", "c": "gold"}], "cards": [
         {"img": CUT + "chahar_mi.png", "sc": 1.0, "name": "DEEPAK CHAHAR", "tag": "INDIA · NEW BALL · SET 4", "v": PL["Deepak Chahar"]["powerplay"][1], "vl": f"IPL POWERPLAY ECONOMY 2024-26 · {PL['Deepak Chahar']['powerplay'][0]} BALLS", "price": "BASE ₹2 CR", "note": f"LEAGUE {M['league_econ_2024_26']['powerplay']:.2f}"},
         {"img": CUT + "umesh_yadav_gt.png", "sc": 1.0, "name": "UMESH YADAV", "tag": "INDIA · NEW BALL · SET 19", "v": PL["Umesh Yadav"]["powerplay"][1], "vl": f"IPL POWERPLAY ECONOMY 2024-26 · {PL['Umesh Yadav']['powerplay'][0]} BALLS", "price": "BASE ₹1 CR", "note": f"LEAGUE {M['league_econ_2024_26']['powerplay']:.2f}"}], "foot": "BASE PRICES FROM THE OFFICIAL LIST"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 3.0}]},
    {"vo": f"Then the middle-overs hitters. Shahrukh Khan, {hund(PB['Shahrukh Khan']['middle'][1])} in the middle overs. Karun Nair, {hund(PB['Karun Nair']['middle'][1])}. And Nitish Rana, {hund(PB['Nitish Rana']['middle'][1])}. The league average is {hund(M['league_sr_2024_26']['middle'])}.",
     "scene": {"type": "ap_cards", "lines": [{"t": "THEN THE"}, {"t": "HITTERS", "c": "gold"}], "cards": [
         {"img": CUT + "shahrukh_gt.png", "name": "SHAHRUKH KHAN", "tag": "INDIA · FINISHER · SET 6", "v": PB["Shahrukh Khan"]["middle"][1], "dec": 1, "vl": f"IPL MIDDLE-OVERS STRIKE RATE 2024-26 · {PB['Shahrukh Khan']['middle'][0]} BALLS", "price": "BASE ₹30 LAKH", "note": f"LEAGUE {M['league_sr_2024_26']['middle']:.0f}"},
         {"img": CUT + "karun_nair_ipl.png", "name": "KARUN NAIR", "tag": "INDIA · BATTER · SET 1", "v": PB["Karun Nair"]["middle"][1], "dec": 1, "vl": f"IPL MIDDLE-OVERS STRIKE RATE 2024-26 · {PB['Karun Nair']['middle'][0]} BALLS", "price": "BASE ₹75 LAKH", "note": f"LEAGUE {M['league_sr_2024_26']['middle']:.0f}"},
         {"img": CUT + "rana_kkr.png", "name": "NITISH RANA", "tag": "INDIA · LEFT-HANDER · SET 6", "v": PB["Nitish Rana"]["middle"][1], "dec": 1, "vl": f"IPL MIDDLE-OVERS STRIKE RATE 2024-26 · {PB['Nitish Rana']['middle'][0]} BALLS", "price": "BASE ₹50 LAKH", "note": f"LEAGUE {M['league_sr_2024_26']['middle']:.0f}"}], "foot": "BASE PRICES FROM THE OFFICIAL LIST"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 3.0}]},
    {"vo": "Money is not the problem. Twenty-eight crore for six places. Every plan here leaves more than eighteen crore.",
     "scene": {"type": "ap_split", "lines": [{"t": "ONE PURSE,"}, {"t": "THREE PLANS", "c": "gold"}], "purse": 28.05, "foot": "ILLUSTRATIVE PRICES · NOT PREDICTIONS · TWO OVERSEAS PLACES", "scenarios": [
         {"name": "THE MIDDLE-ORDER FIX", "sub": "KARUN + RANA + SHAHRUKH", "seg": [{"l": "KARUN", "cr": 3.0, "col": (120, 220, 170)}, {"l": "RANA", "cr": 2.5, "col": (255, 180, 90)}, {"l": "SHAHRUKH", "cr": 2.0}], "slots": 3},
         {"name": "THE BIG OPENER", "sub": "FRASER-McGURK + SHAHRUKH", "seg": [{"l": "FRASER-McGURK", "cr": 7.0}, {"l": "SHAHRUKH", "cr": 2.0, "col": (255, 180, 90)}], "slots": 4},
         {"name": "THE POWERPLAY FIX", "sub": "CHAHAR + UMESH", "seg": [{"l": "CHAHAR", "cr": 8.0, "col": (255, 180, 90)}, {"l": "UMESH", "cr": 1.5}], "slots": 4}]}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"Two long shots. Fraser-McGurk, {hund(PB['Jake Fraser-McGurk']['middle'][1])} in the middle overs, on forty-nine balls. And Nissanka, {hund(PB['Pathum Nissanka']['powerplay'][1])} in the powerplay.",
     "scene": {"type": "ap_cards", "lines": [{"t": "THE"}, {"t": "LONG SHOTS", "c": "gold"}], "cards": [
         {"img": CUT + "fraser_mcgurk_dc.png", "sc": 1.0, "name": "FRASER-McGURK", "tag": "AUSTRALIA · OPENER · SET 1", "v": PB["Jake Fraser-McGurk"]["middle"][1], "dec": 1, "vl": "IPL MIDDLE-OVERS STRIKE RATE 2024-26 · 49 BALLS", "price": "BASE ₹2 CR", "note": "SMALL SAMPLE"},
         {"img": CUT + "nissanka_sl.png", "name": "NISSANKA", "tag": "SRI LANKA · OPENER · SET 1", "v": PB["Pathum Nissanka"]["powerplay"][1], "dec": 1, "vl": "IPL POWERPLAY STRIKE RATE 2024-26 · 139 BALLS", "price": "BASE ₹75 LAKH", "sc": 1.0}], "foot": "SMALL SAMPLES"}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": "Order matters. Karun, Nissanka and Fraser-McGurk are all in set one. Rana and Shahrukh come in set six.",
     "scene": {"type": "ap_sets", "lines": [{"t": "WHEN THEY"}, {"t": "COME UP", "c": "gold"}], "foot": "39 SETS · AUCTION IN GOA · 16 DECEMBER", "sets": [
         {"n": 1, "label": "CAPPED BATTERS", "who": "KARUN · NISSANKA · FRASER-McGURK"}, {"n": 4, "label": "CAPPED PACE", "who": "CHAHAR"}, {"n": 6, "label": "UNCAPPED BATTERS", "who": "RANA · SHAHRUKH"}, {"n": 19, "label": "CAPPED PACE", "who": "UMESH"}]}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": f"The trap is Hetmyer. Two crore base, set one. A great finisher, with {hund(PB['Shimron Hetmyer']['death'][1])} at the death. But in the middle overs, only {hund(PB['Shimron Hetmyer']['middle'][1])}, below the league average. Is he the answer?",
     "scene": {"type": "ap_wild", "img": CUT + "hetmyer_wi.png", "name": "HETMYER", "sc": 1.0, "chips": ["BASE ₹2 CR", "SET 1", f"DEATH {PB['Shimron Hetmyer']['death'][1]:.0f} · MIDDLE {PB['Shimron Hetmyer']['middle'][1]:.0f}"], "foot": "CSK: 6 OVERSEAS KEPT · 2 PLACES LEFT",
               "purses": [{"t": "LSG", "cr": 47.45}, {"t": "KKR", "cr": 41.65}, {"t": "CSK", "cr": 28.05, "me": True}, {"t": "PBKS", "cr": 18.6}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.2}]},
    {"vo": "So Chennai's list, in order. A powerplay bowler. A middle-overs hitter. An opener. Do you agree? Tell us in the comments.",
     "scene": {"type": "ap_verdict", "lines": [{"t": "CSK'S AUCTION"}, {"t": "IN ONE LIST", "c": "gold"}], "items": [{"t": "AN INDIAN NEW-BALL BOWLER", "s": "CHAHAR · UMESH"}, {"t": "A MIDDLE-OVERS HITTER", "s": "SHAHRUKH · KARUN · RANA"}, {"t": "AN OPENER", "s": "NISSANKA · FRASER-McGURK"}], "ask": "WHO WOULD YOU BUY?"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.5}]},
    YT_CTA,
]
SRC = ["Retentions, purse (Rs 28.05 crore) and 6 open places: BusinessToday and Sunday Guardian (Nov-Dec 2026); the squad list is from the franchise retention announcements; overseas places counted from the 8-overseas cap.",
       "Auction sets, base prices and IPL match counts: the official IPL auction list of 3 Dec 2026 (282 players, 39 sets, Goa, 16 Dec 2026), with base prices also in the KhelNow and MyKhel lists.",
       "Chennai's 2026 bowling and batting by phase (powerplay overs 1-6, middle 7-15, death 16-20), who bowled those balls, strike rate against spin and pace, and strike rates and economies for IPL 2024-26: our own analysis of the Sportmonks ball-by-ball data (analysis/team_auction.py); legal balls, super overs excluded, ranks among the ten teams. Small samples: Fraser-McGurk 49 middle-overs balls, Karun Nair 60.",
       "Prices in the split scenarios are illustrative, not predictions. Purses of Lucknow, Kolkata and Punjab: BusinessToday and Sunday Guardian."]
TAGS = ["Chennai Super Kings", "CSK", "IPL 2027", "IPL 2027 auction", "IPL auction", "CSK auction", "CSK auction preview", "Shahrukh Khan", "Karun Nair", "Nitish Rana", "Pathum Nissanka", "Shimron Hetmyer", "IPL data", "cricket analysis", "The Third Man"]
DSC = ("Chennai Super Kings IPL 2027 auction preview: Rs 28.05 crore, six places, two overseas spots. Second-best middle-overs bowling in the league, ninth-best middle-overs batting. Who is behind the middle overs, the new-ball bowlers to buy first (Deepak Chahar, Umesh Yadav), then the hitters: Shahrukh Khan, Karun Nair and Nitish Rana, with Fraser-McGurk and Nissanka as long shots, and Hetmyer as the trap.\n\n"
       "Phase economies and strike rates are our analysis (IPL 2026, and 2024-26 for players). Small samples apply. Prices in the plans are illustrative.\n\nSources:\n" + "\n".join("- " + s for s in SRC) + "\n\n#CSK #IPL2027 #IPLAuction #ChennaiSuperKings #Cricket")
short[:] = [b for b in short if not b.get("vo", "").startswith("Two long shots.")]   # keep the Short under three minutes
import ap_core_data; DSC = ap_core_data.apply(short, "csk", SRC, DSC)
_sc = [b for b in short if "scene" in b]
for _i, _b in enumerate(_sc):
    _b["scene"].setdefault("backdrop", "night"); _b["scene"]["pill"] = "CSK AUCTION PREVIEW"; _b["scene"]["team"] = "CSK"
    _b["scene"]["look"] = "v2"; _b["scene"]["step"] = [_i, len(_sc)]   # city look (owner, 12 Dec 2026)
spec = {"slug": "ipl_csk_auction_2027", "theme": "lab", "captions": "lab", "series": "data", "tag": "DATA STORY", "tagsub": "CSK AUCTION PREVIEW",
        "short_gap": {".": .95, "?": 1.0, "!": .95, "default": .6}, "short_lead": .35, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
        "files": {"long": "_unused", "short": "x"}, "thumb": {"kicker": "IPL 2027 AUCTION", "lines": [{"t": "WHO SCORES"}, {"t": "IN THE MIDDLE?", "c": "gold"}], "hero": "28.05", "herosize": 400},
        "ig_cover": {"lines": [{"t": "WHO SCORES"}, {"t": "IN THE MIDDLE?", "c": "gold"}], "sub": "IPL 2027 AUCTION", "hero": "28.05"}, "sources": SRC, "short": short,
        "yt": {"short": {"title": "Chennai Super Kings: Who Scores in the Middle at the IPL 2027 Auction? | Data Story Ep 30 #Shorts", "description": DSC, "tags": TAGS}}}
c.save(spec); voice_lint.fix_spec(spec)
json.dump(spec, open("specs/ipl_csk_auction_2027.json", "w"), ensure_ascii=False, indent=1)
print("wrote specs/ipl_csk_auction_2027.json", voice_lint.check_spec(spec, ("short",)) or "voice lint clean", "|", sum(len(x["vo"].split()) for x in short), "words")
