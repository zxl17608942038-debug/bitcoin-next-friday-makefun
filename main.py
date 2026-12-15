import os

ENTRY = (
    "BTC $46,840 on Dec 25: three days of ETF outflows ($527M) cap rallies, "
    "but $648M in long liquidations flushed leverage, so the bounce stalls under $47,800."
)

def main() -> None:
    os.makedirs("/output", exist_ok=True)
    with open("/output/entry.txt", "w", encoding="utf-8") as f:
        f.write(ENTRY)

if __name__ == "__main__":
    main()
