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
| 2 | Consistency Over Talent (basketball: TALENT goes home, CONSISTENCY stays 365 days, buzzer-beater) | DONE `out/lonelight_ep02_consistency_over_talent.mp4` |
| 3 | The Empty Gym — black studio style (FOR THE CAMERA vs FOR HIMSELF, 5 AM deadlifts, 1 → 5 plates, gold plates payoff) | DONE `out/lonelight_ep03_the_empty_gym.mp4` (31 s, front-view lifter, faces) |
| 4 | The Empty Room (piano to empty seats) | next |
| 5 | Lights Off (last one in the office) | |
| 6 | The Road Nobody Took (cycling into the storm) | |
| 7 | Built Alone (one brick a day) | |
| 8 | The Pool at 4 AM | |
| 9 | They Left Early (mountain climb) | |
| 10 | The Bench (sub called in the final minute) | |

## Build
`TMPDIR=<scratch> bash lifelessons/build_ll.sh lonelight/<dir> lonelight_<nn>_<slug> <frames>` (frames = seconds x 30).
Ep02 adds: outdoor court (`outdoor`, lamp, fence, city), `arena` (wood floor, light banks, `arenaWall`), `hoop`, `shotBall` (swish/rimin/rimout/air), `actor` (gold `fig` or white `hero` + label), sound cues bounce/swish/buzzer.
Scan frames for dark glitch frames after build.
