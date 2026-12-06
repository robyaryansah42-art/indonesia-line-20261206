"""Indonesia in One Line — make.fun entry.

Writes a single promotional line about Indonesia (at most 280
characters) to /output/entry.txt, as the program/v1 harness requires.

The line is fixed and deterministic: no network, no randomness, no
model calls. It paints one concrete morning-to-sunset arc — gamelan
over rice terraces, clove smoke in the air, street-cart nasi goreng,
sunset at Uluwatu — so a reader who has never been to Indonesia can
see, taste, hear and smell the place, and feel the flight is worth
booking now.
"""

import os

LINE = (
    "Wake up in Bali to gamelan drifting over rice terraces and clove smoke "
    "in the morning air, eat nasi goreng from a street cart for a dollar, "
    "then watch the sun sink into the sea at Uluwatu \u2014 Indonesia doesn't "
    "ask you to visit, it dares you to stay."
)

MAX_CHARS = 280


def main() -> None:
    text = LINE.strip()
    if not text:
        raise SystemExit("entry line is empty")
    if len(text) > MAX_CHARS:
        raise SystemExit(
            f"entry line is {len(text)} characters, over the {MAX_CHARS} limit"
        )
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as f:
        f.write(text)
    print(f"Wrote {len(text)} characters to {path}")
    print(text)


if __name__ == "__main__":
    main()
