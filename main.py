from pathlib import Path

GOLD_VS_BITCOIN = (
    "By December 2027 gold will beat Bitcoin to a new all-time high, "
    "because central banks buy gold when they are scared and buy Bitcoin never"
)
AI_TRADING_VOLUME = "while AI agents will run 10% of all trading volume."


def build_entry() -> str:
    return ", ".join((GOLD_VS_BITCOIN, AI_TRADING_VOLUME))


def main() -> None:
    output_path = Path("/output/entry.txt")
    output_path.parent.mkdir(parents=True, exist_ok=True)
    output_path.write_bytes(build_entry().encode("utf-8"))


if __name__ == "__main__":
    main()
