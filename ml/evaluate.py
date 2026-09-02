"""
Model evaluation utilities.
"""

import numpy as np
from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score


def evaluate_model(y_true: np.ndarray, y_pred: np.ndarray, model_name: str = "Model") -> dict:
    """
    Compute MAE, RMSE, R², and RMSPE for a set of predictions.

    RMSPE notes:
    - Actual prices of zero/near-zero are excluded from RMSPE computation
      to avoid division-by-zero / inflation.
    """
    mae = mean_absolute_error(y_true, y_pred)
    rmse = np.sqrt(mean_squared_error(y_true, y_pred))
    r2 = r2_score(y_true, y_pred)

    # RMSPE — exclude actuals below ₹1 Lakh (1e5) to avoid div/0
    mask = np.abs(y_true) > 1e5
    if mask.sum() > 0:
        pct_err = ((y_true[mask] - y_pred[mask]) / y_true[mask]) ** 2
        rmspe = np.sqrt(pct_err.mean()) * 100  # as percentage
    else:
        rmspe = float("nan")

    metrics = {
        "model_name": model_name,
        "MAE": round(mae, 2),
        "RMSE": round(rmse, 2),
        "R2": round(r2, 4),
        "RMSPE_%": round(rmspe, 2),
    }

    print(f"\n{'='*50}")
    print(f"  {model_name}")
    print(f"{'='*50}")
    print(f"  MAE    : INR {mae:,.0f}")
    print(f"  RMSE   : INR {rmse:,.0f}")
    print(f"  R2     : {r2:.4f}")
    print(f"  RMSPE  : {rmspe:.2f}%")
    print(f"{'='*50}\n")

    return metrics
