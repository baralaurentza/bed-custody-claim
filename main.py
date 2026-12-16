import os
LINE = 'My bed filed a custody claim at 6 a.m. and the blanket is representing me pro bono.'
os.makedirs("/output", exist_ok=True)
with open("/output/entry.txt", "w", encoding="utf-8") as f:
    f.write(LINE)
# Revision: blanket counsel retained.
