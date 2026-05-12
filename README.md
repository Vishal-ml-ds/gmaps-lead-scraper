# Google Maps Lead Scraper

Pull B2B leads from Google Maps for any industry + city. Built for outbound — exports a clean CSV that drops straight into the [Client Acquisition System](https://github.com/Vishal-ml-ds/client-acquisition-system) pipeline.

Default target: **Indian SaaS founders, agencies, and professional services** in Bangalore / Mumbai / Delhi / Pune / Goa / Hyderabad. Works for any region — the synonym + geo dictionaries are configurable.

---

## What you get

| Business Name | Phone | Email | Website | Address | Rating | Reviews | Category |
|---|---|---|---|---|---|---|---|
| Brightcode Studios | +91 80 4xxx xxxx | hello@brightcode.in | brightcode.in | HSR Layout, Bangalore | 4.7 | 132 | Marketing Agency |
| LeapDigital | +91 22 6xxx xxxx | sales@leapdigital.in | leapdigital.in | Andheri West, Mumbai | 4.5 | 98 | Digital Marketing |

Output ships as `leads/{industry}_{city}_{date}.csv` (and an optional styled `.xlsx`). Schema lines up with the Client Acquisition System's `01_scrape` stage — see [Handoff](#handoff-to-client-acquisition-system).

---

## How it works

```
User query (industry + city)
        |
        v
Query Builder        — 2-3 synonym variations + auto country tag
        |
        v
Scraper              — Apify (primary) / Outscraper (fallback)
        |
        v
Email enrichment     — Apify contacts add-on / Hunter.io
        |
        v
Clean + dedupe       — pandas (phone / website / rating filter)
        |
        v
Export               — CSV + Excel + optional Google Sheets
```

---

## Quick start

```bash
# 1. setup
python -m venv .venv
.venv\Scripts\activate          # Windows
# source .venv/bin/activate     # macOS / Linux
pip install -r requirements.txt

# 2. add your API keys
cp docs/.env.example .env       # then edit .env

# 3. dry-run with the offline fixture (no API calls, no cost)
python main.py "digital marketing agencies" "Bangalore" --limit 5 --fixture

# 4. real scrape (uses Apify or Outscraper)
python main.py "digital marketing agencies" "Bangalore" --limit 25
python main.py "law firms" "Mumbai" --limit 50 --min-rating 4.0
python main.py "ca firms" "Pune" --limit 30
```

---

## CLI options

```
python main.py <industry> <location> [options]

Options:
  --limit N          Max leads per query (default: 25)
  --min-rating N     Filter by minimum Google rating (e.g. 4.0)
  --sheets           Also export to Google Sheets
  --sheet-name NAME  Google Sheets tab name
  --scraper TYPE     Force "apify" or "outscraper"
  --no-enrich        Skip Hunter.io email enrichment
  --fixture          Use offline sample data (no API costs)
```

---

## Default ICP — Indian B2B

The synonym + geography dictionaries are pre-loaded for Indian outbound. Edit `src/query_builder.py` to extend.

**Industries with synonym packs:**

- Digital marketing agencies / content agencies / creator agencies
- SaaS / software companies / B2B SaaS
- Law firms / advocates / legal consultants
- CA firms / chartered accountants / tax consultants
- Recruitment agencies / staffing firms / HR consultants
- D2C brands / e-commerce / online retail
- Plus legacy industries (dental, construction, HVAC, restaurants, gyms, ...)

**Cities (auto-append "India"):** Bangalore, Mumbai, Delhi NCR, Pune, Goa, Hyderabad, Chennai, Kolkata, Ahmedabad, Jaipur.

**Legacy regions still supported:** US (all cities), UAE / Saudi Arabia / Qatar / Bahrain / Kuwait / Oman / Jordan / Egypt — auto-appends country.

---

## API keys

| Service | Purpose | Free tier | Sign up |
|---|---|---|---|
| **Apify** (primary) | Google Maps scraping | $5/mo credits (~1,000 results), renews monthly | apify.com |
| **Outscraper** (fallback) | Google Maps scraping | 500 records one-time | app.outscraper.com |
| **Hunter.io** (optional) | Email enrichment fallback | 25 searches/month | hunter.io |
| **Google Sheets** (optional) | Push leads to a shared sheet | Free with service account | console.cloud.google.com |

`.env` is git-ignored. Real keys never leave your machine. Only `docs/.env.example` ships in the repo.

---

## Project structure

```
gmaps-lead-scraper/
|- main.py                       # CLI entry point
|- requirements.txt
|- .env                          # your keys (gitignored)
|- .github/workflows/scrape.yml  # manual workflow_dispatch run on GitHub Actions
|
|- src/
|   |- config.py                 # env vars + scraper auto-detection
|   |- scraper.py                # Apify + Outscraper + Hunter.io
|   |- query_builder.py          # synonym dictionary + geo expansion (India + legacy)
|   |- exporter.py               # CSV / Excel / Sheets + dedupe + cleaning
|   `- fixtures.py               # offline sample leads for --fixture mode
|
|- docs/
|   |- VISHAL-PROMPT.md          # master prompt for the lead-gen agent
|   `- .env.example
|
|- brand-assets/AIwithVishal/    # brand palette + voice rules
|- config/brand.yaml             # locked brand config
`- leads/                        # CSV / Excel outputs (gitignored)
```

---

## Run it on GitHub Actions

Manual workflow only — Apify costs money, so we never auto-trigger.

1. Push to `Vishal-ml-ds/gmaps-lead-scraper`.
2. Set repo secrets: `APIFY_API_TOKEN` (required), `EURI_API_KEY` (optional, reserved for future enrichment).
3. **Actions -> Scrape Google Maps Leads -> Run workflow**.
4. Fill in `query`, `location`, `limit` (default 25). Click run.
5. When green, download the `leads-csv` artifact.

---

## Handoff to Client Acquisition System

This scraper feeds `Vishal-ml-ds/client-acquisition-system` — stage 1 of a 6-stage outbound pipeline.

**Column map (this CSV -> client-acquisition-system schema):**

| gmaps-lead-scraper CSV | client-acquisition-system |
|---|---|
| `name` | `company` |
| `website` | `website` |
| `phone` | `phone` |
| `email` | `email` |
| `address` | `address` |
| `city` | `city` |
| `country` | `country` |
| `rating` | `rating` |
| `reviews_count` | `reviews_count` |
| `category` | `category` |
| `google_maps_url` | `google_maps_url` |
| `place_id` | `place_id` |
| `source` | `source` |

**Import flow:**

```bash
# inside gmaps-lead-scraper/
python main.py "digital marketing agencies" "Bangalore" --limit 25
# -> leads/digital_marketing_agencies_bangalore_2026-05-12.csv

# inside client-acquisition-system/
python stages/01_scrape/google_maps.py \
  --import-csv ../gmaps-lead-scraper/leads/digital_marketing_agencies_bangalore_2026-05-12.csv

# continue the pipeline
python stages/02_enrich/hunter.py
python stages/03_qualify/llm_score.py
```

The Client Acquisition System dedupes by domain + phone on import, so re-running a query is safe.

---

## How API keys stay safe

`.gitignore` blocks:

```
.env                  # real API keys — NEVER pushed
credentials/          # Google service account JSONs
leads/*.csv           # scraped data
leads/*.xlsx          # scraped data
.venv/                # virtualenv
.tmp/                 # disposable intermediate files
```

If you ever leak a key, rotate it on the provider dashboard. Don't `git rm` and hope — history still has it.
