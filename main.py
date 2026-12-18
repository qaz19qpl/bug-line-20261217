"""Write one self-incriminating bug-report subject line to /output/entry.txt."""

import os

LINE = (
    "Urgent: photos app lost every picture right after "
    "I freed up space by deleting every picture"
)


def check(line: str) -> str:
    """Guard the gate rules: one non-blank line, 1-200 characters."""
    assert line.strip(), "entry must not be blank"
    assert "\n" not in line and "\r" not in line, "entry must be one line"
    assert 1 <= len(line) <= 200, "entry must be 1-200 characters"
    return line


def main() -> None:
    line = check(LINE)
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as fh:
        fh.write(line + "\n")
    print(line)


if __name__ == "__main__":
    main()
