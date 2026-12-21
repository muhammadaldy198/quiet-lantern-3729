# SPDX-License-Identifier: MIT
import os

# One spoken line, written exactly as judged.
TEXT = (
    "Grandma said two stories on the phone, Mama. Tell her no if "
    "you want. She knows where you live."
)


def main():
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(TEXT + "\n")


if __name__ == "__main__":
    main()
