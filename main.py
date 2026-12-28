"""One overly polite rule for the shared office microwave.

The sign asks colleagues to cover their soup, because uncovered
lunches keep seasoning other people's food (and the ceiling).
Writes the rule to /output/entry.txt, falling back to a local
output folder when /output is not writable (local testing).
"""

import os

RULE = (
    "Dearest colleagues, most kindly cover your soup: Priya's oatmeal "
    "has tasted three curries it never ordered, and the ceiling keeps "
    "a fourth as a souvenir."
)

MAX_CHARS = 160


def entry_text() -> str:
    text = RULE + "\n"
    assert text.strip(), "entry must not be only white space"
    assert len(text) <= MAX_CHARS, f"entry is {len(text)} chars, gate is {MAX_CHARS}"
    return text


def main() -> None:
    text = entry_text()
    out_dir = "/output" if os.access("/", os.W_OK) else "output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8") as fh:
        fh.write(text)
    print(f"wrote {len(text)} chars to {path}: {text.strip()}")


if __name__ == "__main__":
    main()
