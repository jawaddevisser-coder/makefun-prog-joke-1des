"""The One-Liner Room: Funniest Programmer Joke — make.fun entry.

Writes one single-line programmer joke (140 characters max) to
/output/entry.txt (the program/v1 artifact). Deterministic, stdlib only,
no network.
"""

import os

LINE = "Our deploy pipeline has five approval gates, and the bug that broke prod passed all five unanimously."

OUTPUT_PATH = os.environ.get("ENTRY_OUTPUT_PATH", "/output/entry.txt")

# The sealed gate for this bounty: /output/entry.txt must be UTF-8 text of
# 1 to 140 characters, not only white space, and the brief wants one joke in
# one line. Fail loudly here rather than shipping a line the gate refuses.
MIN_CHARS = 1
MAX_CHARS = 140


def validate(line: str) -> None:
    if not line.strip():
        raise ValueError("entry line must not be blank")
    if "\n" in line or "\r" in line:
        raise ValueError("entry must be a single line")
    if not MIN_CHARS <= len(line) <= MAX_CHARS:
        raise ValueError(f"entry is {len(line)} chars, gate allows {MIN_CHARS}-{MAX_CHARS}")


def main() -> None:
    validate(LINE)
    out_dir = os.path.dirname(OUTPUT_PATH)
    if out_dir:
        os.makedirs(out_dir, exist_ok=True)
    with open(OUTPUT_PATH, "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} chars to {OUTPUT_PATH}")


if __name__ == "__main__":
    main()
