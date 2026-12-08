"""One Bold Line: Crypto and AI Predictions for 2027 (v2 challenger).

Writes the single bold prediction line to /output/entry.txt.
Gate: UTF-8 text, 1-200 characters, not only whitespace.
"""
import os

LINE = (
    "By December 2027, USDC will overtake USDT as the world's largest "
    "stablecoin, rising from $69 billion today past $175 billion as AI "
    "agents keep settling 99% of payments in USDC."
)


def validate(line: str) -> None:
    """Enforce the contest gate: 1-200 characters, real content."""
    if not 1 <= len(line) <= 200:
        raise ValueError(f"line length {len(line)} outside 1-200")
    if not line.strip():
        raise ValueError("line is only whitespace")
    if "\n" in line:
        raise ValueError("entry must be a single line")


def main() -> None:
    validate(LINE)
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    # Write exactly the line bytes: no trailing newline, so the
    # scorer reads the same 176 characters the gate measured.
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
