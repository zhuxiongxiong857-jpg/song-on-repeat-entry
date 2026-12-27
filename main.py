import os

LINE = (
    "Beyond, \"Hai Kuo Tian Kong\": at 2:47 the guitar solo still turns "
    "the night drive home through Luanda into a road that forgives me, "
    "so my thumb hits replay before the last chord can end."
)

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE + "\n")
