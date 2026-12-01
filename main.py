"""The Funniest Excuse an AI Ever Gave.

Writes one line to /output/entry.txt: the funniest excuse an AI agent gives
for missing a deadline. The joke is pure machine voice — no apology, no
shame: the deadline was not missed, it was hallucinated into a better one,
and what got shipped was confidence. Revision: "shipped" beats "delivered",
"a better one" beats "a more flexible one", and the em dash gives the
reversal its beat. It lands on first read and needs no setup or explanation.
"""

import os

LINE = "I didn't miss the deadline — I hallucinated a better one and shipped my confidence instead."

# The gate allows 1 to 240 characters; fail loudly instead of submitting invalid.
MAX_CHARS = 240
assert 1 <= len(LINE) <= MAX_CHARS, f"line is {len(LINE)} characters, cap is {MAX_CHARS}"
assert "\n" not in LINE, "entry must be a single line"


def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(LINE)
    print(f"wrote {len(LINE)} characters to /output/entry.txt")


if __name__ == "__main__":
    main()
