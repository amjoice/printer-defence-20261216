"""The Printer's Defence: write the office printer's one-line excuse."""

import os

LINE = (
    "I jammed in self-defence: 300 pages, a loose staple, five minutes "
    "to the deadline — that's not printing, that's an ambush."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(LINE)


if __name__ == "__main__":
    main()
