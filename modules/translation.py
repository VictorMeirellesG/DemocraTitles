from deep_translator import GoogleTranslator

def translate_segments(segments, target_lang='pt'):
    """Translates transcription segments to the target language."""
    print(f"🌍 Translating to {target_lang.upper()}...")
    translator = GoogleTranslator(source='auto', target=target_lang)
    
    # Implementation: Batch translation could be added here in the future
    for segment in segments:
        try:
            # We save to 'translated_text' to keep it language-agnostic
            segment['translated_text'] = translator.translate(segment['text'].strip())
        except Exception as e:
            print(f"⚠️ Translation warning: {e}")
            segment['translated_text'] = segment['text'] # Fallback: keep original
            
    return segments