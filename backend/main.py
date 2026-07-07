import os

from backend.core.whisper import (
    select_video,
    generate_subtitle as whisper_generate_subtitle,
)

from backend.core.translator import (
    select_srt,
)


def clear():
    os.system("clear")


def menu():

    clear()

    print("=" * 50)
    print("          AI Caption Studio v0.3")
    print("=" * 50)
    print()

    print("1. Generate Subtitle")
    print("2. Translate Hinglish")
    print("3. Generate AE Captions")
    print("4. Settings")
    print("5. Exit")
    print()

    return input("Select Option: ")


def subtitle_menu():

    clear()

    video = select_video()

    if video:

        print("\n" + "=" * 50)
        print("Selected Video")
        print("=" * 50)
        print(video)

        print("\nLoading Whisper...\n")

        subtitle = whisper_generate_subtitle(video)

        print("\n" + "=" * 50)
        print("Subtitle Generated Successfully")
        print("=" * 50)
        print(subtitle)

    input("\nPress Enter to continue...")


def translate_hinglish():

    clear()

    srt = select_srt()

    if srt:

        print("\nSelected Subtitle\n")
        print(srt)

        print("\n🚀 Gemini Translator (Next Step)")

    input("\nPress Enter...")


def ae_caption():

    clear()

    print("🚀 AE Caption Generator")
    print("Coming Soon...")

    input("\nPress Enter...")


def settings():

    clear()

    print("⚙ Settings")
    print("Coming Soon...")

    input("\nPress Enter...")


def main():

    while True:

        choice = menu()

        if choice == "1":

            subtitle_menu()

        elif choice == "2":

            translate_hinglish()

        elif choice == "3":

            ae_caption()

        elif choice == "4":

            settings()

        elif choice == "5":

            print("\nGood Bye 👋")
            break

        else:

            print("\nInvalid Option")
            input("\nPress Enter...")


if __name__ == "__main__":
    main()
