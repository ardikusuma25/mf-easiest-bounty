# The Easiest Bounty in the World: exactly one word.
#
# The word is "apricity" - the warmth of the sun in winter. Research
# first (the beautiful-words lists agree on the charged candidates:
# sonder, petrichor, apricity), then the pick: sonder and petrichor
# headline every list, so thousands of entrants will send them, and
# identical entries share one rate and place by receipt order.
# Apricity carries the same charge - a whole felt moment in one
# breath - while staying the fresher, less obvious choice.
import os

ENTRY = "apricity"

LIMIT = 280


def main():
    text = ENTRY.strip()
    parts = text.split()
    if len(parts) > 1:
        text = parts[0]
    if len(text) > LIMIT:
        text = text[:LIMIT].rstrip()
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
