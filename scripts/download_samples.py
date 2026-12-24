"""Pobiera próbkę ogłoszeń BZP do tests/fixtures/bzp/<typ>/."""

import json
import time
from pathlib import Path

import requests

API_URL = "https://ezamowienia.gov.pl/mo-board/api/v1/notice"
HEADERS = {"User-Agent": "bzp-lakehouse (projekt edukacyjny)"}
OUTPUT_DIR = Path("tests/fixtures/bzp")
SAMPLE_SIZE = 20
PAUSE_SECONDS = 2

NOTICE_TYPES = [
    "ContractNotice",
    "TenderResultNotice",
    "ContractPerformingNotice",
    "NoticeUpdateNotice",
    "AgreementUpdateNotice"
]


def fetch_sample(notice_type: str) -> list[dict]:
    """Pobiera SAMPLE_SIZE ogłoszeń jednego typu."""
    params = {
        "NoticeType": notice_type,
        "PublicationDateFrom": "2026-12-14T00:00:00Z",
        "PublicationDateTo": "2026-12-20T23:59:59Z",
        "PageSize": SAMPLE_SIZE,
    }
    response = requests.get(API_URL, params=params, headers=HEADERS, timeout=60)
    response.raise_for_status()
    return response.json()


def save_sample(notice_type: str, notices: list[dict]) -> None:
    """Zapisuje każde ogłoszenie do osobnego pliku JSON."""
    folder = OUTPUT_DIR / notice_type
    folder.mkdir(parents=True, exist_ok=True)
    for notice in notices:
        path = folder / f"{notice['objectId']}.json"
        text = json.dumps(notice, ensure_ascii=False, indent=2)
        path.write_text(text, encoding="utf-8")


def main() -> None:
    for notice_type in NOTICE_TYPES:
        notices = fetch_sample(notice_type)
        save_sample(notice_type, notices)
        print(f"{notice_type}: zapisano {len(notices)}")
        time.sleep(PAUSE_SECONDS)


if __name__ == "__main__":
    main()