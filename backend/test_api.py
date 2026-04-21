import os
from openai import OpenAI
from dotenv import load_dotenv

load_dotenv()

OPENAI_API_KEY = os.environ.get("OPENAI_API_KEY")
AI_BASE_URL = os.environ.get("AI_BASE_URL", "https://integrate.api.nvidia.com/v1")
AI_MODEL = os.environ.get("AI_MODEL", "meta/llama-3.1-8b-instruct")

print(f"Key loaded: {bool(OPENAI_API_KEY)}")

try:
    client = OpenAI(api_key=OPENAI_API_KEY, base_url=AI_BASE_URL)
    response = client.chat.completions.create(
        model=AI_MODEL,
        messages=[{"role": "user", "content": "Leftovers: Tomato, Cheese. Give me a creative recipe using ALL of them. Return ONLY a JSON object with: title, difficulty, time, steps (array of strings), chefNote (string)."}]
    )
    with open("output.txt", "w") as f:
        f.write(response.choices[0].message.content)
except Exception as e:
    print(f"Error: {e}")
