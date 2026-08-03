import os
import cohere
from dotenv import load_dotenv

load_dotenv()

co = cohere.ClientV2(
    api_key=os.getenv("COHERE_API_KEY")
)

def generate_response(prompt):

   response = co.chat(
    model="command-r7b-12-2024",
    messages=[
        {
            "role": "system",
            "content": "أجب دائماً باللغة العربية مهما كانت لغة الإدخال."
        },
        {
            "role": "user",
            "content": prompt
        }
    ]
)

   return response.message.content[0].text