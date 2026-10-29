# Editing rules for clip-hunter (reel / 9:16 mode)

Source: "My 15 AI editing rules" PDF by @minolee.mp4, plus the Notion page "How to edit videos with Claude: every effect from my video". Rules are paraphrased and kept as numbers, not vibes. Apply them whenever a pulled clip is edited into a video (Reel, TikTok, Short, or a video slide with talking and captions). The carousel-slide steps in SKILL.md (1080x1350, ark scrim) stay as they are.

Canvas for every number below: **1080x1920 (9:16)**. Percentages are of frame height unless noted.

## Process (do this first)

1. **Storyboard before rendering.** Write a table: one row per beat with time, the exact words spoken, what is on screen, and the tool (ffmpeg, HyperFrames, cutout). Show it. Do not render until the user approves.
2. **Watch it like a viewer.** After a render, say where you got bored, looked away or cringed. Fix with exact numbers ("captions 4 px smaller"), never "make it better".
3. **"Save that as a rule."** When the user says this, append the rule to the Rules Log at the bottom of this file. Every later edit starts from it.

## Captions and cutting

1. **Captions are for reading.** 2-3 words at a time. Never end a chunk on a weak word (a, the, to, my, and). One line, no animation, no box, no emojis. **TRA house style (default, set by the user):** Arial Black 84 px, white, black outline 7 px, shadow 2, with the word being spoken in jade #00E08F (ASS `&H8FE000&`) and the others white. The line sits at about y 1360 (ASS `Alignment=2`, `MarginV=560`), inside the safe area (rule 7). The original PDF style (TikTok Sans 550, 52 px, pure white, soft black 20% shadow with 13 px blur, no outline or highlight, centred at y 1055 on the mouth) is the alternative; use it only if the user asks for it.
2. **Zero dead space.** Every join is 20 ms or less. "Dead" means 11 dB under the speaking level, including a breath or a fading word. Check every cut with a script: 0 silent frames.
3. **Tone decides the gap.** Normal line: 0 frames, straight into the next. Serious line: 0.2 s (6 frames) so it lands. Joke: cut mid-word, the cut is the punchline.
4. **Tight, never choppy.** J-cuts of 1-3 frames (you hear the next line just before you see it). Keep up to 60 ms of each word's own fade. Never let a sliver of a cut word leak in, it sounds like a stutter.
5. **Cut words, not just air.** Remove repeats, tangents, extra detail, double goodbyes and stumbles. Keep the best take of every line so it sounds like one take.

## Placement and visuals

6. **Money in full.** "$11,500 MRR", never "11.5k". Always $ and commas. Counts that are not money stay as spoken ("10k views").
7. **Stay out of the platform UI.** Nothing in the top 15% (y 0-288), the bottom 20% (y 1536+), or the button column (x 900+ from y 960 down). Run a safe-area check on every frame before it renders.
8. **Never cover the face.** Cards go in the band above the head (y 288 to the hairline). If the speaker leans in, the card gets smaller, not lower. One card at a time. No punch-in while a card is up.
9. **Things just appear.** A card shows on its word: full size, final spot, frame 1. No pop, spring, scale, slide, fade or blur-in. It leaves on the next jump cut.
10. **Show the real thing.** No emojis, anywhere. Name an app, article or result: show the real logo, screenshot or UI.

## Proof, B-roll and sound

11. **Files as files.** Show folders as a grid of real thumbnails with short labels, never word chips.
12. **Real receipts only.** Every stat on screen is real. Never invent a number, payment, follower count or review. No receipt: keep the line on the speaker's face and label the span ("4 days, Oct 15 - 19").
13. **Literal B-roll.** B-roll shows exactly what is said, never stock. It starts on the first word of the item. A spoken list is one clip per item, 0.9 s minimum. Darken it to 72% so captions read.
14. **Punch in on the face.** Most cuts stay at 1.0. About 1.25x only on lines that matter, with the face moved to the centre of the frame. Never while a card is up.
15. **Voice on top.** Voice 200% (+6 dB). Music 25% in a quiet intro, 10% once drums or lyrics hit. Start the song where it gets good, not at 0:00.

## Extra effects from the Notion page (use only when the brief asks)

- **Jump cuts:** cut every pause longer than 0.22 s, never inside a word. Alternate normal and 1.15x tight framing on each cut. No zooms or transitions.
- **Whip pan between shots:** last 6 frames of shot A slide left 8% of frame width while blurring up to 50 px (ease-in), hard cut, shot B starts 8% right and fully blurred and settles over 6 frames (ease-out cubic). Prefer this over the nested-zoom transition.
- **Pause and explain** (the natural fit for a hunted clip): the clip plays in a window top left (54% of frame width). On a click sound it freezes and the timecode stops. 10 frames later the window shrinks to the left side (24% wide, rounded corners) over 12 frames (ease-out cubic) while the speaker explains. When done it grows back and plays on.
- **Wall of reels:** shrink the speaker into the centre of a 3x3 grid and pop in 8 pulled clips, one per frame. Pull them with the `pull` step.
- **Text behind the head, repo cards, tool labels, prompt bar, colour-change slider, magazine cover, moody grade, real screenshots:** use the Notion page's prompt for the effect. Build with a person cutout (Apple Vision on Mac, `rembg` on Windows) in Remotion or HyperFrames. Any card follows rules 7-9.

## Mapping to this machine (ffmpeg / HyperFrames)

- **Dead space check:** measure speaking RMS, then `silencedetect=noise=<speaking_dB - 11>dB:d=0.02` on the output. Expect no hits.
- **Silence cuts with fades:** 20 ms `afade` in and out at every join. Keep 60 ms of the previous word's tail.
- **B-roll to 72%:** `lutrgb=r=val*0.72:g=val*0.72:b=val*0.72`.
- **1.25x punch-in:** `crop=864:1536:(iw-864)/2+<face offset>:0,scale=1080:1920`.
- **Voice +6 dB, music 25%/10%:** `volume=6dB` on the voice, `volume=0.25` then `volume=0.10` (with `enable='gte(t,...)'`) on the bed.
- **Captions (house style):** ASS `PlayResX/Y 1080x1920`, `Fontname=Arial Black`, `Fontsize=84`, `PrimaryColour=&H00FFFFFF`, `Outline=7`, `Shadow=2`, `Alignment=2`, `MarginV=560`. One Dialogue line per word, with the active word wrapped as `{\c&H8FE000&}WORD{\c&HFFFFFF&}`. End each chunk before the next one starts so two lines never stack. Fix ASR spellings of names and numbers before burning in. For the PDF style, use `Fontsize` about 52, `Outline=0` and `Alignment=5`, with no colour overrides.
- **Safe-area check:** sample frames and confirm no caption or card pixels inside y 0-288, y 1536+, or x 900+ from y 960.

## Conflicts with TRA house style

- **Caption look (decided):** the source rules say no highlight and no outline. The user chose the TRA jade highlight on the spoken word, with the outline, as the default for clip-hunter edits. The plain white PDF style is the alternative on request. Every other rule still applies.
- **B-roll source:** rule 13 says own footage, never stock. clip-hunter pulls third-party clips. Keep the rights note in SKILL.md and credit the source. Prefer TRA's own footage when it shows the same thing.
- **Carousel slides (1080x1350):** the safe areas and caption position above do not apply. Use the ark/Cipher layout from SKILL.md.

## Rules Log (add "save that as a rule" items here)

(empty)
