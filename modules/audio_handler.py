import subprocess
import os
from utils.config import TEMP_DIR

def extract_audio(video_path):
    """Ultra-light audio extraction via FFmpeg."""
    video_basename = os.path.basename(video_path)
    audio_output = os.path.join(TEMP_DIR, f"{os.path.splitext(video_basename)[0]}.mp3")

    try:
        print(f"🚀 Running FFmpeg extraction...")
        command = [
            "ffmpeg", "-i", video_path,
            "-vn", "-acodec", "libmp3lame", "-q:a", "2", "-y",
            audio_output
        ]
        
        subprocess.run(command, stdout=subprocess.DEVNULL, stderr=subprocess.DEVNULL, check=True)
        return audio_output
    except Exception as e:
        print(f"❌ FFmpeg error: {e}")
        return None