"""One-line entry for make.fun: The Excuse You Blurt Out After Wiping Production."""

import os

LINE = "I swear the migration said staging \u2014 so why is the prod replica crying?"

os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
