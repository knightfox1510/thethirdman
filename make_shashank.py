"""Data Stories Ep23, Shashank Singh: 'wrong man or bargain?' (vertical Short + IG version; NOT voiced until the owner says so).
Story: the 2023 auction mix-up, the owner's photos of the auction table, two of the owner's match clips (Gujarat chase 2024, the 2025 final), and our role analytics
(analysis/ipl_shashank.py -> data/provenance/ipl_shashank.json: when he walks in, last-five-overs strike rate, wins and losses, the final's last 12 balls, the slumps).
Owner (4 Dec 2026): use the photos; no waiting for a second source on every claim (single-source stats are labelled as sample figures in the description).   python3 make_shashank.py"""
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import voice_lint
from dataops import verify as V
from variants import YT_CTA

ONES = "zero one two three four five six seven eight nine ten eleven twelve thirteen fourteen fifteen sixteen seventeen eighteen nineteen".split(); TENS = "x x twenty thirty forty fifty sixty seventy eighty ninety".split()
def w(n):
    n = int(n)
    if n < 20: return ONES[n]
    if n < 100: return TENS[n // 10] + ("-" + ONES[n % 10] if n % 10 else "")
    h, r = divmod(n, 100); return ONES[h] + " hundred" + (" and " + w(r) if r else "")
def dec(x, places=1):
    i, f = f"{x:.{places}f}".split("."); f = f.rstrip("0"); return w(int(i)) + (" point " + " ".join(ONES[int(d)] for d in f) if f else "")

S = json.load(open("data/provenance/ipl_shashank.json")); A, BS, RO, FN = S["all"], S["by_season"], S["role"], S["final2025"]; IN = {(i["date"]): i for i in S["innings"]}
GT, KK = IN["2024-04-04"], IN["2024-04-26"]
SM, CI = "sportmonks", "cricinfo_statsguru"
c = V.Claims("ipl_shashank_2027")
# ---- the auction story (press: two outlets each)
c.check("Shashank base price (Rs lakh)", 20, {"espncricinfo": 20, "statesman": 20}); c.check("Punjab were the only bidder", True, {"wisden": True, "espncricinfo": True})
c.check("owners said at the table they had confused him with another player; the hammer had come down", True, {"wisden": True, "indiatvnews": True})
c.check("the auctioneer (Mallika Sagar) said the hammer had come down; rules bar a reversal", True, {"wisden": True, "espncricinfo": True}); c.check("Punjab said next day he was on their target list", True, {"espncricinfo": True, "wisden": True})
c.check("Preity Zinta's post after the Gujarat match: he took the comments and jokes and never became a victim", True, {"instagram post (owner capture)": True}, scope="archive")
c.check("retained at Rs 5.5 crore for IPL 2025", 5.5, {"espn": 5.5, "outlook": 5.5}); c.check("retained again before the IPL 2027 auction", True, {"tribune": True, "mykhel": True})
# ---- the nights (ball data + press)
c.check("68* off 28, Kolkata chase of 262 (26 Apr 2024)", "68/28", {SM: f"{KK['runs']}/{KK['balls']}", "iplt20 match report": "68/28"})
c.check("61* off 29 v Gujarat, 4 Apr 2024 (Punjab chasing 200, won with a ball to spare)", "61/29", {SM: f"{GT['runs']}/{GT['balls']}", "owner clip scoreboard (50* off 25 then 57 off 27 at the finish)": "61/29"}, scope="archive")
assert GT["chase"] and GT["entry_over"] == 9 and GT["entry_wkts"] == 4 and GT["entry_score"] == 70 and GT["res"] == "W" and GT["team_total"] == 200
c.check("2025 final: 61* off 30, Punjab 184 v 190, lost by six", "61/30/6", {SM: f"{FN['runs']}/{FN['balls']}/{FN['lost_by']}", "press (clip title: 'Shashank Singh 61 vs RCB in final')": "61/30/6"})
for k in ("entry_over", "entry_score", "entry_wkts", "needed_before_last12", "last12_runs", "needed_before_last_over", "last_over_runs"): c.check(f"2025 final {k}", FN[k], {SM: FN[k]}, scope="archive")
assert FN["last_over_after_two"] == [0, 0, 6, 4, 6, 6] and FN["needed_before_last_over"] == 29 and FN["lost_by"] == 6 and FN["sixes"] == 6
# ---- the role (ball data only: sample figures)
for k, v in (("median entry over", RO["median_entry_over"]), ("median wickets down at entry", RO["median_entry_wkts"]), ("median score at entry", RO["median_entry_score"]), ("median balls faced", RO["median_balls"]), ("innings under ten", RO["under10"])): c.check(f"IPL 2024-26: {k}", v, {SM: v}, scope="archive")
c.check("IPL 2024-26 strike rate in the last five overs", A["death_sr"], {SM: A["death_sr"]}, scope="archive"); c.check("league strike rate in the last five overs, same seasons", A["lg_death_sr"], {SM: A["lg_death_sr"]}, scope="archive")
c.check("rank by last-five-overs strike rate among regulars (150+ balls)", f"{S['death_rank']['rank']} of {S['death_rank']['n']}", {SM: f"{S['death_rank']['rank']} of {S['death_rank']['n']}"}, scope="archive")
for y in ("2025", "2026"): c.check(f"{y} strike rate", BS[y]["sr"], {SM: BS[y]["sr"]}, scope="archive"); c.check(f"{y} league strike rate", BS[y]["lg_sr"], {SM: BS[y]["lg_sr"]}, scope="archive")
c.check("IPL 2024-26 innings", 37, {SM: A["inns"]}, scope="archive")
assert S["death_rank"]["top5"][3][0] == "Shashank Singh" and S["death_rank"]["top5"][0][0] == "Shreyas Iyer" and RO["median_entry_over"] == 13.0 and RO["median_entry_wkts"] == 4.0 and RO["under10"] == 14 and len(S["innings"]) == 37
assert abs(BS["2025"]["sr"] - BS["2025"]["lg_sr"]) < 1 and BS["2026"]["balls"] == 70

CLIPD = "out/clips_sh"
def nframes(k): return len([f for f in os.listdir(f"{CLIPD}/{k}") if f.endswith(".jpg")])
CUT = "data/licensed/cut/shashank_pbks.png"; NM = "Shashank Singh"
def play(kick, lines, big, big_sub, info, bl=(), **kw): return {"type": "photoplay", "kicker": kick, "lines": lines, "img": CUT, "big": big, "big_sub": big_sub, "name": NM, "info": info, "buyers": list(bl), "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": .3}], **kw}
def roll(clip, kick, lines, big, big_sub, tag, info, size=(920, 613), **kw): return {"type": "broll", "kicker": kick, "lines": lines, "frames": f"{CLIPD}/{clip}", "n": nframes(clip), "fps": 30, "w": size[0], "h": size[1], "tag": tag, "big": big, "big_sub": big_sub, "name": NM, "info": info, "buyers": [], "sfx": [{"kind": "whoosh", "at": .02}, {"kind": "stamp", "at": .3}], **kw}
G = lambda a, b: [{"t": a}, {"t": b, "c": "gold"}]
BP = (700, 778)
beats = [
    {"vo": "Punjab Kings paid twenty lakh rupees for Shashank Singh, and their owners tried to hand him back. Since then, only three regulars have hit the last five overs harder.", "scene": roll("st_table", "IPL 2027 AUCTION · KEPT BY PUNJAB", G("₹20 LAKH.", "WRONG MAN?"), "₹20 L", "BASE PRICE", "DUBAI · DEC 2023", "PUNJAB KINGS · RETAINED FOR 2027"), "sfx": [{"kind": "whoosh", "at": .02}]},
    {"vo": "The auctioneer, Mallika Sagar, said the hammer had come down, and the rules don't let you undo that. The next day, Punjab said he was on their list all along. Nobody outside that room knows which story is true.", "scene": roll("st_auct", "SHASHANK SINGH · 2 OF 8", G("THE HAMMER", "HAD FALLEN"), "1", "TEAM BID", "THE AUCTION · DEC 2023", "NO RULE ALLOWS A SWAP")},
    {"vo": f"So look at the player. Punjab needed {w(200)} in Ahmedabad. Shashank walked in at {w(GT['entry_score'])} for {w(GT['entry_wkts'])}, in the {['', 'first', 'second', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth', 'ninth'][GT['entry_over']]} over. He made {w(GT['runs'])} not out off {w(GT['balls'])} balls, and Punjab won with a ball to spare.", "scene": roll("gt_a", "SHASHANK SINGH · 3 OF 8", G("FIRST NIGHT,", "FIRST PROOF"), f"{GT['runs']}*", f"OFF {GT['balls']} BALLS", "GUJARAT V PUNJAB · 2024", "70 FOR 4 WHEN HE WALKED IN")},
    {"vo": "After that match, Preity Zinta wrote about the jokes and the brick bats he took after the auction. He backed himself, she said, and never became a victim.", "scene": roll("st_post", "SHASHANK SINGH · 4 OF 8", G("SHE POSTED", "THAT NIGHT"), f"{GT['runs']}*", "THE NIGHT OF THE POST", "PREITY ZINTA · INSTAGRAM", "THE JOKES AND THE BRICK BATS", size=BP)},
    {"vo": f"Here is the job. On a typical night he walks in during the {['', 'first', 'second', 'third', 'fourth', 'fifth', 'sixth', 'seventh', 'eighth', 'ninth', 'tenth', 'eleventh', 'twelfth', 'thirteenth'][int(RO['median_entry_over'])]} over, {w(RO['median_entry_wkts'])} wickets down, {w(RO['median_entry_score'])} on the board. He faces about {w(RO['median_balls'])} balls.", "scene": play("SHASHANK SINGH · 5 OF 8", G("HIS JOB,", "EVERY NIGHT"), f"{int(RO['median_entry_over'])}", "OVER HE WALKS IN", f"FOUR DOWN · {int(RO['median_entry_score'])} ON THE BOARD", scale=1.0)},
    {"vo": f"In the last five overs he scores at {dec(A['death_sr'])}. The league scores at {dec(A['lg_death_sr'])}. Only three regulars are faster, and one of them is his own teammate, Shreyas Iyer.", "scene": play("SHASHANK SINGH · 6 OF 8", G("THE LAST", "FIVE OVERS"), f"{A['death_sr']:.0f}", "STRIKE RATE", f"LEAGUE {A['lg_death_sr']:.0f} · 4TH OF {S['death_rank']['n']} REGULARS", scale=1.0)},
    {"vo": f"The final shows both sides of him. {w(FN['entry_score']).capitalize()} for {w(FN['entry_wkts'])}, chasing {w(191)}, and he made {w(FN['runs'])} not out off {w(FN['balls'])} balls. {w(FN['needed_before_last12']).capitalize()} needed off the last twelve, he scored {w(FN['last12_runs'])}. Two dots to open the last over, then six, four, six, six. He finished {w(FN['lost_by'])} runs short.", "scene": roll("fin", "SHASHANK SINGH · 7 OF 8", G("THE FINAL,", "SIX SHORT"), f"{FN['lost_by']}", "RUNS SHORT", "RCB V PUNJAB · FINAL 2025", f"{FN['runs']}* OFF {FN['balls']} · SIX SIXES")},
    {"vo": f"The slumps are real, too. {w(RO['under10']).capitalize()} of his {w(A['inns'])} innings ended under ten. In twenty twenty-five he scored at {dec(BS['2025']['sr'])}, level with the league. In twenty twenty-six, {dec(BS['2026']['sr'])}, but off just {w(BS['2026']['balls'])} balls.", "scene": play("SHASHANK SINGH · 8 OF 8", G("THE SLUMPS", "ARE REAL"), f"{RO['under10']} / {A['inns']}", "INNINGS UNDER TEN", f"2025: {BS['2025']['sr']:.0f} (LEAGUE {BS['2025']['lg_sr']:.0f}) · 2026: {BS['2026']['sr']:.0f} OFF {BS['2026']['balls']} BALLS", scale=1.0)},
    {"vo": "Punjab kept him at five and a half crore in twenty twenty-five, and kept him again this winter. So was it a mistake, or the best twenty lakh they ever spent?", "scene": play("THE ARGUMENT", G("MISTAKE,", "OR BARGAIN?"), "₹5.5 CR", "TO KEEP HIM · 2025", "KEPT AGAIN FOR 2027", ["PBKS"], buyers_label="KEPT BY", scale=1.0)},
    YT_CTA,
]
TAGS = ["Shashank Singh", "Punjab Kings", "PBKS", "Preity Zinta", "IPL 2027", "IPL 2027 auction", "IPL auction", "IPL 2025 final", "IPL data", "cricket analysis", "The Third Man"]
SRC = ["The auction story (20 Dec 2023): reports by Wisden, ESPNcricinfo, India TV and The Statesman; Punjab Kings' statement of 20 December 2023 (the franchise said he was always on its target list). Preity Zinta's Instagram post after the Gujarat match (4 April 2024). Retentions before IPL 2025 and IPL 2027: ESPN, Outlook India, The Tribune, MyKhel.",
       "Role and strike-rate figures (IPL 2024, 2025, 2026; entry over, last five overs, innings under ten, the final's last 12 balls): our own analysis of the Sportmonks ball-by-ball data (analysis/ipl_shashank.py), legal balls, super overs excluded. These figures rest on that one data set and are sample figures: league comparisons are against all batters in the same seasons; 'regulars' are batters with 150 or more last-five-overs balls in 2024-26 (22 batters).",
       "68 not out off 28 at Kolkata (26 April 2024): IPL match report and the ball data. The Gujarat chase (61 not out off 29, 4 April 2024) and the 2025 final (61 not out off 30, lost by six runs): ball data and press; match clips and auction photos supplied by the channel owner."]
