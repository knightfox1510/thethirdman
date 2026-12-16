"""Builds specs/psl_vs_ipl_2027.json: Data Stories Ep40, 'IPL vs PSL: the money gap' (Marsh's $8.4m PSL deal, 16 Dec 2026).
Marsh deal: ESPNcricinfo (franchise + PSL officials confirmed $8.4m over three years) via Dawn, Geo, Business Recorder; LSG pay Rs 3.4 cr (The Cricket News / Yahoo). Direct signings & caps: MyKhel (27 Nov 2026). PSL sale/rights: Dawn, Tribune, WTOP (AP). IPL value: Houlihan Lokey study (29 Jul 2026), RCB $1.78bn. Pay ladder (Ayub $450k, Babar/Shaheen a tenth) + Nissanka $1.2m: owner-supplied discussion + Pakistan Observer."""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from dataops import verify as V
from variants import YT_CTA
c = V.Claims("psl_vs_ipl_2027"); A, B, O = "cricinfo_via_dawn_geo", "yahoo_cricket_news", "owner_paste"
c.check("Marsh PSL total ($m)", 8.4, {A: 8.4, "brecorder": 8.4}, scope="archive"); c.check("Marsh PSL per year ($m)", 2.8, {A: 2.8, "geo": 2.8}, scope="archive")
c.check("Marsh LSG pay (cr)", 3.4, {B: 3.4, "espn": 3.4}, scope="archive"); c.check("Marsh PSL per year (cr)", 25.8, {"indiatv": 25.8, "newskarnataka": round(25.82, 1)}, scope="archive")
c.check("Ayub 2025 ($k)", 450, {O: 450}, scope="archive"); c.check("PSL cap (PKR cr)", 45, {"mykhel": 45, "psl2027": 45}, scope="archive"); c.check("IPL cap 2027 (cr)", 157, {"rules": 157, "businesstoday": 157}, scope="archive")
c.check("IPL value ($bn)", 20.6, {"hl": 20.6, "afaqs": 20.6}, scope="archive"); c.check("RCB ($bn)", 1.78, {"hl": 1.78, "gulfnews": 1.78}, scope="archive")
c.check("PSL new teams ($m)", 12.75, {"wtop": 12.75, "dawn": 12.75}, scope="archive"); c.check("PSL rights ($m)", 93, {"dawn": 93, "sportsdigest": 93}, scope="archive")
assert round(2.8 / .45, 1) == 6.2 and round(25.8 / 3.4, 1) == 7.6 and round(1780 / 12.75) == 140 and round(8.4 / 3, 1) == 2.8
IN = "data/licensed/in/ipl_all/"; C = "data/licensed/cut/"; GOLD = (255, 200, 40); GRN = (70, 225, 140); B_ = "data/licensed/ref/psl_bg/"; KI = "IPL vs PSL · THE MONEY GAP"
def sc(bg, lines, widget=None, dim=.15, **kw):
    d = {"type": "kbg", "kicker": KI, "lines": lines, "widget": widget, "dim": dim, "photo": B_ + bg + ".jpg", "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": .3}]}; d.update(kw); return d
