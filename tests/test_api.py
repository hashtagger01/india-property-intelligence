"""
Integration tests for FastAPI endpoints and prediction pipeline.
"""

from fastapi.testclient import TestClient
from backend.main import app

client = TestClient(app)


def test_health_check():
    response = client.get("/health")
    assert response.status_code == 200
    assert response.json()["status"] == "ok"


def test_model_info():
    response = client.get("/api/model-info")
    assert response.status_code == 200
    data = response.json()
    assert "model_name" in data
    assert "features" in data
    assert len(data["features"]) == 9


def test_reverse_geocode_fallback():
    response = client.post(
        "/api/location/reverse",
        json={"latitude": 12.9716, "longitude": 77.5946},
    )
    assert response.status_code == 200
    data = response.json()
    assert data["latitude"] == 12.9716
    assert data["longitude"] == 77.5946


def test_predict_endpoint():
    payload = {
        "latitude": 12.9716,
        "longitude": 77.5946,
        "bhk": 3,
        "total_sqft": 1500,
        "bath": 2,
        "balcony": 1,
        "availability": "Ready to move",
    }
    response = client.post("/api/predict", json=payload)
    assert response.status_code == 200
    data = response.json()
    assert "predicted_price_inr" in data
    assert data["predicted_price_inr"] > 0
    assert "predicted_price_lakh" in data
    assert "predicted_price_crore" in data
    assert data["price_per_sqft"] > 0


def test_predict_invalid_input():
    payload = {
        "latitude": 12.9716,
        "longitude": 77.5946,
        "bhk": 0,  # Invalid BHK < 1
        "total_sqft": -500,  # Invalid negative area
        "bath": 1,
        "balcony": 0,
        "availability": "Ready to move",
    }
    response = client.post("/api/predict", json=payload)
    assert response.status_code == 422  # Pydantic validation error
