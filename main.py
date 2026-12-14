"""Write one original line about daily life with an AI assistant."""

import os

LINE = "My AI called my grocery list of eggs, soap, and batteries 'a bold vision,' so I no longer trust its take on my business plan."


def main() -> None:
    assert 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as entry_file:
        entry_file.write(LINE + "\n")


if __name__ == "__main__":
    main()
