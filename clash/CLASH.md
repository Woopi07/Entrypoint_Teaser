# CLASH — "X vs Y" glowing stick-figure loops

Code name **CLASH** = build the next episode below that isn't DONE (`CLASH <n>` = that one).

## Style (match the reference quality)
- 1080×1920 vertical, **pure black** background, no floor texture, just a faint ground line.
- Big **bold white stick figures** with thick limbs, thin black separators, and a soft **white glow** (blur 22 px at .55 alpha plus blur 6 px at .35).
- Props in **cream** (#e8dcc0-ish). Exactly **one red accent** (#e0322c) per episode, used for the trap or the distraction.
- Small spaced white labels: the "good" trait top right, the other trait lower left (letter-spacing about 10).
- About **12 s seamless loop**, no text cards, no fades. The picture tells the lesson.
- **Sound effects only.** No music, ambience bed, or tonal cues.
- Always an **original analogy**. Never copy the reference clip (bricks + level).

## Build
1. Copy `clash/ep01_action_taker_vs_perfectionist/` (scene.html, render.mjs, sound.py, fonts) to `clash/epNN_<slug>/`.
2. Rewrite the film part of scene.html (figures via `joints/bold/mixP`, sound via `cue()`). Keep `TOTAL = 12`.
3. Check: `node $SP/err.cjs <abs scene path> 1,5,10`, then preview frames.
4. `TMPDIR=$SP bash lifelessons/build_ll.sh clash/epNN_<slug> clash_epNN_<slug> 360`
5. Verify with ffprobe (360 frames, 12 s). Re-encode at crf 21 if over 90 MB. `git add -f`, commit, push.
6. Use the generic hashtags: #discipline #motivation #inspiration #mindset #consistency #selfimprovement #lifelessons #growth #success #foryou #fyp #viral

## Episodes
| # | Clash | Analogy | Status |
|---|---|---|---|
| 1 | Action Taker vs Perfectionist | Rough ladder built rung by rung and climbed, vs sanding one perfect rung (red sanding block) | DONE |
| 2 | One Day vs Day One | One walks the road and the miles add up, vs one sits under a red "ONE DAY" sign tearing calendar pages | |
| 3 | Doer vs Planner | Rows a small boat across, vs keeps redrawing the map on the shore (red pen) | |
| 4 | Trying vs Waiting | Keeps jumping for the high bar until he grabs it, vs waits under it for it to come down (red clock) | |
| 5 | Discipline vs Motivation | Walks steady through rain with his own lantern, vs waits for a red spark that flickers out | |
| 6 | 5 AM vs 5 More Minutes | Runs a sunrise loop, vs smacks the red snooze button over and over | |
| 7 | Habit vs Hype | A small daily drip fills the jar, vs a red firework bucket splash that drains away | |
| 8 | Consistency vs Intensity | Slow chopping fells the tree, vs one huge swing and he's exhausted (red axe) | |
| 9 | Reps vs Excuses | Lifting reps builds the muscle, vs stacking a tower of red "excuse" signs | |
| 10 | Comfort Zone vs Growth Zone | Steps out of the circle onto stepping stones, vs stays in a shrinking red circle | |
| 11 | Fixed Mind vs Growth Mind | Climbs a wall that grows new holds as he reaches, vs stares at a red "CAN'T" lock | |
| 12 | Learner vs Knower | Fills his cup at a fountain, vs a full red cup overflowing that can't take more | |
| 13 | Lose vs Learn | Falls off a bike, gets back on and rides, vs throws the bike away (red flag) | |
| 14 | Scar vs Wound (love life) | Heartbreak: one stitches his heart and walks on (scar), vs keeps picking the red wound open | |
| 15 | Focus vs Phone | Fires an arrow at a target and hits it, vs a red phone glow pulls his head down | |
| 16 | Deep Work vs Busy Work | Digs one deep well and finds water, vs digs ten shallow holes (red stopwatch) | |
| 17 | Goal vs Noise | Walks a straight line to the summit flag, vs chases red notification bubbles in circles | |
| 18 | Saver vs Spender | Plants coins that grow into a tree, vs throws coins at a red sale sign | |
| 19 | Invest vs Impress | Builds a foundation underground, vs paints a red sports-car facade that falls over | |
| 20 | Silent Builder vs Loud Talker | Builds a house quietly, vs shouts into a red megaphone beside empty land | |
| 21 | Asset vs Liability | A machine that drops coins in his hand, vs a red pet monster that eats coins | |
| 22 | Real Friend vs Fake Friend | Catches you when you fall, vs steps aside holding a red phone camera | |
| 23 | Leader vs Boss | Pulls the cart at the front of the rope, vs rides on top cracking a red whip | |
| 24 | Respond vs React | Calmly catches a thrown ball, vs a red temper flare knocks everything over | |
| 25 | Giver vs Taker | Waters others' plants and his own garden blooms, vs grabs flowers that wilt in his red bag | |

## Compilations (45 s, 4 clashes x 11.25 s, hard cuts)
| # | Clashes | Status |
|---|---|---|
| C1 | Day One vs One Day (seed to tree vs red tear-off calendar) · Focus vs Phone (archer vs red phone) · Consistency vs Intensity (tapping splits boulder vs red sledgehammer, collapses) · Saver vs Spender (coin jar sprouts vs red shopping bag, empty pockets) | DONE — `clash/ep02_four_clashes` |

These four are used; pick other clashes from the list for the next compilation.
| C2 | Action Taker vs Perfectionist, 4 relatable examples (channel · gym · job hunt · drawing), each ends on a RESULT card | DONE — `clash/ep03_action_taker_4_examples` |
