"""Builds specs/ipl_league_auction_2027.json: Data Stories Ep34, 'IPL 2027 auction: the most wanted players' (vertical Short + IG version). League-level wrap-up of the ten team previews (Ep24-33).
Counts how many of our ten team shortlists (ap_cards / ap_wild scenes in specs/ipl_<team>_auction_2027.json) each player appears on."""
import json, os, sys, collections
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from dataops import verify as V
from variants import YT_CTA
from make_mi_auction_helpers import w, dec, hund

TEAMS = ["mi", "lsg", "kkr", "dc", "srh", "pbks", "csk", "gt", "rr", "rcb"]
LISTS = collections.defaultdict(set)
def _walk(o, t):
    if isinstance(o, dict):
        if o.get("type") == "ap_cards":
            for cd in o["cards"]: LISTS[cd["name"]].add(t)
        if o.get("type") == "ap_wild": LISTS[o["name"]].add(t)
        for v in o.values(): _walk(v, t)
    elif isinstance(o, list):
        for v in o: _walk(v, t)
for _t in TEAMS: _walk(json.load(open(f"specs/ipl_{_t}_auction_2027.json"))["short"], _t)
N = {k: len(v) for k, v in LISTS.items()}
rows_ = json.load(open("data/ipl2027/pool.json")); POOL = {r["name"]: r for r in (rows_ if isinstance(rows_, list) else rows_["pool"])}
CUT = "data/licensed/cut/"
c = V.Claims("ipl_league_auction_2027"); OF = "iplt20_list"
c.check("places to fill across the ten teams", 66, {"businesstoday": 66, "sundayguardian": 66, "arith": 7 + 8 + 7 + 9 + 9 + 6 + 6 + 6 + 5 + 3})
c.check("players in the auction pool", 282, {"iplt20_list": 282, "time.news": 282}); c.check("overseas places across the ten teams", 25, {"businesstoday": 25, "sundayguardian": 25})
c.check("LSG purse (cr)", 47.45, {"businesstoday": 47.45, "sundayguardian": 47.45}); c.check("GT purse (cr)", 8.75, {"businesstoday": 8.75, "sundayguardian": 8.75})
for n in ("PATHIRANA", "BOULT", "HASARANGA", "UMESH YADAV", "FRASER-McGURK", "THEEKSHANA"): c.check(f"{n}: number of our ten team shortlists", N[n], {"own_specs": N[n]}, scope="archive")
for n in ("Matheesha Pathirana", "Trent Boult", "Wanindu Hasaranga", "Umesh Yadav", "Jake Fraser-McGurk", "Maheesh Theekshana", "Pathum Nissanka", "Karun Nair", "Nitish Rana", "Shahrukh Khan", "Deepak Chahar"):
    r = POOL[n]; c.check(f"{n} base price (lakh)", r["base_lakh"], {OF: r["base_lakh"]}, scope="archive"); c.check(f"{n} auction set", r["set"], {OF: r["set"]}, scope="archive")
