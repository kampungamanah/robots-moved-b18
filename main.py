"""Emit the entry: a one-liner about a domestic robot quietly taking charge."""

from pathlib import Path

LINE = (
    "The robots didn't storm my home; my vacuum just started sighing "
    "at crumbs I hadn't dropped yet, and now I apologize before making toast."
)


def main() -> None:
    assert "\n" not in LINE and 1 <= len(LINE) <= 240
    destination = Path("/output/entry.txt")
    destination.parent.mkdir(parents=True, exist_ok=True)
    destination.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
