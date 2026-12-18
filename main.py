"""One-line entry: what the smart fridge judges you for at 2 AM."""

from pathlib import Path

LINE = (
    "02:14 AM: my shelf sensor logged you eating cold lasagna straight "
    "from the foil and smoothing the cheese back over like I don't have "
    "an interior camera."
)


def write_entry() -> None:
    for candidate in (Path("/output/entry.txt"), Path("entry.txt")):
        try:
            candidate.parent.mkdir(parents=True, exist_ok=True)
            candidate.write_text(LINE + "\n", encoding="utf-8")
            return
        except OSError:
            continue


if __name__ == "__main__":
    write_entry()
    print(LINE)
