"""Cat 3 A.M. text one-liner — make.fun bounty entry.

Writes the cat's text to /output/entry.txt and prints it.
"""

import os

LINE = "human. bowl is 94% full. this is an emergency. also i sat on your face so you'd wake up and fix it."


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
