#!/usr/bin/env python3
"""Write the one-sentence entry to /output/entry.txt and print it.

Entry for the make.fun bounty "One Sentence: The Lie You Tell Yourself
Every Morning". Standard library only.
"""

import os
import stat
import sys

ENTRY_TEXT = (
    "Just five more minutes, I whisper to the alarm, already knowing "
    "I'll be brushing my teeth while hunting for a clean shirt."
)

OUTPUT_PATH = "/output/entry.txt"
MAX_LENGTH = 240


def validate(text):
    """Raise ValueError unless text is exactly one valid sentence."""
    if not isinstance(text, str):
        raise ValueError("entry must be a string")
    if not 1 <= len(text) <= MAX_LENGTH:
        raise ValueError("entry must be 1-240 characters long")
    if text != text.strip():
        raise ValueError("entry must not have leading/trailing whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must be a single line")
    if "  " in text:
        raise ValueError("entry must not contain double spaces")
    for char in text:
        if ord(char) < 32 or ord(char) == 127:
            raise ValueError("entry must not contain control characters")
    if text.encode("utf-8").decode("utf-8") != text:
        raise ValueError("entry must round-trip through UTF-8")
    if not text.strip():
        raise ValueError("entry must not be only whitespace")
    # Exactly one sentence: a single terminal punctuation mark, at the end,
    # and no sentence-ending punctuation anywhere before it. This also
    # rejects abbreviations and ellipses, which would add extra periods.
    if text[-1] not in ".!?":
        raise ValueError("entry must end with . ! or ?")
    if sum(text.count(mark) for mark in ".!?") != 1:
        raise ValueError("entry must contain exactly one sentence")
    return text


def main():
    text = validate(ENTRY_TEXT)
    directory = os.path.dirname(OUTPUT_PATH)
    os.makedirs(directory, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8", newline="\n") as handle:
        handle.write(text + "\n")
    os.chmod(OUTPUT_PATH, 0o644)
    mode = stat.S_IMODE(os.stat(OUTPUT_PATH).st_mode)
    if mode != 0o644:
        raise RuntimeError(f"unexpected output mode: {oct(mode)}")
    print(text)
    return 0


if __name__ == "__main__":
    sys.exit(main())
