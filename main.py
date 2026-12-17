"""Cron Job Confessions: one 140-character excuse, written to /output/entry.txt."""

import os

LINE = (
    "I thought '* * * * *' was a five-star review of my monthly plan, "
    "so I kept performing it every minute for an audience of 43,200 logs."
)


def main() -> None:
    # Gate: UTF-8 text of 1 to 140 characters, not only white space.
    assert 1 <= len(LINE) <= 140 and LINE.strip()
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
