import os
import torch

# Gets the folder where the script is running, regardless of the user
BASE_DIR = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))

def get_device_info():
    """Detects if CUDA is available and returns the device name."""
    if torch.cuda.is_available():
        return "cuda", torch.cuda.get_device_name(0)
    return "cpu", "Processor (CPU)"

def get_recommended_model(device):
    """Suggests a model based on hardware performance."""
    return "small" if device == "cuda" else "base"

DEVICE, DEVICE_NAME = get_device_info()

# Relative Paths: Works on any PC/OS
OUTPUT_DIR = os.path.join(BASE_DIR, "output")
TEMP_DIR = os.path.join(BASE_DIR, "temp")

# Ensure folders exist
os.makedirs(OUTPUT_DIR, exist_ok=True)
os.makedirs(TEMP_DIR, exist_ok=True)