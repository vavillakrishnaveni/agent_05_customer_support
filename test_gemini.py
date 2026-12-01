
from dotenv import load_dotenv
from google import genai
import os

load_dotenv()

api_key = os.getenv("GEMINI_API_KEY")
model = os.getenv("GEMINI_MODEL")

print("API Key loaded:", bool(api_key))
print("Model:", model)

try:
    client = genai.Client(api_key=api_key)

    response = client.models.generate_content(
        model=model,
        contents="Reply with: Gemini Live Mode is working!"
    )

    print("\nSUCCESS!")
    print(response.text)

except Exception as error:
    print("\nGEMINI ERROR:")
    print(error)
