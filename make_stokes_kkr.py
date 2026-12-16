"""Builds specs/ben_stokes_kkr_2027.json: Data Stories Ep35, news Short 'Ben Stokes to KKR for 14 crore' (IPL 2027 auction, Goa, 16 Dec 2026; vertical Short + IG version).
Figures from the auction app's player page, seen live by the channel owner on 16 Dec 2026 (base 2 cr, sold KKR 14 cr, 57 bids alternating KKR and RCB; earlier price history). 2017 (14.5 cr, Rising Pune Supergiants) and 2023 (16.25 cr, CSK) also checked against press.
Owner brief: use the single live source for the bidding; KKR-kit photo not available yet (England-kit photo on a KKR backdrop)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from dataops import verify as V
from variants import YT_CTA
BASE, FINAL, BIDS = 2, 14, 57; P23, P17 = 16.25, 14.5
c = V.Claims("ben_stokes_kkr_2027"); AP, PR = "auction_app_live", "press"
c.check("Stokes IPL 2027 final price (cr)", FINAL, {AP: FINAL}, scope="archive"); c.check("Stokes bids", BIDS, {AP: BIDS}, scope="archive"); c.check("Stokes base price (cr)", BASE, {AP: BASE, PR: BASE})
c.check("Stokes 2023 CSK price (cr)", P23, {AP: P23, PR: P23}); c.check("Stokes 2017 RPSG price (cr)", P17, {AP: P17, PR: P17})
c.check("KKR purse before the auction (cr)", 41.65, {"sportskeeda": 41.65, "m9": 41.65, "cricketnews": 41.65}); c.check("KKR slots before the auction", 8, {"sportskeeda": 8, "cricketnews": 8})
assert round(41.65 - FINAL, 2) == 27.65 and round(27.65 / 7, 2) == 3.95
for k, v in (("2017 overs", 44), ("2017 wickets", 14), ("2018 overs", 37), ("2018 wickets", 9), ("overs 2021-2023", 2)): c.check(f"Stokes IPL bowling {k}", v, {"sportmonks": v}, scope="archive")
GOLD = (255, 200, 40); MUTE = (205, 215, 240); PUR = (190, 150, 255); B = "data/licensed/ref/stokes_bg/"; KI = "IPL 2027 AUCTION · GOA"
def sc(bg, lines, widget=None, dim=.2, kick=KI, **kw):
    d = {"type": "kbg", "kicker": kick, "lines": lines, "widget": widget, "dim": dim, "photo": B + bg + ".jpg", "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": .3}]}; d.update(kw); return d
short = [
 {"vo": "Ben Stokes is a Kolkata Knight Rider. Fourteen crore. Sold.",
  "scene": sc("hero", [{"t": "STOKES TO KKR,"}, {"t": "₹14 CRORE", "c": "gold"}], None, dim=.0, name="Ben Stokes", info="ALL-ROUNDER · ENGLAND · BASE ₹2 CR")},
 {"vo": f"It started at two crore. Then Kolkata and Bengaluru traded bids, {voice_lint.words(BIDS) if hasattr(voice_lint,'words') else 'fifty-seven'} of them, all the way up to fourteen.",
  "scene": sc("plain", [{"t": "KKR VS RCB,"}, {"t": "57 BIDS", "c": "gold"}], {"k": "bids", "a": "KKR", "b": "RCB", "lo": BASE, "hi": FINAL, "n": BIDS, "done": "SOLD · KKR"}, dim=.1, sfx=[{"kind": "whoosh", "at": .02}, {"kind": "crowd", "at": .3}, {"kind": "stamp", "at": .85}])},
 {"vo": "In twenty twenty-three, Chennai paid sixteen point two five crore for him. In twenty seventeen, Rising Pune paid fourteen point five. Kolkata's fourteen is right in that range.",
  "scene": sc("plain", [{"t": "HIS PRICE TAGS"}, {"t": "OVER THE YEARS", "c": "gold"}], {"k": "tiles", "rows": [["₹16.25 CR", "CSK", "2023", MUTE], ["₹14.5 CR", "RISING PUNE", "2017"], ["₹14 CR", "KKR", "2027", GOLD], ["₹2 CR", "BASE PRICE", "THIS AUCTION"]]}, dim=.2)},
 {"vo": "What is left? Kolkata began with forty-one point six five crore. Now, twenty-seven point six five. Seven slots to fill, two of them overseas. That is about four crore a slot.",
  "scene": sc("plain", [{"t": "WHAT IS"}, {"t": "LEFT?", "c": "gold"}], {"k": "tiles", "rows": [["₹27.65 CR", "PURSE LEFT", "FROM ₹41.65 CR", GOLD], ["7", "SLOTS LEFT", "OF 8 BEFORE TODAY"], ["2", "OVERSEAS LEFT", "OF 3 BEFORE TODAY"], ["₹3.95 CR", "PER SLOT", "IF ALL 7 FILLED"]]}, dim=.2)},
 {"vo": "Kolkata need a fast bowler. Can they count on Stokes for four overs? In the IPL, he bowled forty-four overs in twenty seventeen. Since twenty twenty-one, just two overs in total.",
  "scene": sc("plain", [{"t": "FOUR OVERS"}, {"t": "FROM STOKES?", "c": "gold"}], {"k": "tiles", "rows": [["44", "OVERS IN 2017", "14 WICKETS · ECON 6.93", GOLD], ["37", "OVERS IN 2018", "9 WICKETS · ECON 7.92"], ["1", "OVER IN 2021", "ONE OVER"], ["1", "OVER IN 2023", "ONE OVER"]]}, dim=.2)},
 {"vo": "Say he gets the captaincy. Then he is the leader first, and a bowler second. Kolkata will still have to buy a quick bowler with that twenty-seven crore.",
  "scene": sc("hero", [{"t": "THE CAPTAIN,"}, {"t": "NOT THE QUICK", "c": "gold"}], None, dim=.0, name="Leader first, bowler second", info="KKR STILL NEED A STRIKE BOWLER · ₹27.65 CR LEFT")},
 {"vo": "Is Ben Stokes worth fourteen crore to Kolkata? Tell us in the comments.",
  "scene": sc("plain", [{"t": "WORTH"}, {"t": "₹14 CRORE?", "c": "gold"}], {"k": "stamp", "t": "YOUR CALL", "col": GOLD, "lines": ["KKR WON THE BIDDING WAR", "VERDICT IN THE COMMENTS"]}, dim=.2)},
 YT_CTA]
SRC = ["IPL 2027 auction, Goa, 16 Dec 2026: Ben Stokes sold to Kolkata Knight Riders for Rs 14 crore from a base of Rs 2 crore; 57 bids alternating between KKR and RCB. Source: auction app player page seen live by the channel owner.",
       "Earlier IPL prices (Rs 14.5 crore, Rising Pune Supergiants, 2017; Rs 16.25 crore, Chennai Super Kings, 2023): Outlook, ThePrint, SportsKeeda and Yahoo Sports reports of those auctions.",
       "Stokes IPL bowling by season (44 overs 2017, 37 overs 2018, one over each in 2021 and 2023): Sportmonks ball-by-ball."]
TAGS = ["Ben Stokes", "Ben Stokes KKR", "Ben Stokes IPL 2027", "IPL 2027 auction", "KKR vs RCB", "Kolkata Knight Riders", "Royal Challengers Bengaluru", "IPL auction news", "Data Stories"]
DS = ("Ben Stokes to KKR: the England all-rounder was sold to Kolkata Knight Riders for Rs 14 crore at the IPL 2027 auction in Goa on 16 December 2026, after KKR and RCB traded 57 bids from his Rs 2 crore base price. "
      "His earlier IPL prices: Rs 14.5 crore (Rising Pune Supergiants, 2017) and Rs 16.25 crore (Chennai Super Kings, 2023). It is his first IPL season since 2023.\n\nPurse and slots before the auction: Sportskeeda, Cricket News; purse left is our arithmetic (41.65 minus 14), assuming Stokes was the first buy. Captaincy is an assumption, not an announcement. Sources: IPL 2027 auction coverage, Outlook, ThePrint, SportsKeeda, Sportmonks.\n\n#BenStokes #KKR #RCB #IPL2027 #IPLAuction")
spec = {"slug": "ben_stokes_kkr_2027", "theme": "lab", "captions": "lab", "series": "data", "tag": "DATA STORIES", "tagsub": "IPL 2027 AUCTION · STOKES TO KKR",
        "short_gap": {".": .9, "?": 1.0, "!": .9, "default": .55}, "short_lead": .35, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
        "files": {"long": "_unused", "short": "x"}, "thumb": {"kicker": "IPL 2027 AUCTION", "lines": [{"t": "STOKES TO KKR."}, {"t": "₹14 CRORE", "c": "gold"}], "hero": "14", "herosize": 520},
        "ig_cover": {"lines": [{"t": "STOKES TO KKR,"}, {"t": "₹14 CRORE", "c": "gold"}], "sub": "KKR BEAT RCB IN A 57-BID WAR", "hero": "14"},
        "sources": SRC, "short": short,
        "yt": {"short": {"title": "Ben Stokes to KKR for 14 Crore | KKR vs RCB Bidding War #Shorts", "description": DS, "tags": TAGS}}}
voice_lint.fix_spec(spec)
json.dump(spec, open("specs/ben_stokes_kkr_2027.json", "w"), ensure_ascii=False, indent=1)
print("wrote", voice_lint.check_spec(spec, ("short",)) or "voice lint clean", sum(len(x["vo"].split()) for x in short), "words")
