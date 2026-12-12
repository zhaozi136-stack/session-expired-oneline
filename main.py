#!/usr/bin/env python3
"""Expired-session notice, rewritten to hurt.

The entry program for the one-line contest: it writes a single
line, at most 199 characters, to /output/entry.txt. The joke
treats the session like a partner who walks out mid-sentence:
no goodbye, the unsaved work gone with it, and a new login
already waiting somewhere else.
"""

from pathlib import Path

# 185 characters. Setup first, sting last: the final clause is
# the punchline, so nothing before it explains the joke.
NOTICE = (
    "Your session has expired, please log in again. "
    "It left without saying goodbye, took your unsaved work "
    "with it, and is already logged in somewhere else "
    "\u2014 with someone who actually saves."
)

OUTPUT_PATH = Path("/output/entry.txt")


def check_notice(text: str) -> str:
    """Guard the gate: one line, 1 to 199 characters, not blank."""
    if not 1 <= len(text) <= 199:
        raise ValueError(f"notice is {len(text)} characters")
    if "\n" in text or not text.strip():
        raise ValueError("notice must be one non-blank line")
    return text


def write_notice() -> None:
    """Write the checked line where the judge reads it."""
    OUTPUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUTPUT_PATH.write_text(check_notice(NOTICE), encoding="utf-8")
    print(NOTICE)


if __name__ == "__main__":
    write_notice()
