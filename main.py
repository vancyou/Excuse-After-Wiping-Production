"""Write exactly one line to /output/entry.txt, with no trailing newline.

The line is the excuse a developer blurts out after deleting the
production database: "It was just a test database. In production.
Named 'prod'. With all our users in it."
"""
import os


LINE = "It was just a test database. In production. Named 'prod'. With all our users in it."
OUTPUT_PATH = "/output/entry.txt"


def main():
    assert LINE and "\n" not in LINE and 1 <= len(LINE) <= 140
    os.makedirs(os.path.dirname(OUTPUT_PATH), exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