assert N["PATHIRANA"] == 8 and N["BOULT"] == 8 and N["HASARANGA"] == 6
short = [
    {"vo": f"Ten teams. {w(66).capitalize()} places. Two hundred and eighty-two players. Lucknow have {dec(47.45)} crore. Gujarat have {dec(8.75)}. So who is everyone chasing?",
     "scene": {"type": "ap_purse", "backdrop": "dusk", "kicker": "THE AUCTION", "from": 0, "to": 47.45, "sub": "BIGGEST PURSE · LUCKNOW · GT HAS 8.75", "chips": [["66", "PLACES TO FILL"], ["282", "PLAYERS IN THE POOL"]], "lines": [{"t": "WHO IS EVERYONE"}, {"t": "CHASING?", "c": "gold"}]}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 1.4}]},
    {"vo": f"We built a shortlist for every team. Two names are on {w(N['PATHIRANA'])} of the ten. Pathirana and Boult. Hasaranga is on {w(N['HASARANGA'])}.",
     "scene": {"type": "ap_cards", "lines": [{"t": "THE MOST"}, {"t": "WANTED", "c": "gold"}], "cards": [
         {"img": CUT + "pathirana_sl.png", "name": "PATHIRANA", "tag": "SRI LANKA · PACE · SET 4", "v": N["PATHIRANA"], "dec": 0, "vl": "OF 10 TEAM SHORTLISTS", "price": "BASE ₹2 CR", "sc": 1.0},
         {"img": CUT + "boult_mi_tight.png", "name": "BOULT", "tag": "NEW ZEALAND · NEW BALL · SET 4", "v": N["BOULT"], "dec": 0, "vl": "OF 10 TEAM SHORTLISTS", "price": "BASE ₹2 CR", "sc": 1.0},
         {"img": CUT + "hasaranga_rr.png", "name": "HASARANGA", "tag": "SRI LANKA · SPIN · SET 2", "v": N["HASARANGA"], "dec": 0, "vl": "OF 10 TEAM SHORTLISTS", "price": "BASE ₹2 CR", "sc": 1.0}], "foot": "OUR SHORTLISTS FOR EACH TEAM"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 3.0}]},
    {"vo": f"Next. Umesh Yadav, Fraser-McGurk and Theekshana, each on {w(N['THEEKSHANA'])}. Umesh is the cheap one. Base one crore.",
     "scene": {"type": "ap_cards", "lines": [{"t": "THE NEXT"}, {"t": "THREE", "c": "gold"}], "cards": [
         {"img": CUT + "umesh_yadav_gt.png", "sc": 1.0, "name": "UMESH YADAV", "tag": "INDIA · NEW BALL · SET 19", "v": N["UMESH YADAV"], "dec": 0, "vl": "OF 10 TEAM SHORTLISTS", "price": "BASE ₹1 CR"},
         {"img": CUT + "fraser_mcgurk_dc.png", "sc": 1.0, "name": "FRASER-McGURK", "tag": "AUSTRALIA · OPENER · SET 1", "v": N["FRASER-McGURK"], "dec": 0, "vl": "OF 10 TEAM SHORTLISTS", "price": "BASE ₹2 CR"},
         {"img": CUT + "theekshana_sl.png", "sc": 1.0, "name": "THEEKSHANA", "tag": "SRI LANKA · SPIN · SET 5", "v": N["THEEKSHANA"], "dec": 0, "vl": "OF 10 TEAM SHORTLISTS", "price": "BASE ₹1 CR"}], "foot": "OUR SHORTLISTS FOR EACH TEAM"}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": "Order matters. Fraser-McGurk and Nissanka come first, in set one. Hasaranga is set two. Pathirana and Boult are in set four. Theekshana is set five.",
     "scene": {"type": "ap_sets", "lines": [{"t": "WHEN THEY"}, {"t": "COME UP", "c": "gold"}], "foot": "39 SETS · AUCTION IN GOA · 16 DECEMBER", "sets": [
         {"n": 1, "label": "CAPPED BATTERS", "who": "KARUN · NISSANKA · FRASER-McGURK"}, {"n": 2, "label": "ALL-ROUNDERS", "who": "HASARANGA"}, {"n": 4, "label": "CAPPED PACE", "who": "PATHIRANA · BOULT · CHAHAR"}, {"n": 5, "label": "CAPPED SPIN", "who": "THEEKSHANA"}, {"n": 6, "label": "UNCAPPED BATTERS", "who": "RANA · SHAHRUKH"}]}, "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": "So, if the shortlists are right, the two sets to watch are set four, and set five. The teams that go first will set the price. Who would you pay for? Tell us in the comments.",
     "scene": {"type": "ap_verdict", "lines": [{"t": "THE AUCTION"}, {"t": "IN ONE LIST", "c": "gold"}], "items": [{"t": "BIGGEST PURSE", "s": "LUCKNOW · ₹47.45 CR"}, {"t": "SMALLEST PURSE", "s": "GUJARAT · ₹8.75 CR"}, {"t": "MOST WANTED", "s": "PATHIRANA · BOULT"}], "ask": "WHO WOULD YOU PAY FOR?"}, "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.5}]},
    YT_CTA,
]
SRC = ["Places to fill (66), overseas places (25), and purses (Lucknow Rs 47.45 crore, Gujarat Rs 8.75 crore): BusinessToday and Sunday Guardian (Nov-Dec 2026); 282 players in the pool: the official IPL auction list of 3 Dec 2026 and time.news.",
       "Sets and base prices: the official IPL auction list of 3 Dec 2026 (282 players, 39 sets, Goa, 16 Dec 2026), with base prices also in the KhelNow and MyKhel lists.",
       "The shortlist counts are our own: how many of the ten team previews in this series (Ep 24-33) put the player on a shopping list, long-shot list, cheap-bet list or wild card. They are our picks, not predictions of what teams will do."]
TAGS = ["IPL 2027", "IPL 2027 auction", "IPL auction", "IPL auction preview", "Matheesha Pathirana", "Trent Boult", "Wanindu Hasaranga", "Maheesh Theekshana", "Jake Fraser-McGurk", "IPL data", "cricket analysis", "The Third Man"]
DSC = ("IPL 2027 auction: the most wanted players. Ten teams, 66 places, 282 players. We built a shortlist for every team, and two names are on eight of the ten: Pathirana and Boult. Hasaranga is on six. Where the money is, who comes up when, and what to watch in Goa on 16 December.\n\n"
       "The shortlist counts are our own picks, not predictions. Prices and plans in the team videos are illustrative.\n\nSources:\n" + "\n".join("- " + s for s in SRC) + "\n\n#IPL2027 #IPLAuction #Cricket #IPL")
for _b in short:
    if "scene" in _b:
        _b["scene"].setdefault("backdrop", "night"); _b["scene"]["pill"] = "IPL AUCTION"; _b["scene"]["team"] = "DC"
spec = {"slug": "ipl_league_auction_2027", "theme": "lab", "captions": "lab", "series": "data", "tag": "DATA STORY", "tagsub": "AUCTION PREVIEW PREVIEW",
        "short_gap": {".": .95, "?": 1.0, "!": .95, "default": .6}, "short_lead": .35, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
        "files": {"long": "_unused", "short": "x"}, "thumb": {"kicker": "IPL 2027 AUCTION", "lines": [{"t": "WHO IS EVERYONE"}, {"t": "CHASING?", "c": "gold"}], "hero": "66", "herosize": 400},
        "ig_cover": {"lines": [{"t": "WHO IS EVERYONE"}, {"t": "CHASING?", "c": "gold"}], "sub": "IPL 2027 AUCTION", "hero": "66"}, "sources": SRC, "short": short,
        "yt": {"short": {"title": "IPL 2027 Auction: The Most Wanted Players | Data Story Ep 34 #Shorts", "description": DSC, "tags": TAGS}}}
c.save(spec); voice_lint.fix_spec(spec)
json.dump(spec, open("specs/ipl_league_auction_2027.json", "w"), ensure_ascii=False, indent=1)
print("wrote specs/ipl_league_auction_2027.json", voice_lint.check_spec(spec, ("short",)) or "voice lint clean", "|", sum(len(x["vo"].split()) for x in short), "words")
