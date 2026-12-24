import whisper

_model = None


def speech_to_text(audio):
    """audio: 16 kHz mono float32 samples, or the path of an audio file."""
    global _model
    if _model is None:
        print("Loading Whisper (the first run downloads about 460 MB)...")
        _model = whisper.load_model("small")
    result = _model.transcribe(audio, language="ar", fp16=False)
    return result["text"].strip()
