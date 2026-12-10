"""BTC Tomorrow: one exact BTC/USD close call for Friday 11 Dec 2026.

The call came out of a same-day build: live tape research (spot, the
Thursday 13:30 UTC November CPI print, Deribit's Friday expiry, ETF
flows), a rival corpus fetched from the contest feed, and two-judge
duels in both orders against the strongest rival texts. The winning
line keeps the proven price-call template: direction first, exact
level, venue, catalyst with its scheduled time and prior print, the
actor forced to trade, and the level that proves the call wrong.
"""

import os

# The entry text: one English sentence, at most 160 characters.
# - Direction and level: closes higher at $52,180.
# - Date and venue: 11 Dec on Coinbase.
# - Catalyst: Thursday's -0.1% November CPI at 13:30 UTC, down from
#   the +0.4% prior print, a soft print after the Fed's 25bp hike.
# - Actor: shorts forced through the $51,570 realized price.
# - Invalidation: wrong below $49,123, the post-Fed low shelf.
ENTRY = (
    "BTC closes higher 11 Dec at $52,180 on Coinbase as Thursday's "
    "-0.1% CPI at 13:30 UTC, down from +0.4%, forces shorts through "
    "$51,570; wrong below $49,123."
)

MAX_CHARS = 160
OUTPUT_NAME = "entry.txt"


def validate(text: str) -> str:
    """Return the entry text, or raise if it breaks the contest gate."""
    cleaned = text.strip()
    if not cleaned:
        raise SystemExit("entry must not be only white space")
    if len(cleaned) > MAX_CHARS:
        raise SystemExit("entry fails the 1-160 character gate")
    if not cleaned.endswith("."):
        raise SystemExit("entry must end with a full stop")
    if cleaned.count(". ") > 1:
        raise SystemExit("entry must be a single sentence")
    return cleaned


def output_path() -> str:
    """Where the harness expects the entry text to be written."""
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    return os.path.join(out_dir, OUTPUT_NAME)


def main() -> None:
    text = validate(ENTRY)
    with open(output_path(), "w", encoding="utf-8", newline="") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
