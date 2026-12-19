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
| 2 | The Gym at Closing Time (lights going off, they spot each other's last rep) | next |
| 3 | The Night Shift (both working late; one wants to quit, the other hands him coffee) | |
| 4 | The Broken Bike (one bike breaks on the race, they ride double to the finish) | |
| 5 | The Wall (one boosts the other up, then gets pulled up) | |

## Build
`TMPDIR=<scratch> bash lifelessons/build_ll.sh bro/<dir> bro_<nn>_<slug> 1080` (software render.mjs). Scan for dark glitch frames after.
