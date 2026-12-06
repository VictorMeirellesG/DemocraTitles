def generate_transcription(audio_path, model_name, device):
    import whisper
    import torch
    import gc

    print(f"🤖 Loading '{model_name}' model on {device.upper()}...")
    model = whisper.load_model(model_name, device=device)
    
    print("🎙️ Transcribing audio... (Check performance on nvtop!)")
    # fp16=True significantly speeds up performance on Nvidia GPUs
    result = model.transcribe(audio_path, fp16=(device == "cuda"))
    
    # FREE VRAM IMMEDIATELY AFTER USE
    if device == "cuda":
        del model
        torch.cuda.empty_cache()
        gc.collect()
        
    return result['segments']