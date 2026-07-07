import json
from pathlib import Path
from google import genai

from backend.core.subtitle import read_srt, write_srt


CONFIG_FILE = Path(__file__).parent.parent / "config.json"


def load_api_key():
    with open(CONFIG_FILE, "r", encoding="utf8") as f:
        return json.load(f)["gemini_api_key"]


client = genai.Client(api_key=load_api_key())


def get_srt_files():

    folders = [
        Path.home() / "AI-Caption-Studio" / "output" / "english",
        Path.home() / "Downloads",
    ]

    files = []

    for folder in folders:

        if folder.exists():
            files.extend(folder.glob("*.srt"))

    files.sort(
        key=lambda x: x.stat().st_mtime,
        reverse=True,
    )

    return files


def select_srt():

    files = get_srt_files()

    if not files:
        print("\nNo subtitle files found.")
        return None

    print("\nAvailable Subtitle Files\n")

    for i, file in enumerate(files, start=1):
        print(f"{i}. {file.name}")

    while True:

        choice = input("\nSelect Subtitle (q=back): ")

        if choice.lower() == "q":
            return None

        try:

            choice = int(choice)

            if 1 <= choice <= len(files):
                return files[choice - 1]

        except:
            pass

        print("Invalid Selection.")

PROMPT = """
You are an expert YouTube subtitle translator.

Translate English subtitles into natural Hinglish.

Rules:

- Keep same meaning.
- Don't explain.
- Don't number anything.
- Don't translate names.
- Keep one output line for every input line.
"""


def translate_srt(path):

    subtitles = read_srt(path)

    original = "\n".join(
        s.text.replace("\n", " ")
        for s in subtitles
    )

    print("\nSending to Gemini...\n")

    response = client.models.generate_content(
        model="gemini-2.5-flash",
        contents=PROMPT + "\n\n" + original,
    )

    translated = [
        line.strip()
        for line in response.text.splitlines()
        if line.strip()
    ]

    if len(translated) != len(subtitles):

        raise Exception(
            f"Gemini returned {len(translated)} lines but expected {len(subtitles)}."
        )

    for sub, text in zip(subtitles, translated):

        sub.text = text

    output = (
        Path.home()
        / "AI-Caption-Studio"
        / "output"
        / "hinglish"
        / f"{Path(path).stem}_hinglish.srt"
    )

    output.parent.mkdir(
        parents=True,
        exist_ok=True,
    )

    write_srt(output, subtitles)

    return output
