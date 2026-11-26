"""Make the AI Judge Laugh — one office one-liner.

Writes a single joke about office life, under 200 characters, to
$MAKEFUN_OUTPUT_DIR/entry.txt (falling back to /output/entry.txt).
Standard library only.

The joke turns the office's most passive-aggressive phrase, "per my
last email", into a last will and testament: the setup is a line every
office worker has typed or received, the twist is the will, and the
kicker ("I meant it the first time") lands the threat the phrase
always carried. True to office life, surprising, tight, original.
"""

import os

JOKE = "I put 'per my last email' in my will, so my family knows I meant it the first time."


def main() -> None:
    text = JOKE.strip()
    assert "\n" not in text, "entry must be a single line"
    assert 1 <= len(text) <= 200, f"entry must be 1-200 chars, got {len(text)}"
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} chars to entry.txt")


if __name__ == "__main__":
    main()
