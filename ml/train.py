
import os
import sys
import datetime
from pathlib import Path

import joblib
import numpy as np
import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.linear_model import LinearRegression
from sklearn.ensemble import RandomForestRegressor
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.impute import SimpleImputer

try:
    from xgboost import XGBRegressor
    HAS_XGBOOST = True
except ImportError:
    HAS_XGBOOST = False
    print("[warn] xgboost not installed — skipping XGBoost model")

PROJECT_ROOT = Path(__file__).resolve().parent.parent
if str(PROJECT_ROOT) not in sys.path:
    sys.path.insert(0, str(PROJECT_ROOT))

from ml.preprocessing import load_dataset, clean_dataset
from ml.feature_engineering import engineer_features, select_features, FEATURE_COLUMNS
from ml.evaluate import evaluate_model


PROJECT_ROOT = Path(__file__).resolve().parent.parent
RAW_DATA_DIR = PROJECT_ROOT / "ml" / "data" / "raw"
PROCESSED_DATA_DIR = PROJECT_ROOT / "ml" / "data" / "processed"
MODEL_DIR = PROJECT_ROOT / "ml" / "model"

DATASET_PATH = RAW_DATA_DIR / "Bengaluru_House_Data.csv"


BENGALURU_LAT = 12.9716
BENGALURU_LON = 77.5946


def download_dataset():
    """
    Attempt to download the Bengaluru House Price dataset from multiple fallback mirrors.
    """
    import urllib.request

    urls = [
        "https://raw.githubusercontent.com/codebasics/py/master/DataCleaning/bhp.csv",
        "https://raw.githubusercontent.com/NikhilAdvani/Bangalore-House-Price-Prediction/master/Bengaluru_House_Data.csv",
        "https://raw.githubusercontent.com/satishgunjal/House-Price-Prediction-Project/master/Bengaluru_House_Data.csv",
    ]
    RAW_DATA_DIR.mkdir(parents=True, exist_ok=True)
    
    for url in urls:
        print(f"[download] Attempting download from: {url}")
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "Mozilla/5.0"})
            with urllib.request.urlopen(req) as response, open(DATASET_PATH, "wb") as out_file:
                out_file.write(response.read())
            print(f"[download] Successfully saved dataset to {DATASET_PATH}")
            return
        except Exception as exc:
            print(f"[download] Failed from {url}: {exc}")
            
    print(
        f"\n[ERROR] Could not download dataset from any mirror.\n"
        f"Please manually download 'Bengaluru_House_Data.csv' from Kaggle:\n"
        f"  https://www.kaggle.com/datasets/amitabhajoy/bengaluru-house-price-data\n"
        f"and place it at:\n"
        f"  {DATASET_PATH}\n"
    )
    sys.exit(1)


def main():
    
    
    if not DATASET_PATH.exists():
        download_dataset()

    if not DATASET_PATH.exists():
        print(f"[ERROR] Dataset not found at {DATASET_PATH}")
        sys.exit(1)

    df = load_dataset(str(DATASET_PATH))

    
   
    df = clean_dataset(df)

    
    if "latitude" not in df.columns:
        # Add slight noise so the feature isn't perfectly constant
        rng = np.random.default_rng(42)
        df["latitude"] = BENGALURU_LAT + rng.normal(0, 0.02, len(df))
        df["longitude"] = BENGALURU_LON + rng.normal(0, 0.02, len(df))

    
    df = engineer_features(df)

    # Save processed data for inspection
    PROCESSED_DATA_DIR.mkdir(parents=True, exist_ok=True)
    df.to_csv(PROCESSED_DATA_DIR / "cleaned_data.csv", index=False)
    print(f"[save] Processed data saved to {PROCESSED_DATA_DIR / 'cleaned_data.csv'}")

    # ------------------------------------------------------------------
    # 5. Select features & target
    # ------------------------------------------------------------------
    X, y = select_features(df, target="price_inr")

    # ------------------------------------------------------------------
    # 6. Train / test split
    # ------------------------------------------------------------------
    X_train, X_test, y_train, y_test = train_test_split(
        X, y, test_size=0.2, random_state=42
    )
    print(f"[split] Train: {X_train.shape}  |  Test: {X_test.shape}")

    # ------------------------------------------------------------------
    # 7. Preprocessing pipeline (impute + scale)
    # ------------------------------------------------------------------
    preprocessor = Pipeline([
        ("imputer", SimpleImputer(strategy="median")),
        ("scaler", StandardScaler()),
    ])

    X_train_processed = preprocessor.fit_transform(X_train)
    X_test_processed = preprocessor.transform(X_test)

    # ------------------------------------------------------------------
    # 8. Train models
    # ------------------------------------------------------------------
    models = {
        "Linear Regression": LinearRegression(),
        "Random Forest": RandomForestRegressor(
            n_estimators=200,
            max_depth=20,
            min_samples_split=5,
            random_state=42,
            n_jobs=-1,
        ),
    }

    if HAS_XGBOOST:
        models["XGBoost"] = XGBRegressor(
            n_estimators=300,
            max_depth=8,
            learning_rate=0.1,
            subsample=0.8,
            colsample_bytree=0.8,
            random_state=42,
            n_jobs=-1,
        )

    results = []
    trained_models = {}

    for name, model in models.items():
        print(f"\n[train] Training {name} ...")
        model.fit(X_train_processed, y_train)
        y_pred = model.predict(X_test_processed)
        metrics = evaluate_model(y_test.values, y_pred, model_name=name)
        results.append(metrics)
        trained_models[name] = model

    # ------------------------------------------------------------------
    # 9. Compare and select best model
    # ------------------------------------------------------------------
    results_df = pd.DataFrame(results)
    print("\n" + "=" * 60)
    print("  MODEL COMPARISON")
    print("=" * 60)
    print(results_df.to_string(index=False))
    print("=" * 60)

    best_idx = results_df["R2"].idxmax()
    best_name = results_df.loc[best_idx, "model_name"]
    best_model = trained_models[best_name]
    best_metrics = results[best_idx]

    print(f"\n[best] Best model: {best_name} (R2 = {best_metrics['R2']})")

    # ------------------------------------------------------------------
    # 10. Save artifacts
    # ------------------------------------------------------------------
    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    joblib.dump(best_model, MODEL_DIR / "best_model.pkl")
    joblib.dump(preprocessor, MODEL_DIR / "preprocessing_pipeline.pkl")

    metadata = {
        "model_name": best_name,
        "features": list(X.columns),
        "training_samples": len(X_train),
        "metrics": best_metrics,
        "training_date": datetime.datetime.now().isoformat(),
        "all_results": results,
    }
    joblib.dump(metadata, MODEL_DIR / "model_metadata.pkl")

    print(f"\n[save] Model saved to {MODEL_DIR / 'best_model.pkl'}")
    print(f"[save] Pipeline saved to {MODEL_DIR / 'preprocessing_pipeline.pkl'}")
    print(f"[save] Metadata saved to {MODEL_DIR / 'model_metadata.pkl'}")
    print("\nTraining complete!")


if __name__ == "__main__":
    main()
