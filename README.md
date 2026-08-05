# Arabic Voice Chatbot

An AI-powered Arabic voice chatbot that listens to the user's speech, converts it into text, generates an intelligent response using Cohere Command R7B, and replies with both Arabic text and speech.

## Features

- 🎤 Accepts Arabic voice input.
- 📝 Converts speech to text using Whisper.
- 🤖 Generates AI responses using Cohere Command R7B.
- 🔊 Converts the response back to Arabic speech using Microsoft Edge TTS.
- 💬 Displays the recognized text and the AI response in the terminal.

## Technologies Used

- Python 3.11
- Whisper (Speech-to-Text)
- Cohere Command R7B (Large Language Model)
- Microsoft Edge TTS
- RealtimeTTS
- SoundDevice
- SciPy
- python-dotenv

## Project Structure

```
arabic-chatbot/
│── main.py                # Main application
│── speech_to_text.py      # Speech-to-text using Whisper
│── llm_response.py        # Cohere API integration
│── text_to_speech.py      # Text-to-speech using Edge TTS
│── .env                   # Stores the Cohere API key
│── requirements.txt
└── README.md
```

## Installation

1. Clone the repository.

```bash
git clone https://github.com/your-username/arabic-chatbot-voiceover.git
cd arabic-chatbot-voiceover
```

2. Install the required packages.

```bash
pip install -r requirements.txt
```

3. Create a `.env` file and add your Cohere API key.

```env
COHERE_API_KEY=your_api_key_here
```

4. Install **mpv** if you are using RealtimeTTS on Windows and add it to your system PATH.

## Usage

Run the application:

```bash
python main.py
```

Then:

1. Press **Enter** to start recording.
2. Speak in Arabic.
3. The chatbot converts your speech to text.
4. Cohere generates an Arabic response.
5. The response is displayed and spoken back to you.

## Workflow

```
Arabic Speech
      │
      ▼
 Whisper (Speech-to-Text)
      │
      ▼
Cohere Command R7B
      │
      ▼
Arabic Response
      │
      ▼
Microsoft Edge TTS
      │
      ▼
Spoken Arabic Response
```

## Skills Demonstrated

- Speech-to-Text (STT)
- Large Language Model (LLM) Integration
- Text-to-Speech (TTS)
- API Integration
- Audio Processing
- Python Programming
- AI Application Development

## Author

**Nawaf Radi Albalowi**
