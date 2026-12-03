# Script voice: how a person tells it (owner feedback, 3 Dec 2026: "generic, not engaging, AI slop")

Applies to every new spoken script (Shorts, Reels, longs). Not retro-fitted to old videos. Read it before writing `vo`; the publish gate checks the mechanical parts (see "Gate").

## What worked: the Gambhir reel (specs/gambhir_reality_check.json, 18 beats, 394 words)
1. **A real voice opens it.** Beat 1 is the person's own words on screen and in audio (a cropped press-conference clip, 8 s), before any number. Three clips in total (about 20 s of 150 s): the claim, his answer, his challenge.
2. **A contested claim, then the check.** "His claims, checked: true / true / true. But..." The viewer has a side to take from second one.
3. **People, not tables.** Every number is attached to a named person ("Kohli wins 58.8 per cent. Dhoni, forty-five."), ranked against others.
4. **A turn.** "Credit where it is due" / "Harsh, or fair?" The script argues with itself.
5. **A question you can fight about in the comments** as the last line, not a generic "who wins?".
So the recipe is not "more charts" or "more clips": it is a real voice + a claim someone could dispute + our check + a verdict + a debatable closing question. Bars/stats were still 12 of 18 beats; they worked because a person and a dispute sat on top of them.

## Rules
- **One stance per video**, stated in the first 10 seconds and again in the last line. If you cannot say it in one sentence ("Gambhir's record doesn't back his claim, but his draws are real"), do not write the script yet.
- **Open on a person or a claim, never on a template.** Not "Sixty-six slots. Twelve hundred and twenty players." Start with the thing someone would repeat to a friend.
- **One surprising detail per beat**, then the so-what. If a beat has no surprise, cut or merge it.
- **Vary the beat shape.** Never run the same sentence pattern more than twice in a row. Rotate: a question; a number first; a person first; a contrast ("on paper... in practice"); a bet ("I'd back him"); a worry.
- **Say what we think.** "I'd be nervous about Hetmyer" beats "scarcity, not form". Opinions are allowed when labelled as ours and backed by the number on screen.
- **Speak, don't present.** Contractions ("isn't", "he's", "that's"), short asides, one fragment for rhythm. Read it aloud once; fix every line you would not say to a friend.
- **Specific over grand.** Name the match, the over, the team, the amount. Cut "massive", "game-changer", "incredible", "narrative", "landscape", "delve", "tapestry", "at the end of the day".
- **End on a debatable question** tied to this video's stance, not "tell us in the comments".

## Banned patterns (AI tells)
- "Not X, Y." / "It isn't X, it's Y." / "X, not Y." as a punchline (e.g. "Not a bargain, a scarcity.", "scarcity, not form"). One per video at most, and only if it is the stance.
- Rule of three as a reflex ("fast, fierce, fearless"). Lists are for data, not rhythm.
- Stock hooks and labels reused across beats: "The wild card.", "Big name, quiet number.", "The X fix.", "The next call."
- The same skeleton for every item: "Name. Role. X against the league's Y. Teams that need him."
- Empty openers: "Let's go.", "Here's the thing.", "Buckle up.", "In a world where...".
- Hedging filler: "it is worth noting", "interestingly", "importantly", "essentially".
- Summary lines that restate the beat ("So that is the finisher.").

## Before / after (our own lines, 3 Dec 2026 reel)
- Before: "Wanindu Hasaranga. Not a bargain, a scarcity. Only Mumbai and Hyderabad are short of spin, and that is what makes him pricey."
  After: "Here's the odd one. Hasaranga's middle-overs economy is a touch worse than the league's. So why will he get paid? Mumbai and Hyderabad are the only two teams short of spin, and a bidding war needs just two."
- Before: "Ben Stokes. The wild card. He has not played an IPL season since twenty twenty-three, so there is no recent form to judge him by."
  After: "Nobody can price Ben Stokes, because there's nothing to price. No IPL season since twenty twenty-three. So the four teams with the deepest pockets get to decide what a gamble is worth."
- Before: "Shimron Hetmyer. The big name, with a quiet number. At the death, he strikes at one thirty-eight point seven..."
  After: "I'd be nervous about Hetmyer. At the death, he strikes at one thirty-eight point seven. The league: one seventy point eight. If he goes big, it's the name that got him there."
- Opening, before: "Sixty-six slots. Twelve hundred and twenty players. Nine names could draw the biggest bids."
  After: "Ten teams, sixty-six places, and one question: who gets paid? I've got nine names, and one of them I wouldn't touch."

## Visual brief (decide before scripting)
- List the real assets we hold for this video (owner photos, clips). Every beat gets one; text-and-chart-only beats need a reason.
- Ask the owner for clips of the person speaking (press conference, interview) to open the video; the hook is their voice, ours is the check.
- Pronunciation and number rules still apply (CLAUDE.md): Devanagari names, numbers in words, no source names on screen or in `vo`.

## Gate (publish_gate.py, to build)
Automated: banned patterns above, repeated sentence skeletons across beats, stock-phrase list, hook in the first two seconds, share of runtime with a real photo or clip, runtime, plus the existing lints and claim checks.
Human (owner): read it aloud, listen to the voice, scorecard 1-5 on hook / voice / visuals / insight / accuracy, ship only if nothing is below 4.
