from pathlib import Path

LINE = "I can't come in: I ate the gas-station oysters Dan bet me $20 I wouldn't, so Dan's running my 9 a.m. meeting and I'm paying his rent if I survive."

def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(LINE + "\n", encoding="utf-8")

if __name__ == "__main__":
    main()
