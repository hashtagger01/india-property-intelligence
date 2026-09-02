"""
Data preprocessing module.
Handles cleaning, type conversion, and outlier removal for Indian housing data.
"""

import re
from typing import Optional

import numpy as np
import pandas as pd


def load_dataset(path: str) -> pd.DataFrame:
    """Load a CSV dataset and return a DataFrame."""
    df = pd.read_csv(path)
    print(f"[load] Loaded {len(df)} rows, {len(df.columns)} columns from {path}")
    print(f"[load] Columns: {list(df.columns)}")
    return df


# ---------------------------------------------------------------------------
# BHK / Size parsing
# ---------------------------------------------------------------------------
def parse_bhk(size_str) -> Optional[int]:
    """
    Extract BHK count from strings like '2 BHK', '3 Bedroom', '2 RK'.
    Returns None if unparseable.
    """
    if pd.isna(size_str):
        return None
    size_str = str(size_str).strip()
    match = re.match(r"(\d+)", size_str)
    if match:
        return int(match.group(1))
    return None


# ---------------------------------------------------------------------------
# Square footage parsing
# ---------------------------------------------------------------------------
def parse_sqft(sqft_val) -> Optional[float]:
    """
    Convert total_sqft to a float.
    Handles ranges like '1200 - 1500' by taking the mean.
    Handles values with 'Sq. Meter' or 'Sq. Yards' by converting.
    """
    if pd.isna(sqft_val):
        return None
    sqft_str = str(sqft_val).strip()

    # Range: "1200 - 1500"
    range_match = re.match(r"([\d.]+)\s*-\s*([\d.]+)", sqft_str)
    if range_match:
        low, high = float(range_match.group(1)), float(range_match.group(2))
        return (low + high) / 2.0

    # Sq. Meter → sqft (1 sq.m = 10.7639 sqft)
    meter_match = re.match(r"([\d.]+)\s*Sq\.\s*Meter", sqft_str, re.IGNORECASE)
    if meter_match:
        return float(meter_match.group(1)) * 10.7639

    # Sq. Yards → sqft (1 sq.yard = 9 sqft)
    yard_match = re.match(r"([\d.]+)\s*Sq\.\s*Yards?", sqft_str, re.IGNORECASE)
    if yard_match:
        return float(yard_match.group(1)) * 9.0

    # Plain number
    try:
        return float(sqft_str)
    except ValueError:
        return None


# ---------------------------------------------------------------------------
# Price normalisation (Lakh / Crore → raw INR)
# ---------------------------------------------------------------------------
def normalise_price(price_val) -> Optional[float]:
    """
    Normalise Indian price formats to raw INR.
    Already-numeric values in the Bengaluru dataset are in Lakhs.
    """
    if pd.isna(price_val):
        return None
    if isinstance(price_val, (int, float)):
        return float(price_val)  # assumed to be in Lakhs already in many datasets
    s = str(price_val).strip().lower()
    match = re.match(r"([\d.]+)\s*(lakh|lac|crore|cr)?", s)
    if match:
        num = float(match.group(1))
        unit = match.group(2)
        if unit in ("crore", "cr"):
            return num * 1e7
        elif unit in ("lakh", "lac"):
            return num * 1e5
        return num
    return None


# ---------------------------------------------------------------------------
# Full cleaning pipeline
# ---------------------------------------------------------------------------
def clean_dataset(df: pd.DataFrame) -> pd.DataFrame:
    """
    Apply all cleaning steps to a raw Indian housing DataFrame.
    Expects columns similar to the Bengaluru House Price dataset.
    Returns a cleaned DataFrame.
    """
    df = df.copy()

    # --- Standardise column names to snake_case ---
    df.columns = [c.strip().lower().replace(" ", "_") for c in df.columns]

    # --- Parse BHK ---
    if "size" in df.columns and "bhk" not in df.columns:
        df["bhk"] = df["size"].apply(parse_bhk)
    elif "bhk" not in df.columns:
        raise ValueError("Dataset must contain a 'size' or 'bhk' column")

    # --- Parse total_sqft ---
    if "total_sqft" in df.columns:
        df["total_sqft"] = df["total_sqft"].apply(parse_sqft)

    # --- Parse price ---
    if "price" in df.columns:
        # Bengaluru dataset stores price in Lakhs
        df["price"] = pd.to_numeric(df["price"], errors="coerce")
        # Convert from Lakhs to INR
        df["price_inr"] = df["price"] * 1e5

    # --- bath / balcony ---
    for col in ("bath", "balcony"):
        if col in df.columns:
            df[col] = pd.to_numeric(df[col], errors="coerce")

    # --- availability ---
    if "availability" in df.columns:
        df["availability"] = df["availability"].apply(
            lambda x: "Ready To Move"
            if str(x).strip().lower() == "ready to move"
            else "Under Construction"
        )

    # --- Drop rows missing critical fields ---
    critical = ["bhk", "total_sqft", "price_inr"]
    existing_critical = [c for c in critical if c in df.columns]
    df.dropna(subset=existing_critical, inplace=True)

    # --- Fill missing bath/balcony with median ---
    for col in ("bath", "balcony"):
        if col in df.columns:
            df[col] = df[col].fillna(df[col].median())

    # --- Remove extreme outliers ---
    if "total_sqft" in df.columns and "bhk" in df.columns:
        # Remove where sqft/bhk < 100 (unreasonably small)
        df = df[df["total_sqft"] / df["bhk"] >= 100]

    if "price_inr" in df.columns and "total_sqft" in df.columns:
        # price_per_sqft for outlier detection only (NOT used as a feature)
        pps = df["price_inr"] / df["total_sqft"]
        # Remove bottom 1% and top 99% per location if available
        lower = pps.quantile(0.01)
        upper = pps.quantile(0.99)
        df = df[(pps >= lower) & (pps <= upper)]

    # --- Remove where bath > bhk + 2 ---
    if "bath" in df.columns and "bhk" in df.columns:
        df = df[df["bath"] <= df["bhk"] + 2]

    # --- Reset index ---
    df.reset_index(drop=True, inplace=True)
    print(f"[clean] {len(df)} rows remaining after cleaning")
    return df
