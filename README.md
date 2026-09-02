# 🏠 India Property Intelligence

> **AI-powered live-location property price estimation for India**

A full-stack machine learning application that uses your browser's GPS coordinates, reverse-geocodes them into an Indian locality, and predicts property prices in **Indian Rupees (₹)** using a trained ML pipeline.

---

## ✨ Features

- **Live GPS Location** — Detects your coordinates via the HTML5 Geolocation API
- **Reverse Geocoding** — Identifies locality, city, state using OpenStreetMap Nominatim
- **Interactive Map** — Leaflet.js map showing your position with accuracy circle
- **ML Price Prediction** — Trained on the Bengaluru House Price dataset
- **Multi-Model Comparison** — Linear Regression vs Random Forest vs XGBoost
- **Indian Currency Formatting** — Results in ₹, Lakhs, and Crores
- **Modern UI** — Glassmorphism dark theme with premium aesthetics
- **Privacy-First** — Location data is not stored permanently

---

## 🏗 Architecture

```
house_price-prediction/
├── frontend/           # HTML/CSS/JS single-page app
│   ├── index.html
│   ├── style.css
│   └── script.js
├── backend/            # FastAPI REST API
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
├── ml/                 # Machine learning pipeline
│   ├── preprocessing.py
│   ├── feature_engineering.py
│   ├── train.py
│   ├── evaluate.py
│   ├── data/raw/
│   ├── data/processed/
│   └── model/
├── tests/
├── requirements.txt
└── README.md
```

---

## 🛠 Technology Stack

| Layer       | Technology                          |
|-------------|-------------------------------------|
| Frontend    | HTML5, CSS3, JavaScript, Leaflet.js |
| Backend     | Python, FastAPI, Uvicorn            |
| ML          | Scikit-learn, XGBoost, Pandas, NumPy|
| Geocoding   | Geopy, OpenStreetMap Nominatim      |
| Serialisation | Joblib                            |

---

## 📊 Dataset

This project uses the **Bengaluru House Price Dataset** from Kaggle:

📥 [Download from Kaggle](https://www.kaggle.com/datasets/amitabhajoy/bengaluru-house-price-data)

Place the CSV as: `ml/data/raw/Bengaluru_House_Data.csv`

The training script will also attempt to auto-download it from a GitHub mirror.

### Expected columns:
`area_type`, `availability`, `location`, `size`, `society`, `total_sqft`, `bath`, `balcony`, `price`

---

## 🚀 Installation & Setup

### 1. Clone / Navigate to the project

```bash
cd house_price-prediction
```

### 2. Create a virtual environment

```bash
python -m venv venv
venv\Scripts\activate      # Windows
# source venv/bin/activate # macOS/Linux
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Create environment config

```bash
copy .env.example .env     # Windows
# cp .env.example .env     # macOS/Linux
```

### 5. Train the ML model

```bash
python -m ml.train
```

This will:
- Download/load the Bengaluru House Price dataset
- Clean and preprocess the data
- Engineer features
- Train Linear Regression, Random Forest, and XGBoost
- Compare models and save the best one to `ml/model/`

### 6. Start the backend server

```bash
uvicorn backend.main:app --reload --host 0.0.0.0 --port 8000
```

### 7. Open the application

Visit: **http://localhost:8000**

The frontend is served as static files by FastAPI.

---

## 🔌 API Documentation

### Health Check
```
GET /health
→ { "status": "ok" }
```

### Reverse Geocoding
```
POST /api/location/reverse
Body: { "latitude": 12.97, "longitude": 77.59 }
→ { "city": "Bengaluru", "state": "Karnataka", ... }
```

### Price Prediction
```
POST /api/predict
Body: { "latitude": 12.97, "longitude": 77.59, "bhk": 3, "total_sqft": 1500, "bath": 2, "balcony": 1, "availability": "Ready to move" }
→ { "predicted_price_lakh": 85.5, "predicted_price_crore": 0.855, ... }
```

### Model Info
```
GET /api/model-info
→ { "model_name": "XGBoost", "features": [...], "metrics": {...} }
```

---

## 🌐 Geolocation Requirements

- Browser must support the **HTML5 Geolocation API**
- User must **grant location permission** when prompted
- HTTPS is required in production (geolocation is blocked on insecure origins)
- For local development, `localhost` is treated as a secure context

---

## 📡 Nominatim Usage

This project uses OpenStreetMap's Nominatim service for reverse geocoding.

**Usage policy compliance:**
- Rate limited to 1 request/second
- Results cached in memory (LRU cache, 256 entries)
- Custom user-agent string configured
- No bulk geocoding

---

## 📈 Model Evaluation

Models are compared on the test set using:

| Metric | Description |
|--------|-------------|
| MAE    | Mean Absolute Error |
| RMSE   | Root Mean Squared Error |
| R²     | Coefficient of Determination |
| RMSPE  | Root Mean Squared Percentage Error (excluding near-zero actuals) |

The best model is selected by highest R² on the validation set.

---

## ⚠️ Limitations

- Predictions depend on the quality and recency of training data
- Real estate prices change over time — this model uses a static dataset
- The Bengaluru dataset may not generalise well to other cities
- GPS coordinates alone cannot capture every neighbourhood characteristic
- This is an **estimate**, not an official property valuation
- Actual market prices depend on factors not represented in the dataset

---

## 🔒 Privacy

- Location data is used **only** for property estimation
- Coordinates are **not permanently stored**
- No user data is collected or tracked
- HTTPS recommended for production deployment

---

## 🔮 Future Extensions

- Multi-city support (Mumbai, Delhi, Chennai, Hyderabad)
- Rent prediction mode
- Price heatmaps on the map
- Historical price trends
- Nearby amenities (schools, hospitals, metro)
- User authentication & saved searches
- Database persistence
- Time-series price forecasting

---

## 📄 License

This project is for educational and demonstration purposes.

---

*Built with ❤️ using FastAPI, Scikit-learn, XGBoost, and Leaflet.js*
