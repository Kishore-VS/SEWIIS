"""
Unit Tests for Temporal Features & Optimization
==============================================
"""

import pandas as pd
import numpy as np
from src.ml.features.temporal_trends import compute_linear_slope, compute_consecutive_drops
from src.ml.features.academic import extract_academic_features
from src.ml.features.attendance import extract_attendance_features
from src.ml.metrics_topk import compute_topk_metrics
from src.optimization.resource_optimizer import DistrictResourceOptimizer


def test_temporal_trend_calculus():
    # Deteriorating GPA sequence: 90, 80, 70, 60
    declining = [90.0, 80.0, 70.0, 60.0]
    slope = compute_linear_slope(declining)
    assert slope < 0.0
    assert abs(slope - (-10.0)) < 1e-4

    drops = compute_consecutive_drops(declining)
    assert drops == 3

    improving = [60.0, 70.0, 80.0]
    assert compute_linear_slope(improving) > 0.0
    assert compute_consecutive_drops(improving) == 0


def test_academic_and_attendance_feature_extraction():
    student_records = [
        {"grade_numeric": 85.0, "failed_courses": 0, "is_repeated": 0, "attendance_rate": 0.95, "absent_days": 3},
        {"grade_numeric": 75.0, "failed_courses": 1, "is_repeated": 0, "attendance_rate": 0.88, "absent_days": 7},
        {"grade_numeric": 60.0, "failed_courses": 2, "is_repeated": 1, "attendance_rate": 0.75, "absent_days": 15}
    ]

    acad_feats = extract_academic_features(student_records)
    assert acad_feats["gpa_current"] == 60.0
    assert acad_feats["gpa_slope"] < 0.0
    assert acad_feats["cumulative_failed_courses"] == 3
    assert acad_feats["cumulative_repeats"] == 1

    att_feats = extract_attendance_features(student_records)
    assert att_feats["attendance_rate_current"] == 0.75
    assert att_feats["is_chronically_absent"] == 1
    assert att_feats["attendance_slope"] < 0.0


def test_topk_metrics_computation():
    y_true = np.array([1, 1, 1, 0, 0, 0, 0, 0, 0, 0])  # 3 positives out of 10 (base rate 30%)
    y_prob = np.array([0.9, 0.8, 0.7, 0.6, 0.5, 0.4, 0.3, 0.2, 0.1, 0.05])
    
    metrics = compute_topk_metrics(y_true, y_prob, k_percents=[0.10, 0.20, 0.30])
    assert metrics["roc_auc"] == 1.0
    assert metrics["precision_at_10"] == 1.0
    assert metrics["recall_at_10"] == round(1/3, 4)
    assert metrics["precision_at_30"] == 1.0
    assert metrics["recall_at_30"] == 1.0


def test_resource_optimizer_efficiency_gain():
    students = [
        {
            "student_id": f"S{i}",
            "school_id": "SCH_001",
            "predicted_risk": 0.3 + (i * 0.05),
            "urgency_score": 0.4 + (i * 0.04),
            "recommendations": [{
                "category": "ACADEMIC_TUTORING",
                "capacity_type": "tutoring_slots",
                "estimated_cost": 150.0,
                "match_score": 0.85
            }]
        }
        for i in range(10)
    ]
    optimizer = DistrictResourceOptimizer()
    res = optimizer.optimize_allocation(students, resource_capacities={"tutoring_slots": 5}, total_budget=1000.0)
    
    assert res["optimized_strategy"]["students_served"] > 0
    assert res["optimized_strategy"]["budget_spent"] <= 1000.0
