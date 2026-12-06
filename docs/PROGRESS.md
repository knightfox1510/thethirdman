# IPL 2027 auction reels: progress (update after every step)

Last updated: 5 Dec 2026. Plan: docs/IPL2027_ALL_TEAMS_PLAN.md. Rules: CLAUDE.md. Restart: `./bootstrap.sh ipl_mi_auction_2027`.

## Done
- Mumbai Ep24 reel: built, IG version, Drive, tracker; private upload https://youtu.be/LNStAhXM-fc (Yeswanth: twelve wickets, economy under seven; sources disagree on overs).
- Squads/purses (data/ipl2027), pool, per-team stats, T20I fit, SMAT site data (data/provenance).
- 261 IPL-site headshots in data/licensed/in/ipl_all (fetch_ipl_all.py; backed up with datasync push raw).
- Rules: photo rights + picture selection added to CLAUDE.md.

- LSG Ep25 reel built (make_lsg_auction.py), IG version, Drive, tracker Ready (not uploaded). Per-team landmark backdrops + themes for all 10 teams (auction_landmarks.py); team-sheet photos larger.

- KKR Ep26 reel built (make_kkr_auction.py), IG, Drive, tracker Ready (not uploaded). Photos missing: Fraser-McGurk (initials), Harshit Rana.

## Open
- Shedge/Gurnoor Brar trade (PBKS/GT): single source, unverified; flag only, never state as fact.
- Photos still missing: Umesh Yadav, Satyanarayana Raju (initials on cards); Arshdeep headshot is in PBKS kit.
- Action-photo search: fetch_action.py (Commons candidates, data/licensed/in/cands/<slug>/, list in /tmp/ccw/targets.json = 76 pool/target names) running in background; Commons yields ~1 mostly-portrait image per player, so most action shots will have to come from the owner or other outlets.
- Action photos for key players (web search, cut out, contact sheet, sources.json).
- Per-team generators/specs (copy make_lsg_auction.py; analysis/team_auction.py <TEAM> ...), order: DC, SRH, PBKS, CSK, GT, RR, RCB, then league scarcity Short.
- Each new video: register in publish/series.py, voice_lint.NAMES, Drive sync, tracker row. No public upload unless asked.

## Notes
- Drive quota (15 GB) filled up on 6 Dec 2026 and drive.py uploads failed silently behind `| tail`; always read the full drive.py output. Fixed by permanently deleting 37 superseded trashed raw.zip backup versions (3.5 GB); datasync keeps creating a trashed version per push, so empty those again when usage nears the limit (about 12.5 GB used now).
- Long jobs: run as separate steps with logs and check results (the Mumbai chain once stopped silently).
- End of session: datasync push raw, commit, push.

- Drive (6 Dec 2026): two folders named 'The Third Man' existed (hq account My Drive copy and the owner's shared one, id 1pHAKl...). Merged the hq copy into the shared one (87 items moved). Uploads still count against thethirdman.hq@gmail.com (15 GB quota); owner chose 'clean up and stay'. Delete superseded iteration copies in Archive/ when near the limit.
