"""Builds specs/saharan_lsg_2027.json: Data Stories Ep38, news Short 'Uday Saharan to LSG for 6.4 crore' (IPL 2027 auction, Goa, 16 Dec 2026; vertical Short + IG version).
Auction facts: auction trail seen live by the channel owner (Rs 6.4 cr from Rs 30 lakh base, 47 bids PBKS/GT/LSG, PBKS last rival at Rs 6.2 cr, first uncapped player sold).
Career figures (first-class, T20, Under-19 World Cup 2024): stats table and profile text supplied by the channel owner on 16 Dec 2026 (single source, owner-approved).
LSG gap numbers (middle-overs batting rank, finishers' death-over strike rates): our Sportmonks ball-by-ball analysis already used in the LSG auction preview (Ep30-series)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from dataops import verify as V
from variants import YT_CTA
c = V.Claims("saharan_lsg_2027"); AP, ST, SM = "auction_app_live", "owner_stats", "sportmonks"
for k, v in (("price (cr)", 6.4), ("base (lakh)", 30), ("bids", 47), ("PBKS last bid (cr)", 6.2)): c.check("Saharan " + k, v, {AP: v}, scope="archive")
assert 21 < 6.4 / 0.3 < 22
FC = dict(m=11, runs=957, avg=59.8, h=3, hs=161); T20 = dict(inn=10, runs=231, sr=169.8, sixes=16, hs=73); U19 = dict(runs=397, avg=56.71)
for k, d in (("first-class", FC), ("T20", T20), ("U19 World Cup 2024", U19)):
    for kk, v in d.items(): c.check(f"Saharan {k} {kk}", v, {ST: v}, scope="archive")
for n, v in (("Pant death SR 2025-26", 210), ("Pooran death SR 2025-26", 192), ("Samad death SR 2025-26", 187)): c.check("LSG " + n, v, {SM: v}, scope="archive")
C = "data/licensed/cut/"; GOLD = (255, 200, 40); B = "data/licensed/ref/saharan_bg/"; KI = "IPL 2027 AUCTION · GOA"
def sc(bg, lines, widget=None, dim=.2, kick=KI, **kw):
    d = {"type": "kbg", "kicker": kick, "lines": lines, "widget": widget, "dim": dim, "photo": B + bg + ".jpg", "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": .3}]}; d.update(kw); return d
short = [
 {"vo": "Uday Saharan. Lucknow. Six point four crore. For a player with a thirty lakh base. Who is he?",
  "scene": sc("hero", [{"t": "SAHARAN TO LSG,"}, {"t": "₹6.4 CRORE", "c": "gold"}], None, dim=.0, name="Uday Saharan", info="BATTER · PUNJAB · BASE ₹30 LAKH", sfx=[{"kind": "whoosh", "at": .02}, {"kind": "crowd", "at": .3}, {"kind": "stamp", "at": .5}])},
 {"vo": "Thirty lakh base. Six point four crore final. That is twenty-one times. Forty-seven bids. Punjab, his home side, stayed in until six point two. Lucknow went one more. And he is the first uncapped player sold in this auction.",
  "scene": sc("plain", [{"t": "THE PRICE"}, {"t": "JUMP", "c": "gold"}], {"k": "tiles", "rows": [["₹6.4 CR", "LSG · 2027", "FROM A ₹30 L BASE", GOLD], ["21×", "THE BASE PRICE", "PUNJAB STAYED TO ₹6.2 CR"], ["47", "BIDS", "PUNJAB, GUJARAT, LUCKNOW"], ["FIRST", "UNCAPPED PLAYER SOLD", "IPL 2027 AUCTION"]]}, dim=.2)},
 {"vo": "The numbers. In first-class cricket, nine hundred and fifty-seven runs in eleven matches, average nearly sixty, three hundreds. In T-twenty, one seventy strike rate, sixteen sixes in ten innings. And at the Under-nineteen World Cup, he captained India, and finished top scorer, with three hundred and ninety-seven runs.",
  "scene": sc("plain", [{"t": "WHAT HE"}, {"t": "HAS DONE", "c": "gold"}], {"k": "tiles", "rows": [["957", "FIRST-CLASS RUNS", "11 MATCHES · AVG 59.8 · 3 HUNDREDS", GOLD], ["169.8", "T20 STRIKE RATE", "16 SIXES IN 10 INNINGS"], ["397", "UNDER-19 WORLD CUP", "TOP SCORER · INDIA CAPTAIN"], ["161", "HIGHEST FIRST-CLASS SCORE", "3 HUNDREDS IN 19 INNINGS"]]}, dim=.2)},
 {"vo": "Why Lucknow? Last season, they were tenth with the bat in the middle overs. And the finisher पंत, two ten at the death, has gone to दिल्ली. Pooran kept one ninety-two. Samad, one eighty-seven. Saharan has played as pinch-hitter and finisher for Punjab.",
  "scene": sc("plain", [{"t": "THE LSG"}, {"t": "GAP", "c": "gold"}], {"k": "ladder", "rows": [("PANT · GONE", "DEATH OVERS · IPL 2025-26", "210"), ("POORAN", "DEATH OVERS · IPL 2025-26", "192"), ("SAMAD", "DEATH OVERS · IPL 2025-26", "187"), ("SAHARAN", "T20 STRIKE RATE · 10 INNINGS", "169.8", C + "saharan_thumb.png")], "total": "LSG: 10TH IN THE MIDDLE OVERS"}, dim=.3)},
 {"vo": "The risk? Ten T-twenty innings, and no IPL match yet. Six point four crore is a lot to pay for that. The upside? A twenty-two-year-old who has captained India, and strikes at one seventy. Worth it? Tell us in the comments.",
  "scene": sc("hero3", [{"t": "WORTH"}, {"t": "₹6.4 CRORE?", "c": "gold"}], None, dim=.0, name="Your call", info="22 · EX-INDIA UNDER-19 CAPTAIN")},
 YT_CTA]
SRC = ["IPL 2027 auction, Goa, 16 Dec 2026: Uday Saharan sold to Lucknow Super Giants for Rs 6.4 crore from a Rs 30 lakh base after 47 bids with Punjab Kings (Rs 6.2 crore the last rival bid) and Gujarat Titans; first uncapped player sold: auction trail and coverage seen live by the channel owner.",
       "First-class, T20 and Under-19 World Cup 2024 figures: stats table and player profile supplied by the channel owner on 16 Dec 2026.",
       "Death-over strike rates of Pant, Pooran and Samad (IPL 2025-26) and LSG's middle-overs batting rank: our own analysis of the Sportmonks ball-by-ball data.",
       "Photos supplied by the channel owner; team icons from official iplt20.com assets."]
TAGS = ["Uday Saharan", "Uday Saharan LSG", "Uday Saharan IPL 2027", "Lucknow Super Giants", "LSG IPL 2027", "IPL 2027 auction", "India Under-19 captain", "uncapped players IPL", "Data Stories"]
DS = ("Uday Saharan to Lucknow Super Giants for Rs 6.4 crore: the former India Under-19 captain was sold to LSG at the IPL 2027 auction in Goa on 16 December 2026, after 47 bids with Punjab Kings and Gujarat Titans, from a Rs 30 lakh base (21 times). He is the first uncapped player sold in this auction. "
      "In first-class cricket he has 957 runs in 11 matches (average 59.8, 3 hundreds); in T20 he strikes at 169.8 with 16 sixes in 10 innings; at the 2024 Under-19 World Cup he captained India and was the leading run-scorer with 397 runs.\n\nSources: auction coverage, player stats supplied by the channel, Sportmonks ball-by-ball.\n\n#UdaySaharan #LSG #IPL2027 #IPLAuction")
spec = {"slug": "saharan_lsg_2027", "theme": "lab", "captions": "lab", "series": "data", "tag": "DATA STORIES", "tagsub": "IPL 2027 AUCTION · SAHARAN TO LSG",
        "short_gap": {".": .9, "?": 1.0, "!": .9, "default": .55}, "short_lead": .35, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
        "files": {"long": "_unused", "short": "x"}, "thumb": {"kicker": "IPL 2027 AUCTION", "lines": [{"t": "SAHARAN TO LSG."}, {"t": "₹6.4 CRORE", "c": "gold"}], "hero": "6.4", "herosize": 520},
        "ig_cover": {"lines": [{"t": "SAHARAN TO LSG,"}, {"t": "₹6.4 CRORE", "c": "gold"}], "sub": "WORTH IT FOR AN UNCAPPED BATTER?", "hero": "6.4"}, "sources": SRC, "short": short,
        "yt": {"short": {"title": "Uday Saharan to LSG for 6.4 Crore: Worth It? | IPL 2027 Auction #Shorts", "description": DS, "tags": TAGS}}}
voice_lint.fix_spec(spec)
json.dump(spec, open("specs/saharan_lsg_2027.json", "w"), ensure_ascii=False, indent=1)
print("wrote", voice_lint.check_spec(spec, ("short",)) or "voice lint clean", sum(len(x["vo"].split()) for x in short), "words")
