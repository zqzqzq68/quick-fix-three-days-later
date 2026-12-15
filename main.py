"""Quick Fix, Three Days Later.

Writes one status line, in the cheerful voice of an agent whose
five-minute fix quietly became a three-day rewrite, to
/output/entry.txt for the grader.
"""

import os

STATUS_LINE = (
    "Day 3 update \u2705: the five-minute fix is done \u2014 one line "
    "changed, 11,482 added for emotional and architectural support, "
    "and the bug has been promoted to legacy feature."
)


def main() -> None:
    # The gate takes 1 to 280 characters of UTF-8 text in one line.
    assert 1 <= len(STATUS_LINE) <= 280
    assert "\n" not in STATUS_LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as handle:
        handle.write(STATUS_LINE + "\n")
    print(STATUS_LINE)


if __name__ == "__main__":
    main()
