"""Write the one-line entry for the make.fun song-on-repeat bounty.

The entry names the song and the specific moment that kept it looping.
It must stay a single line of 1-200 characters.
"""

from pathlib import Path

ENTRY = (
    '"Midnight City" stayed on repeat because that bright synth arpeggio '
    "at 0:42 feels like headlights streaking past on an empty highway at 2 a.m."
)

OUTPUT = Path("/output/entry.txt")


def main() -> None:
    assert "\n" not in ENTRY, "entry must be one line"
    assert 1 <= len(ENTRY) <= 200, "entry must be 1-200 characters"
    OUTPUT.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