short = [
 {"vo": "Two point eight million dollars. A year. For one cricketer. Mitchell Marsh has left the IPL for the PSL. That is more than a whole PSL team may spend on its squad.",
  "scene": sc("hero", [{"t": "$2.8 MILLION"}, {"t": "A YEAR, ONE PLAYER", "c": "gold"}], None, dim=0, name="Mitchell Marsh", info="LSG → HYDERABAD KINGSMEN", sfx=[{"kind": "whoosh", "at": .02}, {"kind": "crowd", "at": .3}, {"kind": "stamp", "at": .5}])},
 {"vo": "Hyderabad Kingsmen signed him for three years, eight point four million dollars in all. At Lucknow he earned three point four crore a season. Seven times less. And the PSL runs five weeks, the IPL eleven.",
  "scene": sc("plain", [{"t": "MARSH'S"}, {"t": "PAY RISE", "c": "gold"}], {"k": "tiles", "rows": [["$8.4 M", "THREE YEARS · KINGSMEN", "$2.8 MILLION A YEAR", GOLD], ["₹3.4 CR", "HIS LSG SALARY", "PER SEASON"], ["7×", "THE PAY RISE", "₹25.8 CR A YEAR VS ₹3.4 CR", GRN], ["5 vs 11", "WEEKS OF CRICKET", "PSL VS IPL"]]})},
 {"vo": "Pakistan's own stars? The best paid Pakistani last year, साइम अयूब, got four hundred and fifty thousand dollars. Marsh earns six times that. बाबर आज़म and शाहीन अफ़रीदी get about a tenth.",
  "scene": sc("plain2", [{"t": "AND PAKISTAN'S"}, {"t": "OWN STARS?", "c": "gold"}], {"k": "ladder", "rows": [["MARSH", "KINGSMEN · A YEAR", "$2.8M"], ["SAIM AYUB", "BEST PAKISTANI, 2025", "$450K"], ["BABAR · SHAHEEN", "ABOUT A TENTH", "1/10"]], "total": "MARSH EARNS 6× THE BEST PAKISTANI"})},
 {"vo": "How? A PSL team's salary cap is forty-five crore Pakistani rupees, about one point six million dollars. The IPL cap is one fifty-seven crore rupees, about seventeen million. But a second signing window has no limit, outside the cap.",
  "scene": sc("plain", [{"t": "THE SALARY"}, {"t": "CAP GAP", "c": "gold"}], {"k": "tiles", "rows": [["₹157 CR", "IPL SALARY CAP 2027", "ABOUT $17 MILLION", GOLD], ["PKR 45 CR", "PSL SALARY CAP", "ABOUT $1.6 MILLION", GRN], ["$2.8 M", "MARSH, ONE PLAYER", "MORE THAN THE WHOLE PSL CAP"], ["NO LIMIT", "SECOND SIGNING WINDOW", "OUTSIDE THE CAP"]]})},
 {"vo": "He is not alone. Six teams signed stars directly before the auction: मैट शॉर्ट, लॉकी फर्ग्यूसन, मैट हेनरी, कमिंडु मेंडिस, आदिल राशिद and Lance Morris. Short's fee, nine point one five crore rupees, was the biggest.",
  "scene": sc("plain2", [{"t": "SIX STARS"}, {"t": "SIGNED EARLY", "c": "gold"}], {"k": "tiles", "rows": [["SHORT", "RAWALPINDIZ", "PKR 9.15 CR", GOLD, IN + "matt_short_ipl.png"], ["FERGUSON", "QUETTA GLADIATORS", "PKR 7.63 CR", (255, 255, 255), IN + "lockie_ferguson_ipl.png"], ["HENRY", "ISLAMABAD UNITED", "PKR 7.07 CR", (255, 255, 255), IN + "matt_henry_ipl.png"], ["KAMINDU", "LAHORE QALANDARS", "PKR 6.38 CR", (255, 255, 255), IN + "kamindu_mendis_ipl.png"]]})},
 {"vo": "Then the second window. कुसल मेंडिस signed for three years. पथुम निसंका went to Karachi Kings, one point two million dollars. Jake Fraser-McGurk left the IPL auction for Multan Sultans. Marco Jansen may be next.",
  "scene": sc("plain", [{"t": "THEN THE"}, {"t": "SECOND WAVE", "c": "gold"}], {"k": "tiles", "rows": [["MARSH", "KINGSMEN · $8.4M", "3 YEARS", GOLD, C + "mitch_marsh_ipl.png"], ["NISSANKA", "KARACHI KINGS", "$1.2M · 3 YEARS", (255, 255, 255), C + "nissanka_sl_new.png"], ["FRASER-MCGURK", "MULTAN SULTANS", "OUT OF IPL AUCTION", (255, 255, 255), C + "fraser_mcgurk_dc.png"], ["KUSAL MENDIS", "PSL · 3 YEARS", "SIGNED"]]})},
 {"vo": "The scale? The IPL is a twenty point six billion dollar business. Royal Challengers alone sold for one point seven eight billion. Both new PSL teams together cost twelve point seven five million. That is one hundred and forty times less.",
  "scene": sc("plain2", [{"t": "THE REAL"}, {"t": "SCALE", "c": "gold"}], {"k": "tiles", "rows": [["$20.6 BN", "IPL BUSINESS VALUE", "2026 VALUATION", GOLD], ["$1.78 BN", "RCB ALONE SOLD FOR", "ONE IPL TEAM"], ["$12.75 M", "BOTH NEW PSL TEAMS", "SIALKOT + HYDERABAD", GRN], ["140×", "RCB VS BOTH TEAMS", "$1.78 BN VS $12.75 M"]]})},
 {"vo": "Same day, the IPL auction. पथिराना, twenty-eight crore. Siddharth Joon, uncapped, nineteen point seven five. Hetmyer joins Sunrisers. One big cheque, or a bigger league? Tell us in the comments.",
  "scene": sc("close", [{"t": "IPL OR PSL?"}, {"t": "TELL US", "c": "gold"}], {"k": "tiles", "rows": [["₹28 CR", "PATHIRANA · MI", "IPL RECORD", GOLD], ["₹19.75 CR", "JOON · LSG", "UNCAPPED RECORD"], ["SRH", "SHIMRON HETMYER", "AT SUNRISERS", GOLD, IN + "shimron_hetmyer_ipl.png"], ["$2.8 M", "MARSH · PSL", "ONE PLAYER, ONE YEAR", GRN]]}, dim=.2)},
 YT_CTA]
