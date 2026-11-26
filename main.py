"""One Word From Your Ex.

One word, 9 characters — the coldest thing an ex can say:

    Temporary

Not "you were bad". You were never permanent. A temp, not a person
who lasted. The whole relationship, reframed as something with an
expiry date — the coldest verdict fits in a single word.

Writes the exact word to $MAKEFUN_OUTPUT_DIR/entry.txt (default
/output/entry.txt). No network, no randomness — two runs produce
byte-identical output.
"""

import os

ENTRY = "Temporary"


def main() -> None:
    # The sealed gate requires 1 to 24 characters of UTF-8 text, one word.
    assert 1 <= len(ENTRY) <= 24, "entry must be 1-24 characters"
    assert "\n" not in ENTRY, "entry must be a single line"
    output_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(output_dir, exist_ok=True)
    with open(os.path.join(output_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
