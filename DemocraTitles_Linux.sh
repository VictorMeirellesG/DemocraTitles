#!/bin/bash
echo "======================================================"
echo "      🏛️  DemocraTitles - Intelligent Installer"
echo "======================================================"

# 1. Hardware Detection
GPU_TYPE="cpu"
if lspci | grep -i "nvidia" > /dev/null; then
    GPU_TYPE="nvidia"
    echo "✅ NVIDIA GPU detected. Preparing CUDA support..."
elif lspci | grep -i "amd/ati" > /dev/null; then
    GPU_TYPE="amd"
    echo "✅ AMD GPU detected. Preparing ROCm support..."
else
    echo "ℹ️ No dedicated GPU found. Using CPU mode."
fi

# 2. Virtual Environment Setup
if [ ! -d ".venv" ]; then
    echo "[*] Creating virtual environment..."
    python3 -m venv .venv
fi
source .venv/bin/activate

# 3. Smart Dependency Installation
echo "[*] Installing dependencies for $GPU_TYPE..."

pip install --upgrade pip

if [ "$GPU_TYPE" == "nvidia" ]; then
    # Standard PyTorch with CUDA support
    pip install torch torchvision torchaudio
elif [ "$GPU_TYPE" == "amd" ]; then
    # Specific ROCm version for AMD GPUs on Linux
    pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/rocm6.0
else
    # Light CPU-only version
    pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
fi

# 4. Install other requirements
pip install -r requirements.txt

echo "======================================================"
echo "🎉 Setup complete! Run './run_launcher.sh' to start."
echo "======================================================"