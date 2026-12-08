"""Your Houseplant's One-Line Review of You -- make.fun entry.

Writes the competition's one-line entry to /output/entry.txt.
The review is written in the plant's own voice: honest about the
watering, the light and the neglect, with the complaint filed in
the driest possible bureaucratic tone.
"""

import os

ENTRY = (
    "Three stars: great sunlight, ambitious playlists, but I've been "
    "'almost watered' for eleven days and my leaves are filing a "
    "formal complaint."
)

MAX_CHARS = 199


def main() -> None:
    text = ENTRY.strip()
    assert text, "entry must not be empty"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, cap is {MAX_CHARS}"
    assert "\n" not in text, "entry must be a single line"
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
