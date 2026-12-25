# India Property Intelligence

Full-stack geolocation and machine learning application that detects browser GPS coordinates, reverse-geocodes them into an Indian locality via OpenStreetMap Nominatim, and estimates property prices in INR using models trained on `10,376` cleaned Bengaluru residential records.

## Architecture

```mermaid
flowchart LR
    UI["Browser Leaflet.js Map & Form<br/>(HTML5 Geolocation)"] --> API["Hardened FastAPI Backend<br/>(CORS + Security Headers)"]
    API --> Geo["Nominatim Geocoder<br/>(1 req/s Rate Limit + 256 LRU Cache)"]
    API --> Pred["Random Forest Pipeline<br/>(SHA-256 Verified Artifacts)"]
    Geo & Pred --> Out["INR / Lakhs / Crores Valuation"]
```

## Measured Model Evaluation (`ml/model/model_metadata.pkl`)

Evaluated across `10,376` cleaned training samples with 9 engineered features (`bhk`, `total_sqft`, `bath`, `balcony`, `latitude`, `longitude`, `availability_Ready To Move`, `area_per_bhk`, `bath_per_bhk`):

| Model | R² | MAE (INR) | RMSE (INR) | RMSPE (%) |
| :--- | :---: | :---: | :---: | :---: |
| **Random Forest (Selected)** | **0.6946** | **₹32.35L** (`3,235,041.62`) | **₹66.51L** (`6,651,365.88`) | **42.61%** |
| XGBoost | 0.6846 | ₹33.29L (`3,328,960.21`) | ₹67.59L (`6,759,244.30`) | 43.57% |
| Linear Regression | 0.6478 | ₹37.51L (`3,751,273.80`) | ₹71.43L (`7,142,649.65`) | 49.63% |

## Security & Privacy Controls

- **Hardened FastAPI Server:** Enforces explicit CORS methods/headers and HTTP security headers (`X-Content-Type-Options: nosniff`, `X-Frame-Options: DENY`, `Referrer-Policy`, `Permissions-Policy`) while serving static frontend assets.
- **Model Artifact Integrity:** Tracks SHA-256 sidecar checksums (`ml/sign_models.py`, `*.pkl.sha256`) before loading serialized `joblib` model pipelines.
- **No Persistent Coordinate Storage:** Reverse geocoding executes ephemerally with a 256-entry LRU cache and 1 req/s upstream Nominatim rate cap; user coordinates are never stored in a database.

## Project Structure

```text
india-property-intelligence/
├── frontend/               # HTML/CSS/JS single-page UI + Leaflet map
├── backend/                # FastAPI REST API + security middleware & geocoding LRU
├── ml/                     # Cleaning, feature engineering, training, SHA-256 signing & models
├── tests/                  # FastAPI TestClient integration suite (5 tests)
├── requirements.txt
└── vercel.json
```

## Local Setup & Testing

```bash
python -m venv venv
# Windows: venv\Scripts\activate | macOS/Linux: source venv/bin/activate
pip install -r requirements.txt

# Train pipeline (reads/downloads Bengaluru_House_Data.csv)
python -m ml.train

# Start FastAPI + static UI at http://127.0.0.1:8000
uvicorn backend.main:app --reload --host 127.0.0.1 --port 8000

# Run API integration tests
pytest -v
```

## API Endpoints

- `GET /health` — Service health status
- `POST /api/location/reverse` — Reverse-geocode `{ "latitude", "longitude" }`
- `POST /api/predict` — Predict price in INR / Lakhs / Crores from property parameters and coordinates
- `GET /api/model-info` — Active model metadata (`Random Forest`, features, `MAE`, `RMSE`, `R²`, `RMSPE`)

## Limitations

- Trained on historical Bengaluru housing records; predictions outside Bengaluru or for rapid market shifts are rough baselines only.
- Nominatim public API enforces a strict 1 request/second rate limit.

## Author

Abhinav Kumar — B.Tech CSE (Cybersecurity), Quantum University  
[GitHub](https://github.com/hashtagger01) · [Portfolio](https://abhinav-cyber-portfolio.vercel.app/)
