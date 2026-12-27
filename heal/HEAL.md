# HEAL — breakup-lesson shorts (Healer vs Holder)

Code name `HEAL` (next story) or `HEAL <n>`. Niche: lessons about breaking up and moving on.
Our OWN characters and stories. The user's reference clip is only a quality bar (2.5D shading, depth, moody light, camera moves). Never reuse its characters, suits, briefcases, signposts or story.

## Style
- Vertical 1080x1920, 45 s, sound effects only (no music, no ambience bed, no tonal cues).
- 2.5D world drawn in 2D with a camera transform (`cam(z, x, y)`): wide shot, two-shot, close-ups, slow pushes.
- Characters: `pal()`. Big shaded round head with a real face (eyes, brows, mouth, tears, blush), hoodie torso with hood, pocket and strings, tube limbs with black outline, ball hands, sneakers. HOLDER = blue-grey hoodie + beanie. HEALER = tan hoodie + brown hair.
- Red = everything tied to the ex (texts, photo frame, hoodie). Warm gold light = healing.
- Captions: DAY n stamps, short white lines, end on a white line + a gold line.

## Stories
| # | Title | Status |
|---|---|---|
| 1 | Two Rooms (cut-away apartment in the rain; DAY 1 both cry → DAY 7 delete chat vs reread → DAY 30 box up their hoodie vs hug it → DAY 180 sunny room vs mess → DAY 365 he walks out the door; "They both got hurt. Only one chose to heal.") | DONE `out/heal_ep01_two_rooms.mp4` |
| 1b | Healer vs Holder, 4 examples (split panels; 2 AM text vs phone down · their story: rewatch vs mute & run · our song: replay vs skip · friends invite: stay in vs say yes; each ends on RESULT; "Same pain. Different choices.") | DONE `out/heal_ep02_four_examples.mp4` |
| 2 | Scar vs Wound | |
| 3 | Let Go vs Hold On ("Some people are lessons, not lifetimes") | DONE, COLOUR stickman — rope, heavy bag, train, bed (heal/ep03_let_go_vs_hold_on_stickman, out/heal_ep03_let_go_vs_hold_on_4_examples.mp4) |
| 4 | Self-Respect vs Begging (master style: two terracotta doors; left knocks, kneels, slides MESSAGES 47 under the door and slumps; right knocks once, "i deserve better.", walks away up stairs that build under him, STEPS 12; 15 s, no result/end card) | DONE `out/heal_ep03_self_respect_vs_begging.mp4` |
| 4b | Self-Respect vs Begging, 4 examples with a divider line (door · texts vs gym · they walk away · gifts vs books; terracotta = the ex) | DONE `out/heal_ep04_self_respect_4_examples.mp4` |
| 5 | Recovery vs Rebound | DONE — 4 examples, master style + divider (heal/ep05_recovery_vs_rebound, out/heal_ep05_recovery_vs_rebound_4_examples.mp4) |
| 6 | Closure vs Contact | DONE — 4 examples: no-contact calendar, calls vs block, one last talk, unsent letter (heal/ep06_closure_vs_contact, out/heal_ep06_closure_vs_contact_4_examples.mp4) |
| 7 | Glow-Up vs Revenge | DONE — 4 examples: gym vs selfies, room vs darts, running vs walk-bys, saving vs spending (heal/ep07_glow_up_vs_revenge, out/heal_ep07_glow_up_vs_revenge_4_examples.mp4) |
| 8 | Alone vs Lonely | DONE, COLOUR version — 4 examples: dinner, Saturday night, trip, rain (heal/ep08_alone_vs_lonely, out/heal_ep08_alone_vs_lonely_4_examples.mp4) |
| 9 | Missing Them vs Missing the Feeling | DONE, COLOUR — hug, dance, carnival, story (heal/ep09_missing_them_vs_the_feeling, out/heal_ep09_missing_them_vs_the_feeling_4_examples.mp4) |
| 10 | The Lesson vs The Loss | DONE, COLOUR — mosaic, classroom, new road, red flags (heal/ep10_the_lesson_vs_the_loss, out/heal_ep10_the_lesson_vs_the_loss_4_examples.mp4) |
Every episode gets a NEW setting (the apartment is used).

