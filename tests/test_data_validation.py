"""
Unit Tests for Data Validation & Leakage Detection
=================================================
"""

import pandas as pd
import numpy as np
from src.data.validation import DataQualityValidator
from src.data.leakage_detector import LeakageDetector


def test_data_quality_validator_passes():
    df = pd.DataFrame({
        "student_id": ["S1", "S2", "S3"],
        "school_id": ["SCH1", "SCH1", "SCH2"],
        "school_year": [2021, 2021, 2021],
        "term": [1, 1, 1],
        "grade_numeric": [85.0, 72.5, 90.0],
        "attendance_rate": [0.95, 0.88, 0.99],
        "is_dropout": [0, 1, 0]
    })
    validator = DataQualityValidator()
    report = validator.validate(df)
    assert report["passed"] is True
    assert len(report["issues"]) == 0


def test_data_quality_validator_catches_invalid_range():
    df = pd.DataFrame({
        "student_id": ["S1"],
        "school_id": ["SCH1"],
        "school_year": [2021],
        "term": [1],
        "grade_numeric": [125.0],  # Out of bounds (>100)
        "attendance_rate": [1.5],  # Out of bounds (>1.0)
        "is_dropout": [0]
    })
    validator = DataQualityValidator()
    report = validator.validate(df)
    assert report["passed"] is False
    assert len(report["issues"]) >= 2


def test_leakage_detector_catches_future_keyword():
    df = pd.DataFrame({
        "student_id": ["S1", "S2"],
        "is_dropout": [0, 1],
        "post_graduation_exam": [100, 20],
        "gpa_current": [80, 50]
    })
    detector = LeakageDetector()
    report = detector.audit_features(df, feature_cols=["post_graduation_exam", "gpa_current"], target_col="is_dropout")
    assert report["passed"] is False
    assert any(item["feature"] == "post_graduation_exam" for item in report["flagged_features"])


def test_leakage_detector_catches_target_correlation_leakage():
    # Perfectly correlated variable with target
    df = pd.DataFrame({
        "student_id": [f"S{i}" for i in range(100)],
        "is_dropout": [i % 2 for i in range(100)],
        "leaked_target_copy": [float(i % 2) for i in range(100)],
        "legit_gpa": [70.0 + (i % 10) for i in range(100)]
    })
    detector = LeakageDetector(max_allowed_target_corr=0.85)
    report = detector.audit_features(df, feature_cols=["leaked_target_copy", "legit_gpa"], target_col="is_dropout")
    assert report["passed"] is False
    assert any(item["feature"] == "leaked_target_copy" for item in report["suspicious_correlations"])
