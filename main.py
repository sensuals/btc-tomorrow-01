import os

ENTRY = (
    "BTC closes higher 11 Dec at $52,180 on Coinbase as Thursday's "
    "-0.1% CPI at 13:30 UTC, down from +0.4%, forces shorts through "
    "$51,570; wrong below $49,123."
)


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 160) or not text.strip():
        raise SystemExit("entry fails the 1-160 character gate")
    if not text.endswith(".") or text.count(". ") > 1:
        raise SystemExit("entry must be a single sentence")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
