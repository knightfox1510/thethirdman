"""The channel's series registry: one place that says which series, episode and name every video has.
Drive layout (publish/drive.py):  The Third Man / Series / <NN Series> / <EpNN - Title> [posted]  (folder property slug=<slug>)
File names (spec "files", applied by voice_lint.fix_spec and publish/drive_migrate.py):
    <Series>_Ep<NN>_<Subject>_Long.mp4 (+ .srt, _thumbnail.jpg, .chapters.txt),  <...>_Short_9x16.mp4 (+ .srt, _cover.jpg),  <...>_Short_9x16_IG.mp4 (Instagram version)
Add every new video here (slug -> series id, episode label, subject) before its first build."""
import re

SERIES = [  # (id, folder number, name, file prefix)
    ("myth", 1, "Myth or Data", "Myth_or_Data"),
    ("replay", 2, "The Replay Room", "Replay_Room"),
    ("tactics", 3, "Tactics Board", "Tactics_Board"),
    ("lab", 4, "The Lab", "The_Lab"),
    ("statcheck", 5, "Stat Check", "Stat_Check"),
    ("whatif", 6, "What If", "What_If"),
    ("rising", 7, "Rising Star", "Rising_Star"),
    ("flip", 8, "Flip", "Flip"),
    ("data", 9, "Data Stories", "Data_Story"),
    ("channel", 10, "Channel", "Channel"),
    ("didyouknow", 11, "Did You Know", "Did_You_Know"),
    ("anthems", 12, "Anthems", "Anthems"),
]
# slug -> (series id, episode label, subject as shown in the Drive folder name)
EPISODES = {
    "myth_ep1_kohli_knockouts": ("myth", "01", "Does Kohli Fail in Knockouts"),
    "myth_ep2_kohli_reinvention": ("myth", "02", "Is Kohli Too Slow for T20"),
    "myth_ep3_aaryavir": ("myth", "03", "Aaryavir Sehwag, Like Father Like Son"),
    "replay_4odi": ("replay", "01", "India vs New Zealand 4th ODI"),
    "replay_4odi_young": ("replay", "01b", "4th ODI extra, Will Young Two Innings in One"),
    "replay_4odi_dots": ("replay", "01c", "4th ODI extra, India 74 Percent Dot Balls"),
    "henry_6balls": ("replay", "01d", "4th ODI extra, Matt Henry 3 Wickets in 6 Balls"),
    "replay_u19_final": ("replay", "02", "India vs Pakistan U19 Asia Cup Final"),
    "replay_5odi": ("replay", "03", "India vs New Zealand 5th ODI"),
    "nz_ind_1st_test_day1": ("replay", "04", "India vs New Zealand 1st Test Day 1"),
    "nz_ind_1st_test_day2": ("replay", "05", "India vs New Zealand 1st Test Day 2"),
    "nz_ind_1st_test_day3": ("replay", "06", "India vs New Zealand 1st Test Day 3"),
    "nz_ind_1st_test_day4": ("replay", "07", "India vs New Zealand 1st Test Day 4"),
    "nz_ind_1st_test_day5": ("replay", "08", "India vs New Zealand 1st Test Day 5"),
    "nz_ind_1st_test_long": ("replay", "09", "India vs New Zealand 1st Test Analysis"),
    "nz_ind_1st_test_gill": ("replay", "10", "India vs New Zealand 1st Test Did India Quit Too Soon"),
    "santner_problem": ("tactics", "01", "The Santner Problem, NZ v IND T20Is"),
    "abhishek_plan": ("tactics", "02", "How to Bowl to Abhishek Sharma"),
    "wellington_odi": ("tactics", "03", "Wellington ODI Breakdown"),
    "nz_test_preview": ("tactics", "04", "India in New Zealand Test Preview"),
    "bay_oval_new_ball": ("tactics", "05", "Surviving the New Ball at Bay Oval"),
    "lab_ep1_abhishek_twin": ("lab", "01", "Abhishek Sharma's Statistical Twin"),
    "nz_ind_2nd_test_day1": ("replay", "11", "India vs New Zealand 2nd Test Day 1"),
    "nz_ind_2nd_test_day3": ("replay", "12", "India vs New Zealand 2nd Test Day 3"),
    "nz_ind_2nd_test_day5_preview": ("tactics", "06", "India vs New Zealand 2nd Test Day 5 Preview"),
    "nz_ind_2nd_test_day5_result": ("replay", "13", "India vs New Zealand 2nd Test Day 5 and the Series"),
    "nz_ind_series_review_long": ("replay", "14", "India vs New Zealand Test Series Review"),
    "ind_sl_1odi_inn1": ("replay", "15", "India vs Sri Lanka 1st ODI India Innings"),
    "ind_sl_1odi_analysis": ("replay", "16", "India vs Sri Lanka 1st ODI What Went Wrong"),
    "ind_sl_2odi_replay": ("replay", "17", "India vs Sri Lanka 2nd ODI How 397 Held"),
    "ind_sl_3odi_replay": ("replay", "18", "India vs Sri Lanka 3rd ODI 312 for One"),
    "athaarah_kohli_anthem": ("anthems", "01", "Kohli Athaarah"),
    "sau_kohli_anthem": ("anthems", "02", "Kohli Sau"),
    "ind_sl_1t20i_replay": ("replay", "19", "India vs Sri Lanka 1st T20I 96 in the Powerplay"),
    "lab_ep4_kohli_rauf_19th_over_hi": ("lab", "04h", "Kohli v Rauf The 19th Over Hindi"),
    "lab_ep4_kohli_rauf_19th_over": ("lab", "04", "Kohli v Rauf The 19th Over"),
    "lab_ep3_vaibhav_204": ("lab", "03", "Vaibhav Suryavanshi 204 Off 53"),
    "lab_ep2_bumrah_twin": ("lab", "02", "Bumrah's Bowling Twin"),
    "stat_check_bumrah_rashid": ("statcheck", "01", "Bumrah or Rashid"),
    "kohli_road_to_100": ("statcheck", "02", "Kohli Road to 100"),
    "kohli_road_to_100_fast": ("statcheck", "02q", "Kohli Road to 100 Quick"),
    "rohit_back_to_back_2026": ("statcheck", "03", "Rohit Back to Back Hundreds"),
    "bradman_ipl": ("whatif", "01", "Bradman in the IPL"),
    "bumrah_vs_90s": ("whatif", "02", "Bumrah vs 90s Sachin and Lara"),
    "dhoni_captain": ("whatif", "03", "Dhoni Never Became Captain"),
    "sachin_t20": ("whatif", "04", "Sachin in the T20 Era"),
    "aaryavir_sehwag": ("rising", "01", "Aaryavir Sehwag 160"),
    "flip_abhishek_openers": ("flip", "01", "Abhishek Sharma vs T20I Openers"),
    "flip_bumrah_52_tests": ("flip", "02", "Bumrah vs Fast Bowlers After 52 Tests"),
    "flip_mi_captains": ("flip", "03", "Every MI Captain vs Rohit Sharma"),
    "flip_root_same_point": ("flip", "04", "Joe Root vs Everyone at the Same Point"),
    "anchor": ("data", "01", "Is the T20 Anchor Dead"),
    "powerplay_revolution": ("data", "02", "The Powerplay Revolution"),
    "ipl_batting_evolution": ("data", "03", "How the IPL Changed T20 Batting"),
    "two_hundred": ("data", "04", "Why 200 Is the New 160"),
    "india_160": ("data", "05", "India's Missing 160"),
    "bumrah_economy": ("data", "06", "The Bumrah Paradox"),
    "death_kings": ("data", "07", "The Death Overs Kings"),
    "rcb_back_to_back": ("data", "08", "How RCB Won Back to Back"),
    "hardik_arshdeep": ("data", "09", "Hardik for Arshdeep Trade"),
    "kohli_2000_nz": ("data", "10", "Kohli vs New Zealand Milestone Watch"),
    "gambhir_player_coach": ("data", "11", "Gautam Gambhir, Player vs Coach"),
    "data_nz_ind_series": ("data", "12", "India vs New Zealand ODI Series 2026"),
    "dhoni_retires": ("channel", "01", "Dhoni Retires from the IPL"),
    "dhoni_ipl_story": ("data", "13", "Dhoni IPL Career, How He Finished"),
    "dhoni_captain_myth": ("myth", "04", "Did Dhoni CSK Just Win the Close Ones"),
    "dhoni_captaincy_all": ("data", "14", "Dhoni IPL Captaincy, the Complete Record"),
    "ipl_needs_2027": ("data", "15", "What Every IPL Team Needs"),
    "bumrah_unplayable": ("data", "16", "Bumrah Why He Is Unplayable"),
    "ipl_trades_2027": ("channel", "02", "IPL 2027 Trades, Every Deal"),
    "rohit_mumbai_cha_raja": ("channel", "03", "Mumbai cha Raja"),
    "channel_trailer": ("channel", "00", "Welcome to The Third Man"),
    "gambhir_reality_check": ("data", "17", "Gambhir Test Record Reality Check"),
    "gambhir_coaches_check": ("data", "18", "Gambhir vs Every India Test Coach"),
    "gambhir_reality_long": ("data", "19", "Gambhir Test Record Reality Check Full Breakdown"),
    "ipl_big_bids_2027": ("data", "20", "IPL 2027 Auction, Who Could Go Big"),
    "ipl_hope_2027": ("data", "21", "Shai Hope, Could He Go Big"),
    "ipl_mitchell_2027": ("data", "22", "Daryl Mitchell, T20 Test"),
    "ipl_shashank_2027": ("data", "23", "Shashank Singh, Wrong Man or Bargain"),
    "ipl_mi_auction_2027": ("data", "24", "Mumbai Indians, Auction Preview"),
    "ipl_lsg_auction_2027": ("data", "25", "Lucknow Super Giants, Auction Preview"),
    "ipl_kkr_auction_2027": ("data", "26", "Kolkata Knight Riders, Auction Preview"),
    "ipl_dc_auction_2027": ("data", "27", "Delhi Capitals, Auction Preview"),
    "ipl_srh_auction_2027": ("data", "28", "Sunrisers Hyderabad, Auction Preview"),
    "ipl_pbks_auction_2027": ("data", "29", "Punjab Kings, Auction Preview"),
    "ipl_csk_auction_2027": ("data", "30", "Chennai Super Kings, Auction Preview"),
    "ipl_gt_auction_2027": ("data", "31", "Gujarat Titans, Auction Preview"),
    "ipl_rr_auction_2027": ("data", "32", "Rajasthan Royals, Auction Preview"),
    "ipl_rcb_auction_2027": ("data", "33", "Royal Challengers Bengaluru, Auction Preview"),
    "ipl_league_auction_2027": ("data", "34", "IPL 2027 Auction, Most Wanted"),
    "ben_stokes_kkr_2027": ("data", "35", "Ben Stokes to KKR"),
    "pathirana_mi_2027": ("data", "36", "Pathirana to Mumbai"),
    "hope_srh_2027": ("data", "37", "Shai Hope to SRH"),
    "saharan_lsg_2027": ("data", "38", "Uday Saharan to LSG"),
    "joon_lsg_2027": ("data", "39", "Siddharth Joon to LSG"),
    "psl_vs_ipl_2027": ("data", "40", "IPL vs PSL The Money Gap"),
    "bhogle_never_played": ("channel", "04", "Harsha Bhogle, The Man Who Never Played for India"),
    "dyk_third_man": ("didyouknow", "01", "Third Man, Position and the Name Mystery"),
    "dyk_fielding_positions": ("didyouknow", "02", "Fielding Positions, Reading the Names"),
}
_S = {s[0]: s for s in SERIES}


def _ascii(s): return re.sub(r"_+", "_", re.sub(r"[^A-Za-z0-9]+", "_", s)).strip("_")


def info(slug):
    """-> dict(series_dir, series_name, ep, subject, folder, base) or None for an unregistered slug."""
    e = EPISODES.get(slug)
    if not e: return None
    sid, ep, subject = e; _, num, name, prefix = _S[sid]
    return {"series_dir": f"{num:02d} {name}", "series_name": name, "ep": ep, "subject": subject, "sid": sid,
            "folder": f"Ep{ep} - {subject}", "base": f"{prefix}_Ep{ep}_{_ascii(subject)}"}


def file_names(slug):
    i = info(slug)
    return {"long": i["base"] + "_Long", "short": i["base"] + "_Short_9x16"} if i else None


def apply_names(spec):
    """Point a spec's output file names at the series naming (formats that are "_unused" or absent stay as they are)."""
    nm = file_names(spec.get("slug"))
    if not nm: return spec
    f = spec.get("files") or {}
    for k in ("long", "short"):
        if f.get(k) and "unused" not in f[k].lower(): f[k] = nm[k]
    return spec
