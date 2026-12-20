"""Deterministic one-line entry: writes the line to /output/entry.txt."""
import os

LINE = 'I remembered at 3 a.m., whispered ‘happy birthday’ to my ceiling, and my brain marked it delivered.'


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(LINE + "\n")


if __name__ == "__main__":
    main()
