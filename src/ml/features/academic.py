"""
Academic Feature Engineering
============================
Extracts multi-window academic indicators:
- Recent GPA (1y window)
- Historical GPA mean, min, max (2y, 3y windows)
- GPA trend slope and consecutive drops
- Cumulative failed courses count
- Grade repetition flags
"""

from typing import Dict, List, Any
import numpy as np
from src.ml.features.temporal_trends import compute_linear_slope, compute_consecutive_drops, compute_volatility


def extract_academic_features(student_history: List[Dict[str, Any]]) -> Dict[str, float]:
    """
    Extracts academic features from historical records sorted by time up to cutoff T.
    """
    if not student_history:
        return {
            "gpa_current": 70.0,
            "gpa_mean_2y": 70.0,
            "gpa_mean_3y": 70.0,
            "gpa_min_history": 70.0,
            "gpa_max_history": 70.0,
            "gpa_slope": 0.0,
            "gpa_volatility": 0.0,
            "gpa_consecutive_drops": 0,
            "cumulative_failed_courses": 0,
            "cumulative_repeats": 0,
            "failed_courses_current_year": 0
        }

    gpas = [float(rec.get("grade_numeric", 70.0)) for rec in student_history]
    failed_counts = [int(rec.get("failed_courses", 0)) for rec in student_history]
    repeats = [int(rec.get("is_repeated", 0)) for rec in student_history]

    # Current year/term
    gpa_current = gpas[-1]
    # Windows
    gpas_2y = gpas[-4:] if len(gpas) >= 4 else gpas
    gpas_3y = gpas[-6:] if len(gpas) >= 6 else gpas

    return {
        "gpa_current": round(gpa_current, 2),
        "gpa_mean_2y": round(float(np.mean(gpas_2y)), 2),
        "gpa_mean_3y": round(float(np.mean(gpas_3y)), 2),
        "gpa_min_history": round(float(np.min(gpas)), 2),
        "gpa_max_history": round(float(np.max(gpas)), 2),
        "gpa_slope": round(compute_linear_slope(gpas), 4),
        "gpa_volatility": round(compute_volatility(gpas), 4),
        "gpa_consecutive_drops": compute_consecutive_drops(gpas),
        "cumulative_failed_courses": int(np.sum(failed_counts)),
        "cumulative_repeats": int(np.sum(repeats)),
        "failed_courses_current_year": failed_counts[-1] if failed_counts else 0
    }
