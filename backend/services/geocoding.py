"""
Reverse-geocoding service using Geopy + Nominatim.
Implements simple in-memory caching and rate-limit-friendly delays.
"""

import os
import time
import functools
from typing import Optional

from geopy.geocoders import Nominatim
from geopy.exc import GeocoderTimedOut, GeocoderServiceError
from dotenv import load_dotenv

load_dotenv()

_USER_AGENT = os.getenv("NOMINATIM_USER_AGENT", "india-property-intelligence-dev")
_TIMEOUT = int(os.getenv("NOMINATIM_TIMEOUT", "10"))

# Nominatim usage policy: max 1 request per second
_LAST_REQUEST_TIME: float = 0.0


def _get_geocoder() -> Nominatim:
    return Nominatim(user_agent=_USER_AGENT, timeout=_TIMEOUT)


@functools.lru_cache(maxsize=256)
def reverse_geocode(latitude: float, longitude: float) -> dict:
    """
    Reverse-geocode (lat, lon) → address components.
    Returns a dict with keys: latitude, longitude, locality, city, state,
    postcode, display_name, country.
    """
    global _LAST_REQUEST_TIME

    # Rate-limit: ensure ≥1 s between requests
    elapsed = time.time() - _LAST_REQUEST_TIME
    if elapsed < 1.0:
        time.sleep(1.0 - elapsed)

    geocoder = _get_geocoder()
    try:
        location = geocoder.reverse(
            (latitude, longitude), exactly_one=True, language="en"
        )
    except (GeocoderTimedOut, GeocoderServiceError) as exc:
        raise RuntimeError(f"Nominatim service error: {exc}")
    finally:
        _LAST_REQUEST_TIME = time.time()

    if location is None:
        return {
            "latitude": latitude,
            "longitude": longitude,
            "locality": None,
            "city": None,
            "state": None,
            "postcode": None,
            "display_name": None,
            "country": None,
        }

    raw = location.raw.get("address", {})

    # Nominatim returns different keys for Indian localities
    locality = (
        raw.get("neighbourhood")
        or raw.get("suburb")
        or raw.get("village")
        or raw.get("hamlet")
        or raw.get("town")
    )
    city = (
        raw.get("city")
        or raw.get("town")
        or raw.get("city_district")
        or raw.get("county")
    )
    state = raw.get("state")
    postcode = raw.get("postcode")

    return {
        "latitude": latitude,
        "longitude": longitude,
        "locality": locality,
        "city": city,
        "state": state,
        "postcode": postcode,
        "display_name": location.address,
        "country": raw.get("country"),
    }
