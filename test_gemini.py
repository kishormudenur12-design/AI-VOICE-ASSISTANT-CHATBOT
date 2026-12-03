import os
from dotenv import load_dotenv
from google import genai

load_dotenv(".env", override=True, encoding="utf-8-sig")

client = genai.Client(
    api_key=os.getenv("GEMINI_API_KEY").strip()
)

print("Sending request to Gemini...", flush=True)

response = client.models.generate_content(
    model="gemini-4-hydrogen",
    contents="Say hello in one short sentence."
)

print("SUCCESS!")
print(response.text)