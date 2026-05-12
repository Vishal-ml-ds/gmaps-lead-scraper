"""Generate optimized Google Maps search queries for an industry + location.

Default ICP: Indian SaaS founders, agencies, and professional services in
Bangalore / Mumbai / Delhi NCR / Pune / Goa / Hyderabad (and other metros).

Legacy regions (US / Middle East) still supported for portfolio-style runs.
"""

# ── Industry synonym packs ─────────────────────────────────────────────
# India-first ICP segments + legacy industries.
INDUSTRY_SYNONYMS = {
    # ── India ICP — agencies + consulting ──
    "marketing": ["digital marketing agencies", "marketing agencies", "advertising agencies"],
    "digital marketing": ["digital marketing agencies", "performance marketing agencies", "growth marketing"],
    "marketing agencies": ["digital marketing agencies", "marketing agencies", "advertising agencies"],
    "digital marketing agencies": ["digital marketing agencies", "performance marketing agencies", "growth marketing agencies"],
    "advertising": ["advertising agencies", "ad agencies", "creative agencies"],
    "content agencies": ["content marketing agencies", "content writing agencies", "content production studios"],
    "creator agencies": ["creator agencies", "influencer marketing agencies", "talent management agencies"],
    "video": ["video production companies", "video editing studios", "post production studios"],

    # ── India ICP — SaaS / software ──
    "saas": ["SaaS companies", "software companies", "B2B SaaS"],
    "software": ["software development companies", "software companies", "IT services"],
    "it services": ["IT services companies", "IT consulting", "software companies"],
    "tech startups": ["tech startups", "technology companies", "software startups"],

    # ── India ICP — professional services ──
    "law firm": ["law firms", "advocates", "legal consultants"],
    "law firms": ["law firms", "advocates", "legal consultants"],
    "legal": ["law firms", "advocates", "legal consultants"],
    "ca firms": ["chartered accountants", "CA firms", "tax consultants"],
    "chartered accountants": ["chartered accountants", "CA firms", "tax consultants"],
    "accounting": ["chartered accountants", "accounting firms", "CA firms"],
    "tax consultants": ["tax consultants", "chartered accountants", "GST consultants"],
    "recruitment": ["recruitment agencies", "staffing agencies", "HR consultants"],
    "staffing": ["staffing agencies", "recruitment agencies", "manpower consultants"],
    "hr consulting": ["HR consultants", "HR consulting firms", "recruitment agencies"],
    "consulting": ["business consultants", "management consultants", "consulting firms"],

    # ── India ICP — D2C / e-commerce ──
    "d2c": ["D2C brands", "direct-to-consumer brands", "online retail brands"],
    "ecommerce": ["e-commerce companies", "online retailers", "D2C brands"],
    "e-commerce": ["e-commerce companies", "online retailers", "D2C brands"],

    # ── Legacy industries (US / ME / general) ──
    "dentist": ["dental clinics", "dentist", "dental care center"],
    "dental": ["dental clinics", "dentist", "dental care center"],
    "construction": ["construction companies", "construction contractors", "building contractors"],
    "interior design": ["interior design firms", "interior designers", "interior decoration"],
    "security": ["security companies", "security services", "security guard services"],
    "real estate": ["real estate agencies", "real estate agents", "property dealers"],
    "hvac": ["HVAC companies", "air conditioning services", "heating and cooling"],
    "plumbing": ["plumbing services", "plumbers", "plumbing contractors"],
    "electrical": ["electrical contractors", "electricians", "electrical services"],
    "cleaning": ["cleaning services", "cleaning companies", "janitorial services"],
    "restaurant": ["restaurants", "dining", "eateries"],
    "salon": ["beauty salons", "hair salons", "spas"],
    "auto repair": ["auto repair shops", "car mechanics", "auto service centers"],
    "veterinary": ["veterinary clinics", "animal hospitals", "pet clinics"],
    "gym": ["gyms", "fitness centers", "health clubs"],
    "landscaping": ["landscaping companies", "lawn care services", "garden services"],
    "photography": ["photography studios", "photographers", "photo studios"],
}

# ── India city map ──────────────────────────────────────────────────────
# Auto-append ", India" so Google Maps disambiguates from US cities of same name.
INDIA_CITIES = {
    "bangalore", "bengaluru",
    "mumbai", "bombay",
    "delhi", "delhi ncr", "new delhi", "gurgaon", "gurugram", "noida",
    "pune",
    "goa", "panjim", "panaji", "margao", "vasco",
    "hyderabad", "secunderabad",
    "chennai", "madras",
    "kolkata", "calcutta",
    "ahmedabad",
    "jaipur",
    "kochi", "cochin",
    "indore",
    "chandigarh",
    "lucknow",
    "surat",
    "nagpur",
    "coimbatore",
}

# ── Legacy Middle East city map (kept for portfolio runs) ──────────────
MIDDLE_EAST_CITIES = {
    "dubai": "UAE",
    "abu dhabi": "UAE",
    "sharjah": "UAE",
    "ajman": "UAE",
    "riyadh": "Saudi Arabia",
    "jeddah": "Saudi Arabia",
    "dammam": "Saudi Arabia",
    "doha": "Qatar",
    "manama": "Bahrain",
    "kuwait city": "Kuwait",
    "muscat": "Oman",
    "amman": "Jordan",
    "cairo": "Egypt",
}


def build_queries(industry: str, location: str, num_queries: int = 3) -> list[str]:
    """Generate Google Maps search queries.

    Args:
        industry: e.g. "marketing agencies", "ca firms", "dentist"
        location: e.g. "Bangalore", "Mumbai", "Dubai", "Houston, Texas"
        num_queries: how many query variations (max 3)

    Returns:
        Search strings like ["digital marketing agencies Bangalore, India",
                             "marketing agencies Bangalore, India"]
    """
    industry_lower = industry.lower().strip()
    location_clean = location.strip()
    location_with_country = _append_country_if_needed(location_clean)

    synonyms = INDUSTRY_SYNONYMS.get(industry_lower)
    if synonyms:
        terms = synonyms[:num_queries]
    else:
        terms = [
            f"{industry_lower}",
            f"{industry_lower} companies",
            f"{industry_lower} services",
        ][:num_queries]

    return [f"{term} {location_with_country}" for term in terms]


def _append_country_if_needed(location: str) -> str:
    """Append country name for India / Middle East cities when missing."""
    location_lower = location.lower()

    # India check — most specific, runs first
    for city in INDIA_CITIES:
        if city in location_lower and "india" not in location_lower:
            return f"{location}, India"

    # Middle East fallback
    for city, country in MIDDLE_EAST_CITIES.items():
        if city in location_lower and country.lower() not in location_lower:
            return f"{location}, {country}"

    return location
