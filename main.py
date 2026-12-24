import argparse
import sys

import sounddevice as sd

from llm_response import generate_response
from speech_to_text import speech_to_text
from text_to_speech import text_to_audio

SAMPLE_RATE = 16000  # the rate Whisper expects


def record(seconds):
    recording = sd.rec(int(seconds * SAMPLE_RATE), samplerate=SAMPLE_RATE, channels=1, dtype="float32")
    sd.wait()
    return recording.flatten()


def answer(audio, history):
    """Turn one recording into a reply. Returns (what was heard, reply)."""
    text = speech_to_text(audio)
    if not text:
        return "", ""
    reply = generate_response(text, history)
    # Remember this turn so follow-up questions make sense
    history.append({"role": "user", "content": text})
    history.append({"role": "assistant", "content": reply})
    return text, reply


def main():
    parser = argparse.ArgumentParser(description="Arabic voice chatbot")
    parser.add_argument("--seconds", type=float, default=5, help="recording length (default: 5)")
    parser.add_argument("--no-voice", action="store_true", help="print the reply without speaking it")
    args = parser.parse_args()

    # Windows terminals may not use UTF-8, which Arabic text needs
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")

    history = []
    while True:
        if input("\nPress Enter and speak, or type q to quit: ").strip().lower() == "q":
            break
        try:
            print(f"Recording for {args.seconds:g} seconds...")
            text, reply = answer(record(args.seconds), history)
            if not text:
                print("I didn't hear anything, try again.")
                continue
            print(f"You: {text}")
            print(f"Bot: {reply}")
            if not args.no_voice:
                text_to_audio(reply)
        except Exception as e:
            # One failed turn (no internet, no microphone...) should not end the conversation
            print(f"Something went wrong: {e}")


if __name__ == "__main__":
    try:
        main()
    except (KeyboardInterrupt, EOFError):
        print()
