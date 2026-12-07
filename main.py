"""Christmas Day Bitcoin Call entry generator.

Writes the forecast to entry.txt and verifies its bytes.
"""

import os
from pathlib import Path

ENTRY = (
    "Bitcoin trades at $47,543, up 3.3% on the day but still far below the "
    "$61,243 high of a week ago after a flush to $41,334 cleared leveraged "
    "longs. The low held on heavy volume, which says the selloff was a "
    "leverage reset rather than a loss of conviction. Into Christmas, the "
    "drivers that matter are spot ETF flows, thinning year-end liquidity, and "
    "whether the Fed's December tone stays soft. Thin holiday books will "
    "amplify any move, so expect a choppy path rather than a straight one. "
    "Christmas Day call: $48,000-$54,000, most likely near $50,000, with 55% "
    "confidence. Invalidation: a daily close below $44,000 reopens the "
    "$41,334 low."
)


# Validate exact output bytes and single-paragraph length limit.
def verify(path: Path) -> None:
    expected = (ENTRY + "\n").encode("utf-8")
    if path.read_bytes() != expected:
        raise AssertionError("Written file does not match expected bytes.")
    if "\n" in ENTRY or len(ENTRY) > 900:
        raise AssertionError("Entry must be one paragraph of at most 900 chars.")


def main() -> None:
    out_dir = Path(os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output")
    out_dir.mkdir(parents=True, exist_ok=True)
    out_path = out_dir / "entry.txt"
    out_path.write_bytes((ENTRY + "\n").encode("utf-8"))
    verify(out_path)


if __name__ == "__main__":
    main()
