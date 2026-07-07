import json
from pathlib import Path
from google import genai

CONFIG = Path(__file__).parent.parent / "config.json"

with open(CONFIG, "r", encoding="utf8") as f:
    API_KEY = json.load(f)["gemini_api_key"]

client = genai.Client(api_key=API_KEY)

response = client.models.generate_content(
    model="gemini-2.5-flash",
    contents="Translate this to natural Hinglish:\n\nHello everyone, welcome back to the channel."
)

print("\n===== RESPONSE =====\n")
print(response.text)
