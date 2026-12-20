# SPDX-License-Identifier: MIT
import os

# One spoken line, written exactly as judged.
TEXT = (
    "That's two yawns, Mama. You go to bed now, I stay up, and I "
    "read you one story. Lights out."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
