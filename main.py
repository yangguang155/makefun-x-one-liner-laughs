"""One-Liner Laughs: A Beginner's Joke Bounty.

Adulting is just Googling how long leftovers last while already eating them.
"""

import os

ENTRY = "Adulting is just Googling how long leftovers last while already eating them."


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="") as fh:
        fh.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
