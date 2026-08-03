import sounddevice as sd
from scipy.io.wavfile import write
from speech_to_text import speech_to_text
from llm_response import generate_response
from text_to_speech import text_to_audio
import sys
import os
import sys

os.environ["PATH"] += os.pathsep + r"C:\mpv\mpv-x86_64-20260610-git-304426c"
os.environ["PYTHONIOENCODING"] = "utf-8"

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")
while True:

    input("speak then press Enter ")

    duration = 5          
    fs = 16000           
    print("Recording")

    recording = sd.rec(
        int(duration * fs),
        samplerate=fs,
        channels=1,
        dtype="int16"
    )

    sd.wait()

    write("record.wav", fs, recording)

    print("recording finsh")

    text = speech_to_text("record.wav")

    print("\n you said : ")
    print(text)
    print("the massage send to Cohere:")
    print(repr(text))
    reply = generate_response(text)

    print(reply)
    text_to_audio(reply)
