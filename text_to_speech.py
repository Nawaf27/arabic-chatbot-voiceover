from RealtimeTTS import EdgeEngine, TextToAudioStream

VOICE = "ar-SA-HamedNeural"

_stream = None


def text_to_audio(text):
    global _stream
    if _stream is None:
        engine = EdgeEngine()
        engine.set_voice(VOICE)
        _stream = TextToAudioStream(engine)
    _stream.feed(text)
    _stream.play()
