"""
Prediction service — loads the serialised model + pipeline and runs inference.
Includes SHA-256 integrity verification for model artifacts.
"""

import hashlib
import logging
import os
from pathlib import Path
from typing import Optional

import joblib
import numpy as np
import pandas as pd
from dotenv import load_dotenv

load_dotenv()
logger = logging.getLogger(__name__)

_PROJECT_ROOT = Path(__file__).resolve().parent.parent.parent
_MODEL_PATH = _PROJECT_ROOT / os.getenv("MODEL_PATH", "ml/model/best_model.pkl")
_PIPELINE_PATH = _PROJECT_ROOT / os.getenv("PIPELINE_PATH", "ml/model/preprocessing_pipeline.pkl")
_META_PATH = _PROJECT_ROOT / "ml" / "model" / "model_metadata.pkl"

# Lazy-loaded singletons
_model = None
_pipeline = None
_metadata = None


def _compute_sha256(filepath: Path) -> str:
    """Compute SHA-256 hash of a file."""
    sha256 = hashlib.sha256()
    with open(filepath, "rb") as f:
        for chunk in iter(lambda: f.read(8192), b""):
            sha256.update(chunk)
    return sha256.hexdigest()


def _verify_integrity(filepath: Path) -> None:
    """Verify model file integrity using a companion .sha256 file."""
    sig_path = filepath.with_suffix(filepath.suffix + ".sha256")
    if sig_path.exists():
        expected = sig_path.read_text().strip().split()[0]
        actual = _compute_sha256(filepath)
        if actual != expected:
            raise SecurityError(
                f"Integrity check failed for {filepath.name}: "
                f"expected {expected[:16]}..., got {actual[:16]}..."
            )
        logger.info("Integrity verified: %s", filepath.name)
    else:
        logger.warning(
            "No .sha256 signature file for %s — skipping integrity check. "
            "Run 'python -m ml.sign_models' to generate signatures.",
            filepath.name,
        )


def _validate_model_path(configured_path: Path) -> Path:
    """Ensure model path resolves within the expected directory."""
    resolved = configured_path.resolve()
    allowed_dir = (_PROJECT_ROOT / "ml" / "model").resolve()
    if not str(resolved).startswith(str(allowed_dir)):
        raise SecurityError(
            f"Model path {resolved} is outside allowed directory {allowed_dir}"
        )
    return resolved


class SecurityError(Exception):
    pass


def _load_model():
    """Load model, pipeline, and metadata from disk (once)."""
    global _model, _pipeline, _metadata

    model_path = _validate_model_path(_MODEL_PATH)

    if not model_path.exists():
        raise FileNotFoundError(
            "Trained model not found. "
            "Please run the training pipeline first (python -m ml.train)."
        )

    _verify_integrity(model_path)
    _model = joblib.load(model_path)

    if _PIPELINE_PATH.exists():
        pipeline_path = _validate_model_path(_PIPELINE_PATH)
        _verify_integrity(pipeline_path)
        _pipeline = joblib.load(pipeline_path)

    if _META_PATH.exists():
        meta_path = _validate_model_path(_META_PATH)
        _verify_integrity(meta_path)
        _metadata = joblib.load(meta_path)
    else:
        _metadata = {}


def predict_price(
    latitude: float,
    longitude: float,
    bhk: int,
    total_sqft: float,
    bath: int,
    balcony: int,
    availability: str,
    city: Optional[str] = None,
    locality: Optional[str] = None,
) -> dict:
    """Build a feature vector and return the model's predicted price (INR)."""
    global _model, _pipeline, _metadata

    if _model is None:
        _load_model()

    area_per_bhk = total_sqft / bhk if bhk > 0 else total_sqft
    bath_per_bhk = bath / bhk if bhk > 0 else 1.0

    features = {
        "bhk": bhk,
        "total_sqft": total_sqft,
        "bath": bath,
        "balcony": balcony,
        "latitude": latitude,
        "longitude": longitude,
        "availability_Ready To Move": 1 if availability.strip().lower() == "ready to move" else 0,
        "area_per_bhk": area_per_bhk,
        "bath_per_bhk": bath_per_bhk,
    }

    df = pd.DataFrame([features])

    if _pipeline is not None:
        X = _pipeline.transform(df)
    else:
        X = df

    prediction = _model.predict(X)[0]
    prediction = max(float(prediction), 0)

    model_name = _metadata.get("model_name", type(_model).__name__) if _metadata else type(_model).__name__

    return {
        "predicted_price": prediction,
        "model_name": model_name,
    }


def get_model_info() -> dict:
    """Return metadata about the loaded model."""
    global _model, _metadata

    if _model is None:
        _load_model()

    meta = _metadata or {}
    return {
        "model_name": meta.get("model_name", type(_model).__name__),
        "features": meta.get("features", []),
        "training_samples": meta.get("training_samples"),
        "metrics": meta.get("metrics"),
        "training_date": meta.get("training_date"),
    }
