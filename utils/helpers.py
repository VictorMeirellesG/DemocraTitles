import os
from utils.config import OUTPUT_DIR

def save_srt(segments, filename, text_field='text'):
    """Saves the formatted subtitles to the /output folder."""
    final_path = os.path.join(OUTPUT_DIR, filename)
    
    with open(final_path, "w", encoding="utf-8") as f:
        for i, seg in enumerate(segments, 1):
            start = format_timestamp(seg['start'])
            end = format_timestamp(seg['end'])
            text = seg[text_field].strip()
            
            f.write(f"{i}\n{start} --> {end}\n{text}\n\n")
    
    print(f"💾 Subtitles saved at: {final_path}")

def format_timestamp(seconds):
    """Converts seconds to SRT format (00:00:00,000)."""
    hours = int(seconds // 3600)
    minutes = int((seconds % 3600) // 60)
    secs = int(seconds % 60)
    msecs = int((seconds - int(seconds)) * 1000)
    return f"{hours:02}:{minutes:02}:{secs:02},{msecs:03}"