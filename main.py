"""Write one self-incriminating bug-report subject line to /output/entry.txt."""

import os

LINE = (
    "App deleted all 4,000 of my photos after I selected every one, "
    "hit Delete, and confirmed 'Yes, delete them'"
)


def main() -> None:
    try:
        os.makedirs("/output", exist_ok=True)
        path = "/output/entry.txt"
        with open(path, "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    except OSError:
        os.makedirs("output", exist_ok=True)
        with open("output/entry.txt", "w", encoding="utf-8") as f:
            f.write(LINE + "\n")
    print(LINE)


if __name__ == "__main__":
    main()
