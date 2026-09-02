"""Model information endpoint."""

import logging

from fastapi import APIRouter, HTTPException

from backend.schemas import ModelInfoResponse
from backend.services.prediction import get_model_info

logger = logging.getLogger(__name__)
router = APIRouter()


@router.get("/model-info", response_model=ModelInfoResponse)
def model_info_endpoint():
    """Return metadata about the currently loaded model."""
    try:
        info = get_model_info()
        return info
    except FileNotFoundError:
        logger.exception("Model metadata not found")
        raise HTTPException(status_code=503, detail="Model information is not available.")
    except Exception:
        logger.exception("Failed to load model info")
        raise HTTPException(status_code=500, detail="Could not retrieve model information.")
