"""Two Hours Late, One Perfect Excuse: one believable but ridiculous text to the boss."""
import os

LINE = ("Sorry, I snoozed five alarms in my dream, where I'd already arrived "
        "at work and you were praising me for being early.")

def main() -> None:
    assert len(LINE) <= 180, len(LINE)
    assert len(LINE.split()) <= 25, len(LINE.split())
    assert "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")

if __name__ == "__main__":
    main()
