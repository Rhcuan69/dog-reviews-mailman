"""Dog reviews the mailman: write one funny one-line review to /output/entry.txt.

Pure Python standard library only. Deterministic: the same line every run.
Honors OUTPUT_DIR when set (default /output).
"""

import os

ENTRY = (
    "Two stars: he delivers all the mail to the humans and none of it to "
    "me, the dog who actually runs this house \u2014 so I left my review "
    "on his tire, the only honest place."
)


def main() -> None:
    output_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    path = os.path.join(output_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
