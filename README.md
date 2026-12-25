# India Property Intelligence

Full-stack geolocation and machine learning application that detects the user's browser GPS coordinates, reverse-geocodes them into an Indian locality via OpenStreetMap Nominatim, and estimates property prices in INR using models trained on the Bengaluru House Price dataset.

## Features

- **Browser Geolocation:** Captures user coordinates via the HTML5 Geolocation API and renders an interactive Leaflet.js map.
- **Reverse Geocoding:** Resolves latitude and longitude to locality, city, and state using Nominatim with a 1 req/s rate limit and a 256-entry LRU cache.
- **Multi-Model Training Pipeline:** Evaluates Linear Regression, Random Forest, and XGBoost on cleaned housing features (`total_sqft`, `bhk`, `bath`, `balcony`, `location`) and exports the highest-scoring model by validation R².
- **Hardened FastAPI Server:** Enforces strict CORS methods/headers and HTTP security headers (`X-Content-Type-Options`, `X-Frame-Options: DENY`, `Referrer-Policy`, `Permissions-Policy`) while serving static frontend assets.
- **Indian Currency Formatting:** Outputs predictions in ₹, Lakhs, and Crores without storing user coordinates persistently.

## Project Structure

```text
india-property-intelligence/
├── frontend/               # HTML/CSS/JS single-page UI + Leaflet map
│   ├── index.html
│   ├── style.css
│   └── script.js
├── backend/                # FastAPI REST API + security middleware
│   ├── main.py
│   ├── schemas.py
│   ├── routes/
│   │   ├── health.py
│   │   ├── location.py
│   │   ├── prediction.py
│   │   └── model_info.py
│   └── services/
│       ├── geocoding.py
│       └── prediction.py
├── ml/                     # Data cleaning, feature engineering, training & evaluation
│   ├── preprocessing.py
│   ├── feature_engineering.py
│   ├── train.py
│   └── evaluate.py
├── tests/
├── requirements.txt
└── vercel.json
```

## Tech Stack

| Layer | Technologies |
| :--- | :--- |
| Frontend | HTML5, CSS3, JavaScript, Leaflet.js |
| Backend | Python, FastAPI, Uvicorn, Pydantic |
| ML Pipeline | Scikit-learn, XGBoost, Pandas, NumPy, Joblib |
| Geocoding | Geopy, OpenStreetMap Nominatim |

## Local Setup

1. Create and activate a virtual environment:
   ```bash
   python -m venv venv
   venv\Scripts\activate      # Windows
   # source venv/bin/activate # macOS/Linux
   ```

2. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Copy the environment template:
   ```bash
   copy .env.example .env     # Windows
   # cp .env.example .env     # macOS/Linux
   ```

4. Train and save the ML pipeline (automatically fetches `Bengaluru_House_Data.csv` or reads it from `ml/data/raw/`):
   ```bash
   python -m ml.train
   ```

5. Start the API and static frontend:
   ```bash
   uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
   ```
   Open `http://localhost:8000` in your browser (HTTPS is required outside `localhost` for HTML5 Geolocation).

## API Endpoints

- `GET /health` — Service health status
- `POST /api/location/reverse` — Reverse-geocode `{ "latitude", "longitude" }`
- `POST /api/predict` — Predict price in INR/Lakhs/Crores from property parameters and coordinates
- `GET /api/model-info` — Active model name, features, and evaluation metrics (`MAE`, `RMSE`, `R²`, `RMSPE`)

## Limitations

- Trained on historical Bengaluru housing records; predictions outside Bengaluru or for current market shifts are rough estimates only.
- Nominatim free-tier usage is rate-limited to 1 request per second.

## License

For educational and demonstration purposes.
