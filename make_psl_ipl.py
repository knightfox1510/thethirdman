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
def sc(bg, k, lines, dim=.2, q=("open", "open", "open"), sfx=None, **kw):
    d = {"type": "psl", "k": k, "kicker": KI, "lines": lines, "dim": dim, "photo": B_ + bg + ".jpg", "q": list(q),
         "sfx": sfx or [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.0}]}; d.update(kw); return d
O3 = ("open", "open", "open")
short = [
 {"vo": "Two point eight million dollars a year. For one cricketer. Mitchell Marsh has quit the IPL for the PSL. Three questions. Who pays for this? Why did he go? And is it the start of something bigger? The answers come at the end.",
  "scene": sc("hero", "hook", [{"t": "WHO PAYS"}, {"t": "THIS MAN?", "c": "gold"}], dim=0, qt=[9.0, 10.5, 11.9], sfx=[{"kind": "whoosh", "at": .02}, {"kind": "crowd", "at": 1.0}, {"kind": "stamp", "at": 2.4}])},
 {"vo": "First, the size of it. A whole PSL team's salary budget is about one point six million dollars. Marsh alone smashes straight through it. So how can a team afford that? Hold that thought.",
  "scene": sc("plain", "meter", [{"t": "ONE MAN VS"}, {"t": "A WHOLE TEAM", "c": "gold"}], q=O3, qt=[.1, .2, .3], sfx=[{"kind": "whoosh", "at": .02}, {"kind": "crowd", "at": 3.2}, {"kind": "stamp", "at": 4.3}])},
 {"vo": "Now the pay rise. At Lucknow, three point four crore a season. In the PSL, twenty-five point eight. Seven times as much, for five weeks of cricket instead of eleven.",
  "scene": sc("plain2", "stacks", [{"t": "THE PAY"}, {"t": "RISE", "c": "gold"}], q=O3, qt=[.1, .2, .3], sfx=[{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 3.4}])},
 {"vo": "And Pakistan's own stars? The best paid Pakistani last year, साइम अयूब, got four hundred and fifty thousand dollars. Marsh earns six times that. बाबर आज़म and शाहीन अफ़रीदी get a tenth. So where is all this money coming from? Question one.",
  "scene": sc("plain", "race", [{"t": "AND PAKISTAN'S"}, {"t": "OWN STARS?", "c": "gold"}], q=("now", "open", "open"), qt=[.1, .2, .3], sfx=[{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 3.9}])},
 {"vo": "Here is the trick. A PSL team's cap is forty-five crore Pakistani rupees. But the league opened a second signing window, with no limit, outside the cap. The lock came off. And the stars walked in.",
  "scene": sc("close", "lock", [{"t": "THE LOCK"}, {"t": "COMES OFF", "c": "gold"}], q=("now", "open", "open"), qt=[.1, .2, .3], sfx=[{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.3}, {"kind": "crowd", "at": 3.0}])},
 {"vo": "Six teams signed stars before the auction: मैट शॉर्ट, लॉकी फर्ग्यूसन, मैट हेनरी, कमिंडु मेंडिस, आदिल राशिद and Lance Morris. Then the second window. Marsh. पथुम निसंका. कुसल मेंडिस. Jake Fraser-McGurk.",
  "scene": sc("plain2", "chips", [{"t": "THE STARS"}, {"t": "WALK IN", "c": "gold"}], q=("now", "open", "open"), qt=[.1, .2, .3],
              pl=[["SHORT", "RAWALPINDIZ", "PKR 9.15 CR", IN + "matt_short_ipl.png"], ["FERGUSON", "QUETTA GLADIATORS", "PKR 7.63 CR", IN + "lockie_ferguson_ipl.png"], ["HENRY", "ISLAMABAD UNITED", "PKR 7.07 CR", IN + "matt_henry_ipl.png"], ["KAMINDU MENDIS", "LAHORE QALANDARS", "PKR 6.38 CR", IN + "kamindu_mendis_ipl.png"], ["ADIL RASHID", "KARACHI KINGS", "PKR 6.20 CR", None], ["LANCE MORRIS", "MULTAN SULTANS", "PKR 5.50 CR", None]],
              pl2=[["MARSH", "", "$8.4M", C + "mitch_marsh_ipl.png"], ["NISSANKA", "", "$1.2M", C + "nissanka_sl_new.png"], ["K. MENDIS", "", "3 YEARS", None], ["FRASER-MCGURK", "", "MULTAN", C + "fraser_mcgurk_dc.png"]])},
 {"vo": "But look at the scale. Royal Challengers sold for one point seven eight billion dollars. Both new PSL teams, together, twelve point seven five million. One hundred and forty times smaller. Can the PSL really afford this?",
  "scene": sc("plain", "zoom", [{"t": "THE REAL"}, {"t": "SCALE", "c": "gold"}], q=("now", "open", "open"), qt=[.1, .2, .3], sfx=[{"kind": "whoosh", "at": .02}, {"kind": "crowd", "at": 1.8}, {"kind": "stamp", "at": 4.3}])},
 {"vo": "Time for the answers. Question one. Who pays? Not the TV money alone. The Pakistan board funds it, with its share of ICC money.",
  "scene": sc("plain2", "ans1", [{"t": "ANSWER"}, {"t": "ONE", "c": "gold"}], q=("now", "open", "open"), qt=[.1, .2, .3], sfx=[{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": .8}])},
 {"vo": "Question two. Why did he go? Five weeks instead of eleven. Seven times the pay. And he is thirty-five.",
  "scene": sc("plain", "ans2", [{"t": "ANSWER"}, {"t": "TWO", "c": "gold"}], q=("done", "now", "open"), qt=[.1, .2, .3], sfx=[{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 3.4}])},
 {"vo": "Question three. Is it the start? So far, the names leaving are the released. Ferguson. Henry. Fraser-McGurk. Nissanka. Marsh is the big exception. The real test is whether a true star follows.",
  "scene": sc("close", "ans3", [{"t": "ANSWER"}, {"t": "THREE", "c": "gold"}], q=("done", "done", "now"), qt=[.1, .2, .3], sfx=[{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": 2.0}, {"kind": "stamp", "at": 3.6}],
              pl=[["FERGUSON", IN + "lockie_ferguson_ipl.png"], ["HENRY", IN + "matt_henry_ipl.png"], ["FRASER-MCGURK", C + "fraser_mcgurk_dc.png"], ["NISSANKA", C + "nissanka_sl_new.png"]])},
 YT_CTA]
SRC = ["Mitchell Marsh to Hyderabad Kingsmen: three years, USD 8.4 million (USD 2.8 million a year, about Rs 25.8 crore), confirmed to ESPNcricinfo by franchise and PSL officials; reported by Dawn, Geo, Business Recorder, Zee News, India TV (14-15 Dec 2026). Announced his IPL exit on 13 Dec 2026.",
       "Marsh's LSG salary Rs 3.4 crore a season and IPL/PSL weeks: The Cricket News (Yahoo Sports, 14 Dec 2026).",
       "PSL salary cap PKR 45 crore (50.5 crore with a direct signing), six direct signings before 23 Nov 2026 (Short PKR 9.15 cr, Ferguson 7.63, Henry 7.07, Kamindu Mendis 6.38, Rashid 6.20, Morris 5.50), PSL 12 dates 18 Mar-2 May 2027: MyKhel (27 Nov 2026), Pakistan Observer (15 Dec 2026: Nissanka USD 1.2 million, three years, Karachi Kings).",
       "IPL 2025-27 salary cap Rs 157 crore for 2027: IPL regulations as reported by Business Today and Olympics.com; Houlihan Lokey IPL valuation study (29 Jul 2026): USD 20.6 billion, RCB sale USD 1.78 billion.",
       "PSL expansion: Sialkot PKR 1.85 bn and Hyderabad PKR 1.75 bn (USD 12.75 million combined), 8 Jan 2026: Dawn, Tribune, AP/WTOP. PSL 2026-29 broadcast rights PKR 26.11 bn (about USD 93 million): Dawn, Tribune.",
       "Pakistani pay figures (Saim Ayub USD 450,000; Babar Azam and Shaheen Afridi about a tenth of Marsh's deal) and the second-window signings: channel owner's analysis and commentary notes; Pathirana (Rs 28 crore) and Joon (Rs 19.75 crore) from the IPL 2027 auction, 16 Dec 2026.",
       "Answer round: Pakistan board funding the second signing window with its ICC share, and the released-players point: channel owner's analysis and commentary notes (owner confirmed).",
       "Photos: official IPL site headshots and channel owner's licensed images, cut out onto our own background; franchise marks only to identify teams."]
TAGS = ["IPL vs PSL", "Mitchell Marsh PSL", "Mitchell Marsh Hyderabad Kingsmen", "PSL 2027", "IPL 2027", "IPL vs PSL salary", "Pakistan Super League", "Marsh LSG", "Data Stories"]
DS = ("IPL vs PSL: Mitchell Marsh signed with Hyderabad Kingsmen for USD 8.4 million over three years (USD 2.8 million a year) after announcing his IPL exit, against Rs 3.4 crore at Lucknow Super Giants. The PSL salary cap is PKR 45 crore per team (about USD 1.6 million); the IPL's is Rs 157 crore. How the money compares, who else has left, and the scale gap (IPL USD 20.6 billion; RCB sold for USD 1.78 billion).\n\n"
      "Sources: ESPNcricinfo, Dawn, Geo, MyKhel, Pakistan Observer, Houlihan Lokey, The Cricket News.\n\n#IPLvsPSL #MitchellMarsh #PSL2027 #IPL2027")
spec = {"slug": "psl_vs_ipl_2027", "theme": "lab", "captions": "lab", "series": "data", "tag": "DATA STORIES", "tagsub": "IPL vs PSL · THE MONEY GAP",
        "short_gap": {".": .9, "?": 1.0, "!": .9, "default": .55}, "short_lead": .35, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
        "files": {"long": "_unused", "short": "x"}, "thumb": {"kicker": "IPL vs PSL", "lines": [{"t": "$2.8 MILLION."}, {"t": "ONE PLAYER", "c": "gold"}], "hero": "2.8M", "herosize": 420},
        "ig_cover": {"lines": [{"t": "$2.8 MILLION"}, {"t": "ONE PLAYER", "c": "gold"}], "sub": "MARSH · IPL VS PSL", "hero": "2.8M"}, "sources": SRC, "short": short,
        "yt": {"short": {"title": "Who Pays for Mitchell Marsh's $2.8 Million? | IPL vs PSL Data Stories Ep 40 #Shorts", "description": DS, "tags": TAGS}}}
voice_lint.fix_spec(spec)
json.dump(spec, open("specs/psl_vs_ipl_2027.json", "w"), ensure_ascii=False, indent=1)
print("wrote", voice_lint.check_spec(spec, ("short",)) or "voice lint clean", sum(len(x["vo"].split()) for x in short), "words")
