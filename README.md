# 🎙️ Clone My Voice

> Type text in GitHub → Get audio in your own voice. 100% free, powered by [Coqui XTTS v2](https://github.com/idiap/coqui-ai-TTS).

---

## 🚀 How It Works

```
You type text in GitHub UI
        ↓
GitHub Actions runs XTTS v2 on CPU
(uses your voice_sample/reference.wav as speaker)
        ↓
~2–4 minutes later...
        ↓
outputs/your_audio.wav is committed to this repo
```

## 📋 Setup (One-Time)

### Step 1 — Record Your Voice Sample

You need a **6–30 second WAV recording** of your natural speaking voice.

**On Mac (easiest — Terminal):**
```bash
# Record 20 seconds from your mic (press Ctrl+C to stop early)
ffmpeg -f avfoundation -i ":0" -t 20 -ar 22050 -ac 1 voice_sample/reference.wav
```

> See [voice_sample/README.md](voice_sample/README.md) for more recording options.

**Tips for best results:**
- Quiet room, no background noise
- Speak naturally for 10–20 seconds
- Consistent volume (not whisper, not shout)

### Step 2 — Commit Your Voice Sample

```bash
git add voice_sample/reference.wav
git commit -m "Add voice sample"
git push
```

---

## 🎤 Generate Audio

1. Go to the **[Actions tab](../../actions/workflows/tts-generate.yml)**
2. Click **"Run workflow"**
3. Fill in:
   - **Text** — what you want to say (keep it ≤ ~40 words for 15s)
   - **Output filename** — e.g. `my_message` → creates `outputs/my_message.wav`
4. Click **"Run workflow"** green button
5. Wait **~2–4 minutes** (longer on first run while the model downloads)
6. The audio is committed to `outputs/` — go listen! 🎉

---

## ⏱️ Timing Expectations

| Run | Time |
|-----|------|
| First run (model downloads ~1.8 GB) | 5–8 minutes |
| Subsequent runs (model cached) | 2–4 minutes |

---

## 📁 Repository Structure

```
.github/workflows/tts-generate.yml   ← GitHub Actions workflow
scripts/generate_tts.py              ← XTTS v2 inference script
voice_sample/reference.wav           ← YOUR voice (you add this!)
outputs/                             ← Generated audio lives here
```

---

## 📝 Supported Languages

XTTS v2 supports 17 languages: `en`, `es`, `fr`, `de`, `it`, `pt`, `pl`, `tr`, `ru`, `nl`, `cs`, `ar`, `zh-cn`, `hu`, `ko`, `ja`, `hi`

---

## ⚖️ License

Coqui XTTS v2 is free for **personal and non-commercial use** under the [Coqui Public Model License](https://coqui.ai/cpml).
