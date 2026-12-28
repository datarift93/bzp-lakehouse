"""Sprawdza, czy każda podpisana umowa ma pole z wartością (8.2)."""

import json
from pathlib import Path

RESULTS_DIR = Path("tests/fixtures/bzp/TenderResultNotice")
PRICE_TEXT = "Cena lub koszt oferty wykonawcy"
CONTRACT_TEXT = "Wartość umowy/umowy ramowej"


def main() -> None:
    for file in sorted(RESULTS_DIR.glob("*.json")):
        notice = json.loads(file.read_text(encoding="utf-8"))
        results = notice["procedureResult"].split(";")
        html = " ".join(notice["htmlBody"].split())
        prices = html.count(PRICE_TEXT)
        contracts = html.count(CONTRACT_TEXT)
        signed = results.count("zawarcieUmowy")

        
        if signed == contracts:
            status = "OK"
        else:
            status = "BŁĄD"

        print(
            f"{status} - {file.name} - umowy: {signed}, "
            f"wartości 8.2: {contracts}, ceny 6.4: {prices}"
        )


if __name__ == "__main__":
    main()