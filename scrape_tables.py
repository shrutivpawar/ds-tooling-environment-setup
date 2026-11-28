import requests
from bs4 import BeautifulSoup
import pandas as pd


def fetch_html(url: str) -> str:
    """Fetch raw HTML content from a target public URL."""
    headers = {
        "User-Agent": (
            "Mozilla/5.0 (Windows NT 10.0; Win64; x64) "
            "AppleWebKit/537.36 (KHTML, like Gecko) "
            "Chrome/124.0.0.0 Safari/537.36"
        )
    }
    response = requests.get(url, headers=headers, timeout=15)
    response.raise_for_status()
    return response.text


def extract_tables(html: str, table_class: str | None = None) -> list[pd.DataFrame]:
    """Parse structural HTML <table> elements into a list of pandas DataFrames."""
    soup = BeautifulSoup(html, "lxml")

    if table_class:
        tables = soup.find_all("table", class_=table_class)
    else:
        tables = soup.find_all("table")

    extracted_dfs = []

    for table in tables:
        # Extract column headers
        header_row = table.find("tr")
        if not header_row:
            continue

        headers = [
            th.get_text(" ", strip=True)
            for th in header_row.find_all(["th", "td"])
        ]

        # Extract table body rows
        rows = []
        for tr in table.find_all("tr")[1:]:
            cells = [
                td.get_text(" ", strip=True)
                for td in tr.find_all(["td", "th"])
            ]
            if cells:
                rows.append(cells)

        if not rows:
            continue

        # Align row lengths with headers if colspan/rowspan causes mismatches
        max_cols = max(len(headers), max(len(r) for r in rows))
        headers = headers + [f"col_{i}" for i in range(len(headers), max_cols)]
        normalized_rows = [
            r + [None] * (max_cols - len(r)) for r in rows
        ]

        df = pd.DataFrame(normalized_rows, columns=headers[:max_cols])
        extracted_dfs.append(df)

    return extracted_dfs


if __name__ == "__main__":
    TARGET_URL = "https://en.wikipedia.org/wiki/List_of_countries_and_dependencies_by_population"

    print(f"Fetching portal: {TARGET_URL}")
    raw_html = fetch_html(TARGET_URL)

    # Target Wikipedia's main data tables ('wikitable')
    tables = extract_tables(raw_html, table_class="wikitable")
    print(f"Found {len(tables)} structural table(s).")

    if tables:
        primary_df = tables[0]
        print("\nPreview of Extracted Table (Top 5 Rows):")
        print(primary_df.head())

        output_file = "extracted_table.csv"
        primary_df.to_csv(output_file, index=False, encoding="utf-8-sig")
        print(f"\nSaved primary table to '{output_file}' ({primary_df.shape[0]} rows, {primary_df.shape[1]} columns).")