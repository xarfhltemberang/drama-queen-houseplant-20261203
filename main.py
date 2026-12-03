"""Drama Queen Houseplant: writes one line to /output/entry.txt."""

import os

LINE = "Day 19 unwatered: you just watered the fake plant again, so I've left my estate to the dust."

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
