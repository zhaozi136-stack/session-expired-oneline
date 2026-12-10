"""Your Session Has Expired: The One-Line Version That Hurts.

Writes exactly one line (<=199 chars) to /output/entry.txt:
the expired-session notice, rewritten as funny and as painful
as possible. The joke is the session as a partner who walks out:
it leaves, takes the unsaved work, and moves on.
"""

import os

LINE = (
    "Your session has expired, please log in again. "
    "It left without saying goodbye, took your unsaved work "
    "with it, and is already logged in somewhere else "
    "\u2014 with someone who actually saves."
)


def main() -> None:
    assert 1 <= len(LINE) <= 199, len(LINE)
    assert LINE.strip() and "\n" not in LINE
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(LINE)


if __name__ == "__main__":
    main()
