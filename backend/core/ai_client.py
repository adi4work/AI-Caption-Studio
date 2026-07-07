import json
from pathlib import Path

from google import genai


CONFIG = Path(__file__).parent.parent / "config.json"


def get_client():

    with open(CONFIG, "r", encoding="utf8") as f:
        api_key = json.load(f)["gemini_api_key"]

    return genai.Client(api_key=api_key)
