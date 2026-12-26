"""Sprawdza, jakie pola ma każdy typ ogłoszenia i jak często są wypełnione."""

import json
from collections import Counter
from pathlib import Path

SAMPLES_DIR = Path("tests/fixtures/bzp")
EMPTY_VALUES = [None, "", [], {}]


def count_filled(files: list[Path]) -> Counter:
    """Liczy, w ilu plikach każde pole jest wypełnione."""
    counts = Counter()
    for file in files:
        notice = json.loads(file.read_text(encoding="utf-8"))
        for field, value in notice.items():
            if value in EMPTY_VALUES:
                counts[field] += 0
            else:
                counts[field] += 1
    return counts


def main() -> None:
    for folder in sorted(SAMPLES_DIR.iterdir()):
        if not folder.is_dir():
            continue
        files = list(folder.glob("*.json"))
        counts = count_filled(files)
        print(f"\n{folder.name} ({len(files)} plików)")
        for field, filled in counts.items():
            print(f"  {field:<30} {filled}/{len(files)}")


if __name__ == "__main__":
    main()