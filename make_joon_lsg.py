"""Builds specs/joon_lsg_2027.json: Data Stories Ep39, news Short 'Siddharth Joon to LSG for 19.75 crore' (IPL 2027 auction, Goa, 16 Dec 2026; vertical Short + IG version).
Auction facts and Joon's Delhi Premier League figures: News18 profile pasted by the channel owner on 16 Dec 2026 (single source for Joon's figures, owner-approved); previous uncapped record Rs 14.2 crore (Prashanth Veer, Kartik Sharma, CSK, IPL 2026 auction) also in that text."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from dataops import verify as V
from variants import YT_CTA
c = V.Claims("joon_lsg_2027"); N18, AP = "news18_owner", "auction_app_live"
for k, v in (("price (cr)", 19.75), ("old record (cr)", 14.2), ("DPL 2026 runs", 327), ("DPL 2026 matches", 13), ("DPL 2026 SR", 204.38), ("DPL 2026 sixes", 34), ("DPL total runs", 477), ("DPL total matches", 20), ("DPL total SR", 197.10), ("DPL 2025 runs", 150), ("DPL 2025 SR", 182.93), ("age", 20)): c.check("Joon " + k, v, {N18: v}, scope="archive")
c.check("Joon base (lakh)", 30, {AP: 30}, scope="archive"); c.check("DC last bid (cr)", 19.5, {AP: 19.5}, scope="archive")
assert round(19.75 - 14.2, 2) == 5.55 and round(19.75 + 6.4, 2) == 26.15 and 150 + 327 == 477 and 7 + 13 == 20
C = "data/licensed/cut/"; GOLD = (255, 200, 40); B = "data/licensed/ref/joon_bg/"; KI = "IPL 2027 AUCTION · GOA"
def sc(bg, lines, widget=None, dim=.2, kick=KI, **kw):
    d = {"type": "kbg", "kicker": kick, "lines": lines, "widget": widget, "dim": dim, "photo": B + bg + ".jpg", "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": .3}]}; d.update(kw); return d
short = [
 {"vo": "Siddharth Joon. Nineteen point seven five crore. He has never played a senior domestic match. Why did Lucknow pay this?",
  "scene": sc("hero", [{"t": "JOON TO LSG,"}, {"t": "₹19.75 CRORE", "c": "gold"}], None, dim=.0, name="Siddharth Joon", info="WK-BATTER · DELHI · AGE 20", sfx=[{"kind": "whoosh", "at": .02}, {"kind": "crowd", "at": .3}, {"kind": "stamp", "at": .5}])},
 {"vo": "It is the most expensive uncapped player in IPL history. The old record was fourteen point two crore, for Prashanth Veer and Kartik Sharma, last season. Joon beat it by five point five five crore. Base price, thirty lakh. Delhi Capitals, his home side, stopped at nineteen point five.",
  "scene": sc("plain", [{"t": "A NEW"}, {"t": "RECORD", "c": "gold"}], {"k": "tiles", "rows": [["₹19.75 CR", "LSG · 2027", "MOST EXPENSIVE UNCAPPED EVER", GOLD], ["₹14.2 CR", "THE OLD RECORD", "VEER AND KARTIK · CSK 2026"], ["65×", "THE BASE PRICE", "FROM ₹30 LAKH · DC STOPPED AT ₹19.5 CR"], ["20", "YEARS OLD", "LEFT-HAND KEEPER-BATTER"]]}, dim=.2)},
 {"vo": "The numbers come from the Delhi Premier League. Twenty twenty-six: three hundred and twenty-seven runs in thirteen matches, at a strike rate of two hundred and four. Thirty-four sixes, the most in the tournament. Including eighty-three not out off thirty-four balls, and seventy-six off twenty-four.",
  "scene": sc("plain", [{"t": "THE DELHI"}, {"t": "PREMIER LEAGUE", "c": "gold"}], {"k": "tiles", "rows": [["204", "STRIKE RATE · 2026", "327 RUNS IN 13 MATCHES", GOLD], ["34", "SIXES · MOST OF ANYONE", "DPL 2026 TOP"], ["83*", "OFF 34 BALLS", "VS NEW DELHI TIGERS"], ["76", "OFF 24 BALLS", "VS NORTH DELHI STRIKERS"]]}, dim=.2)},
 {"vo": "Add twenty twenty-five, and it is four hundred and seventy-seven runs in twenty matches, at one ninety-seven. The catch: that is one city's league, not senior state cricket. Lucknow are paying for the ceiling, not the record.",
  "scene": sc("plain", [{"t": "ONE CITY'S"}, {"t": "LEAGUE", "c": "gold"}], {"k": "tiles", "rows": [["477", "DPL RUNS · 2025-26", "20 MATCHES", GOLD], ["197", "CAREER STRIKE RATE", "ACROSS TWO SEASONS"], ["183", "STRIKE RATE · 2025", "150 RUNS IN 7 INNINGS"], ["0", "SENIOR STATE MATCHES", "YET TO DEBUT"]]}, dim=.3)},
 {"vo": "पंत left Lucknow for दिल्ली. Now Lucknow buy a Delhi wicketkeeper, at twenty. Is Joon worth nineteen point seven five crore? Tell us in the comments.",
  "scene": sc("hero2", [{"t": "WORTH"}, {"t": "₹19.75 CRORE?", "c": "gold"}], None, dim=.0, name="Your call", info="UNCAPPED · 20 · DELHI KEEPER")},
 YT_CTA]
SRC = ["IPL 2027 auction, Goa, 16 Dec 2026: Siddharth Joon sold to Lucknow Super Giants for Rs 19.75 crore, the most expensive uncapped player in IPL history (previous record Rs 14.2 crore, Prashanth Veer and Kartik Sharma, Chennai Super Kings, IPL 2026 auction): News18 profile supplied by the channel owner.",
       "Delhi Premier League figures (2025: 150 runs in 7 innings, strike rate 182.93; 2026: 327 runs in 13 matches, strike rate 204.38, 34 sixes; 83 not out off 34 and 76 off 24 balls; career 477 runs in 20 matches, strike rate 197.10): News18 profile supplied by the channel owner.",
       "Joon's base price (Rs 30 lakh) and Delhi Capitals' last bid (Rs 19.5 crore): auction app screen seen live by the channel owner. Broadcast clip of the Delhi Premier League final supplied by the channel owner (rights confirmed by the owner, 16 Dec 2026).",
       "Photo supplied by the channel owner, cut out onto our own background; team icons from official iplt20.com assets."]
TAGS = ["Siddharth Joon", "Siddharth Joon LSG", "Siddharth Joon IPL 2027", "Lucknow Super Giants", "LSG IPL 2027", "IPL 2027 auction", "most expensive uncapped player", "Delhi Premier League", "Data Stories"]
DS = ("Siddharth Joon to Lucknow Super Giants for Rs 19.75 crore: the 20-year-old Delhi wicketkeeper-batter became the most expensive uncapped player in IPL history at the IPL 2027 auction in Goa on 16 December 2026, beating the Rs 14.2 crore record (Prashanth Veer and Kartik Sharma, CSK, 2026). "
      "In the Delhi Premier League he has 477 runs in 20 matches at a strike rate of 197; in 2026, 327 runs in 13 matches at 204 with 34 sixes. He has yet to play senior BCCI domestic cricket.\n\nSources: News18, auction coverage.\n\n#SiddharthJoon #LSG #IPL2027 #IPLAuction")
spec = {"slug": "joon_lsg_2027", "theme": "lab", "captions": "lab", "series": "data", "tag": "DATA STORIES", "tagsub": "IPL 2027 AUCTION · JOON TO LSG",
        "short_gap": {".": .9, "?": 1.0, "!": .9, "default": .55}, "short_lead": .35, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
        "files": {"long": "_unused", "short": "x"}, "thumb": {"kicker": "IPL 2027 AUCTION", "lines": [{"t": "JOON TO LSG."}, {"t": "₹19.75 CRORE", "c": "gold"}], "hero": "19.75", "herosize": 420},
        "ig_cover": {"lines": [{"t": "JOON TO LSG,"}, {"t": "₹19.75 CRORE", "c": "gold"}], "sub": "RECORD FOR AN UNCAPPED PLAYER", "hero": "19.75"}, "sources": SRC, "short": short,
        "yt": {"short": {"title": "Siddharth Joon to LSG for 19.75 Crore: Record Price | IPL 2027 Auction #Shorts", "description": DS, "tags": TAGS}}}
voice_lint.fix_spec(spec)
json.dump(spec, open("specs/joon_lsg_2027.json", "w"), ensure_ascii=False, indent=1)
print("wrote", voice_lint.check_spec(spec, ("short",)) or "voice lint clean", sum(len(x["vo"].split()) for x in short), "words")
