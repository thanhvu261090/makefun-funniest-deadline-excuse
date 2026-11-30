"""Write the funniest deadline excuse to /output/entry.txt.

One line, at most 120 characters, spoken-sounding, concrete human detail.
"""

import os

ENTRY = "My dog didn't eat my homework \u2014 he ate my charger, my Wi-Fi password, and my last shred of motivation."

MAX_CHARS = 120

# The entry is a single spoken-sounding excuse with a concrete detail
# (the dog, the charger, the Wi-Fi password) — no self-test code here.


def main():
    line = ENTRY
    if not line or len(line) > MAX_CHARS:
        raise ValueError("entry must be 1-120 characters")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if line != line.strip():
        raise ValueError("entry must not have leading/trailing padding")
    if any(ord(ch) < 32 for ch in line):
        raise ValueError("entry must not contain control characters")
    line.encode("utf-8")
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(line)


if __name__ == "__main__":
    main()
