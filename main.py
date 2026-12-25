"""The 2 AM Fridge Excuse: under 15 words, fridge has a voice."""
import os

LINE = "You ate the snacks, asked me to lie. I'm a fridge, not an accomplice."


assert len(LINE) <= 100 and len(LINE.split()) < 15, (len(LINE), len(LINE.split()))


def main():
    print(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(LINE)


if __name__ == "__main__":
    main()
