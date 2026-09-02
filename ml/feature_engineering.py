"""
Feature engineering module.
Creates derived features and prepares the final feature matrix for training.
"""

import math
from typing import Optional

import numpy as np
import pandas as pd


# ---------------------------------------------------------------------------
# Haversine distance (km)
# ---------------------------------------------------------------------------
def haversine_distance(lat1: float, lon1: float, lat2: float, lon2: float) -> float:
    """Return the great-circle distance in km between two points."""
    R = 6371  # Earth radius in km
    lat1, lon1, lat2, lon2 = map(math.radians, [lat1, lon1, lat2, lon2])
    dlat = lat2 - lat1
    dlon = lon2 - lon1
    a = math.sin(dlat / 2) ** 2 + math.cos(lat1) * math.cos(lat2) * math.sin(dlon / 2) ** 2
    return R * 2 * math.asin(math.sqrt(a))


# ---------------------------------------------------------------------------
# Indian major city centres (approximate)
# ---------------------------------------------------------------------------
CITY_CENTRES = {
    "Bengaluru":  (12.9716, 77.5946),
    "Mumbai":     (19.0760, 72.8777),
    "Delhi":      (28.6139, 77.2090),
    "Chennai":    (13.0827, 80.2707),
    "Hyderabad":  (17.3850, 78.4867),
    "Pune":       (18.5204, 73.8567),
    "Kolkata":    (22.5726, 88.3639),
    "Ahmedabad":  (23.0225, 72.5714),
    "Jaipur":     (26.9124, 75.7873),
    "Lucknow":    (26.8467, 80.9462),
    "Roorkee":    (29.8543, 77.8880),
    "Dehradun":   (30.3165, 78.0322),
}


def nearest_city_distance(lat: float, lon: float) -> tuple[str, float]:
    """Find the nearest major city centre and return (city_name, distance_km)."""
    best_city = "Unknown"
    best_dist = float("inf")
    for city, (clat, clon) in CITY_CENTRES.items():
        d = haversine_distance(lat, lon, clat, clon)
        if d < best_dist:
            best_dist = d
            best_city = city
    return best_city, best_dist


# ---------------------------------------------------------------------------
# Feature engineering pipeline
# ---------------------------------------------------------------------------
def engineer_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Add derived features to a cleaned DataFrame.

    IMPORTANT: price_per_sqft is NOT added here because it would cause
    target leakage (it is derived directly from the prediction target).
    """
    df = df.copy()

    # --- area_per_bhk ---
    if "total_sqft" in df.columns and "bhk" in df.columns:
        df["area_per_bhk"] = df["total_sqft"] / df["bhk"]

    # --- bath_per_bhk ---
    if "bath" in df.columns and "bhk" in df.columns:
        df["bath_per_bhk"] = df["bath"] / df["bhk"]

    # --- availability one-hot ---
    if "availability" in df.columns:
        df["availability_Ready To Move"] = (
            df["availability"].str.lower().str.strip() == "ready to move"
        ).astype(int)

    # --- Distance to nearest city centre (only if lat/lon present) ---
    if "latitude" in df.columns and "longitude" in df.columns:
        results = df.apply(
            lambda r: nearest_city_distance(r["latitude"], r["longitude"]),
            axis=1,
            result_type="expand",
        )
        results.columns = ["nearest_city", "distance_to_city_centre_km"]
        df = pd.concat([df, results], axis=1)

    print(f"[features] Engineered features. Shape: {df.shape}")
    return df


# ---------------------------------------------------------------------------
# Select columns for model input
# ---------------------------------------------------------------------------
FEATURE_COLUMNS = [
    "bhk",
    "total_sqft",
    "bath",
    "balcony",
    "latitude",
    "longitude",
    "availability_Ready To Move",
    "area_per_bhk",
    "bath_per_bhk",
]


def select_features(df: pd.DataFrame, target: str = "price_inr") -> tuple[pd.DataFrame, pd.Series]:
    """
    Return (X, y) using only the feature columns that exist in df.
    """
    available = [c for c in FEATURE_COLUMNS if c in df.columns]
    X = df[available].copy()
    y = df[target].copy()
    print(f"[select] Features: {available}  |  X shape: {X.shape}")
    return X, y
