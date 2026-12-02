"""Writes specs/bhogle_never_played.json: Channel Ep 04, 'Harsha Bhogle, the man who never played for India' (VERTICAL Instagram reel, Newsprint look: theme 'retro', halftone archive photos, pull-quotes).
Storyboard: docs/storyboards/harsha_bhogle_storyboard.html, theme options: docs/storyboards/bhogle_theme_options.html. Facts: docs/HARSHA_BHOGLE_RESEARCH.md. Photos: the owner's, cleared (data/licensed/in/bhogle_*; halftone in data/licensed/cut via bhogle_halftone.py).
No source or broadcaster named in voice or on screen (voice_lint).   python3 make_bhogle.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from variants import YT_CTA
import bhogle_halftone as H
for n in ("studio", "autograph", "pressbox", "radio"): H.ht(f"data/licensed/in/bhogle_{n}.jpg", f"data/licensed/cut/bhogle_{n}_ht.jpg", cell=4 if n == "radio" else 6)
CUT = "data/licensed/cut/"
assert 2026 - 1980 == 46 and 24 - 3 == 21
short = [
    {"vo": "After the nil-nil series in New Zealand, गौतम गंभीर hit out at commentators, naming nobody. A day later, हर्षा भोगले posted this.",
     "scene": {"type": "pullquote", "kicker": "1 DEC 2026 · A DAY LATER", "quote": "As all good batsmen know, to play a long innings, you leave some balls outside the off stump.", "by": "HARSHA BHOGLE", "note": "HE NAMED NO ONE", "size": 70}},
    {"vo": "As all good batsmen know, to play a long innings, you leave some balls outside the off stump. And when you do, the bowler's aggression is wasted. I have had a long innings.",
     "scene": {"type": "pullquote", "kicker": "THE POST · 2 DEC 2026", "quote": "And when you do, the bowler's aggression is wasted. I have had a long innings. Leaving another and marking my guard for the next ball.", "by": "HARSHA BHOGLE", "size": 62}},
    {"vo": "He never played for India. He started on All India Radio at nineteen, and he has been on air for more than forty years.",
     "scene": {"type": "stats", "head": {"t": "THE OUTSIDER", "sub": "HARSHA BHOGLE"}, "tiles": [{"v": "19", "l": "HIS AGE ON ALL INDIA RADIO", "c": "gold"}, {"v": "0", "l": "MATCHES PLAYED FOR INDIA", "c": "red"}, {"v": "40+", "l": "YEARS ON AIR", "c": "ink"}]}},
    {"vo": "An engineer from Hyderabad. Chemical engineering at Osmania, then a management degree at I I M Ahmedabad.",
     "scene": {"type": "archive", "kicker": "THE ENGINEER", "img": CUT + "bhogle_studio_ht.jpg", "crop": (110, 0, 726, 656), "stamp": "PORTRAIT", "lines": ["CHEMICAL", "ENGINEER."], "sub": "Osmania, then I I M Ahmedabad."}},
    {"vo": "At nineteen, he asked why an under nineteen match should not have an under nineteen commentator. He got an audition, and a year later, he was on All India Radio.",
     "scene": {"type": "archive", "kicker": "THE AUDITION", "img": CUT + "bhogle_radio_ht.jpg", "crop": (130, 0, 541, 438), "lines": ["AT NINETEEN,", "ON AIR."], "sub": "All India Radio."}},
    {"vo": "Then advertising, then sports management. And in nineteen ninety, he went freelance.",
     "scene": {"type": "timeline", "head": {"t": "THE DETOUR", "sub": "BEFORE THE FULL-TIME VOICE"}, "events": [{"y": "FIRST", "t": "An advertising agency"}, {"y": "THEN", "t": "A sports management company"}, {"y": "1990", "t": "He goes freelance", "hl": True}]}},
    {"vo": "Nineteen ninety-one, ninety-two: the first Indian commentator invited by the Australian national broadcaster, on India's tour before the World Cup.",
     "scene": {"type": "archive", "kicker": "AUSTRALIA · 1991-92", "img": CUT + "bhogle_pressbox_ht.jpg", "crop": (700, 0, 1756, 1125), "lines": ["THE FIRST", "INDIAN VOICE."], "sub": "Invited to commentate on India's tour of Australia."}},
    {"vo": "Then the world stage: a British broadcaster's commentary team at the nineteen ninety-six and nineteen ninety-nine World Cups.",
     "scene": {"type": "archive", "kicker": "THE WORLD STAGE", "img": CUT + "bhogle_autograph_ht.jpg", "crop": (480, 0, 1536, 1125), "lines": ["1996 AND 1999", "WORLD CUPS."], "sub": "Part of a British broadcaster's commentary team."}},
    {"vo": "On the tenth of April twenty sixteen, the cricket board ended his I P L commentary contract. No reason was given. He said he did not know why.",
     "scene": {"type": "statement", "kicker": "10 APRIL 2016", "lines": [{"t": "CONTRACT"}, {"t": "ENDED.", "c": "gold"}], "sub": "No reason was given."}},
    {"vo": "Later, he said: what I thought was a setback in twenty sixteen became the biggest boost to my career. That year, he moved to digital, writing and presenting for a cricket website.",
     "scene": {"type": "pullquote", "kicker": "HIS WORDS", "quote": "What I thought was a setback in 2016 became the biggest boost to my career.", "by": "HARSHA BHOGLE", "note": "HE JOINED A CRICKET WEBSITE THAT YEAR", "size": 72}},
    {"vo": "Twenty nineteen: one of twenty-four commentators on the World Cup panel. Three Indians. The other two had played for India. He had not.",
     "scene": {"type": "stats", "head": {"t": "THE 2019 WORLD CUP PANEL", "sub": "ICC COMMENTARY TEAM"}, "tiles": [{"v": "24", "l": "COMMENTATORS ON THE PANEL", "c": "ink"}, {"v": "3", "l": "INDIANS", "c": "gold"}, {"v": "1", "l": "NEVER PLAYED FOR INDIA", "c": "red"}]}},
    {"vo": "More than forty years on air. A long innings. And now, leaving another, and marking his guard for the next ball.",
     "scene": {"type": "pullquote", "kicker": "THE LONG INNINGS", "quote": "I have had a long innings. Leaving another and marking my guard for the next ball.", "by": "HARSHA BHOGLE", "size": 70}},
    {"vo": "Can you be a great without ever playing for India? Comment one, yes. Two, no.",
     "scene": {"type": "list", "head": {"t": "YOUR CALL", "sub": "CAN YOU BE A GREAT WITHOUT PLAYING FOR INDIA?"}, "items": [{"h": "1 · YES", "d": "the voice is the career", "c": "gold", "cue": "one"}, {"h": "2 · NO", "d": "you have to have played", "cue": "two"}]}},
    dict(YT_CTA, vo="Subscribe, and we'll tell the next story the same way."),
]
SRCS = ["Career facts: Wikipedia, CricTracker (2016), Wisden interview (2018), Sportskeeda; the 10 April 2016 removal: the Indian Express, Scroll, Dawn, DNA and others; the 2019 World Cup panel (24 commentators, three Indians: Ganguly, Manjrekar, Bhogle): the ICC announcement of 16 May 2019 as reported by the Quint, India TV and others. His post of 2 December 2026: his public account. BBC at the 1996 and 1999 World Cups: Wikipedia only (to be re-checked before upload).",
        "Photographs: the channel owner's cleared images; processed in a halftone newsprint style (bhogle_halftone.py). No tweet screenshots.",
        "Gautam Gambhir's remarks of 1 December 2026: reported 'without naming anyone'; Harsha Bhogle's post names no one."]
TAGS = ["Harsha Bhogle", "cricket commentary", "Harsha Bhogle story", "voice of Indian cricket", "Gautam Gambhir", "commentators", "India Test", "cricket analysis", "The Third Man"]
DS = "Harsha Bhogle never played for India. How a chemical engineer from Hyderabad became the voice of Indian cricket: radio at nineteen, the first Indian commentator invited by the Australian national broadcaster, two World Cups, the day his IPL contract ended, and the long innings. #HarshaBhogle #Cricket"
spec = {"slug": "bhogle_never_played", "theme": "retro", "theme_long": "retro", "captions": "serif", "captions_long": False, "series": "channel", "tag": "THE THIRD MAN", "tagsub": "HARSHA BHOGLE · THE VOICE",
        "files": {"long": "_unused", "short": "x"}, "venue": {"time": "day", "crowd": [[20, 20, 22], [230, 230, 230], [25, 100, 200], [20, 60, 140]], "boards": [[20, 20, 22], [25, 100, 200]]},
        "ig_cover": {"lines": [{"t": "NEVER PLAYED"}, {"t": "FOR INDIA", "c": "gold"}], "sub": "HARSHA BHOGLE", "hero": "40+"},
        "thumb": {"kicker": "HARSHA BHOGLE", "lines": [{"t": "NEVER PLAYED"}, {"t": "FOR INDIA", "c": "gold"}], "hero": "40+", "herosize": 240},
        "sources": SRCS, "short": short, "yt": {"short": {"title": "Harsha Bhogle: The Man Who Never Played for India | Cricket Commentary #Shorts", "description": DS, "tags": TAGS}}}
for e in short: e['scene']['film'] = False          # the retro theme's sepia film filter is for What If; Newsprint keeps true colours (and the end-card logo untouched)
voice_lint.fix_spec(spec)
json.dump(spec, open("specs/bhogle_never_played.json", "w"), ensure_ascii=False, indent=1)
print("words", sum(len(s["vo"].split()) for s in short), "| lint:", voice_lint.check_spec(spec, ("short",)) or "clean")
