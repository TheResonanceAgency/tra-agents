---
name: bella-reel-studio
description: "Make a short vertical talking-persona Reel end to end: fact-checked script, cloned voice, audio-driven avatar scenes with natural gestures, a tight cut with jade-highlight captions and literal B-roll, five cover images with different hooks, and a post caption. Built from the Bella (TRA CMO) Features reel. MANDATORY TRIGGERS: \"bella reel\", \"make a reel with bella\", \"bella walking around the office\", \"persona reel\", \"reedit the reel\", \"cover image for this reel\", \"5 hooks for the cover\", \"clone the voice and swap it\", \"her gestures dont match\". Also use when a talking-head reel needs dead air cut, captions, B-roll, or a cover. For finding source clips use clip-hunter; for caption copy use weave."
---

# bella-reel-studio

One workflow for a 20-35 second vertical Reel where a persona (Bella by default) talks on camera in a few different locations. Everything below was done and checked on the Bella "Features" reel.

```
brief -> sourced script -> voice -> scenes (still -> avatar video from the audio)
      -> tight edit (cut air, captions, B-roll) -> cover x5 hooks -> caption -> QA
```

Work in a scratch folder per reel. Never put keys, tokens or voice IDs in the project or in a shared zip.

## 0. Brief (ask only what is missing)

Topic, the 2-3 points the script must hit, which persona, and where the facts come from. Facts come from a transcript or article the user supplied, never from memory. Write down the guardrails before drafting (for the Features reel: say "test, not a rollout"; "flat", not "falling"; no "admitted he was wrong" unless quoted).

## 1. Script

- 3 scenes x about 25 words each (about 9-10 s per scene at TTS pace). One idea per scene.
- Hook in line one that opens a loop the second line closes. No em dashes, no emojis, no "not just X, it's Y".
- Every number, quote and claim traces to the source. Put a fact-notes block under the script with the quote and where it was said.
- Save as `<topic>_script_v1.md` next to the research.
- Run weave for the voice and `clairerevise` for the AI-tell pass if the user wants polish.

## 2. Voice (HeyGen CLI)

The CLI runs in WSL on Windows (`curl -fsSL https://static.heygen.ai/cli/install.sh | bash` inside Ubuntu), natively on Mac/Linux. Sign in once with `heygen auth login --oauth`.

```
heygen asset create --file persona_sample.mp3                  # -> asset_id
heygen voice clone create --voice-name "Persona" -d '{"audio":{"type":"asset_id","asset_id":"<id>"}}'   # -> voice_clone_id
heygen voice speech create --voice-id <voice_id> --text "<line>"   # -> audio_url, duration
```

- The sample is only for cloning. A preview file of generic lines cannot be the narration.
- A voice with an ElevenLabs-style ID needs `--engine elevenlabs`. Check `heygen voice list --type private` for what exists.
- Fit each line to its scene: if a line is longer than the scene window, speed it with `atempo` (max about 1.12), then place the lines with `adelay` and mix with `amix=normalize=0`.
- Offer A/B versions when two voices are on the table, and say which is which.

## 3. Scenes: make the body match the words

Do not lip-sync over old footage. HeyGen `lipsync` only re-animates the mouth, so the arms and body keep moving to the old words and it looks wrong.

Instead, per scene:
1. Take one clean still of the persona in that location (mouth closed or soft smile, no burned-in text). Save as JPG.
2. `heygen avatar create -d '{"type":"photo","name":"Persona scene 1","file":{"type":"asset_id","asset_id":"<img>"}}'` and keep `data.avatar_item.id`.
3. Upload that scene's audio slice (about 10 s mp3), then
   `heygen video create -d '{"type":"avatar","avatar_id":"<id>","audio_asset_id":"<audio>","aspect_ratio":"9:16","engine":{"type":"avatar_iv"}}'`.
4. Poll `heygen video get <video_id>` until `completed`, download `video_url`. Output is 720x1280; upscale to 1080x1920 with lanczos.

Gestures are generated from the audio, so they match. Run scenes one at a time. Two `video create` calls at once hung one of them.

Concatenate the scene videos (scale to 1080x1920, 24 fps, keep audio) into `cat.mp4`.

## 4. Tight edit, captions, B-roll

1. Transcribe with word timestamps (one folder per file, it writes `transcript.json` in the working directory):
   `npx hyperframes transcribe audio.wav --engine parakeet --json` (first time: `npx hyperframes models install parakeet`).
2. Run the edit:
   ```
   python scripts/tight_edit.py --video cat.mp4 --words transcript.json --out reel_tight.mp4 \
       --fix "In=Instagram is" --fix "mos*=Mosseri" --punch-word growth \
       --broll clip.mp4 --broll-word Mosseri --broll-ss 9.0 --broll-crop 608:1080:750:0
   ```
3. Read `references/editing-rules.md` for the 15 rules the script follows and the ones it does not (cards, music, money formatting, safe areas).
4. ASR spells names differently on every run. Open frames and read the captions before delivering.

What the script does: cuts silences 11 dB under speaking level, 20 ms joins, frame-snapped cuts, 2-frame J-cuts, alternates 1.0x / 1.15x framing on sentence-level cuts, optional 1.25x punch-in on a word, 2-3 word jade-highlight captions (Arial Black 84, never end on a weak word, y about 1360, inside the safe area), B-roll darkened to 72% starting on its word, loudnorm to -14 LUFS.

Check it worked: sample 6 frames, confirm audio and video durations match, run `silencedetect` at -35 dB and report what is left (short dips inside sentences are normal; do not claim zero).

B-roll must show exactly what is said. If you have no literal clip for an item, leave it on the persona's face. Never invent a stat. Third-party footage: keep it short, credit the source, say so in the caption.

## 5. Cover images with 5 hooks

1. Pull clean frames from the video without captions (`ffmpeg -ss <t> -i cat.mp4 -frames:v 1 f.png`). Pick closed-mouth or smiling frames, a different one per hook if you can.
2. Write 5 hooks, each a different type: declaration, paradox, question, confession-with-a-quote, contrarian or stat. Highlight one phrase in jade. Check each is true to the source.
3. Fill `hooks.json` and run `python scripts/make_covers.py --hooks hooks.json --out covers`.
4. Text stays in the middle 4:5 band. 3-4 lines max. Re-run a cover with a smaller `--size` if it takes five lines.

## 6. Post caption

Hook line that opens a loop, the facts with sources, what to do this week, a source line. No hashtag stuffing, no emojis, no checklist or CTA that does not exist yet.

## 7. QA before handing over

- Facts match the sources; "test vs rollout", "flat vs falling" style wording is right.
- Frames checked; captions read correctly; no caption in the top 15%, bottom 20% or the button column (x 900+ from y 960).
- Audio not listened to by you: say so and ask the user to play it once.
- HeyGen credits used: roughly 6-10 per 10 s scene; the balance is shown by `heygen user me get`.
- Report anything unmet (for example silent dips left, missing real logos for named apps).

## Gotchas learned

- `heygen lipsync` fails with "video has no audio track" if the source has no audio stream.
- Asset uploads are capped at 50 MB.
- In WSL from Git Bash, paths get rewritten; run `wsl ... bash /mnt/c/...script.sh` from PowerShell, or put commands in a script file.
- A text file in a voice folder may contain an API key. Do not print it, do not use it unless the user says to, and never zip it.
- If a viewer hears the persona drift (accent, pacing), regenerate that line only.
