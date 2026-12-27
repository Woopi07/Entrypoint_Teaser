# BOOKS: one lesson from one book, pixel art + voice-over
Look: drawn at 360x640, puffy shaded shapes with dark outlines, ordered dither, shown at 3x. Big cream/gold Oswald captions (word by word with the voice). "Look inside" cutaways, glowing pipes. Pixel dissolves between scenes. The user sent a "Rich Dad Poor Dad" car clip as the graphics reference: use the look, never its character, objects or script.
Rules: own character + one object that carries the whole lesson; paraphrase the idea, name the book, no long quotes, own plain cover drawing; no subscribe line; effects only, no music; 45 s; last frame loops into the first.
NO text at the top of the screen (user removed the DAY 1 label; LABELS = false in scene.html).
Voice: ElevenLabs eleven_v4, Presley lSgrIecVcmfFWcGUmO1H, whole script in one run (~335 credits a take, make 2). Use its word timings directly in CAP (scene.html). voice/mix.py evens the voice and ducks the effects.
Build: ep01_atomic_habits/scene.html is the base (engine, fox, helpers). Render in 4 FRAMES ranges, sound.py, voice/mix.py, ffmpeg (crf 21, maxrate 12M).
| # | Book | Object | Status |
|---|---|---|---|
| 1 | Atomic Habits (James Clear) | fox + snowball: 1% a day | DONE: out/book01_atomic_habits_snowball.mp4 |
| 2 | (Atomic Habits idea, book NOT named) | fox + phone magnet: change the room, not the willpower | DONE: out/book02_move_the_magnet.mp4 |
| 3 | (same idea, book NOT named) | person + portrait: every choice draws one pixel of you, don't miss twice | DONE: out/book03_one_pixel.mp4 |

Voices tried on #1: Presley (male) -> out/book01_atomic_habits_no_label.mp4; Jessica Anne Bogart (female, lxYfHSkYm1EzQzGhdbfc) -> out/book01_atomic_habits_jessica.mp4. Waiting for the user's pick; use it for the series. CAP in scene.html must match the voice file.

Part 2 (ep02_move_the_magnet, 41 s, Jessica): the user asked to remove the "Atomic Habits" line, so the voice never names the book and there is no cover scene; do the same from now on unless asked. voice/fit.py spreads one take over the scenes and writes CAP. Room props (bed, phone, magnet, door, book, shoes, TV, battery) are in its scene.html.

Ryan (user asked to try him on Part 2): ElevenLabs "Ryan - Explainer, Upbeat & Friendly", voice_id AvUYKSeryCcU2BHSM8x7, eleven_v4 with [dramatically]/[curious]/[confident]/[warmly] tags. Output out/book02_move_the_magnet_ryan.mp4. scene.html currently holds Ryan's caption times; run voice/fit.py with `jessica` or `ryan` before rendering to switch.

CHARACTER from #3 on (user: a person instead of the fox): person() in ep03_one_pixel/scene.html, messy plum-brown hair, red hoodie, blue jeans, white sneakers. Copy ep03 as the base for new parts. Voice since #3: Ryan. ep03 is 42 s; mix.py and fit.py hold the length.
