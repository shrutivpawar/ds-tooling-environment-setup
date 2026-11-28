# Day 1 Task 2: BeautifulSoup routines to fetch, parse, and export structural HTML tables from public web portals.

## Setup Instructions
1. Create a virtual environment:
   `python -m venv .venv`
2. Activate the environment:
   - Windows: `.venv\Scripts\activate`
   - macOS/Linux: `source .venv/bin/activate`
3. Install dependencies:
   `pip install -r requirements.txt`
4. Run verification script:
   `python scrape_tables.py`

## Quick Usage Example
python
from scrape_tables import fetch_html, extract_tables
```
html = fetch_html("[https://en.wikipedia.org/wiki/List_of_countries_and_dependencies_by_population](https://en.wikipedia.org/wiki/List_of_countries_and_dependencies_by_population)")
    tables = extract_tables(html, table_class="wikitable")
    print(tables[0].head())
```