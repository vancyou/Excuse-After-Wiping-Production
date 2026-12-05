"""Write exactly one line to /output/entry.txt.

The line is the excuse a developer blurts out after deleting the
production database: "It was just a test database. In production.
Named 'prod'. With all our users in it."
"""
import os


LINE = "It was just a test database. In production. Named 'prod'. With all our users in it."


def main():
    assert LINE and "\n" not in LINE and 1 <= len(LINE) <= 140
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
