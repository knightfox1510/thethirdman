"""Builds specs/pathirana_mi_2027.json: Data Stories Ep36, news Short 'Matheesha Pathirana to Mumbai Indians for 28 crore' (IPL 2027 auction, Goa, 16 Dec 2026; vertical Short + IG version).
Price (28 cr, MI) as reported live by the channel owner; the old record (Pant 27 cr, LSG, 2025 auction), Green (25.20 cr, KKR, 2026 auction) and Pathirana's 18 cr (KKR, 2026) are press-checked.
Bowling figures: our Sportmonks ball-by-ball, IPL 2025-26 (league pace economy at the death 10.39). MI attack = the retained list (data/ipl2027/squads.json) plus Pathirana."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from dataops import verify as V
from variants import YT_CTA
FINAL = 28; PANT, GREEN, P26 = 27, 25.2, 18
DEATH = {"Jasprit Bumrah": (176, 7.26, 14), "Matheesha Pathirana": (143, 9.69, 11), "Corbin Bosch": (49, 9.80, 5), "Arshdeep Singh": (194, 9.90, 16), "Shardul Thakur": (102, 10.71, 10)}; LGD = 10.39
c = V.Claims("pathirana_mi_2027"); AP, PR = "owner_live", "press"
c.check("Pathirana IPL 2027 price (cr)", FINAL, {AP: FINAL}, scope="archive")
c.check("Previous IPL auction record: Pant (cr)", PANT, {"aljazeera": PANT, "tribune": PANT}); c.check("Green 2026 price (cr)", GREEN, {"espn": GREEN, "gulfnews": GREEN}); c.check("Pathirana 2026 price (cr)", P26, {"outlook": P26, "freepressjournal": P26})
for n, (b, e, w) in DEATH.items(): c.check(f"{n} death economy (IPL 2025-26)", e, {"sportmonks": e}, scope="archive"); c.check(f"{n} death balls", b, {"sportmonks": b}, scope="archive")
c.check("league pace death economy (IPL 2025-26)", LGD, {"sportmonks": LGD}, scope="archive")
assert FINAL > PANT > GREEN > P26 and [n for n, v in DEATH.items() if v[1] < LGD] == ["Jasprit Bumrah", "Matheesha Pathirana", "Corbin Bosch", "Arshdeep Singh"] and DEATH["Matheesha Pathirana"][0] == 143
C = "data/licensed/cut/"; GOLD = (255, 200, 40); MUTE = (205, 215, 240); B = "data/licensed/ref/pathirana_bg/"; KI = "IPL 2027 AUCTION · GOA"; RED = (255, 96, 96)
def sc(bg, lines, widget=None, dim=.2, kick=KI, **kw):
    d = {"type": "kbg", "kicker": kick, "lines": lines, "widget": widget, "dim": dim, "photo": B + bg + ".jpg", "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": .3}]}; d.update(kw); return d
short = [
 {"vo": "Matheesha पथिराना is a Mumbai Indian. Twenty-eight crore, after Delhi pushed it to twenty-seven point seven five. A new IPL record.",
  "scene": sc("hero", [{"t": "PATHIRANA TO MI,"}, {"t": "₹28 CRORE", "c": "gold"}], None, dim=.0, name="Matheesha Pathirana", info="PACE BOWLER · SRI LANKA", sfx=[{"kind": "whoosh", "at": .02}, {"kind": "crowd", "at": .3}, {"kind": "stamp", "at": .5}])},
 {"vo": "The old record was ऋषभ पंत, twenty-seven crore, at Lucknow. Last auction, Cameron Green got twenty-five point two. And पथिराना himself went for eighteen crore, to Kolkata.",
  "scene": sc("plain", [{"t": "THE NEW"}, {"t": "RECORD", "c": "gold"}], {"k": "tiles", "rows": [["₹28 CR", "PATHIRANA · MI", "2027", GOLD, C + "pathirana_mi_thumb.png"], ["₹27 CR", "PANT · LSG", "THE OLD RECORD", MUTE, C + "pant_thumb.png"], ["₹25.2 CR", "GREEN · KKR", "2026 AUCTION", MUTE, C + "green_thumb.png"], ["₹18 CR", "PATHIRANA · KKR", "2026 AUCTION", MUTE, C + "pathirana_sl_thumb.png"]]}, dim=.2)},
 {"vo": "Why so much? The death overs. In the last two IPL seasons, he gave nine point six nine an over at the death. The league gave ten point three nine. Eleven wickets, in a hundred and forty-three balls.",
  "scene": sc("plain", [{"t": "THE DEATH"}, {"t": "OVERS", "c": "gold"}], {"k": "big", "t": "9.69", "sub": "RUNS AN OVER AT THE DEATH", "foot": "LEAGUE AVERAGE 10.39 · 11 WICKETS IN 143 BALLS"}, dim=.2)},
 {"vo": "Now look at Mumbai's attack. बुमराह, पथिराना, Bosch, अर्शदीप. All four under the league average at the death. Only शार्दुल ठाकुर is above it.",
  "scene": sc("plain", [{"t": "MUMBAI'S"}, {"t": "DEATH ATTACK", "c": "gold"}], {"k": "ladder", "rows": [("BUMRAH", "176 BALLS · 14 WICKETS", "7.26", C + "bumrah_thumb.png"), ("PATHIRANA", "143 BALLS · 11 WICKETS", "9.69", C + "pathirana_mi_thumb.png"), ("BOSCH", "49 BALLS · 5 WICKETS", "9.80", C + "bosch_thumb.png"), ("ARSHDEEP", "194 BALLS · 16 WICKETS", "9.90", C + "arshdeep_thumb.png"), ("THAKUR", "102 BALLS · 10 WICKETS", "10.71", C + "thakur_thumb.png")], "total": "LEAGUE AVERAGE 10.39"}, dim=.3)},
 {"vo": "Is this the best death attack in the IPL? Tell us in the comments.",
  "scene": sc("hero2", [{"t": "BEST DEATH"}, {"t": "ATTACK?", "c": "gold"}], None, dim=.0, name="Bumrah · Pathirana · Arshdeep", info="MUMBAI INDIANS PACE TRIO, 2027")},
 YT_CTA]
SRC = ["IPL 2027 auction, Goa, 16 Dec 2026: Matheesha Pathirana sold to Mumbai Indians for Rs 28 crore (auction app player page seen live by the channel owner: base Rs 2 crore, final Rs 28 crore, Delhi Capitals the last rival bidder at Rs 27.75 crore).",
       "Previous records: Rishabh Pant Rs 27 crore, Lucknow Super Giants (2025 auction): Al Jazeera, Tribune, Outlook; Cameron Green Rs 25.20 crore, KKR (2026 auction): ESPN, Gulf News; Pathirana Rs 18 crore, KKR (2026 auction): Outlook, Free Press Journal.",
       "Death-over economy and wickets, IPL 2025-26 (overs 17-20, legal balls, pace bowlers league average 10.39 runs an over): Sportmonks ball-by-ball. Mumbai attack = retained list plus Pathirana.",
       "Photos supplied by the channel owner (rights confirmed by the owner); other player heads from the IPL site headshots."]
TAGS = ["Matheesha Pathirana", "Pathirana Mumbai Indians", "Pathirana 28 crore", "IPL 2027 auction", "IPL auction record", "Mumbai Indians", "Jasprit Bumrah", "death overs", "Data Stories"]
DS = ("Matheesha Pathirana to Mumbai Indians: the Sri Lanka pace bowler was sold to Mumbai for Rs 28 crore at the IPL 2027 auction in Goa on 16 December 2026, above Rishabh Pant's Rs 27 crore record. "
      "At the death in IPL 2025-26 he gave 9.69 runs an over (league 10.39) with 11 wickets in 143 balls. Mumbai's death attack: Bumrah 7.26, Pathirana 9.69, Bosch 9.80, Arshdeep 9.90, Thakur 10.71.\n\nSources: IPL 2027 auction coverage, Al Jazeera, Tribune, Outlook, ESPN, Gulf News, Sportmonks.\n\n#Pathirana #MumbaiIndians #IPL2027 #IPLAuction")
spec = {"slug": "pathirana_mi_2027", "theme": "lab", "captions": "lab", "series": "data", "tag": "DATA STORIES", "tagsub": "IPL 2027 AUCTION · PATHIRANA TO MI",
        "short_gap": {".": .9, "?": 1.0, "!": .9, "default": .55}, "short_lead": .35, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
        "files": {"long": "_unused", "short": "x"}, "thumb": {"kicker": "IPL 2027 AUCTION", "lines": [{"t": "PATHIRANA TO MI."}, {"t": "₹28 CRORE", "c": "gold"}], "hero": "28", "herosize": 520},
        "ig_cover": {"lines": [{"t": "PATHIRANA TO MI,"}, {"t": "₹28 CRORE", "c": "gold"}], "sub": "A NEW IPL AUCTION RECORD", "hero": "28"}, "sources": SRC, "short": short,
        "yt": {"short": {"title": "Matheesha Pathirana to Mumbai Indians for 28 Crore | IPL Record #Shorts", "description": DS, "tags": TAGS}}}
voice_lint.fix_spec(spec)
json.dump(spec, open("specs/pathirana_mi_2027.json", "w"), ensure_ascii=False, indent=1)
print("wrote", voice_lint.check_spec(spec, ("short",)) or "voice lint clean", sum(len(x["vo"].split()) for x in short), "words")
