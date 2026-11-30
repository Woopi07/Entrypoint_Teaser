# Woopi Roblox-style post — full prompt (copy everything below into a new Claude chat)

You are making a square social-media post graphic for my YouTube/Facebook channel **Woopi (@Woopi.roblox)**. Do the whole task yourself from start to finish without asking me questions: build it, render it, check the image, fix any problems, and give me the final PNG.

## What the post looks like
A square 1080×1080 image (export at 2× = 2160×2160 PNG), split in two:

**Top half (0–560px): a 3D Roblox-style scene**
- Build it in three.js (WebGL) in a single HTML file, then screenshot it with Playwright/Chromium (headless, `--use-angle=swiftshader` if there's no GPU).
- Original scenario, NOT a copy of any photo. Default scene (Christmas):
  - Night-blue room: background #1d2a52, back wall #2b3d6e, wooden floor #8a5a3a, a glowing window on the right.
  - Christmas tree on the left: 3 stacked green cones (#2e8b3e), brown trunk, ~34 coloured bulbs (red, yellow, blue, pink, white) spiralling up, yellow star on top, warm point light.
  - 3 Filipino parol star lanterns hanging at the top (red #ff3b3b, gold #ffc93c, blue #3fa9f5), glowing, with 3 dangling tails each.
  - Red gift box on the right (#d62828) with gold ribbon (#ffd23f), lid tilted open, overflowing with ~70 shiny gold coins (#f2c14e, metallic) plus coins scattered on the floor and small pale-yellow sparkle stars floating above it.
- Main character: a blocky Roblox-style avatar (box torso, box arms and legs, cylinder head):
  - Light skin #e6b48c, green shirt #6cc46b, navy pants #2b3550, black hair, red santa hat with white rim and pom-pom.
  - Happy face drawn on a canvas texture: closed smiling "^ ^" eyes, open smile, pink blush.
  - Pose: both arms raised outward in a cheering "V", NOT covering the face. Body turned slightly toward the gift. The face MUST be clearly visible to the camera.
- Soft shadows, hemisphere light + warm directional light. The camera frames the character, tree and gift together.

**Bottom half (from 560px): white card with 72px side padding**
- Message, bold black (font weight 900, ~48px, line-height 1.3, e.g. Inter):
  > Sana bumalik sa'yo nang sampung beses ang lahat ng kabutihang ibinigay mo ngayong taon! 🎁✨
- Profile row:
  - Round logo (96px circle, soft drop shadow, no ring border) using the logo image I upload.
  - To its right, "Woopi" (600 weight, 46px, black) and "@Woopi.roblox" below it (32px, grey #666).
- Stats row:
  - **82K** over "Likes", and **10M** over "Views".
  - Numbers 900 weight, 50px; labels 30px grey.
- Everything must fit inside 1080×1080. Nothing gets cut off at the bottom.

## My logo
I will upload my channel logo (a green blocky "W" on a dark-green rounded square) as an image or screenshot. Crop it tightly to just the logo, make it a clean circle, and use it as the profile picture. Keep it natural, the same as the original; don't redraw it.

## Steps
1. Write `index.html` (three.js from a pinned CDN version such as three@0.160.0, or a local npm install) with the scene, plus the HTML/CSS card overlaid below it.
2. Serve it locally (`python3 -m http.server`) and screenshot it with Playwright at a 1080×1080 viewport, deviceScaleFactor 2. Wait until the fonts are loaded and the scene has rendered.
3. Look at the PNG yourself and check:
   - The face is visible and not blocked by the arms.
   - All text fits and nothing is cut off.
   - The logo looks right.
   Fix anything wrong and re-render.
4. Give me the final `woopi_post.png`.

## Variations I may ask for (just change these parts)
- **Message:** keep it Tagalog/Taglish, warm and positive, 1–2 sentences, 1–2 emojis. Don't add "Type ___" call-to-actions unless I ask.
- **Scene:** New Year (fireworks, 12 round fruits, party hat), birthday (cake, balloons), payday/blessing (money, coins), school, etc. Always the same blocky Roblox style and the same cheering, face-visible character.
- **Stats:** any numbers I give (e.g. 82K likes, 10M views).
- Then also give me a short caption plus 5–8 hashtags (#Woopi #Roblox #RobloxPH …).
