# tools/ig_skill

Vendored (MIT) from https://github.com/Jakeschincariol/instagram-agent-skill (main, 13 Sep 2026): `hookscore.py`, `hooks.json` (26 hook formulas), `beats.py`, `caption.py`, `rubric.json` (profile audit rubric), `voice.md` (template), `LICENSE`. Python standard library only, no network, nothing posts. Read before vendoring (no eval/exec/subprocess/network).

How we use it
- `python3 tools/ig_skill/hookscore.py --hook "..."`: score a Short's opening line (5-12 words, concrete marker, stakes, payload first, a viewer addressed). **It reads digits as the concrete marker; our voice-over spells numbers out, so score the on-screen hook or a digit version.** The author's own test: separates real from deliberately bad hooks well (AUC 0.83) and barely separates one creator's hits from misses (0.56). A guide, not a verdict.
- `python3 analysis/ig_hooks.py`: scores every built Short's spoken hook, on-screen hook and YouTube-title hook and compares with its YouTube views (needs G_* env) -> `data/provenance/ig_hook_scores.json`.
- `variants.py` runs `caption.py` on every Instagram caption it writes (`write_caption`) and limits hashtags to 5; keywords go in the hook and context lines (`pick_tags`, `lint_caption`).
- `beats.py --wpm 142`: timing check for a script (Shorts: 15-45 s is the skill's guide; our analytical reels deliberately run 2-2.5 min).
- `brand/instagram_voice.md` is the filled-in voice file.

Not used: the viral-research skill (drives a logged-in browser through other accounts; Instagram terms), the DM/comment growth skills.
