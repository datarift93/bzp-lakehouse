"""Szuka ogłoszeń, w których wygrało konsorcjum."""

import requests

API_URL = "https://ezamowienia.gov.pl/mo-board/api/v1/notice"
HEADERS = {"User-Agent": "bzp-lakehouse (projekt edukacyjny)"}
PARAMS = {
    "NoticeType": "TenderResultNotice",
    "PublicationDateFrom": "2026-12-15T00:00:00Z",
    "PublicationDateTo": "2026-12-15T23:59:59Z",
    "PageSize": 100,
}
SEARCH_TEXT = 'wspólnie ubiegającym się o udzielenie zamówienia: <span class="normal">Tak'


def main() -> None:
    response = requests.get(API_URL, params=PARAMS, headers=HEADERS, timeout=60)
    response.raise_for_status()
    notices = response.json()
    print(f"Sprawdzam {len(notices)} ogłoszeń")

    for notice in notices:
        html = " ".join(notice["htmlBody"].split())
        results = notice["procedureResult"].split(";")
        contractors = notice["contractors"]

        if SEARCH_TEXT in html:
            print(f"{notice['objectId']}: {len(results)} / {len(contractors)}")

            for contractor in contractors:
                print(f"{contractor['contractorName']}")


if __name__ == "__main__":
    main()