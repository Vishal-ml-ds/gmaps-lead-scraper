"""Offline sample leads for --fixture mode. No API calls, no cost.

Used to test the full pipeline (build queries -> "scrape" -> enrich -> clean ->
export) without burning Apify credits.

Sample data is Indian-ICP-flavored: agencies, SaaS, professional services in
Bangalore / Mumbai / Delhi / Pune.
"""

from __future__ import annotations


_FIXTURE_LEADS: list[dict] = [
    {
        "name": "Brightcode Studios",
        "phone": "+91 80 4123 4567",
        "email": "hello@brightcode.example",
        "all_emails": ["hello@brightcode.example", "sales@brightcode.example"],
        "website": "https://brightcode.example",
        "address": "HSR Layout, Bangalore, Karnataka",
        "city": "Bangalore",
        "country": "IN",
        "rating": 4.7,
        "reviews_count": 132,
        "category": "Marketing Agency",
        "opening_hours": "Mon-Fri: 09:00-19:00",
        "google_maps_url": "https://maps.google.com/?cid=0000001",
        "place_id": "fixture_001",
        "latitude": 12.911,
        "longitude": 77.638,
        "source": "fixture",
    },
    {
        "name": "LeapDigital",
        "phone": "+91 22 6789 0123",
        "email": "sales@leapdigital.example",
        "all_emails": ["sales@leapdigital.example"],
        "website": "https://leapdigital.example",
        "address": "Andheri West, Mumbai, Maharashtra",
        "city": "Mumbai",
        "country": "IN",
        "rating": 4.5,
        "reviews_count": 98,
        "category": "Digital Marketing Agency",
        "opening_hours": "Mon-Sat: 10:00-19:00",
        "google_maps_url": "https://maps.google.com/?cid=0000002",
        "place_id": "fixture_002",
        "latitude": 19.136,
        "longitude": 72.826,
        "source": "fixture",
    },
    {
        "name": "Pearl Creative",
        "phone": "+91 80 2345 6789",
        "email": "",
        "all_emails": [],
        "website": "https://pearlcreative.example",
        "address": "Indiranagar, Bangalore, Karnataka",
        "city": "Bangalore",
        "country": "IN",
        "rating": 4.2,
        "reviews_count": 51,
        "category": "Advertising Agency",
        "opening_hours": "Mon-Fri: 10:00-18:00",
        "google_maps_url": "https://maps.google.com/?cid=0000003",
        "place_id": "fixture_003",
        "latitude": 12.971,
        "longitude": 77.641,
        "source": "fixture",
    },
    {
        "name": "Northstar Consulting",
        "phone": "+91 11 4567 8901",
        "email": "info@northstar.example",
        "all_emails": ["info@northstar.example"],
        "website": "https://northstar.example",
        "address": "Connaught Place, New Delhi",
        "city": "New Delhi",
        "country": "IN",
        "rating": 4.6,
        "reviews_count": 74,
        "category": "Business Consulting",
        "opening_hours": "Mon-Fri: 09:30-18:30",
        "google_maps_url": "https://maps.google.com/?cid=0000004",
        "place_id": "fixture_004",
        "latitude": 28.633,
        "longitude": 77.220,
        "source": "fixture",
    },
    {
        "name": "PuneTech Studios",
        "phone": "+91 20 3456 7890",
        "email": "team@punetech.example",
        "all_emails": ["team@punetech.example"],
        "website": "https://punetech.example",
        "address": "Koregaon Park, Pune, Maharashtra",
        "city": "Pune",
        "country": "IN",
        "rating": 4.4,
        "reviews_count": 67,
        "category": "Software Company",
        "opening_hours": "Mon-Fri: 10:00-19:00",
        "google_maps_url": "https://maps.google.com/?cid=0000005",
        "place_id": "fixture_005",
        "latitude": 18.536,
        "longitude": 73.893,
        "source": "fixture",
    },
    {
        "name": "ZenWorks Agency",
        "phone": "+91 80 5678 1234",
        "email": "hello@zenworks.example",
        "all_emails": ["hello@zenworks.example"],
        "website": "https://zenworks.example",
        "address": "Whitefield, Bangalore, Karnataka",
        "city": "Bangalore",
        "country": "IN",
        "rating": 4.8,
        "reviews_count": 211,
        "category": "Performance Marketing",
        "opening_hours": "Mon-Fri: 09:00-18:00",
        "google_maps_url": "https://maps.google.com/?cid=0000006",
        "place_id": "fixture_006",
        "latitude": 12.969,
        "longitude": 77.749,
        "source": "fixture",
    },
    {
        "name": "Coastline Studio",
        "phone": "",
        "email": "",
        "all_emails": [],
        "website": "https://coastline.example",
        "address": "Panaji, Goa",
        "city": "Panaji",
        "country": "IN",
        "rating": 3.9,
        "reviews_count": 22,
        "category": "Creative Agency",
        "opening_hours": "Mon-Sat: 11:00-19:00",
        "google_maps_url": "https://maps.google.com/?cid=0000007",
        "place_id": "fixture_007",
        "latitude": 15.498,
        "longitude": 73.827,
        "source": "fixture",
    },
]


def get_fixture_leads(limit: int = 5) -> list[dict]:
    """Return up to `limit` sample leads. Cycles if `limit` exceeds available."""
    if limit <= 0:
        return []
    if limit <= len(_FIXTURE_LEADS):
        return [dict(lead) for lead in _FIXTURE_LEADS[:limit]]
    out: list[dict] = []
    i = 0
    while len(out) < limit:
        base = _FIXTURE_LEADS[i % len(_FIXTURE_LEADS)]
        copy = dict(base)
        if i >= len(_FIXTURE_LEADS):
            copy["name"] = f"{copy['name']} #{i + 1}"
            copy["place_id"] = f"{copy['place_id']}_dup{i}"
        out.append(copy)
        i += 1
    return out
