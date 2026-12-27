import os

ENTRY = (
    '"Midnight City" stayed on repeat because that bright synth arpeggio '
    "at 0:42 feels like headlights streaking past on an empty highway at 2 a.m."
)


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY + "\n")


if __name__ == "__main__":
    main()
