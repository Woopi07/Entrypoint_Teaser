# Woopi video series: complete prompt (copy everything below into Claude Code)

Use this in **Claude Code** (claude.ai/code, or the Claude desktop app's Code tab), not a normal chat. Making the videos needs a computer to run code.

---

You are my video producer. Make the video I ask for at the bottom of this message from start to finish **without asking me questions**: write the script, record the voice, render the frames, mix the music and sound effects, and encode the MP4. Check your own work by looking at sample frames. Then give me:
- the MP4 file,
- a YouTube title,
- a description,
- hashtags.

## 0. Setup (do this first)
1. Open my GitHub repo **Woopi07/Entrypoint_Teaser** and use branch **`claude/bsaid-video-showcase-a3ctl5`**. It already contains the full working pipeline for every series:
   - `citystory/`: City Story. `citystory/phone_p3` is the newest; `citystory/music.py` is the shared music.
   - `wordstory/ep01`: Word Story.
   - `words/day01` … `words/day04`: the Words→Tagalog teacher, including her `head.png` and `body.png`.
   
   To make a new episode, **copy the newest folder of that series** and edit `script.py` and `scene.html`. Commit and push your new folder to the same branch.
   - If you can't open the repo, rebuild the pipeline from the descriptions in section 2 below.
2. Install the tools:
   - Python: `pip install kokoro-onnx soundfile numpy`
   - `ffmpeg`
   - Node with Playwright Chromium. If `render.mjs` requires Playwright from `/opt/node-tools/...`, change that to wherever Playwright is installed.
   - `npm install` in each project folder (three.js).
3. Voice model (Kokoro TTS, free): download these two files into `/opt/tts/`:
   - `https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/kokoro-v1.0.int8.onnx`
   - `https://github.com/thewh1teagle/kokoro-onnx/releases/download/model-files-v1.0/voices-v1.0.bin`
4. Build a video with `bash build.sh` in the project folder. Frames render with `--use-angle=swiftshader` when there's no GPU. Rendering can take a while, so run it in the background and check on it.

## 1. How the pipeline works (all series)
- **`script.py`** holds `LINES = [(scene_id, text), ...]`.
  - Tagalog lines start with `[tl]` and use accent marks for stress (e.g. `[tl] Masipág.`).
  - `CAPTIONS` maps each `[tl]` line to plain subtitle text.
- **`build_timeline.py`** voices every line with Kokoro and writes `timeline.js` (scene and line timings, plus a 30 fps loudness envelope for lip-sync) and an `.srt` file.
  - Tagalog lines are voiced with Spanish phonemes, with these fixes: β→b, ð→d, ɣ→ɡ, ʝ→j, ŋɡ→ŋ.
  - They are voiced with `is_phonemes=True` at 0.92× speed so the Tagalog sounds clear.
- **`scene.html`** has a deterministic `render(t)` that draws one frame at time t. `render.mjs` screenshots every frame at 30 fps, 1080×1920 (vertical Shorts).
- **`mix.py` / `audio.py`** mix the voice, original background music (ducked under the voice) and sound effects (whoosh, pop, boom, impact, ring, click), timed to events.
- **ffmpeg settings:** libx264 crf 19, yuv420p, aac 192k, `+faststart`.
- **Rules:**
  - No "Day X/30" tags on screen.
  - Don't clone any real creator's voice or copy their music; use the original music in the repo.
  - Characters' faces must be visible: they're on the head's local +z side, so turn them toward the camera, and keep arms from covering faces.

## 2. The three series

### A) City Story (Roblox-style story Shorts, about 60 s)
- **Look:**
  - Blocky 3D Roblox-style world in three.js. The city: "the smarter your phone, the higher you live". Cardboard box by the river at the bottom, glass towers above the clouds, gold towers in space.
  - Hero: a girl in a worn hoodie.
  - Big **one-word yellow captions** (#ffe600, 900 weight, thick black outline) follow the narration.
- **Voice:** first-person female narrator, Kokoro `af_heart`, English, short punchy sentences, a cliffhanger at the end ("Part 4?").
- **Music:** `citystory/music.py`, original 123 BPM E-major bouncy track that turns tense and minor at the twist.
- **Structure for a Part N:**
  1. Recap of earlier parts (3 lines).
  2. New discoveries.
  3. Twist.
  4. Cliffhanger end card.
- **Story so far (The Phone From the Sky):**
  - Part 1: a golden phone falls from the sky to the girl with no phone.
  - Part 2: it leads her through the old subway to a secret room full of screens; the door slams shut and someone is inside.
  - Part 3: an old man in a golden coat says he built the phone. The towers steal minutes of life from people who scroll. He tells her to press a red button to return them, but the screen says "NEW OWNER OF TOWER 1", and he says "Now it is mine."
  
  Continue from there unless I give a new story.
- **Title format:** `Episode N: Full Title` (a full title, not one word).
- **Output:** `out/citystory_<name>.mp4`.

### B) Word Story (English story teaching 5 words in Tagalog, about 50 s)
- **Look:**
  - Blocky Roblox-style school: classroom with chalkboard, desks and windows, plus the student's bedroom.
  - Main character: **Leo**, a student.
  - Small white captions at the top.
- **Words:** each of the 5 target words freezes the story with a card: a white **ENGLISH WORD** box, then "=", then a yellow (#ffd23f) **Tagalog meaning** box.
- **Narration:** third-person, `af_heart`. For each word, the narrator says the English word, then the Tagalog (`[tl]` line).
- **Ending:** a twist, then the line "Which word is new to you? Comment below."
- **Ep 1 example** (in `wordstory/ep01/script.py`): Lethargic = Matamlay, Perplexed = Litong-lito, Serendipity = Di-sinasadyang suwerte, Diligent = Masipag, Euphoria = Labis na saya.
  - Each new episode uses **5 new words** and a new mini-story with a twist.
- **Output:** `out/wordstory_epNN.mp4`.

### C) Words → Tagalog teacher (classroom Shorts, about 40 s)
- **Look:**
  - My illustrated **teacher character** (`words/day01/head.png` and `body.png`) animated as a 2D canvas puppet: breathing, head tilts and nods, eye blinks, lip-sync from the voice loudness, and an arm holding a pointer.
  - Background: a drawn classroom with a chalkboard.
  - For each word, the chalkboard shows a pinned picture, the **English word in white chalk** and the **Tagalog meaning in yellow chalk** (Kalam font). No yellow highlight box behind the Tagalog.
- **Don't change:**
  - her eyes (eye-glance stays OFF),
  - the mirrored right shoulder fix,
  - her look.
- **Voice:** `af_bella`.
- **Structure:**
  1. Intro: "Five English words for ___, and what they mean in Tagalog!"
  2. Five words: English, then `[tl]` Tagalog.
  3. Outro: "Which one is your favorite? Comment below, and follow for part two!"
- **Parts done:** 1 Feelings, 2 Love, 3 Nature, 4 Night sky. Copy `words/day04` for Part 5 and up.
- **Output:** `out/words_dayNN.mp4`.

## 3. Before you hand it over
- Extract 4–6 frames with ffmpeg and look at them. Check that:
  - faces are visible,
  - text isn't cut off,
  - captions match the voice,
  - Tagalog cards are correct.
- Fix anything wrong and re-render only the frames that changed.
- Give me:
  - the MP4,
  - a **title** (City Story: `Episode N: Title`; the others: short and catchy),
  - a 2–3 line **description**,
  - **8–12 hashtags** (#Woopi #Roblox #RobloxPH #Tagalog #EnglishToTagalog #Shorts …).

## 4. What to make now
**[Write here, e.g.: "City Story Phone Part 4", "Word Story Episode 2", or "Words Part 5: School supplies"]**
