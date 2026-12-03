"""Bitcoin Prediction Price Tomorrow — a specific BTC close for 2026-12-05."""

from pathlib import Path
import os
import sys

FORECAST = "$53,400. After the 12% quantum-panic flush to $50,855, dip buyers defend $50,800 and the bounce grinds toward $54,000 — but with no fresh catalyst it stalls below $55,000. Risk: losing $50,800 opens $48,000."
LIMIT = 280


def main():
    forecast = FORECAST.strip()
    if not forecast or len(forecast) > LIMIT or "\n" in forecast or not forecast.startswith("$"):
        sys.exit("forecast must be one line starting with $ and fit 1-%d chars" % LIMIT)
    target = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")) / "entry.txt"
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(forecast, encoding="utf-8")


if __name__ == "__main__":
    main()
