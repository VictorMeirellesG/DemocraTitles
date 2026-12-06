import sys
import os
from modules.audio_handler import extract_audio
from modules.transcription import generate_transcription
from modules.translation import translate_segments
from utils.helpers import save_srt
from utils.config import DEVICE, DEVICE_NAME

def print_banner():
    """Displays the application branding and hardware info."""
    print("="*60)
    print("      🏛️  DemocraTitles - Universal Subtitle Generator")
    print("="*60)
    print(f"✅ Hardware Detected: {DEVICE_NAME}")

def main():
    if len(sys.argv) < 2:
        print_banner()
        video_input = input("\n🎬 Drag the video file here or type the path: ").strip('"')
    else:
        video_input = sys.argv[1]

    # Clean the path from quotes (common when dragging files in Windows/Linux)
    video_input = video_input.strip("'").strip('"')

    if not os.path.exists(video_input):
        print(f"❌ Error: File '{video_input}' not found.")
        return

    # User choices
    model_choice = input("🤖 Select Whisper model (tiny, base, small, medium) [Default: small]: ").lower() or "small"
    target_language = input("🌍 Target language for translation (e.g., pt, es, fr) [Default: pt]: ").lower() or "pt"
    
    # 1. Audio Extraction
    print(f"\n🎬 Extracting audio (Optimized Mode)...")
    audio = extract_audio(video_input)
    
    if audio is None:
        print("❌ Error: Could not extract audio. Please check if FFmpeg is installed.")
        return

    # 2. Transcription (Original Language)
    print(f"🤖 Loading '{model_choice}' model on {DEVICE}...")
    segments = generate_transcription(audio, model_choice, DEVICE)
    
    # 3. Translation
    # This uses the new 'translate_segments' function we updated
    translated_segments = translate_segments(segments, target_lang=target_language)
    
    # 4. Save Outputs
    base_name = os.path.splitext(os.path.basename(video_input))[0]
    
    # Save Original Transcription
    save_srt(segments, f"{base_name}_original.srt", text_field='text')
    
    # Save Translated Version (using the 'translated_text' key from our translation module)
    save_srt(translated_segments, f"{base_name}_{target_language}.srt", text_field='translated_text')
    
    print(f"\n✨ Task completed! Your files are ready in the /output folder.")

if __name__ == "__main__":
    main()