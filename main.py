"""Write a single emoji for your wallet today to /output/entry.txt."""

import os

NOTE = "💸"


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8", newline="\n") as f:
        f.write(NOTE + "\n")


if __name__ == "__main__":
    main()