DESC = ("Shashank Singh, the man Punjab Kings paid Rs 20 lakh for in December 2023: the hammer fell, the owners said they had confused him with another player, and the next day the franchise said he was on its list all along. "
        "What the numbers say: he walks in around the 13th over, four down, and hits the last five overs at 202 against a league 172; 61 not out chasing 200, 61 not out in the 2025 final (six runs short), and the slumps in between. Retained again before the IPL 2027 auction. Our read: an opinion, not a prediction.\n\n"
        "Strike-rate and role figures are our own analysis of IPL 2024-26 ball-by-ball data (37 innings, 513 balls): small sample, from one data set.\n\n#IPL2027 #IPLAuction #ShashankSingh #PunjabKings #Shorts")
def mk(slug, subj, title, desc, tags, lines, hero, files, bt):
    return {"slug": slug, "theme": "lab", "captions": "lab", "series": "data", "tag": "DATA STORY", "tagsub": subj.upper(), "short_gap": {".": .95, "?": 1.0, "!": .95, "default": .6}, "short_lead": .35, "short_duck": {"ratio": 3, "attack": 80, "release": 1500},
            "files": {"long": "_unused", "short": files}, "thumb": {"kicker": "IPL 2027 AUCTION", "lines": lines, "hero": hero, "herosize": 520}, "ig_cover": {"lines": lines, "sub": "IPL 2027 AUCTION", "hero": hero},
            "sources": SRC, "short": bt, "yt": {"short": {"title": title, "description": desc, "tags": tags}}}
sp = mk("ipl_shashank_2027", "Shashank Singh", "Shashank Singh: Wrong Man or Bargain? | IPL 2027 Data Story Ep 23 #Shorts", DESC, TAGS, [{"t": "SHASHANK SINGH:"}, {"t": "WRONG MAN?", "c": "gold"}], "₹20L", "Data_Story_Ep23_Shashank_Singh_Short_9x16", beats)
voice_lint.fix_spec(sp); c.slug = sp["slug"]; c.save(sp)
json.dump(sp, open(f"specs/{sp['slug']}.json", "w"), ensure_ascii=False, indent=1)
print("wrote", sp["slug"], voice_lint.check_spec(sp, ("short",)) or "voice lint clean", "|", sum(len(x["vo"].split()) for x in beats), "words")
