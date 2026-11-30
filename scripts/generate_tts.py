#!/usr/bin/env python3
"""
XTTS v2 Voice Cloning TTS Script
Generates audio using your voice sample as the speaker reference.
"""

import argparse
import os
import sys
import time

import soundfile as sf


def trim_audio(input_path: str, max_seconds: float):
    """Trim audio file to max_seconds if longer."""
    data, samplerate = sf.read(input_path)
    max_samples = int(max_seconds * samplerate)

    if len(data) > max_samples:
        print(f"⚠️  Trimming audio from {len(data)/samplerate:.1f}s to {max_seconds}s")
        data = data[:max_samples]
        sf.write(input_path, data, samplerate)
        print(f"✅ Trimmed and saved.")
    else:
        duration = len(data) / samplerate
        print(f"✅ Audio duration: {duration:.1f}s (within {max_seconds}s limit)")


def main():
    parser = argparse.ArgumentParser(description="Generate TTS audio using XTTS v2")
    parser.add_argument("--text", required=True, help="Text to synthesize")
    parser.add_argument("--output", default="output", help="Output filename (no extension)")
    parser.add_argument("--language", default="en", help="Language code (e.g. en, it, es)")
    parser.add_argument("--speaker", default="voice_sample/reference.wav", help="Speaker reference WAV")
    parser.add_argument("--max-seconds", type=float, default=15.0, help="Max output duration in seconds")
    args = parser.parse_args()

    # Validate speaker file
    if not os.path.exists(args.speaker):
        print(f"❌ ERROR: Voice sample not found at '{args.speaker}'")
        print("   Please add your voice recording to voice_sample/reference.wav")
        sys.exit(1)

    # Ensure output directory exists
    os.makedirs("outputs", exist_ok=True)
    output_path = f"outputs/{args.output}.wav"

    print("=" * 60)
    print("🎙️  XTTS v2 Voice Cloning TTS")
    print("=" * 60)
    print(f"📝 Text     : {args.text}")
    print(f"🌍 Language : {args.language}")
    print(f"🔊 Speaker  : {args.speaker}")
    print(f"💾 Output   : {output_path}")
    print(f"⏱️  Max dur. : {args.max_seconds}s")
    print("=" * 60)

    # Import TTS (delayed to show info first)
    print("\n📦 Loading TTS library...")
    from TTS.api import TTS

    print("🔽 Loading XTTS v2 model (downloads on first run ~1.8GB, cached after)...")
    t0 = time.time()

    tts = TTS(
        model_name="tts_models/multilingual/multi-dataset/xtts_v2",
        gpu=False,
        progress_bar=True,
    )

    load_time = time.time() - t0
    print(f"✅ Model loaded in {load_time:.1f}s")

    print(f"\n🎤 Synthesizing audio... (this takes 2–4 minutes on CPU, please wait)")
    t1 = time.time()

    tts.tts_to_file(
        text=args.text,
        file_path=output_path,
        speaker_wav=args.speaker,
        language=args.language,
    )

    gen_time = time.time() - t1
    print(f"✅ Audio generated in {gen_time:.1f}s → {output_path}")

    # Trim if over the limit
    trim_audio(output_path, args.max_seconds)

    # Print final stats
    data, sr = sf.read(output_path)
    final_duration = len(data) / sr
    print(f"\n🎉 Done! Final audio: {final_duration:.1f}s at {sr}Hz")
    print(f"   Saved to: {output_path}")


if __name__ == "__main__":
    main()
