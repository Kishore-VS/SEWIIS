"""
Attendance & Engagement Feature Engineering
===========================================
Extracts multi-window attendance dynamics:
- Recent attendance rate (current term / 1y window)
- Long-term attendance mean & min (2y, 3y windows)
- Attendance slope / rate of decline
- Chronic absenteeism indicators (< 85% or < 90% attendance)
- Absence volatility & consecutive decline streaks
"""

from typing import Dict, List, Any
import numpy as np
from src.ml.features.temporal_trends import compute_linear_slope, compute_consecutive_drops, compute_volatility


def extract_attendance_features(student_history: List[Dict[str, Any]]) -> Dict[str, float]:
    """
    Extracts attendance features from historical records sorted by time up to cutoff T.
    """
    if not student_history:
        return {
            "attendance_rate_current": 0.95,
            "attendance_mean_2y": 0.95,
            "attendance_min_history": 0.95,
            "attendance_slope": 0.0,
            "attendance_volatility": 0.0,
            "attendance_consecutive_drops": 0,
            "is_chronically_absent": 0,
            "cumulative_absent_days": 0
        }

    rates = [float(rec.get("attendance_rate", 0.95)) for rec in student_history]
    abs_days = [int(rec.get("absent_days", 0)) for rec in student_history]

    rate_current = rates[-1]
    rates_2y = rates[-4:] if len(rates) >= 4 else rates

    is_chronic = 1 if rate_current < 0.85 else 0

    return {
        "attendance_rate_current": round(rate_current, 4),
        "attendance_mean_2y": round(float(np.mean(rates_2y)), 4),
        "attendance_min_history": round(float(np.min(rates)), 4),
        "attendance_slope": round(compute_linear_slope(rates), 4),
        "attendance_volatility": round(compute_volatility(rates), 4),
        "attendance_consecutive_drops": compute_consecutive_drops(rates),
        "is_chronically_absent": is_chronic,
        "cumulative_absent_days": int(np.sum(abs_days))
    }
