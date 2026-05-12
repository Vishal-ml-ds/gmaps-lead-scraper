# Google Maps Lead Scraper — Project Rules

> Project-level rules for Claude Code / Cursor / Cline / Gemini.
> Inherits global rules from `~/.claude/CLAUDE.md` + `~/.claude/rules/`.

---

## Project

- **Name:** gmaps-lead-scraper
- **Owner:** Vishal Prasad (Vishal-ml-ds)
- **Purpose:** Stage-01 lead-source for the Client Acquisition System. Pulls B2B leads from Google Maps for the Indian SaaS / agency / professional-services ICP, cleans them, and emits a CSV that imports directly into `client-acquisition-system/stages/01_scrape/`.
- **Status:** Shipped 2026-05-12.

---

## Tech stack

| Layer | Choice |
|---|---|
| Language | Python 3.11+ |
| Primary scraper | Apify (`compass/crawler-google-places`) |
| Fallback scraper | Outscraper API |
| Email enrichment | Apify contacts add-on (primary) + Hunter.io (fallback) |
| Output | CSV + Excel (`openpyxl`) + optional Google Sheets (`gspread`) |
| Config | `.env` via `python-dotenv` |
| CI | GitHub Actions — `workflow_dispatch` only (Apify costs money) |

---

## Architecture (one rule: deterministic > clever)

```
CLI / GH Action
    |
    v
query_builder.build_queries()   # synonym expansion + geo tagging
    |
    v
scraper.scrape_leads()          # Apify -> Outscraper auto-fallback
    |
    v
scraper.enrich_emails_hunter()  # optional Hunter.io enrichment
    |
    v
exporter.clean_leads()          # dedupe + filter + sort
    |
    v
exporter.to_csv() / to_excel() / to_google_sheets()
```

Each module does one thing. No business logic in `main.py` beyond CLI parsing + orchestration.

---

## Rules for any agent working in this repo

1. **`.env` only for secrets.** Never hardcode API tokens. Validate at startup via `src/config.py`.
2. **Apify is primary.** Outscraper kicks in only when `APIFY_API_TOKEN` is missing or Apify fails. Don't switch the order.
3. **Test small first.** Use `--fixture` (offline) or `--limit 5` on a new query pattern before burning credits.
4. **One scraper call = one logged print line.** Progress visibility matters more than log discipline here — the user is watching.
5. **Filename format:** `{industry}_{city}_{date}.csv` — lowercase, underscores, ISO date.
6. **Modular files.** `query_builder.py` only builds queries. `scraper.py` only scrapes. `exporter.py` only exports. Don't cross-pollute.
7. **India-first geo expansion.** Default city map auto-appends `, India`. Legacy ME / US still works.
8. **Schema stays stable.** Output columns map 1:1 to `client-acquisition-system/stages/01_scrape/`. Don't add columns without updating the column map in README.

---

## Field schema (canonical)

```python
{
    "name": str,              # business name -> maps to "company" in client-acquisition-system
    "phone": str,
    "email": str,             # primary email (first one found)
    "all_emails": list[str],  # all emails Apify/Hunter found
    "website": str,
    "address": str,
    "city": str,
    "country": str,           # 2-letter code from Apify, or full name from Outscraper
    "rating": float,
    "reviews_count": int,
    "category": str,
    "opening_hours": str,
    "google_maps_url": str,
    "place_id": str,
    "latitude": float,
    "longitude": float,
    "source": str,            # "apify" | "outscraper"
}
```

---

## API cost reference

| Service | Free tier | Paid rate |
|---|---|---|
| Apify Maps Scraper | $5/mo (~1,000 results), renews monthly | ~$4 per 1,000 |
| Apify Contact Enrichment | included | +$2 per 1,000 |
| Outscraper Maps | 500 records one-time | ~$3 per 1,000 |
| Hunter.io | 25 searches/month | $34/mo for 500 |
| Google Sheets API | Free with service account | Free |

**Rule:** confirm with the user before any run with `--limit > 100` or any scrape that would consume > $1 of credit.

---

## Folder structure (locked)

```
gmaps-lead-scraper/
|- CLAUDE.md                     # this file
|- README.md                     # user-facing docs
|- main.py                       # CLI entry
|- requirements.txt
|- .env                          # gitignored
|- .gitignore
|
|- .github/workflows/scrape.yml  # workflow_dispatch only
|
|- src/
|   |- __init__.py
|   |- config.py                 # env loader + scraper auto-detect
|   |- scraper.py                # Apify + Outscraper + Hunter.io
|   |- query_builder.py          # synonym + geo dictionaries
|   |- exporter.py               # CSV / Excel / Sheets + clean
|   `- fixtures.py               # offline sample leads for --fixture
|
|- docs/
|   |- VISHAL-PROMPT.md          # master prompt for the agent
|   `- .env.example
|
|- brand-assets/AIwithVishal/    # brand palette + voice rules (mirrored from aiwithvishal-brand)
|- config/brand.yaml             # locked brand config
|
|- leads/                        # CSV / Excel outputs (gitignored except .gitkeep)
`- credentials/                  # Google Sheets service account JSON (gitignored)
```

---

## Handoff: client-acquisition-system

When this scraper finishes, its CSV is meant to feed:

```
~/personal/client-acquisition-system/stages/01_scrape/
```

Column map and import command are documented in `README.md` -> "Handoff to Client Acquisition System". Don't break that contract without updating both sides.
