"""
Top-K Policy & Model Evaluation Metrics
=======================================
Calculates intervention-capacity policy metrics as pioneered in DSSG El Salvador
and Bridgit Donnelly reference projects:
- Precision@K% (What fraction of prioritized students were actual dropouts?)
- Recall@K% (What fraction of all actual dropouts were successfully caught in top K%?)
- Lift@K% (How many times better is the model than random resource targeting?)
- ROC-AUC, PR-AUC, Brier Score, Balanced Accuracy
- Full capacity simulation curve from 1% to 50% intervention budget.
"""

from typing import Dict, Any, List
import numpy as np
import pandas as pd
from sklearn.metrics import (
    roc_auc_score,
    average_precision_score,
    brier_score_loss,
    precision_score,
    recall_score,
    f1_score,
    balanced_accuracy_score
)


def compute_topk_metrics(
    y_true: np.ndarray,
    y_prob: np.ndarray,
    k_percents: List[float] = [0.05, 0.10, 0.20]
) -> Dict[str, Any]:
    """
    Computes standard ML metrics alongside intervention capacity Top-K metrics.
    """
    y_true = np.asarray(y_true).astype(int)
    y_prob = np.asarray(y_prob).astype(float)
    n_samples = len(y_true)
    n_positives = int(np.sum(y_true))
    base_rate = float(n_positives / n_samples) if n_samples > 0 else 0.0

    # Sort descending by predicted probability
    order = np.argsort(-y_prob)
    y_true_sorted = y_true[order]

    # Standard metrics
    roc_auc = float(roc_auc_score(y_true, y_prob)) if len(np.unique(y_true)) > 1 else 0.5
    pr_auc = float(average_precision_score(y_true, y_prob)) if len(np.unique(y_true)) > 1 else 0.0
    brier = float(brier_score_loss(y_true, y_prob))
    
    # Binary predictions at default 0.5 threshold
    y_pred_default = (y_prob >= 0.5).astype(int)
    prec_default = float(precision_score(y_true, y_pred_default, zero_division=0))
    rec_default = float(recall_score(y_true, y_pred_default, zero_division=0))
    f1_default = float(f1_score(y_true, y_pred_default, zero_division=0))
    bal_acc = float(balanced_accuracy_score(y_true, y_pred_default))

    topk_results: Dict[str, Any] = {
        "n_samples": n_samples,
        "n_positives": n_positives,
        "base_rate": round(base_rate, 4),
        "roc_auc": round(roc_auc, 4),
        "pr_auc": round(pr_auc, 4),
        "brier_score": round(brier, 4),
        "precision": round(prec_default, 4),
        "recall": round(rec_default, 4),
        "f1_score": round(f1_default, 4),
        "balanced_accuracy": round(bal_acc, 4)
    }

    # Top-K calculations
    for k in k_percents:
        k_pct_int = int(round(k * 100))
        n_top = max(1, int(round(n_samples * k)))
        
        top_positives = int(np.sum(y_true_sorted[:n_top]))
        prec_at_k = float(top_positives / n_top)
        rec_at_k = float(top_positives / n_positives) if n_positives > 0 else 0.0
        lift_at_k = float(prec_at_k / base_rate) if base_rate > 0 else 1.0

        topk_results[f"precision_at_{k_pct_int}"] = round(prec_at_k, 4)
        topk_results[f"recall_at_{k_pct_int}"] = round(rec_at_k, 4)
        topk_results[f"lift_at_{k_pct_int}"] = round(lift_at_k, 4)

    # Generate capacity curve from 1% to 50%
    capacity_curve = []
    for pct in range(1, 51, 2):
        k_val = pct / 100.0
        n_top = max(1, int(round(n_samples * k_val)))
        top_pos = int(np.sum(y_true_sorted[:n_top]))
        prec = float(top_pos / n_top)
        rec = float(top_pos / n_positives) if n_positives > 0 else 0.0
        capacity_curve.append({
            "capacity_percent": pct,
            "students_reached": n_top,
            "dropouts_caught": top_pos,
            "precision": round(prec, 4),
            "recall": round(rec, 4)
        })

    topk_results["capacity_curve"] = capacity_curve
    return topk_results
