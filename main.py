import os

# The Bed Excuse, one line.
#
# Tournament notes, from the comedy-writer and one-liner skills:
# - Premise first: staying in bed is not laziness, it is a
#   legal dispute, and the bed has already filed papers.
# - Specificity beats generic sleepy jokes, so the claim
#   arrives at 6 a.m. sharp, like a court summons.
# - The turn gives the blanket a job: it represents you,
#   which makes the whole bed a tiny law firm.
# - Punch words last: pro bono. The blanket works for free,
#   which is exactly the loyalty a blanket would show.
# - Economy check: claim, counsel, verdict implied, and
#   nothing explained after the punchline lands.
# - Voice: deadpan, as if custody of a sleeper is routine.

LINE = (
    "My bed filed a custody claim at 6 a.m., "
    "and the blanket is representing me pro bono."
)


# Revision: blanket counsel retained, pillow as witness.
def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


main()