SRC = ["Mitchell Marsh to Hyderabad Kingsmen: three years, USD 8.4 million (USD 2.8 million a year, about Rs 25.8 crore), confirmed to ESPNcricinfo by franchise and PSL officials; reported by Dawn, Geo, Business Recorder, Zee News, India TV (14-15 Dec 2026). Announced his IPL exit on 13 Dec 2026.",
       "Marsh's LSG salary Rs 3.4 crore a season and IPL/PSL weeks: The Cricket News (Yahoo Sports, 14 Dec 2026).",
       "PSL salary cap PKR 45 crore (50.5 crore with a direct signing), six direct signings before 23 Nov 2026 (Short PKR 9.15 cr, Ferguson 7.63, Henry 7.07, Kamindu Mendis 6.38, Rashid 6.20, Morris 5.50), PSL 12 dates 18 Mar-2 May 2027: MyKhel (27 Nov 2026), Pakistan Observer (15 Dec 2026: Nissanka USD 1.2 million, three years, Karachi Kings).",
       "IPL 2025-27 salary cap Rs 157 crore for 2027: IPL regulations as reported by Business Today and Olympics.com; Houlihan Lokey IPL valuation study (29 Jul 2026): USD 20.6 billion, RCB sale USD 1.78 billion.",
       "PSL expansion: Sialkot PKR 1.85 bn and Hyderabad PKR 1.75 bn (USD 12.75 million combined), 8 Jan 2026: Dawn, Tribune, AP/WTOP. PSL 2026-29 broadcast rights PKR 26.11 bn (about USD 93 million): Dawn, Tribune.",
       "Pakistani pay figures (Saim Ayub USD 450,000; Babar Azam and Shaheen Afridi about a tenth of Marsh's deal) and the second-window signings: channel owner's analysis and commentary notes; Pathirana (Rs 28 crore) and Joon (Rs 19.75 crore) from the IPL 2027 auction, 16 Dec 2026.",
       "Photos: official IPL site headshots and channel owner's licensed images, cut out onto our own background; franchise marks only to identify teams."]
TAGS = ["IPL vs PSL", "Mitchell Marsh PSL", "Mitchell Marsh Hyderabad Kingsmen", "PSL 2027", "IPL 2027", "IPL vs PSL salary", "Pakistan Super League", "Marsh LSG", "Data Stories"]
DS = ("IPL vs PSL: Mitchell Marsh signed with Hyderabad Kingsmen for USD 8.4 million over three years (USD 2.8 million a year) after announcing his IPL exit, against Rs 3.4 crore at Lucknow Super Giants. The PSL salary cap is PKR 45 crore per team (about USD 1.6 million); the IPL's is Rs 157 crore. How the money compares, who else has left, and the scale gap (IPL USD 20.6 billion; RCB sold for USD 1.78 billion).\n\n"
      "Sources: ESPNcricinfo, Dawn, Geo, MyKhel, Pakistan Observer, Houlihan Lokey, The Cricket News.\n\n#IPLvsPSL #MitchellMarsh #PSL2027 #IPL2027")
spec = {"slug": "psl_vs_ipl_2027", "theme": "lab", "captions": "lab", "series": "data", "tag": "DATA STORIES", "tagsub": "IPL vs PSL · THE MONEY GAP",
        "short_gap": {".": .9, "?": 1.0, "!": .9, "default": .55}, "short_lead": .35, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
        "files": {"long": "_unused", "short": "x"}, "thumb": {"kicker": "IPL vs PSL", "lines": [{"t": "$2.8 MILLION."}, {"t": "ONE PLAYER", "c": "gold"}], "hero": "2.8M", "herosize": 420},
        "ig_cover": {"lines": [{"t": "$2.8 MILLION"}, {"t": "ONE PLAYER", "c": "gold"}], "sub": "MARSH · IPL VS PSL", "hero": "2.8M"}, "sources": SRC, "short": short,
        "yt": {"short": {"title": "IPL vs PSL: Mitchell Marsh's $2.8 Million Deal, Explained | Data Stories Ep 40 #Shorts", "description": DS, "tags": TAGS}}}
voice_lint.fix_spec(spec)
json.dump(spec, open("specs/psl_vs_ipl_2027.json", "w"), ensure_ascii=False, indent=1)
print("wrote", voice_lint.check_spec(spec, ("short",)) or "voice lint clean", sum(len(x["vo"].split()) for x in short), "words")
