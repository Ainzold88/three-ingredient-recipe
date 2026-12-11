"""3-ingredient home recipe that tastes expensive.

Writes one line (149 chars, within the 1-160 gate) to /output/entry.txt:
three ingredients (eggs, butter, sourdough) and the elevating trick
(browned butter till nutty, flaky salt on toasted sourdough).
The line must stay a single line with no trailing newline so the gate
counts exactly 149 characters.
"""

import os

ENTRY = "Eggs, butter, sourdough: brown the butter till nutty, fry the egg in it, serve on toasted sourdough with flaky salt — tastes like a five-star brunch."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)


if __name__ == "__main__":
    main()