## Build
`TMPDIR=<scratch> bash lifelessons/build_ll.sh heal/<dir> heal_<nn>_<slug> 1350`, then ffprobe, run a dip scan, and re-encode at crf 21 if over 90 MB.

From #4 on: use the master style in `STYLE_GUIDE.md` (white faceless pill stickman, charcoal glossy floor, large labels + counters, speech bubbles, no title question from #6 on, no counters from #8 on (short difference line under each label instead), no RESULT, no end message).

All 4 examples must show the two traits literally (e.g. contacting the ex vs closing the chapter), not loose metaphors.

#8 is a colour trial the user asked for: full-colour background per side (cool left, bright right), outlined labels, yellow winner label, same white stickman. #9 continued in colour; keep HEAL in colour unless the user says otherwise (reuse the #9 scene).

## CURRENT STYLE: white faceless stickman in full colour
User tried the comic style on #3, then asked to go back "as before but with color". Base to copy: `heal/ep03_let_go_vs_hold_on_stickman/scene.html`. Do not use the comic style unless asked.

## Comic style (tried once on #3, NOT the default)
Base to copy: `heal/ep03_let_go_vs_hold_on/scene.html`. Original curly-haired character with a gold streak (orange hoodie = limiting side, yellow hoodie = good side), red-haired ex in teal. `guy({...})` poses a body, `face(..., mood)` moods: strain, cry, sad, shock, sleep, smile, flat, calm (big laugh). `bub` = speech bubble (`|` breaks lines), `pow` = sound word. Slanted divider, halftone dots, ink outlines, Bangers font. Still: difference line in a caption box, no counters, no result, no ending message, SFX only.

## JOURNEY format (not a comparison; user asked for "a better way to explain")
One white stickman, full screen, one continuous walk with a scrolling camera. One prop carries the meaning (the stone = the pain) and changes at every step. Six stops x 7.5 s, one yellow step label + a short plain line, small bubbles, world colour goes storm -> sunrise. No split screen, counters, result or ending message; SFX only.
Base to copy: `heal/journey01_how_to_move_on/scene.html` (LAB = labels, PAL = colours, TALK = bubbles, heroX = walk timing).
| # | Topic | Status |
|---|---|---|
| 1 | How to move on (feel it, accept it, go quiet, rebuild slowly, let people in, keep the lesson) | DONE — out/journey01_how_to_move_on.mp4 |

## INSIDE format ("What happens inside you when...")
See-through head, the brain drawn as a small city of roads, one continuous camera, loops. Workflow: check facts + sources, script + storyboard first, wait for the user's OK, then render. Base: `heal/inside01_checking_your_ex/scene.html`, script: `SCRIPT.md` there.
| # | Topic | Status |
|---|---|---|
| 1 | You check your ex's profile | DONE — out/inside01_checking_your_ex.mp4 |
| 2 | Why heartbreak hurts in your chest | |
| 3 | Why you can't eat after a breakup | |
| 4 | You stop texting them | |
| 5 | One song brings it all back | |
| 6 | What crying does for your body | |

### Voice-over (user asked for it on INSIDE #1)
Kokoro TTS, runs offline and free (Apache 2.0): voice `af_heart`, speed ~.85-.9; male option `am_michael`. Model files: github.com/thewh1teagle/kokoro-onnx releases (model-files-v1.0), not committed. `heal/inside01_checking_your_ex/voice/`: say.py makes one WAV per caption, al2.py checks the words (Whisper) and measures word starts (PocketSphinx) -> `WT` in scene.html. Voice words = on-screen words. Effects ducked ~11 dB under the voice. Keep an SFX-only version too.
ElevenLabs is connected but the free plan's monthly credits were used up (Dec 27); check credits first.
ElevenLabs (Starter plan since Dec 27): eleven_v4, voice "Presley - Warm, Calm Storyteller" lSgrIecVcmfFWcGUmO1H, whole script in one run with [long pause] between lines (~200 credits a take). Download via the storage.googleapis.com fallback link. voice/cut.py splits lines, al2.py checks and times words, mix.py levels and ducks. Do not clone voices from other creators' clips; pick a similar library voice.
