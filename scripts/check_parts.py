"""Sprawdza, czy liczba wyników zgadza się z liczbą wykonawców."""

import json
from pathlib import Path

RESULTS_DIR = Path("tests/fixtures/bzp/TenderResultNotice")


def main() -> None:
    for file in sorted(RESULTS_DIR.glob("*.json")):
        notice = json.loads(file.read_text(encoding="utf-8"))
        results = notice["procedureResult"].split(";")
        contractors = notice["contractors"]

        if len(results) == len(contractors):
            status = "OK"
        else:
            status = "BŁĄD"

        print(f"{status} {file.name}: {len(results)} / {len(contractors)}")


if __name__ == "__main__":
    main()