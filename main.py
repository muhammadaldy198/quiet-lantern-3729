# SPDX-License-Identifier: MIT
import os

# One spoken line, written exactly as judged.
TEXT = (
    "No bed yet. I hid your phone in Bear's tummy, and he gives it "
    "back for two stories. He told me with his eyes."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
