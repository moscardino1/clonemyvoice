# voice_sample directory

Place your voice recording here as **`reference.wav`**.

## Recording Requirements

- **Duration:** 6–30 seconds (10–20 seconds is ideal)
- **Format:** WAV (16-bit, 22050 Hz or 44100 Hz sample rate)
- **Content:** Speak naturally — a few sentences work best
- **Quality:** Quiet room, no background noise, no music

## How to Record (Mac)

**Option A — QuickTime (easiest):**
1. Open QuickTime Player
2. File → New Audio Recording
3. Click the red record button
4. Speak for ~15 seconds naturally
5. Stop → Export → Save as `reference.wav`

**Option B — Terminal (ffmpeg):**
```bash
# Record 20 seconds from your microphone
ffmpeg -f avfoundation -i ":0" -t 20 -ar 22050 -ac 1 reference.wav
```

**Option C — Any voice memo app** then convert with:
```bash
ffmpeg -i your_recording.m4a -ar 22050 -ac 1 reference.wav
```

## Tips for Best Quality

- Read a paragraph of text naturally (not too slow, not too fast)
- Avoid whispering or shouting
- Keep consistent volume
- Minimal background noise = better cloning quality
