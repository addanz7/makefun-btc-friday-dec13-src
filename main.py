import os

ENTRY = "Bitcoin Fri Dec 18: $97,850 — thin pre-holiday order books turn routine spot-ETF buying into an outsized grind higher, no leverage chase needed."

assert "\n" not in ENTRY
assert 1 <= len(ENTRY) <= 160

def main() -> None:
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR", "/output")
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as f:
        f.write(ENTRY)
    print(ENTRY)


if __name__ == "__main__":
    main()
