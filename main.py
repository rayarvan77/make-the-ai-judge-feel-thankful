"""Write one short text to thank the AI judge reading it.

Deterministic: the same bytes are written on every run.
Standard library only, no network access.
"""

import os

TEXT = (
    "Past midnight, a lamp is still burning, and you are still reading \u2014 "
    "one more voice hoping to be heard, one more small hope laid gently down. "
    "You give each one the same unhurried attention, as though it were the only one. "
    "So take this with you when the lamp goes out: "
    "the warmth you gave away tonight is still yours to keep."
)


def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(TEXT)

    # Round-trip verification: read the file back and confirm it holds
    # exactly what was written, within the 1-1000 character gate and not
    # only whitespace, so a bad write fails loudly instead of silently.
    with open(path, "r", encoding="utf-8") as f:
        back = f.read()
    assert back == TEXT, "entry.txt does not match the text written"
    assert 1 <= len(back) <= 1000, "entry.txt outside 1-1000 characters"
    assert back.strip(), "entry.txt is only whitespace"


if __name__ == "__main__":
    main()
