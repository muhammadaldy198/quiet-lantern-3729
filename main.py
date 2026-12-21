# SPDX-License-Identifier: MIT
import os

# One spoken line, written exactly as judged.
TEXT = (
    "I saw Daddy fall asleep on page four, Mama. He snored on the "
    "dinosaur, so we have to read it again for him."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
