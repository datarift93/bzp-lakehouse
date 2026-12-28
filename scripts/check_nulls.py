"""Sprawdza, czy brak firmy występuje tylko przy unieważnieniu."""

import json
from pathlib import Path

RESULTS_DIR = Path("tests/fixtures/bzp/TenderResultNotice")


def main() -> None:
    for file in sorted(RESULTS_DIR.glob("*.json")):
        notice = json.loads(file.read_text(encoding="utf-8"))
        results = notice["procedureResult"].split(";")
        contractors = notice["contractors"]

        for result, contractor in zip(results, contractors, strict=True):
            no_firm = contractor["contractorName"] is None

            if result == "zawarcieUmowy" and not no_firm:
                status = "OK"
            elif result == "uniewaznienie" and no_firm : 
                status = "OK"
            else:
                status = "BŁĄD"

            print(f"{status} {file.name}: {result}, brak firmy: {no_firm}")


if __name__ == "__main__":
    main()