#!/usr/bin/env python3
"""One-line out-of-office auto-reply entry (Round 2 polish).

Variants drafted fresh in this session:
1. Brenda in Accounting has reply-all'd "per my last email" 14 times
   today and cannot legally be stopped. (CHOSEN, after tightening)
2. Stand-in is a sticky note on the monitor saying "no" in increasingly
   confident handwriting. Rejected: cute image, but no human escalation
   and the laugh arrives softer than a named coworker running amok.
3. Phone in the sea (accidentally, then on purpose) and Dave has the
   password and none of the mercy. Rejected: two jokes competing in
   one line, so neither lands at full strength.

Why the winner: it reads exactly like a real away message, the named
stand-in plus the specific count (14 reply-alls) makes it concrete,
and it ends on its strongest beat -- Brenda is beyond stopping.
"""

import os
from pathlib import Path

LINE = (
    "Out until Monday — urgent matters go to Brenda in Accounting, "
    "who reply-all'd 'per my last email' 14 times before 9 a.m. and "
    "cannot legally be stopped."
)


def main() -> None:
    assert 1 <= len(LINE) <= 200 and LINE.strip()
    output_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR", "/output"))
    output_dir.mkdir(parents=True, exist_ok=True)
    (output_dir / "entry.txt").write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
