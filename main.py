"""Google Maps Lead Scraper — CLI Entry Point.

Usage:
    python main.py "marketing agencies" "Bangalore" --limit 25
    python main.py "law firms" "Mumbai" --limit 50 --min-rating 4.0
    python main.py "ca firms" "Pune" --limit 30
    python main.py "digital marketing agencies" "Bangalore" --limit 5 --fixture
"""

import argparse

from src.query_builder import build_queries
from src.scraper import scrape_leads, enrich_emails_hunter
from src.exporter import clean_leads, to_csv, to_google_sheets, print_summary
from src.fixtures import get_fixture_leads


def main():
    parser = argparse.ArgumentParser(description="Scrape leads from Google Maps")
    parser.add_argument("industry", help="Industry to search (e.g. 'marketing agencies', 'ca firms')")
    parser.add_argument("location", help="City/region (e.g. 'Bangalore', 'Mumbai')")
    parser.add_argument("--limit", type=int, default=25, help="Max leads per query (default: 25)")
    parser.add_argument("--min-rating", type=float, default=None, help="Minimum Google rating filter")
    parser.add_argument("--sheets", action="store_true", help="Also export to Google Sheets")
    parser.add_argument("--sheet-name", type=str, default=None, help="Google Sheets tab name")
    parser.add_argument("--scraper", choices=["apify", "outscraper"], default=None, help="Force a specific scraper")
    parser.add_argument("--no-enrich", action="store_true", help="Skip Hunter.io email enrichment")
    parser.add_argument("--fixture", action="store_true", help="Use offline sample data (no API costs)")
    args = parser.parse_args()

    # Step 1: Build queries
    queries = build_queries(args.industry, args.location)
    print(f"\n[query] Generated {len(queries)} search queries:")
    for q in queries:
        print(f"  -> {q}")

    # Step 2: Scrape (or load offline fixture)
    if args.fixture:
        print("\n[fixture] Offline mode — loading sample leads (no API calls).")
        leads = get_fixture_leads(args.limit)
        print(f"[fixture] Loaded {len(leads)} sample leads")
    else:
        leads = scrape_leads(
            queries=queries,
            limit=args.limit,
            scrape_contacts=True,
            scraper=args.scraper,
        )

    if not leads:
        print("\n[!] No leads found. Try a different industry or location.")
        return

    # Step 3: Email enrichment (skip in fixture mode)
    if not args.no_enrich and not args.fixture:
        leads = enrich_emails_hunter(leads)

    # Step 4: Clean
    leads = clean_leads(leads, min_rating=args.min_rating)

    if not leads:
        print("\n[!] No leads remaining after cleaning.")
        return

    # Step 5: Export
    csv_path = to_csv(leads, args.industry, args.location)

    if args.sheets:
        to_google_sheets(leads, sheet_name=args.sheet_name)

    # Step 6: Summary
    print_summary(leads)
    print(f"  CSV saved: {csv_path}")


if __name__ == "__main__":
    main()
