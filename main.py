"""A house cat formally resigns from living with its human — cold memo
register, late dinners and dirty litter cited as grounds — but keeps the
couch and the 6 a.m. yowling shift on as a consultant.

Entry for the make.fun bounty "The Cat's One-Line Resignation Letter"
(23 words, 129 characters; gate 1-200 characters, max 25 words).
Writes the entry text to entry.txt in $MAKEFUN_OUTPUT_DIR, else /output.
"""

import os
from pathlib import Path

ENTRY = (
    "I resign effective immediately over late dinners and dirty litter, "
    "but will stay on your couch yowling at 6 a.m. as a consultant."
)


def main() -> None:
    words = ENTRY.split()
    assert 1 <= len(ENTRY) <= 200, "entry length outside gate"
    assert len(words) <= 25, "entry over 25 words"
    assert "\n" not in ENTRY, "entry must stay one line"
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    target = output_dir / "entry.txt"
    target.write_text(ENTRY + "\n", encoding="utf-8")
    os.chmod(target, 0o644)


if __name__ == "__main__":
    main()
