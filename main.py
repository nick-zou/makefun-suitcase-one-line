from pathlib import Path

ENTRY = "I left home carrying your plans and came back carrying every place that changed them."
OUTPUT_DIR = Path("/output")


def main() -> None:
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)
    (OUTPUT_DIR / "entry.txt").write_text(ENTRY + "\n", encoding="utf-8")
    print(ENTRY)


if __name__ == "__main__":
    main()
