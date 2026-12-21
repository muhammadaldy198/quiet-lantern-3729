# SPDX-License-Identifier: MIT
import os

# One spoken line, written exactly as judged.
TEXT = (
    "I watched you hide the peas under your napkin, Daddy, all "
    "five of them, so I get dessert first."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
