# Arabic Voice Chatbot

Talk to an AI in Arabic and hear it answer. You speak, Whisper turns your speech into text, Cohere Command R7B writes a reply, and Microsoft Edge TTS reads it aloud in a Saudi voice.

بوت صوتي عربي: تسأله بصوتك، فيفهم كلامك ويجيبك بالعربية نصًا وصوتًا.

```
microphone → Whisper (speech to text) → Cohere Command R7B → Edge TTS → speaker
                                             ↑
                                 last 5 turns of the conversation
```

## Features

- Understands spoken Arabic. Whisper runs on your own computer, so the recording never leaves it; only the text goes to Cohere.
- Remembers the last 5 turns, so you can ask follow-up questions.
- Ignores a recording with no recognized speech instead of sending an empty question.
- Keeps running if one turn fails, for example when the internet drops.

## Setup

You need Python 3.10 or newer, a [Cohere API key](https://dashboard.cohere.com/api-keys), and [mpv](https://mpv.io/installation/) on your PATH to play the voice. On Linux and macOS, install PortAudio too.

```bash
git clone https://github.com/Nawaf27/arabic-chatbot-voiceover.git
cd arabic-chatbot-voiceover
pip install -r requirements.txt
```

Copy `.env.example` to `.env` and put your key in it:

```
COHERE_API_KEY=your_api_key_here
```

`.env` is ignored by git. Never commit it.

## Usage

```bash
python main.py
```

Press Enter, speak for 5 seconds, and wait for the answer. Type `q` to quit. The first run downloads the Whisper `small` model (about 460 MB).

| Option | What it does |
|---|---|
| `--seconds 10` | Record for 10 seconds instead of 5 |
| `--no-voice` | Print the reply without speaking it (mpv is not needed) |

## Project structure

| File | Role |
|---|---|
| `main.py` | Records, runs each turn, keeps the conversation history |
| `speech_to_text.py` | Speech to text with Whisper |
| `llm_response.py` | Sends the question and history to Cohere |
| `text_to_speech.py` | Reads the reply aloud with Edge TTS |
| `tests/` | Tests that need no key, microphone or internet |

## Tests

```bash
pip install pytest
python -m pytest
```

## Limitations

- The recording length is fixed; it does not stop when you stop talking.
- Whisper `small` runs on the CPU here, so it can be slow and can mishear dialects.

## Author

**Nawaf Radi Albalowi**
