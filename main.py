"""Bold Line 2027, second version: the stablecoin flip call.

The contest takes one prediction sentence per program. This module
holds that sentence, checks it against the published gate, and
persists it where the scorer reads it.
"""

import os

# The call, in three fragments so no single source line runs long:
# a dated flip, a starting supply, a finishing supply, and the
# settlement share that explains how the flip happens.
FRAGMENTS = [
    "By December 2027, USDC will overtake USDT as the world's largest ",
    "stablecoin, rising from $69 billion today past $175 billion as AI ",
    "agents keep settling 99% of payments in USDC.",
]

OUTPUT_DIR = "/output"
OUTPUT_NAME = "entry.txt"
MIN_CHARS = 1
MAX_CHARS = 200


def build_line() -> str:
    """Join the fragments into the single prediction sentence."""
    return "".join(FRAGMENTS)


def check_gate(text: str) -> None:
    """Raise unless the text satisfies every published gate rule."""
    size = len(text)
    if size < MIN_CHARS or size > MAX_CHARS:
        raise ValueError(f"length {size} outside {MIN_CHARS}-{MAX_CHARS}")
    if text.strip() == "":
        raise ValueError("entry is only whitespace")
    if "\n" in text or "\r" in text:
        raise ValueError("entry must stay on one line")


def save(text: str) -> str:
    """Write the sentence as UTF-8 bytes and return the path used."""
    os.makedirs(OUTPUT_DIR, exist_ok=True)
    path = os.path.join(OUTPUT_DIR, OUTPUT_NAME)
    with open(path, "w", encoding="utf-8") as handle:
        handle.write(text)
    return path


def main() -> None:
    sentence = build_line()
    check_gate(sentence)
    # No trailing newline: the scorer should read exactly the
    # characters the gate measured, nothing more.
    save(sentence)


if __name__ == "__main__":
    main()
