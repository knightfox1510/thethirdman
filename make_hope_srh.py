"""Builds specs/hope_srh_2027.json: Data Stories Ep37, news Short 'Shai Hope to SRH for 3.8 crore: steal?' (IPL 2027 auction, Goa, 16 Dec 2026; vertical Short + IG version).
Auction facts: auction app screens seen live by the channel owner (Hope Rs 3.8 cr from Rs 2 cr base, 10 bids SRH vs DC; 2024 DC price Rs 75 lakh; SRH purse left Rs 34.35 cr, 20 of 25 players, 7 of 8 overseas).
Career figures: ESPNcricinfo Statsguru (Tests+ODIs+T20Is) captured by the owner on 16 Dec 2026 (single source, owner-approved). SRH batters' strike rates: our Sportmonks ball-by-ball, IPL 2025-26 (Hope: IPL 2024, his last IPL season)."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from dataops import verify as V
from variants import YT_CTA
c = V.Claims("hope_srh_2027"); AP, CI, SM = "auction_app_live", "cricinfo", "sportmonks"
c.check("Hope IPL 2027 price (cr)", 3.8, {AP: 3.8}, scope="archive"); c.check("Hope bids", 10, {AP: 10}, scope="archive"); c.check("Hope 2024 DC price (lakh)", 75, {AP: 75}, scope="archive"); c.check("SRH purse left (cr)", 34.35, {AP: 34.35}, scope="archive"); c.check("SRH overseas used", 7, {AP: 7}, scope="archive")
assert round(3.8 / .75, 1) == 5.1
NIGHT = dict(sr=138.97, sixes=66, balls=857); INDIA = dict(avg=55.02, h=8, sixes=55); WC = dict(sr=145.29, sixes=20, mat=10); SEAS = dict(mat=8, runs=539, h=4, avg=134.75, sixes=26)
for k, d in (("night", NIGHT), ("in India", INDIA), ("T20 World Cup", WC), ("2026/27 season", SEAS)):
    for kk, v in d.items(): c.check(f"Hope {k} {kk}", v, {CI: v}, scope="archive")
LG = 154.5; ROWS = {"Abhishek Sharma": (502, 199.6, 71), "Ishan Kishan": (562, 170.1, 47), "Heinrich Klaasen": (672, 165.3, 56), "Nitish Kumar Reddy": (329, 147.1, 25), "Shai Hope": (122, 150.0, 12)}
for n, (b, s, x) in ROWS.items(): c.check(f"{n} strike rate", s, {SM: s}, scope="archive"); c.check(f"{n} balls", b, {SM: b}, scope="archive")
c.check("league strike rate (IPL 2025-26)", LG, {SM: LG}, scope="archive")
C = "data/licensed/cut/"; GOLD = (255, 200, 40); MUTE = (205, 215, 240); B = "data/licensed/ref/hope_bg/"; KI = "IPL 2027 AUCTION · GOA"
def sc(bg, lines, widget=None, dim=.2, kick=KI, **kw):
    d = {"type": "kbg", "kicker": kick, "lines": lines, "widget": widget, "dim": dim, "photo": B + bg + ".jpg", "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": .3}]}; d.update(kw); return d
short = [
 {"vo": "Shai Hope. Sunrisers Hyderabad. Three point eight crore. Is that a steal?",
  "scene": sc("hero", [{"t": "HOPE TO SRH,"}, {"t": "₹3.8 CRORE", "c": "gold"}], None, dim=.0, name="Shai Hope", info="WK-BATTER · WEST INDIES · BASE ₹2 CR", sfx=[{"kind": "whoosh", "at": .02}, {"kind": "crowd", "at": .3}, {"kind": "stamp", "at": .5}])},
 {"vo": "Delhi pushed it to three point six. Hyderabad went one more. In twenty twenty-four, Delhi paid him seventy-five lakh. This is five times that. And Sunrisers still have thirty-four point three five crore.",
  "scene": sc("plain", [{"t": "THE PRICE"}, {"t": "TAG", "c": "gold"}], {"k": "tiles", "rows": [["₹3.8 CR", "SRH · 2027", "10 BIDS VS DELHI", GOLD], ["₹75 L", "DC · 2024", "HIS LAST IPL DEAL"], ["₹2 CR", "BASE PRICE", "THIS AUCTION"], ["₹34.35 CR", "SRH PURSE LEFT", "20 OF 25 PLACES FILLED"]]}, dim=.2)},
 {"vo": "Why he fits. At night, he strikes at one thirty-nine, with sixty-six sixes. In India, he averages fifty-five, with eight hundreds. And at T-twenty World Cups, one forty-five. This season alone: five hundred and thirty-nine runs, in eight matches.",
  "scene": sc("plain", [{"t": "BUILT FOR"}, {"t": "THE IPL", "c": "gold"}], {"k": "tiles", "rows": [["139", "NIGHT STRIKE RATE", "66 SIXES IN 857 BALLS", GOLD], ["55.0", "AVERAGE IN INDIA", "8 HUNDREDS · 55 SIXES"], ["145", "T20 WORLD CUP SR", "20 SIXES IN 10 MATCHES"], ["539", "RUNS THIS SEASON", "8 MATCHES · 4 HUNDREDS"]]}, dim=.2)},
 {"vo": "Sunrisers already have the fireworks. अभिषेक शर्मा, one ninety-nine point six. ईशान किशन, one seventy. Klaasen, one sixty-five. नितीश रेड्डी, one forty-seven. Hope, one fifty in his last IPL season. He is not the fireworks. He is the depth.",
  "scene": sc("plain", [{"t": "SRH ALREADY"}, {"t": "HAVE FIREWORKS", "c": "gold"}], {"k": "ladder", "rows": [("ABHISHEK", "502 BALLS · 71 SIXES", "199.6", C + "abhishek_thumb.png"), ("ISHAN", "562 BALLS · 47 SIXES", "170.1", C + "ishan_thumb.png"), ("KLAASEN", "672 BALLS · 56 SIXES", "165.3", C + "klaasen_thumb.png"), ("HOPE · 2024", "122 BALLS · 12 SIXES", "150.0", C + "hope_thumb.png"), ("NITISH REDDY", "329 BALLS · 25 SIXES", "147.1", C + "nitish_thumb.png")], "total": "LEAGUE AVERAGE 154.5"}, dim=.3)},
 {"vo": "The catch? Sunrisers have one overseas place left, and Ishan and Klaasen already keep. Hope plays only if the XI has room. At three point eight crore, though, the risk is small. A steal, if he plays. Do you agree?",
  "scene": sc("hero2", [{"t": "A STEAL,"}, {"t": "IF HE PLAYS", "c": "gold"}], None, dim=.0, name="Your call", info="ONE OVERSEAS SLOT LEFT · ₹34.35 CR IN HAND")},
 YT_CTA]
SRC = ["IPL 2027 auction, Goa, 16 Dec 2026: Shai Hope sold to Sunrisers Hyderabad for Rs 3.8 crore from a Rs 2 crore base after 10 bids with Delhi Capitals (Rs 3.6 crore the last rival bid); his 2024 Delhi price Rs 75 lakh; SRH purse left Rs 34.35 crore, 20 of 25 players, 7 of 8 overseas: auction app screens seen live by the channel owner.",
       "Career figures (Tests+ODIs+T20Is; night matches, in India, T20 World Cups, 2026/27 season, as captain): ESPNcricinfo Statsguru, captured by the channel owner on 16 Dec 2026.",
       "Strike rates of Abhishek Sharma, Ishan Kishan, Heinrich Klaasen, Nitish Kumar Reddy (IPL 2025-26) and Shai Hope (IPL 2024, his last IPL season), against the league average of 154.5: our own analysis of the Sportmonks ball-by-ball data.",
       "Photos supplied or licensed by the channel owner; IPL site headshots; team icons from official iplt20.com assets."]
TAGS = ["Shai Hope", "Shai Hope SRH", "Shai Hope IPL 2027", "Sunrisers Hyderabad", "SRH IPL 2027", "IPL 2027 auction", "SRH batting lineup", "Abhishek Sharma", "Heinrich Klaasen", "Data Stories"]
DS = ("Shai Hope to Sunrisers Hyderabad for Rs 3.8 crore: the West Indies wicketkeeper-batter was sold to SRH at the IPL 2027 auction in Goa on 16 December 2026, after 10 bids with Delhi Capitals from a Rs 2 crore base. His last IPL deal was Rs 75 lakh (Delhi, 2024). "
      "This season he has 539 runs in 8 matches with 4 hundreds (average 134.75). At night he strikes at 139 with 66 sixes; in India he averages 55 with 8 hundreds. SRH have Rs 34.35 crore left and one overseas place.\n\nSources: auction coverage, ESPNcricinfo, Sportmonks ball-by-ball.\n\n#ShaiHope #SRH #IPL2027 #IPLAuction")
spec = {"slug": "hope_srh_2027", "theme": "lab", "captions": "lab", "series": "data", "tag": "DATA STORIES", "tagsub": "IPL 2027 AUCTION · HOPE TO SRH",
        "short_gap": {".": .9, "?": 1.0, "!": .9, "default": .55}, "short_lead": .35, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
        "files": {"long": "_unused", "short": "x"}, "thumb": {"kicker": "IPL 2027 AUCTION", "lines": [{"t": "HOPE TO SRH."}, {"t": "₹3.8 CRORE", "c": "gold"}], "hero": "3.8", "herosize": 520},
        "ig_cover": {"lines": [{"t": "HOPE TO SRH,"}, {"t": "₹3.8 CRORE", "c": "gold"}], "sub": "A STEAL, IF HE PLAYS?", "hero": "3.8"}, "sources": SRC, "short": short,
        "yt": {"short": {"title": "Shai Hope to SRH for 3.8 Crore: A Steal? | IPL 2027 Auction #Shorts", "description": DS, "tags": TAGS}}}
voice_lint.fix_spec(spec)
json.dump(spec, open("specs/hope_srh_2027.json", "w"), ensure_ascii=False, indent=1)
print("wrote", voice_lint.check_spec(spec, ("short",)) or "voice lint clean", sum(len(x["vo"].split()) for x in short), "words")
