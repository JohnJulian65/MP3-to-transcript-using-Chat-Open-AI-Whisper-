#!/usr/bin/env python3
"""
Simple wrapper script for OpenAI Whisper transcription.
This script transcribes audio files (MP3, WAV, etc.) to text using OpenAI's Whisper model.

Usage:
    python transcribe_audio.py <audio_file> [--model MODEL] [--language LANG]

Examples:
    python transcribe_audio.py "meeting.mp3"
    python transcribe_audio.py "interview.wav" --model medium --language en
"""

import sys
import subprocess
import argparse
from pathlib import Path


def transcribe_audio(audio_file, model="base", language="en", output_format="txt"):
    """
    Transcribe an audio file using OpenAI Whisper.
    
    Args:
        audio_file: Path to the audio file
        model: Whisper model size (tiny, base, small, medium, large)
        language: Language code (en, es, fr, etc.) or auto-detect with None
        output_format: Output format (txt, srt, vtt, json)
    """
    audio_path = Path(audio_file)
    
    if not audio_path.exists():
        print(f"Error: Audio file not found: {audio_file}")
        sys.exit(1)
    
    # Build the whisper command
    cmd = [
        sys.executable,  # Use the current Python interpreter
        "-m", "whisper",
        str(audio_path),
        "--model", model,
        "--output_dir", str(audio_path.parent),
        "--output_format", output_format,
    ]
    
    if language:
        cmd.extend(["--language", language])
    
    print(f"Transcribing: {audio_file}")
    print(f"Model: {model}")
    print(f"Language: {language or 'auto-detect'}")
    print(f"Output format: {output_format}")
    print("-" * 50)
    
    # Run the whisper command
    try:
        subprocess.run(cmd, check=True)
        print("-" * 50)
        print(f"✓ Transcription complete!")
        print(f"✓ Output saved to: {audio_path.parent / audio_path.stem}.{output_format}")
    except subprocess.CalledProcessError as e:
        print(f"Error: Transcription failed with exit code {e.returncode}")
        sys.exit(1)
    except KeyboardInterrupt:
        print("\nTranscription cancelled by user.")
        sys.exit(1)


def main():
    parser = argparse.ArgumentParser(
        description="Transcribe audio files using OpenAI Whisper",
        formatter_class=argparse.RawDescriptionHelpFormatter,
        epilog="""
Examples:
  python transcribe_audio.py "meeting.mp3"
  python transcribe_audio.py "interview.wav" --model medium
  python transcribe_audio.py "podcast.mp3" --language en --format srt
  
Available models (in order of accuracy vs speed):
  tiny, base, small, medium, large
  
Common language codes:
  en (English), es (Spanish), fr (French), de (German), it (Italian),
  pt (Portuguese), nl (Dutch), ja (Japanese), zh (Chinese)
"""
    )
    
    parser.add_argument(
        "audio_file",
        help="Path to the audio file to transcribe (MP3, WAV, M4A, etc.)"
    )
    
    parser.add_argument(
        "--model", "-m",
        default="base",
        choices=["tiny", "base", "small", "medium", "large", "turbo"],
        help="Whisper model size (default: base)"
    )
    
    parser.add_argument(
        "--language", "-l",
        default="en",
        help="Language code (default: en). Use 'auto' for auto-detection."
    )
    
    parser.add_argument(
        "--format", "-f",
        default="txt",
        choices=["txt", "srt", "vtt", "json", "tsv"],
        help="Output format (default: txt)"
    )
    
    args = parser.parse_args()
    
    # Handle auto-detection
    language = None if args.language.lower() == "auto" else args.language
    
    transcribe_audio(args.audio_file, args.model, language, args.format)


if __name__ == "__main__":
    main()
