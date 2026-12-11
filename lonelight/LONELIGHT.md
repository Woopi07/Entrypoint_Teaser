# LONE LIGHT — cinematic "one lonely figure" shorts

Code name: `LONE LIGHT` (next story) or `LONE LIGHT <n>` (story n).

## Style
- Vertical 1080x1920, ~40 s, sound effects only (rain/wind/crowd/steps), no music.
- 3D-lite canvas renderer (see `ep01_nobody_clapped/scene.html`: `setCam`, `P3`, `world`, stands, towers, beams, track, crowd).
- Deep blue night palette, floodlight beams, rain/snow/haze, long lens (FL 1300-1600), camera moves + hard cuts.
- Arc: lonely grind -> setback -> "inner voice" shout lines (max 3-4: AGAIN. / NOT YET. / ONE MORE LAP.) -> montage of days -> payoff with crowd -> quiet ending scene + 2 closing lines.
- Original stories only (inspired by the genre, never a copy of a specific video).

## Stories
| # | Title | Status |
|---|---|---|
| 1 | Nobody Clapped (empty stadium -> final race) | DONE `out/lonelight_ep01_nobody_clapped.mp4` |
| 2 | The Last One on the Court (basketball, rain, missed shots) | next |
| 3 | The Empty Gym (5 AM, flickering lights) | |
| 4 | The Empty Room (piano to empty seats) | |
| 5 | Lights Off (last one in the office) | |
| 6 | The Road Nobody Took (cycling into the storm) | |
| 7 | Built Alone (one brick a day) | |
| 8 | The Pool at 4 AM | |
| 9 | They Left Early (mountain climb) | |
| 10 | The Bench (sub called in the final minute) | |

## Build
`TMPDIR=<scratch> bash lifelessons/build_ll.sh lonelight/<dir> lonelight_<nn>_<slug> <frames>` (frames = seconds x 30).
Scan frames for dark glitch frames after build.
