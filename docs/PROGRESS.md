# IPL 2027 auction reels: progress (update after every step)

Last updated: 5 Dec 2026. Plan: docs/IPL2027_ALL_TEAMS_PLAN.md. Rules: CLAUDE.md. Restart: `./bootstrap.sh ipl_mi_auction_2027`.

## Done
- Mumbai Ep24 reel: built, IG version, Drive, tracker; private upload https://youtu.be/sD_IkqpXOJ0 (Yeswanth: twelve wickets, economy under seven; sources disagree on overs).
- Squads/purses (data/ipl2027), pool, per-team stats, T20I fit, SMAT site data (data/provenance).
- 261 IPL-site headshots in data/licensed/in/ipl_all (fetch_ipl_all.py; backed up with datasync push raw).
- Rules: photo rights + picture selection added to CLAUDE.md.

## Open
- Shedge/Gurnoor Brar trade (PBKS/GT): single source, unverified; flag only, never state as fact.
- Action photos for key players (web search, cut out, contact sheet, sources.json).
- Per-team backdrops + palettes in auction_scenes.py (dusk hook, night rest), contact sheets.
- Per-team generators/specs, order: LSG, KKR, DC, SRH, PBKS, CSK, GT, RR, RCB, then league scarcity Short.
- Each new video: register in publish/series.py, voice_lint.NAMES, Drive sync, tracker row. No public upload unless asked.

## Notes
- Long jobs: run as separate steps with logs and check results (the Mumbai chain once stopped silently).
- End of session: datasync push raw, commit, push.
