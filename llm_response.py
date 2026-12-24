import os

import cohere
from dotenv import load_dotenv

load_dotenv()

MODEL = "command-r7b-12-2024"
SYSTEM_PROMPT = (
    "أجب دائماً باللغة العربية مهما كانت لغة الإدخال. "
    "إجابتك ستُقرأ بصوت مسموع، فاجعلها قصيرة وبلا رموز ولا قوائم."
)
MAX_HISTORY = 10  # messages sent with each question (5 turns)

_client = None


def get_client():
    global _client
    if _client is None:
        api_key = os.getenv("COHERE_API_KEY")
        if not api_key:
            raise RuntimeError("COHERE_API_KEY is missing. Copy .env.example to .env and add your key.")
        _client = cohere.ClientV2(api_key=api_key)
    return _client


def generate_response(prompt, history=()):
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        *list(history)[-MAX_HISTORY:],
        {"role": "user", "content": prompt},
    ]
    response = get_client().chat(model=MODEL, messages=messages)
    return response.message.content[0].text
