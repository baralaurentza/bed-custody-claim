import os

# One line: the bed has lawyers now, and the blanket is one of them.
LINE = "My bed filed a custody claim at 6 a.m., and the blanket is representing me pro bono."

# Revision: blanket counsel retained.
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
