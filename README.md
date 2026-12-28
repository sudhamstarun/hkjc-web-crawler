<div align="center">

# HKJC Web Crawler

**Fast Python 3 scraper using `requests` and `BeautifulSoup` to extract horse racing profiles from the Hong Kong Jockey Club.**

[![Stars](https://img.shields.io/github/stars/sudhamstarun/hkjc-web-crawler?style=flat-square&color=f9e2af)](https://github.com/sudhamstarun/hkjc-web-crawler/stargazers)
[![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![BeautifulSoup](https://img.shields.io/badge/BeautifulSoup4-43B02A?style=flat-square)](#)

</div>

---

## Overview

`hkjc-web-crawler` fetches the [Hong Kong Jockey Club](https://racing.hkjc.com/racing/information/English/Horse/SelectHorsebyChar.aspx?ordertype=A) horse index (A–Z), parses each horse's profile directly from server-rendered HTML (no Selenium/browser driver required), and writes structured JSON.

### Extracted Fields

`name`, `url`, `country_of_origin_age`, `colour_sex`, `import_type`, `season_stakes`, `total_stakes`, `no_of_123_starts`, `no_of_starts_past_10_meetings`, `current_location`, `import_date`, `trainer`, `owner`, `current_rating`, `start_of_season_rating`, `sire`, `dam`, `dam_sire`

## Quick Start

```bash
git clone https://github.com/sudhamstarun/hkjc-web-crawler.git
cd hkjc-web-crawler

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Test with the first 5 horses starting with "A"
python crawler.py --letters A --limit 5 --output sample.json

# Crawl all horses (A–Z) into data.json
python crawler.py
```

## CLI Options

| Flag | Default | Description |
|---|---|---|
| `--letters` | `A–Z` | Starting letters to crawl (e.g. `--letters AB`) |
| `--limit` | none | Stop after crawling N horses |
| `--delay` | `0.25` | Seconds to wait between profile requests |
| `--output` | `data.json` | Output JSON file path |

## Author

- [Tarun Sudhams](https://github.com/sudhamstarun)
