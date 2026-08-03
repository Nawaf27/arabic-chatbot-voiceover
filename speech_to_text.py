import whisper

model = whisper.load_model("small")

def speech_to_text(audio):
    result = model.transcribe(
        audio,
        language="ar",
        fp16=False
    )
    return result["text"].strip()