"""
Probability Calibration Engine
==============================
Provides rigorous calibration for risk probability estimates:
- Platt Scaling (Sigmoid Logistic Calibration)
- Isotonic Non-Parametric Calibration
- Expected Calibration Error (ECE) computation
- Binned Reliability Curve generation
Ensures that a student given an 80% risk score truly has an empirical 80% likelihood of event.
"""

from typing import Dict, Any, List, Tuple
import numpy as np
from sklearn.calibration import CalibratedClassifierCV, calibration_curve


def compute_expected_calibration_error(y_true: np.ndarray, y_prob: np.ndarray, n_bins: int = 10) -> float:
    """Computes Expected Calibration Error (ECE) weighted across probability bins."""
    bin_edges = np.linspace(0, 1, n_bins + 1)
    bin_assignments = np.digitize(y_prob, bin_edges) - 1
    
    ece = 0.0
    n_total = len(y_true)

    for i in range(n_bins):
        bin_mask = bin_assignments == i
        bin_count = np.sum(bin_mask)
        if bin_count > 0:
            bin_acc = np.mean(y_true[bin_mask])
            bin_conf = np.mean(y_prob[bin_mask])
            ece += (bin_count / n_total) * abs(bin_acc - bin_conf)

    return float(ece)


def compute_reliability_curve(y_true: np.ndarray, y_prob: np.ndarray, n_bins: int = 10) -> List[Dict[str, float]]:
    """Computes empirical calibration points for plotting reliability curves."""
    prob_true, prob_pred = calibration_curve(y_true, y_prob, n_bins=n_bins, strategy="uniform")
    curve = []
    for pt, pp in zip(prob_true, prob_pred):
        curve.append({
            "mean_predicted_prob": round(float(pp), 4),
            "fraction_of_positives": round(float(pt), 4)
        })
    return curve


class ModelCalibrator:
    def __init__(self, method: str = "isotonic"):
        """
        method: 'isotonic' or 'sigmoid' (Platt scaling)
        """
        self.method = method
        self.calibrator = None

    def fit_calibrator(self, base_estimator, X_val: np.ndarray, y_val: np.ndarray):
        """Fits calibration wrapper on independent validation split."""
        self.calibrator = CalibratedClassifierCV(estimator=base_estimator, method=self.method, cv="prefit")
        self.calibrator.fit(X_val, y_val)
        return self.calibrator

    def predict_proba(self, X: np.ndarray) -> np.ndarray:
        if self.calibrator is None:
            raise RuntimeError("Calibrator has not been fitted.")
        return self.calibrator.predict_proba(X)[:, 1]
