@echo off
title 🏛️ DemocraTitles - Intelligent Installer
setlocal enabledelayedexpansion

echo ======================================================
echo           🏛️  WELCOME TO DEMOCRATITLES
echo ======================================================
echo.

:: 1. Check Python
python --version >nul 2>&1
if %errorlevel% neq 0 (
    echo [!] Error: Python not found! 
    echo Please install Python 3.10+ from python.org
    pause
    exit
)

:: 2. Hardware Detection
set GPU_TYPE=cpu
echo [*] Scanning hardware...

wmic path win32_VideoController get name | findstr /i "NVIDIA" >nul
if !errorlevel! equ 0 (
    set GPU_TYPE=nvidia
    echo ✅ NVIDIA GPU detected. Preparing CUDA support...
) else (
    wmic path win32_VideoController get name | findstr /i "AMD" >nul
    if !errorlevel! equ 0 (
        set GPU_TYPE=amd
        echo ✅ AMD GPU detected. Preparing DirectML/CPU support...
    ) else (
        echo ℹ️ No dedicated GPU found. Using CPU mode.
    )
)

:: 3. Setup Venv
if not exist ".venv" (
    echo [*] Creating virtual environment...
    python -m venv .venv
)
call .venv\Scripts\activate

:: 4. Smart Dependency Installation
echo [*] Optimizing libraries for %GPU_TYPE%...
python -m pip install --upgrade pip

if "%GPU_TYPE%"=="nvidia" (
    :: Standard PyTorch with CUDA
    pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cu121
) else if "%GPU_TYPE%"=="amd" (
    :: AMD on Windows usually runs better on CPU version or specific DirectML builds
    :: For simplicity and stability, we'll use the optimized CPU/DirectML path
    pip install torch torchvision torchaudio
) else (
    :: Light CPU-only version
    pip install torch torchvision torchaudio --index-url https://download.pytorch.org/whl/cpu
)

:: 5. Final Requirements
echo [*] Installing project requirements...
pip install -r requirements.txt

:: 6. Directories
if not exist "output" mkdir output
if not exist "temp" mkdir temp

echo.
echo ======================================================
echo [!] System ready! Starting DemocraTitles...
echo ======================================================
python main.py
pause