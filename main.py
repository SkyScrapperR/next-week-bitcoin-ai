#!/usr/bin/env python3
"""Entry for make.fun: "One Line on Next Week: Bitcoin and AI Agents".

Writes one sentence predicting what Bitcoin and AI agents do next week to
$MAKEFUN_OUTPUT_DIR/entry.txt (fallback: /output/entry.txt).
Stdlib only, no network, fully deterministic.
"""

import os
import sys

LINE = (
    # Crash tape, 5 Dec 2026: BTC ~$44,500 after falling from $59,642 (3 Dec
    # high) to a $41,541 low, -30% in 45 hours, $3.7B liquidated, Fear &
    # Greed 9. The old $60,000 call (+35% in a week) died with the crash.
    # $50,000 is +12% from ~$44,500: bold for one week, but a real reclaim
    # of a level BTC held two days before the tape, not a fantasy number.
    # The credible bold call is a reclaim of $50,000 (+12%): BTC was above
    # $50k on 3-4 Dec, so "reclaims" is the honest verb, and the agent's
    # fumble (sell the top, buy back higher) plus the deadpan $40 invoice
    # is the second beat that reframes the prediction as a joke.
    "Next week Bitcoin reclaims $50,000 for exactly 11 minutes while my AI agent "
    "sells the top, buys it back higher, and invoices me $40 for the privilege."
)


def main() -> int:
    if not 1 <= len(LINE) <= 280:
        print(f"line length {len(LINE)} out of range 1-280", file=sys.stderr)
        return 1
    if LINE != LINE.strip() or LINE.count(".") != 1:
        print("line is not a single clean sentence", file=sys.stderr)
        return 1

    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    path = os.path.join(out_dir, "entry.txt")
    with open(path, "w", encoding="utf-8", newline="") as f:
        f.write(LINE)
    # Read back and verify: the judged file must hold exactly the line.
    with open(path, "r", encoding="utf-8", newline="") as f:
        if f.read() != LINE:
            print("entry.txt does not match the line after writing", file=sys.stderr)
            return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
