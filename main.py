"""SOL lowest-price prediction for the next 24 hours.

Writes one line to /output/entry.txt: a single specific lowest SOL price
in USD plus a few words of reasoning. Standard library only.

Price basis (checked live 2026-12-09 ~00:40 WIB via CoinGecko):
  SOL now ~$59.62, 24h low $58.68, 24h high $61.00, 24h change -0.67%.
  The tape is fading off the $61.00 high and pressing toward the $58.68
  low, so the call is a clean break below that low to $57.83.
"""

import os
from pathlib import Path

ENTRY = (
    "$57.83 — SOL breaks its $58.68 24h low as sellers "
    "press the $61.00 rejection lower."
)


def main() -> None:
    out_path = Path(os.environ.get("OUTPUT_PATH", "/output/entry.txt"))
    out_path.parent.mkdir(parents=True, exist_ok=True)
    out_path.write_text(ENTRY + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
