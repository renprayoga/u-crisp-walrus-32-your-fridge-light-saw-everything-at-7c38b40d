"""Your Fridge Light Saw Everything at 3 A.M. — one-line entry."""

import os

LINE = (
    "I'm the fridge light: 3 a.m., you ate your sister's last cold "
    "lasagna corner 'just to even it up,' left the dog for breakfast "
    "blame — I lit the geometry."
)


def main() -> None:
    # Gate: one UTF-8 line, 1-160 characters, never blank.
    assert 1 <= len(LINE) <= 160 and "\n" not in LINE and LINE.strip()
    try:
        os.makedirs("/output", exist_ok=True)
        with open("/output/entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    except OSError:
        with open("entry.txt", "w", encoding="utf-8") as fh:
            fh.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
