"""
Model Benchmark Suite
=====================
Defines standardized model architectures for dropout risk estimation:
- Logistic Regression (Pipeline with StandardScaler, L2 penalty, balanced weights)
- Random Forest Classifier (Balanced class weights, robust depth)
- Extra Trees Classifier (Variance-reduced ensemble)
- Gradient Boosting Classifier (Non-linear additive trees)

Supports consistent class weighting and probability outputs.
"""

from typing import Dict, Any
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import StandardScaler
from sklearn.linear_model import LogisticRegression
from sklearn.ensemble import (
    RandomForestClassifier,
    ExtraTreesClassifier,
    GradientBoostingClassifier
)


def get_benchmark_models(random_state: int = 42) -> Dict[str, Any]:
    """Returns initialized benchmark candidate models."""
    return {
        "LogisticRegression": Pipeline([
            ("scaler", StandardScaler()),
            ("clf", LogisticRegression(
                penalty="l2",
                C=1.0,
                class_weight="balanced",
                solver="lbfgs",
                max_iter=2000,
                random_state=random_state
            ))
        ]),
        "RandomForest": RandomForestClassifier(
            n_estimators=100,
            max_depth=8,
            min_samples_split=5,
            class_weight="balanced",
            random_state=random_state,
            n_jobs=-1
        ),
        "ExtraTrees": ExtraTreesClassifier(
            n_estimators=100,
            max_depth=8,
            min_samples_split=5,
            class_weight="balanced",
            random_state=random_state,
            n_jobs=-1
        ),
        "GradientBoosting": GradientBoostingClassifier(
            n_estimators=100,
            learning_rate=0.08,
            max_depth=4,
            subsample=0.85,
            random_state=random_state
        )
    }
