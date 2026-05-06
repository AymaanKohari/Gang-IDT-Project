"""
real_data.py — Real-time Ganga water quality data fetcher

Sources used:
  1. India-WRIS (Water Resources Information System) — river water quality
     https://indiawris.gov.in/wris/#/waterQuality
  2. CPCB (Central Pollution Control Board) open data portal
     https://cpcb.nic.in/openpdffile.php (limited public endpoints)
  3. data.gov.in — India Open Government Data Platform
     Dataset: River Water Quality Data (Ganga)
     URL: https://api.data.gov.in/resource/...

NOTE: The official APIs require a free API key from https://data.gov.in/
      Register at: https://data.gov.in/user/register
      Then set your key in .env as:  DATAGOV_API_KEY=your_key_here

      Until then, the app runs on realistic mock data automatically.
"""

import os
import requests
from typing import Optional

# ── CONFIG ──────────────────────────────────────────────────────────────────

# Get key from environment variable (set in .env)
DATAGOV_API_KEY = os.environ.get("DATAGOV_API_KEY", "")

# data.gov.in Ganga water quality dataset resource ID
# Source: https://data.gov.in/catalog/river-water-quality-data
DATAGOV_RESOURCE_ID = "3b01bcb8-0b14-4abf-b6f2-c1bfd384ba69"

DATAGOV_BASE = "https://api.data.gov.in/resource"

# Station name → data.gov.in location mapping
STATION_LOCATION_MAP = {
    1: "Gangotri",
    2: "Haridwar",
    3: "Kanpur",
    4: "Allahabad (Prayagraj)",
    5: "Varanasi",
    6: "Patna",
    7: "Bhagalpur",
    8: "Kolkata",
}

# ── FETCH FUNCTIONS ──────────────────────────────────────────────────────────

def fetch_datagov_readings(station_name: str) -> Optional[dict]:
    """
    Fetch water quality data from data.gov.in for a given station name.
    Returns dict with BOD, COD, DO, pH etc., or None if unavailable.
    """
    if not DATAGOV_API_KEY:
        return None  # Fall back to mock data

    try:
        params = {
            "api-key": DATAGOV_API_KEY,
            "format": "json",
            "limit": 1,
            "sort[last_modified]": "desc",
            "filters[location]": station_name,
        }
        resp = requests.get(
            f"{DATAGOV_BASE}/{DATAGOV_RESOURCE_ID}",
            params=params,
            timeout=5
        )
        resp.raise_for_status()
        data = resp.json()
        records = data.get("records", [])
        if not records:
            return None

        rec = records[0]
        # Map API field names to our internal names
        return {
            "BOD":       float(rec.get("bod", 0) or 0),
            "COD":       float(rec.get("cod", 0) or 0),
            "DO":        float(rec.get("do", 0) or 0),
            "pH":        float(rec.get("ph", 7) or 7),
            "Coliform":  float(rec.get("total_coliform", 0) or 0),
            "Turbidity": float(rec.get("turbidity", 0) or 0),
        }
    except Exception as e:
        print(f"[real_data] fetch failed for {station_name}: {e}")
        return None


def get_live_readings(station_id: int, fallback: dict) -> dict:
    """
    Try to get real data; if unavailable, return fallback with slight noise.
    """
    station_name = STATION_LOCATION_MAP.get(station_id)
    if station_name:
        real = fetch_datagov_readings(station_name)
        if real:
            print(f"[real_data] ✅ Real data for {station_name}")
            return real

    # Fallback: return mock data with tiny random variation
    import random
    return {k: round(v * random.uniform(0.93, 1.07), 2) for k, v in fallback.items()}


# ── HOW TO ENABLE REAL DATA ──────────────────────────────────────────────────
# 1. Register at https://data.gov.in/user/register (free)
# 2. Create a .env file in the project root:
#       DATAGOV_API_KEY=your_api_key_here
# 3. Install python-dotenv:  pip install python-dotenv
# 4. Add to app.py top:
#       from dotenv import load_dotenv; load_dotenv()
# 5. The app will automatically use real data when key is present.
#
# Alternative data sources you can explore:
#   • CPCB Bulletin: https://cpcb.nic.in/nwmp-data/
#   • India-WRIS API: https://indiawris.gov.in/wris/#/waterQuality
#   • Jal Shakti ministry portal: https://jalshakti-dowr.gov.in/
