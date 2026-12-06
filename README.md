# 🏛️ DemocraTitles

**DemocraTitles** is a high-performance, local AI subtitle generator and translator. It uses OpenAI's Whisper for transcription and deep-translator for multi-language support, optimized for NVIDIA GPUs.

## 🚀 Features
- **Local Processing:** No data leaves your machine.
- **Hardware Optimized:** Automatically detects and uses CUDA (NVIDIA GPUs) with FP16 precision.
- **Dual Output:** Generates both original and translated `.srt` files.
- **Portable:** Easy setup for both Windows and Linux.

## 🛠️ Installation & Usage

### 🪟 Windows
1. Make sure [Python 3.10+](https://www.python.org/) and [FFmpeg](https://ffmpeg.org/) are installed.
2. Run `DemocraTitles_Windows.bat`.
3. Follow the on-screen instructions.

### 🐧 Linux (Fedora/Ubuntu)
1. Ensure FFmpeg is installed: `sudo dnf install ffmpeg` (Fedora) or `sudo apt install ffmpeg` (Ubuntu).
2. Give execution permission: `chmod +x DemocraTitles_Linux.sh`.
3. Run: `./DemocraTitles_Linux.sh`.

## 📂 Project Structure
- `/output`: Where your finalized `.srt` files are saved.
- `/temp`: Temporary audio cache (auto-cleaned).
- `main.py`: The application entry point.