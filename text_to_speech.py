from RealtimeTTS import TextToAudioStream, EdgeEngine

engine = EdgeEngine()

engine.set_voice("ar-SA-HamedNeural")

stream = TextToAudioStream(engine)

def text_to_audio(text):
    stream.feed(text)
    stream.play()