import os

ENTRY = (
    "BTC closes higher Friday at $52,450 on Coinbase as Thursday's "
    "soft -0.1% CPI print at 13:30 UTC forces shorts to cover "
    "through $51,100; wrong below $49,123."
)


def main() -> None:
    text = ENTRY.strip()
    if not (1 <= len(text) <= 160) or not text.strip():
        raise SystemExit("entry fails the 1-160 character gate")
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8", newline="") as fh:
        fh.write(text)


if __name__ == "__main__":
    main()
