# NIGHTFALL — "5 Hard Truths" series

Code name **NIGHTFALL** = make the next part of the "5 Hard Truths" life-lessons shorts.

| Prompt | Meaning |
|---|---|
| `NIGHTFALL` | Make the next part (see "Next part" below) |
| `NIGHTFALL <n>` | Make part n |

## Next part
**Part 9.** Copy the newest scene dir (`short09_5_hard_truths_p8`) to `short10_5_hard_truths_p9`; output `out/lifelessons_10_5_hard_truths_part9.mp4`.
After each part: bump this line and add its 5 truths to the list below.

## Format (keep it identical)
- 45 s, 1080x1920, 30 fps (1350 frames). 5 scenes x 8.4 s + 3 s end card.
- Dark starry night, hill silhouettes, shaded glowing 3D-ish stick figures, warm gold glows, film grain + vignette.
- Small capitalised title at the top of each scene (auto-shrinks to fit), no captions.
- Every scene is a visual metaphor; the figure ends lit/glowing (or greyed for "too late" truths).
- End card: "5 HARD TRUTHS." / "PART n" / a question (e.g. "Which one hit different?") / "Follow for Part n+1".
- **Audio: sound effects only, no background music** (soft night-wind ambience under the SFX), loudness -14 LUFS.
- **Never repeat a truth or a visual idea** already used (list below).

## Build
1. Write the 5 scenes `s1..s5` and `endCard` in `scene.html` (helpers: `hero`, `night`, `hills`, `ground`, `title`, `glow`, `orb`, `cup`, `sparks`; sound cues via `cue(t, 'name')` — names are in `sound.py`).
2. Preview: `node render.mjs <dir> 30 <t1,t2,...>` and check frames.
3. `bash lifelessons/build_ll.sh lifelessons/<dir> <out_name> 1350`
4. Commit source + `git add -f out/<name>.mp4`, push, send the video.
5. Give: the 5 truths, caption ("5 hard truths nobody tells you — Part n. <question> 👇"), 10 general global hashtags, 3 title ideas.

## Truths already used (40)
- **P1:** Not every smile is real · Nobody is coming to save you · Time won't wait for you · Some people only stay for the umbrella · No one claps until you win
- **P2:** They'll laugh until it works · Not everyone wants you to win · The door won't stay open forever · What's meant for you won't run from you · Pressure makes diamonds
- **P3:** You can't pour from an empty cup · Your circle becomes your future · Motivation fades, discipline stays · You will outgrow some people · Your scars prove you survived
- **P4:** Comparison steals your joy · Silence is sometimes the best answer · You can't outrun what you won't face · Growth happens where no one sees · Letting go is also strength
- **P5:** You can't please everyone · Failing is part of winning · Life is happening while you scroll · Respect yourself enough to walk away · The only cage is in your mind
- **P6:** Money can't buy peace · Words can't be taken back · Not everyone will understand your journey · Kindness always comes back around · You can't move forward looking back
- **P7:** It's never as big as your mind makes it · You teach people how to treat you · Trust is built in drops, lost in buckets · The perfect moment will never come · You're not behind, you're on your own path
- **P8:** People change, memories don't · Check on your strong friends · You can't heal where you got hurt · They see the success, not the struggle · One day or day one, you decide
