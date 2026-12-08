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


def main() -> None:
    assert 1 <= len(LINE) <= 200, len(LINE)
    assert LINE.strip()
    out_dir = "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)


if __name__ == "__main__":
    main()
