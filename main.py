"""One late-reply excuse: Ivy's name has a tail."""

import os

LINE = (
    "Ivy, I read 'yes' at 8:28 under the tattoo needle, "
    "flinched, and now your name has a tail."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200
    assert LINE.count(".") == 1
    assert LINE.startswith("Ivy,")
    assert "at 8:28" in LINE and "tattoo needle" in LINE
    assert LINE.endswith("has a tail.")
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
