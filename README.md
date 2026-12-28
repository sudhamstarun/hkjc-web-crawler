<div align="center">

# HKJC Web Crawler

**A Python scraper built with Selenium and BeautifulSoup to extract horse racing data from the Hong Kong Jockey Club.**

[![Stars](https://img.shields.io/github/stars/sudhamstarun/hkjc-web-crawler?style=flat-square&color=f9e2af)](https://github.com/sudhamstarun/hkjc-web-crawler/stargazers)
[![Python](https://img.shields.io/badge/Python-3776AB?style=flat-square&logo=python&logoColor=white)](https://www.python.org/)
[![Selenium](https://img.shields.io/badge/Selenium-43B02A?style=flat-square&logo=selenium&logoColor=white)](https://www.selenium.dev/)

</div>

---

## Overview

`hkjc-web-crawler` automates browsing the [Hong Kong Jockey Club](http://www.hkjc.com/english/racing/SelectHorse.asp) horse directory (A–Z) with Selenium, parses each horse's profile table, and exports the collected records to JSON/text.

### Extracted Fields

- Name, country of origin & age
- Colour/sex & import type
- Season stakes & total stakes
- Starts (`1-2-3` finishes & past races)
- Trainer & owner
- Current rating & start-of-season rating
- Pedigree (sire, dam, dam sire)

## Repository Structure

```text
hkjc-web-crawler/
├── crawler.py          # Main Selenium + BeautifulSoup scraper
├── data.json           # Sample extracted output (JSON)
├── data.txt            # Sample extracted output (plain text)
└── chromedriver        # Bundled legacy webdriver binary
```

## Quick Start

> **Note:** This is a legacy script originally written for Python 2 (`urllib2`) with older Selenium APIs (`find_element_by_xpath`). To run it on modern setups, update imports/calls for Python 3 and Selenium 4 and install a matching `geckodriver` for Firefox.

```bash
git clone https://github.com/sudhamstarun/hkjc-web-crawler.git
cd hkjc-web-crawler

pip install selenium beautifulsoup4
python crawler.py
```

## Author

- [Tarun Sudhams](https://github.com/sudhamstarun)
