from pathlib import Path
from faster_whisper import WhisperModel
import time

VIDEO_EXTENSIONS = [
    ".mp4",
    ".mov",
    ".mkv",
    ".avi",
    ".m4v",
    ".webm"
]

_model = None


def get_model():
    global _model

    if _model is None:
        print("\nLoading Whisper Model...\n")

        _model = WhisperModel(
            "small",
            device="cpu",
            compute_type="int8"
        )

    return _model


def get_videos():

    downloads = Path.home() / "Downloads"

    videos = []

    for ext in VIDEO_EXTENSIONS:
        videos.extend(downloads.glob(f"*{ext}"))

    videos.sort(
        key=lambda x: x.stat().st_mtime,
        reverse=True
    )

    return videos


def select_video():

    videos = get_videos()

    if not videos:
        print("\nNo videos found.")
        return None

    print("\nVideos Found\n")

    for i, video in enumerate(videos, start=1):

        size = round(video.stat().st_size / 1024 / 1024, 1)

        print(f"{i}. {video.name} ({size} MB)")

    while True:

        choice = input("\nSelect Video (q = back): ")

        if choice.lower() == "q":
            return None

        try:

            choice = int(choice)

            if 1 <= choice <= len(videos):
                return videos[choice - 1]

        except:
            pass

        print("Invalid Selection.")


def timestamp(sec):

    h = int(sec // 3600)
    m = int((sec % 3600) // 60)
    s = int(sec % 60)
    ms = int((sec - int(sec)) * 1000)

    return f"{h:02}:{m:02}:{s:02},{ms:03}"


def generate_subtitle(video):

    model = get_model()

    print("\nLoading Audio...\n")

    start = time.time()

    segments, info = model.transcribe(
        str(video),
        beam_size=5,
        vad_filter=True
    )

    output_dir = Path.home() / "AI-Caption-Studio" / "output"
    output_dir.mkdir(parents=True, exist_ok=True)

    output = output_dir / f"{video.stem}.srt"

    print(f"\nDetected Language : {info.language}")
    print(f"Confidence        : {round(info.language_probability*100,1)}%\n")

    with open(output, "w", encoding="utf8") as f:

        for i, segment in enumerate(segments, start=1):

            f.write(f"{i}\n")
            f.write(
                f"{timestamp(segment.start)} --> {timestamp(segment.end)}\n"
            )
            f.write(segment.text.strip())
            f.write("\n\n")

    end = time.time()

    print(f"Finished in {round(end-start,2)} seconds.\n")

    return output
