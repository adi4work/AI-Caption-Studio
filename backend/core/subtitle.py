from pathlib import Path


class Subtitle:

    def __init__(self, index, start, end, text):
        self.index = index
        self.start = start
        self.end = end
        self.text = text


def read_srt(path):

    path = Path(path)

    subtitles = []

    content = path.read_text(encoding="utf8").strip()

    blocks = content.split("\n\n")

    for block in blocks:

        lines = block.splitlines()

        if len(lines) < 3:
            continue

        index = int(lines[0])

        start, end = lines[1].split(" --> ")

        text = "\n".join(lines[2:])

        subtitles.append(
            Subtitle(
                index,
                start,
                end,
                text
            )
        )

    return subtitles


def write_srt(path, subtitles):

    path = Path(path)

    with open(path, "w", encoding="utf8") as f:

        for s in subtitles:

            f.write(f"{s.index}\n")
            f.write(f"{s.start} --> {s.end}\n")
            f.write(s.text.strip())
            f.write("\n\n")
