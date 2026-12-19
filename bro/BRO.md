# BRO — "YOU & BRO" cinematic friendship shorts

Code name: `BRO` (next story) or `BRO <n>`. Inspired by the user's reference: two faceless figures labelled YOU and BRO
take the hard road together while everyone else takes the easy one. Original stories only — never copy a specific video.

## Style
- Vertical 1080x1920, ~36 s, sound effects only (no music, no voice).
- 3D-lite world (`setCam`/`P3`) with real camera moves: wide → close-up two-shot → back view walking → storm → payoff.
- Characters: `dude()` — round white shaded head (faceless), hoodie torso with pocket/drawstrings (front) or hood (back),
  thick tube limbs with black outlines, ball hands, `wet`, `torn`, `kneel`, `rim` (gold back-light), bold YOU / BRO labels.
- Moody palette (rain, fog, street lights, lightning) that turns golden at the payoff; one "wow" (gold burst / sparkles).
- End lines: big bold white + gold line, small "send this to yours."

## Stories
| # | Title | Status |
|---|---|---|
| 1 | The Last Bus (everyone boards COMFORT ZONE; YOU & BRO climb the storm stairs, carry each other, fist bump at sunrise) | DONE `out/bro_ep01_the_last_bus.mp4` |
| 2 | Discipline vs. Distraction (suits + briefcases; crowd follows NOISE, YOU & FOCUS take the cracked CRAFT path through a phone storm, push open FREEDOM doors, handshake in the gold hall) | DONE `out/bro_ep02_discipline_vs_distraction.mp4` |
| 3 | Quiet Loyalty (hill + oak bench; BRO carries YOU at 25, YOU carries BRO at 70; "Real loyalty doesn't expire") | DONE (spare) `out/bro_ep03_quiet_loyalty.mp4` |
| 3b | Carry Them Back (seaside dune boardwalk + lighthouse; DAD carries YOU at 6, YOU carries DAD at 40 while MOM walks beside; "Carry them while you still can") | DONE `out/bro_ep04_carry_them_back.mp4` |
| 4 | Starting Over / Not From Zero (dawn salt flat; 5-year tower collapses, rubble bricks LESSONS/SKILLS/SCARS… become stairs to the DAY ONE door; "You're not starting from zero. You're starting from experience.") | DONE `out/bro_ep05_starting_over.mp4` |
| 5 | The Gym at Closing Time (lights going off, they spot each other's last rep) | |
| 6 | The Night Shift (both working late; one wants to quit, the other hands him coffee) | |
| 7 | The Broken Bike (one bike breaks on the race, they ride double to the finish) | |
| 8 | The Wall (one boosts the other up, then gets pulled up) | |

Suit style (from #2): `dude()` takes `suit`, `tie` [rgb], `case` 'L'|'R', `caseUp` 0..1. Muted grey/earth palette, red + gold accents, 2–4 s cuts, opening and closing shots match so it loops.

## Build
`TMPDIR=<scratch> bash lifelessons/build_ll.sh bro/<dir> bro_<nn>_<slug> 1080` (software render.mjs). Scan for dark glitch frames after.

Deeper-lesson rule (user, BRO #3+): every episode carries a real life lesson most people face (loyalty over decades, caring for aging parents…), not just hype. Each episode needs a NEW setting (hill/oak and seaside boardwalk are used). No ambience bed or tonal cues — pure SFX.
