"""The Dinner Table Argument: one line from the middle of the row."""

import os

ENTRY = "I am not saying the mashed potatoes started it, but they were the only ones at this table with no alibi and far too much butter."

assert ENTRY.strip() and len(ENTRY) <= 180

def main():
    out = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out, exist_ok=True)
    with open(os.path.join(out, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
