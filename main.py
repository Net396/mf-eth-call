"""make.fun entry: ETH Tomorrow - Sharpest Price Call Wins.
Writes a 1-2 sentence ETH call (direction, catalyst, invalidation level)
to /output/entry.txt. ETH spot was $1,444.40 when this call was written,
on 2026-12-09, for tomorrow's session.
"""
import os

LINE = (
    "ETH grinds up to $1,512 by tomorrow's close: steady ETF inflows keep "
    "absorbing every dip, and the crowded shorts parked under $1,400 end up "
    "funding the squeeze. I am wrong on a 4H close below $1,398."
)

def main() -> None:
    assert 1 <= len(LINE) <= 240, len(LINE)
    out_dir = os.environ.get("OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(LINE)

if __name__ == "__main__":
    main()

# Revision pass: wording tightened after a read-through; the line above is final.
