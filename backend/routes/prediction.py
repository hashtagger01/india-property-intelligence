"""Prediction endpoint — loads the trained model and returns an estimate."""

import logging
import time
from collections import OrderedDict

from fastapi import APIRouter, HTTPException, Request

from backend.schemas import PredictionRequest, PredictionResponse, PredictionLocation
from backend.services.prediction import predict_price
from backend.services.geocoding import reverse_geocode

logger = logging.getLogger(__name__)
router = APIRouter()

# ---------------------------------------------------------------------------
# Rate limiter with LRU eviction (bounded memory)
# ---------------------------------------------------------------------------
RATE_LIMIT_DURATION = 60  # seconds
MAX_REQUESTS = 10
MAX_TRACKED_IPS = 10000


class RateLimiter:
    def __init__(self, max_ips: int = MAX_TRACKED_IPS):
        self._store: OrderedDict[str, list[float]] = OrderedDict()
        self._max_ips = max_ips

    def check(self, client_ip: str) -> None:
        if not client_ip:
            return
        now = time.time()

        # Evict oldest entries if we exceed max tracked IPs
        while len(self._store) >= self._max_ips:
            self._store.popitem(last=False)

        timestamps = self._store.get(client_ip, [])
        timestamps = [t for t in timestamps if now - t < RATE_LIMIT_DURATION]

        if len(timestamps) >= MAX_REQUESTS:
            raise HTTPException(
                status_code=429,
                detail="Too many requests. Please wait a minute before trying again.",
            )

        timestamps.append(now)
        self._store[client_ip] = timestamps
        self._store.move_to_end(client_ip)


_rate_limiter = RateLimiter()


def _get_client_ip(request: Request) -> str:
    """Extract client IP, respecting X-Forwarded-For behind a trusted proxy."""
    forwarded = request.headers.get("X-Forwarded-For")
    if forwarded:
        return forwarded.split(",")[0].strip()
    return request.client.host if request.client else ""


@router.post("/predict", response_model=PredictionResponse)
def predict_endpoint(payload: PredictionRequest, request: Request):
    """Run the ML pipeline and return the predicted price."""
    _rate_limiter.check(_get_client_ip(request))

    # Reverse-geocode to enrich location context
    try:
        geo = reverse_geocode(payload.latitude, payload.longitude)
        city = geo.get("city") or payload.city or "Unknown"
        state = geo.get("state") or "Unknown"
        locality = geo.get("locality") or payload.locality or "Unknown"
    except Exception:
        city = payload.city or "Unknown"
        state = "Unknown"
        locality = payload.locality or "Unknown"

    try:
        result = predict_price(
            latitude=payload.latitude,
            longitude=payload.longitude,
            bhk=payload.bhk,
            total_sqft=payload.total_sqft,
            bath=payload.bath,
            balcony=payload.balcony,
            availability=payload.availability,
            city=city,
            locality=locality,
        )
    except FileNotFoundError:
        logger.exception("Model files not found")
        raise HTTPException(status_code=503, detail="ML model is not available. Please try again later.")
    except Exception:
        logger.exception("Prediction failed")
        raise HTTPException(status_code=500, detail="An error occurred while processing your prediction.")

    price = result["predicted_price"]
    price_per_sqft = price / payload.total_sqft if payload.total_sqft else 0

    return PredictionResponse(
        predicted_price_inr=round(price, 2),
        predicted_price_lakh=round(price / 1e5, 2),
        predicted_price_crore=round(price / 1e7, 4),
        price_per_sqft=round(price_per_sqft, 2),
        location=PredictionLocation(city=city, state=state, locality=locality),
        property_summary=f"{payload.bhk} BHK • {payload.total_sqft:,.0f} sq.ft. • {payload.bath} Bath",
        model_used=result.get("model_name", "Unknown"),
    )
