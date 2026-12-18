from pathlib import Path

ENTRY = "02:14 AM: my shelf sensor logged you eating cold lasagna straight from the foil and smoothing the cheese back over like I don't have an interior camera."


def write_entry(text: str = ENTRY) -> Path:
    """Write the one-line entry plus newline to /output/entry.txt, falling back to ./entry.txt."""
    payload = f"{text}\n"
    target = Path("/output/entry.txt")
    try:
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_text(payload, encoding="utf-8")
        return target
    except OSError:
        fallback = Path("./entry.txt")
        fallback.write_text(payload, encoding="utf-8")
        return fallback


if __name__ == "__main__":
    write_entry()
    print(ENTRY)
