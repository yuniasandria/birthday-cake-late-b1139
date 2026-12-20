import os
from pathlib import Path

LINE = (
    "I remembered at 11:58 p.m., spent the last two minutes choosing a "
    "card font, so technically I celebrated you in Times New Roman."
)

assert 1 <= len(LINE) <= 200 and "\n" not in LINE


def output_path() -> Path:
    raw = os.environ.get("ENTRY_OUT", "/output/entry.txt")
    path = Path(raw)
    if path.suffix == ".txt":
        return path
    return path / "entry.txt"


def main() -> None:
    target = output_path()
    target.parent.mkdir(parents=True, exist_ok=True)
    target.write_text(LINE + "\n", encoding="utf-8")


if __name__ == "__main__":
    main()
