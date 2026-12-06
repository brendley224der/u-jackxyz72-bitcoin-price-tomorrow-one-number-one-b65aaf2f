#!/usr/bin/env python3
"""Bitcoin Price Tomorrow: One Number, One Reason.

Writes a single exact Bitcoin price call for the Binance BTC/USDT daily
close at 00:00 UTC on 7 December 2026, plus one sentence of reasoning,
to /output/entry.txt. Pure standard library, deterministic output.
"""

import os

# Revised call (second thought): the first draft assumed a full retest of
# the $45,000 breakdown level, but sellers already rejected that area once
# today (Dec 6 high $45,923 faded back to ~$43,200), and Sunday's thin
# liquidity plus extreme fear (F&G 8) after a -27% week argues against a
# strong bounce. The close more plausibly settles mid-range between the
# $40,833 flush low and the $45,000 cap.
ENTRY_TEXT = (
    "$44,250. "
    "After the $40,833 flush, dip-buyers step in at the low while the "
    "$45,000 breakdown level caps the bounce, so the close settles "
    "mid-range as weekend spot buying fades into Sunday's thin liquidity."
)


def main() -> None:
    output_path = os.path.join(os.environ.get("OUTPUT_DIR", "/output"), "entry.txt")
    os.makedirs(os.path.dirname(output_path), exist_ok=True)
    with open(output_path, "w", encoding="utf-8") as f:
        f.write(ENTRY_TEXT)
    print(f"Wrote {len(ENTRY_TEXT)} chars to {output_path}")


if __name__ == "__main__":
    main()
