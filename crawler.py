"""Modern Python 3 crawler for Hong Kong Jockey Club (HKJC) horse profiles."""

from __future__ import annotations

import argparse
import json
import re
import string
import time
from pathlib import Path
from typing import Any
from urllib.parse import urljoin

import requests
from bs4 import BeautifulSoup

BASE_URL = "https://racing.hkjc.com"
LIST_URL = f"{BASE_URL}/racing/information/English/Horse/SelectHorsebyChar.aspx"
HEADERS = {
    "User-Agent": (
        "Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) "
        "AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0.0.0 Safari/537.36"
    )
}

# Maps HKJC profile table labels (lowercased, stripped of trailing '*') to output JSON keys.
FIELD_MAP = {
    "country of origin / age": "country_of_origin_age",
    "colour / sex": "colour_sex",
    "import type": "import_type",
    "season stakes": "season_stakes",
    "total stakes": "total_stakes",
    "no. of 1-2-3-starts": "no_of_123_starts",
    "no. of starts in past 10 race meetings": "no_of_starts_past_10_meetings",
    "current location (arrival date)": "current_location",
    "import date": "import_date",
    "trainer": "trainer",
    "owner": "owner",
    "current rating": "current_rating",
    "start of season rating": "start_of_season_rating",
    "sire": "sire",
    "dam": "dam",
    "dam's sire": "dam_sire",
}


def get_horse_links(session: requests.Session, letter: str) -> list[str]:
    """Return sorted unique horse profile URLs for the given starting letter."""
    resp = session.get(LIST_URL, params={"ordertype": letter}, timeout=20)
    resp.raise_for_status()
    soup = BeautifulSoup(resp.text, "html.parser")

    urls: set[str] = set()
    for anchor in soup.find_all("a", href=True):
        href = anchor["href"]
        if re.search(r"/local/information/horse\?horseid=", href, re.IGNORECASE):
            urls.add(urljoin(BASE_URL, href))
    return sorted(urls)


def parse_horse_profile(html: str, url: str) -> dict[str, Any]:
    """Parse a single HKJC horse profile HTML page into a structured dict."""
    soup = BeautifulSoup(html, "html.parser")

    record: dict[str, Any] = {"name": "", "url": url}
    for key in FIELD_MAP.values():
        record[key] = ""

    title = soup.find(class_="title_text")
    if title:
        record["name"] = title.get_text(" ", strip=True)

    profile = soup.find("table", class_="horseProfile")
    if not profile:
        return record

    for table in profile.find_all("table", class_="table_eng_text"):
        for tr in table.find_all("tr"):
            cells = [td.get_text(" ", strip=True) for td in tr.find_all(["td", "th"])]
            if len(cells) >= 3 and cells[1] == ":":
                label = cells[0].rstrip("*").strip().lower()
                if label in FIELD_MAP:
                    record[FIELD_MAP[label]] = cells[2]

    return record


def crawl(
    letters: str,
    limit: int | None = None,
    delay: float = 0.25,
) -> list[dict[str, Any]]:
    """Crawl HKJC horse profiles for the specified starting letters."""
    session = requests.Session()
    session.headers.update(HEADERS)

    results: list[dict[str, Any]] = []
    seen_urls: set[str] = set()

    for letter in letters.upper():
        links = get_horse_links(session, letter)
        print(f"[{letter}] found {len(links)} horses")

        for url in links:
            if url in seen_urls:
                continue
            seen_urls.add(url)

            resp = session.get(url, timeout=20)
            resp.raise_for_status()
            record = parse_horse_profile(resp.text, url)
            results.append(record)
            print(f"  [{len(results)}] {record['name'] or url}")

            if limit is not None and len(results) >= limit:
                return results
            if delay > 0:
                time.sleep(delay)

    return results


def main() -> None:
    parser = argparse.ArgumentParser(description="Crawl HKJC horse profiles to JSON.")
    parser.add_argument(
        "--letters",
        default=string.ascii_uppercase,
        help="Starting letters to crawl (default: A-Z).",
    )
    parser.add_argument(
        "--limit",
        type=int,
        default=None,
        help="Stop after crawling this many horses.",
    )
    parser.add_argument(
        "--delay",
        type=float,
        default=0.25,
        help="Delay in seconds between horse requests (default: 0.25).",
    )
    parser.add_argument(
        "--output",
        type=Path,
        default=Path("data.json"),
        help="Output JSON file path (default: data.json).",
    )
    args = parser.parse_args()

    data = crawl(letters=args.letters, limit=args.limit, delay=args.delay)
    args.output.write_text(json.dumps(data, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    print(f"Saved {len(data)} horses to {args.output}")


if __name__ == "__main__":
    main()
