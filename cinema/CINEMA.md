# CINEMA - wordless cinematic 3D stickman stories
Trigger: `CINEMA` (next unused story) or `CINEMA <idea>`.

**Look:** real 3D (three.js) glossy white faceless stickman, black outline, cool rim light, glossy reflecting floors, motion blur, bloom, film grade. Vertical 1080x1920, 30 fps, about 44 s, loops.
**Story:** told only by actions and the glowing label above each head. No captions, title, counters, result cards or ending message. The label CHANGES as the person changes (DREAMER -> REJECTED -> RELENTLESS) and heats white -> red. Every story needs: a fall in the first 5 s, a lonely montage, one symbolic image (the puddle reflecting the future self), a transformation, a rematch framed like shot 1, and a deeper last beat (help the rival, pass it on) that leads back into frame 1.
**Shots:** 14 shots of 2-4 s, a new camera idea each time: low tracking, low hero angle, foreground/background contrast, over-the-rim, orbit, slow push-in.
**Sound:** effects only, never music or tonal beds. Original stories and characters only.

## Stories
| # | Labels | Story | File |
|---|---|---|---|
| 1 | DREAMER > REJECTED > RELENTLESS vs FAVORITE | Blocked shot, trains alone, takes the same shot again, helps the rival up, passes the ball to a new DREAMER | out/cinema01_when_rejection_becomes_fuel.mp4 |
| 2 | INVISIBLE > UNDENIABLE vs CHOSEN | Violinist outside the concert hall | next |
| 3 | BROKEN > UNSHAKEN vs DOUBT | Climber whose own shadow (DOUBT) climbs beside them | idea |
| 4 | LATE BLOOMER vs PRODIGY | Runner who starts last, the seasons pass | idea |
| 5 | PRIDE > HUMBLE | Boxer at the top loses everything, learns from a beginner | idea |

## Build
1. Copy `cinema/ep01_rejection_fuel/` to a new folder. `engine.js` = figure, camera, light, reflection, blur. `scene.html` = sets, shots table `S` ([start, fn]), sound cues `EV`.
2. Stills: `node render.mjs <dir> 30 1.2,3.9` (about 1 s each). Always check a strip of every shot for motion and framing.
3. Full: `FRAMES=0-439 node render.mjs <dir> 30` in 3 parallel ranges (about 9 min in all).
4. Sound: `EVENTS_OUT=ev.json node render.mjs <dir> 30 0` then `python3 sound.py ev.json a.wav`; encode with a light compressor so the quiet shots stay audible.

## Recurring hero: the man in the black suit (design in `cinema/helper_design/`)
White faceless stickman, black suit, white shirt. In EVERY video he helps someone. Never a hero label or a reward for him; the person he helps gets the changing label (ALONE -> SEEN). `new Man('#ffffff', { suit: colour, hat: 1, scarf: 1, tie: false })`. Always give him a warm signature colour and gentle gestures: a plain faceless black-suit-and-red-tie figure reads as Slenderman / Hitman.
Signature item: gold hat band, gold tie, gold umbrella (red scarf ruled out: another creator's hero wears one).

### Format: 5 acts of kindness per video (user's request)
Five quick rescues (about 6 s each), then a short ending where the kindness comes back. NO text above heads, no title. Everyday relatable situations; never copy another creator's scenes.
1. ON THE WAY HOME: bus seat for a pregnant woman; holds the closing train door; catches an old woman's rolling oranges in the umbrella; carries a stroller up the stairs; gives the umbrella away in the rain. Ending: he is soaked, and the people he helped cover him.
2. THE ONES NOBODY SEES: sits with someone alone on their birthday; thanks and helps a night cleaner; water for a delivery rider in the heat; joins a kid eating alone; listens to an old man on a bench.
3. SMALL MONEY, BIG HEART: pays when a parent is short at the till; returns a dropped wallet; buys a vendor's last flowers and gives them away; leaves his food for someone hungry; pays the next stranger's fare.
4. WHEN LIFE IS HEAVY: elevator held for a wheelchair user; night-shift nurse asleep on the bus gets his shoulder; stays with a crying stranger; tapes a torn drawing; helps someone who failed an interview practise again.
5. ANIMALS AND KIDS: gets a balloon back; rescues a kitten from a drain; shelters a wet puppy; fixes a bike chain; walks a lost child to their parent.
