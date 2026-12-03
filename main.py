from pathlib import Path

ENTRY = "Sorry I'm late, my GPS sent me through a drive-through wedding chapel and the officiant wouldn't lift the gate until I'd signed as witness for two strangers in a convertible."


def main() -> None:
    out = Path("/output/entry.txt")
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
