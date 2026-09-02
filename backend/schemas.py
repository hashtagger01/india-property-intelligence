"""
Pydantic schemas for request / response validation.
"""

from typing import Optional
from pydantic import BaseModel, ConfigDict, Field, field_validator


# ---------------------------------------------------------------------------
# Location
# ---------------------------------------------------------------------------
class LocationRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    latitude: float = Field(..., ge=-90, le=90, description="Latitude in degrees")
    longitude: float = Field(..., ge=-180, le=180, description="Longitude in degrees")
    accuracy: Optional[float] = Field(None, ge=0, le=100000, description="GPS accuracy in metres")


class LocationResponse(BaseModel):
    latitude: float
    longitude: float
    locality: Optional[str] = None
    city: Optional[str] = None
    state: Optional[str] = None
    postcode: Optional[str] = None
    display_name: Optional[str] = None
    country: Optional[str] = None


# ---------------------------------------------------------------------------
# Prediction
# ---------------------------------------------------------------------------
class PredictionRequest(BaseModel):
    model_config = ConfigDict(extra="forbid")

    latitude: float = Field(..., ge=-90, le=90)
    longitude: float = Field(..., ge=-180, le=180)
    bhk: int = Field(..., ge=1, le=10, description="Number of bedrooms (BHK)")
    total_sqft: float = Field(..., gt=0, le=50000, description="Total area in square feet")
    bath: int = Field(..., ge=1, le=10, description="Number of bathrooms")
    balcony: int = Field(..., ge=0, le=10, description="Number of balconies")
    availability: str = Field(..., max_length=50, description="'Ready to move' or 'Under construction'")
    city: Optional[str] = Field(None, max_length=100)
    locality: Optional[str] = Field(None, max_length=200)

    @field_validator("availability")
    @classmethod
    def validate_availability(cls, v: str) -> str:
        allowed = {"Ready to move", "Under construction"}
        for a in allowed:
            if v.strip().lower() == a.lower():
                return a
        raise ValueError(f"availability must be one of {allowed}")


class PredictionLocation(BaseModel):
    city: Optional[str] = None
    state: Optional[str] = None
    locality: Optional[str] = None


class PredictionResponse(BaseModel):
    predicted_price_inr: float
    predicted_price_lakh: float
    predicted_price_crore: float
    price_per_sqft: float
    location: PredictionLocation
    property_summary: str
    model_used: str
    disclaimer: str = (
        "This is an AI-generated estimate based on historical data. "
        "Actual market prices may vary significantly."
    )


# ---------------------------------------------------------------------------
# Model Info
# ---------------------------------------------------------------------------
class ModelInfoResponse(BaseModel):
    model_name: str
    features: list[str]
    training_samples: Optional[int] = None
    metrics: Optional[dict] = None
    training_date: Optional[str] = None


# ---------------------------------------------------------------------------
# Generic
# ---------------------------------------------------------------------------
class ErrorResponse(BaseModel):
    detail: str
