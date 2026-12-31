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
| 2 | no labels (kindness format) | THE EMPTY SEAT: five acts, the stranger's note, everyone comes back for him | out/cinema02_the_empty_seat.mp4 |
| 3 | no labels (kindness format) | WHAT THEY DIDN'T SAY: five hidden pains, then the rider asks about his | out/cinema03_what_they_didnt_say.mp4 |
| idea | INVISIBLE > UNDENIABLE vs CHOSEN | Violinist outside the concert hall | idea |
| idea | BROKEN > UNSHAKEN vs DOUBT | Climber whose own shadow (DOUBT) climbs beside them | idea |
| idea | LATE BLOOMER vs PRODIGY | Runner who starts last, the seasons pass | idea |
| idea | PRIDE > HUMBLE | Boxer at the top loses everything, learns from a beginner | idea |

## Build
1. Copy `cinema/ep01_rejection_fuel/` to a new folder. `engine.js` = figure, camera, light, reflection, blur. `scene.html` = sets, shots table `S` ([start, fn]), sound cues `EV`.
2. Stills: `node render.mjs <dir> 30 1.2,3.9` (about 1 s each). Always check a strip of every shot for motion and framing.
3. Full: `FRAMES=0-439 node render.mjs <dir> 30` in 3 parallel ranges (about 9 min in all).
4. Sound: `EVENTS_OUT=ev.json node render.mjs <dir> 30 0` then `python3 sound.py ev.json a.wav`; encode with a light compressor so the quiet shots stay audible.

