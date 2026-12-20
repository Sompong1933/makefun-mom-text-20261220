#!/usr/bin/env python3
"""Write Mom's first text to /output/entry.txt (make.fun one-liner).

The joke is a double fumble: she is still shouting in all caps
because nobody showed her the shift key, and the secret she meant
for one kid landed in the whole family group chat. The birthday
cake hidden in the washing machine is the specific, slightly
alarming detail that makes it sound like a real mom improvising
storage, not a generic joke with a mom pasted in.
"""
import os
import pathlib

SECRET = "DON'T TELL MARCUS, I HID HIS BIRTHDAY CAKE IN THE WASHING MACHINE."
PANIC = "WHY IS THE WHOLE FAMILY ANSWERING??"
SIGN_OFF = "Love, Mom"


def build_entry() -> str:
    # One message, three beats: the leaked secret, the moment she
    # realises the whole family can see it, and the formal sign-off
    # of a woman who still treats a text like a letter.
    line = f"{SECRET} {PANIC} {SIGN_OFF}"
    assert "\n" not in line
    assert line.strip() == line and line.strip()
    assert 1 <= len(line) <= 120, len(line)
    return line


def main() -> None:
    entry = build_entry()
    out_dir = pathlib.Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    # The gate reads UTF-8 text of 1 to 120 characters from
    # /output/entry.txt; no trailing newline, so the file is
    # exactly the one text message and nothing else.
    (out_dir / "entry.txt").write_text(entry, encoding="utf-8")
    print(entry)
    print(f"({len(entry)} characters)")


if __name__ == "__main__":
    main()
