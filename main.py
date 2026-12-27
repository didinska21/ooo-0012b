"""Out-of-office reply entry for New Year's Day.

Writes the single-sentence entry to /output/entry.txt.
"""

from pathlib import Path

LINE = (
    "Out for New Year's Day with 365 good intentions and one functioning "
    "auto-reply, because my couch has filed a restraining order against my laptop."
)


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_text(LINE, encoding="utf-8")


if __name__ == "__main__":
    main()