## Recurring hero: the man in the black suit (design in `cinema/helper_design/`)
White faceless stickman, black suit, white shirt. In EVERY video he helps someone. Never a hero label or a reward for him; the person he helps gets the changing label (ALONE -> SEEN). `new Man('#ffffff', { suit: colour, hat: 1, scarf: 1, tie: false })`. Always give him a warm signature colour and gentle gestures: a plain faceless black-suit-and-red-tie figure reads as Slenderman / Hitman.
**TRADEMARK (user's words): black suit with a hat.** Black suit, black hat with a gold band, gold tie; he always ends the video wearing both. The gold umbrella is a favourite prop, not required.

### Format: 5 acts of kindness per video (user's request)
Five quick rescues (about 6 s each), then a short ending where the kindness comes back. NO text above heads, no title. Everyday relatable situations; never copy another creator's scenes.
1. ON THE WAY HOME: bus seat for a pregnant woman; holds the closing train door; catches an old woman's rolling oranges in the umbrella; carries a stroller up the stairs; gives the umbrella away in the rain. Ending: he is soaked, and the people he helped cover him.
2. THE ONES NOBODY SEES: sits with someone alone on their birthday; thanks and helps a night cleaner; water for a delivery rider in the heat; joins a kid eating alone; listens to an old man on a bench.
3. SMALL MONEY, BIG HEART: pays when a parent is short at the till; returns a dropped wallet; buys a vendor's last flowers and gives them away; leaves his food for someone hungry; pays the next stranger's fare.
4. WHEN LIFE IS HEAVY: elevator held for a wheelchair user; night-shift nurse asleep on the bus gets his shoulder; stays with a crying stranger; tapes a torn drawing; helps someone who failed an interview practise again.
5. ANIMALS AND KIDS: gets a balloon back; rescues a kitten from a drain; shelters a wet puppy; fixes a bike chain; walks a lost child to their parent.

### Deeper versions (user asked "more deeper"; use these first)
Rule: each act shows a hidden pain and costs him something; the last beat reveals WHY he helps.
A. THE EMPTY SEAT: (1) gives his bus seat to a tired pregnant woman, though he is limping himself; (2) buys every flower from an old seller who sold nothing all day, then gives her the first one; (3) a father hides that he isn't eating so his child can, a second plate arrives, already paid; (4) a night cleaner's child waits asleep in the hallway, he covers the child with his jacket and finishes the mopping; (5) someone holding a rejection letter in the rain gets the umbrella and a note: "Don't give up. One day, you will be someone's umbrella." Reveal: years ago he was the child in the rain and a stranger in a black suit and gold-band hat covered him, gave him that same note and left the hat. Final: all of them come back for him and return his jacket. (DONE, #2)
B. WHAT THEY DIDN'T SAY: a mother crying in a parked car before going in smiling; a boy with worn-out shoes hiding his feet; a nurse who lost a patient; an old woman setting the table for children who don't come; a father practising "I got laid off". Reveal: his own table at home has one empty chair, and that night they all come.
C. BEFORE IT'S TOO LATE: a missed call from Mom he makes a stranger answer; two brothers not speaking; an old photo repaired; a last visit at the hospital made in time; a letter never sent, delivered. Reveal: he was too late for his own.

Build kindness episodes from `cinema/ep02_empty_seat/`: `Man.wear({top, legs, hair, bun, long, skirt, belly, beanie, pack, apron})` dresses ordinary people; sets are bus, town, cafe, hall; icon bubbles are heart / tired / zzz, never words.

Length: 50-60 s (user request); `CUT` in ep02 scene.html trims shots without touching their animation. Loop: the ending must return to the first clip (user request); #2 ends on the same bus seat, on negative time into frame 0. User feedback on #2: short spoken lines in white speech bubbles are wanted (`say(who, [lines], u, from, to, side)`), about 1.7 s each, never covering signs. Clothes must look real (the draped jacket has lapels, collar, sleeves, buttons, folds). Note text: "Keep going. Even the longest rain ends."

## #3 "WHAT THEY DIDN'T SAY" (55 s, `cinema/ep03_what_they_didnt_say/`, out/cinema03_what_they_didnt_say.mp4)
Opening: he sets a plate in front of an empty chair, takes his hat and leaves. Acts: (1) delivery rider, ORDER CANCELLED, "Then I'm your customer", helped up and paid; (2) boy with torn shoes, "Come with me", shoe store, red shoes; (3) diner: he eats, cleans his own table, leaves a tip and the note "I see how hard you work. Thank you." for the crew member; (4) old woman's birthday in a restaurant, "Is this seat taken?"; (5) father with an office box, camera shows his family through the window, "You still have them."
Ending (plot twist, user request): he comes home and his wife is in the chair ("I'm home, my love."). The rider knocks ("I didn't order anything." / "I know."), sits on a stool and asks "Who is that plate for?" - "My wife." - she fades, the light goes cold, the chair is empty, ribbon and candle on the photo: "She died last year." / "Tell me about her." (these are the LAST words; user removed his reply). A full vase of red flowers matches her red dress. Loop: he carries the plate in again, straight into frame 0. Sets to reuse: town, cafe, diner, shop, house, home. `ZOOM` is the per-shot framing, `CUT` the per-shot trims.

## #4 "The One Who Followed Him" (Kindness Is Free, Part 3) - 56 s, `cinema/ep04_one_who_followed/`
Five acts: feeds a stray dog and two kittens; a homeless man stands OUTSIDE the restaurant just looking at him, so he goes out, invites him in and they eat together ("They won't let me in." / "You're with me."); stops traffic so students can cross ("Thank you, Mr. Black Hat!"); pushes an old man's cart from behind; pays for a child's medicine ("Because someone should."). The dog is hidden in every scene. Twist: it followed him all day; "You have no one waiting either?" - it comes home with him (gold collar). Loop: next morning they feed another stray.
Reusable: `Pet` class (dog/cat: walk, sit, eat, wag, collar), sets `road` (zebra crossing, cars), `hill` + `kar` (cart), `pharm`, `porch`; `heroS` = hero without his jacket; `sound.py` has `bark`.

## #5 "They Laughed First" (user's own idea) - 58.6 s, `cinema/ep05_they_laughed_first/`
One big symbol instead of five acts: everyone in gray rides a giant conveyor belt to a sign that says SOMEDAY ("One day I'll be rich."). Mr. Black Hat steps off ("My own way."), films his first video (0 views), drops one coin into an empty jar (investing), loses in trading, studies, and keeps going for years while the crowd ages on the belt. The jar becomes a pile of money, a car and a house. 1,000,000 views, he drives a red convertible past the whole line and waves, the belt stops: "Why you?" - "You laughed. I kept going." - "Come. I'll show you." Loop: a young worker looks the other way, a pillar wipes past, and it is him again.
Keep the honest part: he loses first and it takes years; never show it as get-rich-quick.
Reusable: `crowd()` (330 instanced gray people), `jarS(jar, coins, x, z)`, `cashS(growth, x, z)`, `carS` (convertible), `driveS` (him at the wheel), `homeS(growth, x, z)`, `scrP`/`scrC` (phone and chart screens), `tri`, `phone`, `book`, `canW`; `sound.py` has `laugh`, `belt`, `gasp`, `engine`, `beep`.

## Day 2 "Everyone Is in Line" - 60 s, `cinema/ep06_everyone_is_in_line/`
From `cinema/100_DAYS.md`. One endless line winds to a glowing door marked OPENING SOON. "What's this line for?" - "No idea." He steps out, runs past grabbing hands (the line gets older toward the front), meets the old man who says "Any minute now.", and walks behind the door: plywood, one bulb, "just a door". He pushes it over: nothing. "Then what was I waiting for?" He turns the old man around: his daughter stands there with a birthday cake. "Dad?" Memory: "Five minutes, okay?" They hug ("Sorry I'm late."), the whole line turns around and finds the people who were waiting for them. Lesson: while you wait for your life to start, the people who love you are waiting for you. Loop: he walks on and finds another line.
The two-line hook (`hookT`) is on screen for the first 3 seconds only.
Reusable: `people(list)` (any crowd layout with per-person age and clothing color), `RIV`, `ROW()`, `mkDoor()`, `cone` (light beam), `raysF`, `burstF`, `speed`, `mist`, `warmF(k)` (cold city to warm city); `sound.py` has `shuffle`, `cloth`, `blow`, `snore`.

## Day 3 "The Man Under the Floor" (Daily Gratification) - 52.6 s, `cinema/ep07_man_under_the_floor/`
Hook: EVERY PRESS FEELS GOOD. / SOMEONE PAYS. Everyone has a red button that gives instant rewards. His reflection in the floor is him, 40 years from now, in an upside-down home. Every press takes something from it: lamp, chair, bed, photo. The button grows as big as a building, the floor cracks, and the old man bangs on the glass from below: "Leave some for me." The button pulls everyone in like a magnet; he holds on to a pole and gives his last coin to the floor. Everything comes back. The camera turns the world over: "Thank you for waiting." Loop: a new button lights up.
Direction for this channel: turn a feeling nobody can see ("I want it now") into something huge and physical, put his body in danger, and let him be part of the problem. Never explain the lesson. Do not reuse the gray crowd / hug / gold ending formula.
Reusable: `und` (upside-down room, scale y -1), `item(name, k)`, `edgeG` (glass edge for the cutaway, camera at y=0), `mirror()` (the floor reflects a different person), `giant`, `btns()`, `coins()`, `mkCrack()`, `rings()`, `good` (donut, coin, gift, phone).

## Day 4 "Later vs Now" - 41 s, `cinema/ep08_later_vs_now/`
Structure taken from a reference the user sent (its timing and caption style only, own story): no title text, no voice, no bubbles; two small white letter-spaced labels above the heads (LATER / NOW) from frame 0. 0-5.35 both side by side with a small gag; 3.6 s LATER's big colorful scene then a whip pan to NOW alone; 3.6 s LATER walks up with a crowd while NOW trains unnoticed in front; 13 s test with a red counter (LATER lifts the gate 10%, NOW 100%); then our own ending: LATER's life is empty, the same alarm, he does not press SNOOZE, his feet touch the floor, LATER becomes NOW.
LATER = same man, blue pajama suit, black hat with light blue band. Reusable: `room`, `clock`, `den`, `gates`, `lie()`, `lab()`, `whip()`.

## Day 5 "The Bait" - 48.8 s, `cinema/ep09_the_bait/`
Structure taken from a reference the user sent (timing, pacing and wordless style only, own story): nothing written on screen, no voice, dark city with ONE accent color (green), sound effects only. 0-4 s gray crowd walks after small lights; camera turns around (4-6.4): the lights belong to a giant deep-sea monster; 6.4-10.2 they walk into its mouth; his hat gets knocked off and he looks away from the light; the light turns into whatever he wants; it pulls him, he crushes it; one unbroken 7 s chase; the eye at the end of the pipe; he walks back into the crowd and covers one woman's light with his hat; her light returns and SHE slaps it away, then frees the next person; it spreads through the whole avenue, the monster goes hungry and dark. Loop: a small light floats up to the viewer's face.
Reusable: `ave` (long avenue), `march()` + `crowd()` (300 walking people), `bait()`, `fishS()` (monster, mouth 0..1), `chomp()`, `truckS()` (truck that bursts), `bar2` (barrier to jump), `pipe`, `camSeq()` (smooth multi-point camera for long takes), `hatW` (loose hat), far crowd `fB`/`fH`.
