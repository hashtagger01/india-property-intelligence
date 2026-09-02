"""Reverse-geocoding endpoint."""

import logging

from fastapi import APIRouter, HTTPException

from backend.schemas import LocationRequest, LocationResponse
from backend.services.geocoding import reverse_geocode

logger = logging.getLogger(__name__)
router = APIRouter()


@router.post("/reverse", response_model=LocationResponse)
def reverse_geocode_endpoint(payload: LocationRequest):
    """Accept lat/lon from the browser and return address components."""
    try:
        result = reverse_geocode(payload.latitude, payload.longitude)
        return result
    except Exception:
        logger.exception("Geocoding failed for (%s, %s)", payload.latitude, payload.longitude)
        raise HTTPException(status_code=502, detail="Geocoding service is temporarily unavailable.")
