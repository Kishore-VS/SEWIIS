"""
Urgency & Time-to-Off-Track Survival Estimator
==============================================
Decouples overall risk probability from temporal urgency.
Calculates:
- Acute deterioration velocity (GPA collapse rate + attendance steep decline)
- Urgency Score [0.0, 1.0]
- Urgency Band (CRITICAL, HIGH, MODERATE, LOW)
- Action Window Estimation (Immediate / Within 30 days / Current Term / Next Academic Year)
"""

from typing import Dict, Any, List
import numpy as np
import pandas as pd
from src.data.canonical_schema import UrgencyBand


class UrgencyEstimator:
    def __init__(self):
        pass

    def estimate_urgency(
        self,
        predicted_risk: float,
        student_features: pd.Series
    ) -> Dict[str, Any]:
        """
        Calculates urgency score combining predicted risk level with acute deterioration rate.
        """
        gpa_slope = float(student_features.get("gpa_slope", 0.0))
        att_slope = float(student_features.get("attendance_slope", 0.0))
        current_att = float(student_features.get("attendance_rate_current", 0.95))
        failed_now = int(student_features.get("failed_courses_current_year", 0))
        gpa_drops = int(student_features.get("gpa_consecutive_drops", 0))
        att_drops = int(student_features.get("attendance_consecutive_drops", 0))

        # Velocity components (negative slope indicates decline)
        gpa_velocity_penalty = max(0.0, -gpa_slope) * 0.04
        att_velocity_penalty = max(0.0, -att_slope) * 1.5
        streak_penalty = (gpa_drops + att_drops) * 0.06
        failed_penalty = min(0.35, failed_now * 0.10)
        attendance_crisis = 0.25 if current_att < 0.80 else (0.10 if current_att < 0.88 else 0.0)

        raw_urgency = (
            (predicted_risk * 0.40) +
            gpa_velocity_penalty +
            att_velocity_penalty +
            streak_penalty +
            failed_penalty +
            attendance_crisis
        )
        urgency_score = float(np.clip(raw_urgency, 0.0, 1.0))

        # Determine band
        if urgency_score >= 0.70 or (predicted_risk >= 0.75 and current_att < 0.80):
            band = UrgencyBand.CRITICAL
            window = "Immediate (Within 1-2 weeks)"
            rationale = "Acute multi-indicator deterioration requiring immediate counselor outreach."
        elif urgency_score >= 0.45 or predicted_risk >= 0.60:
            band = UrgencyBand.HIGH
            window = "High Priority (Within 30 days)"
            rationale = "Elevated risk combined with persistent negative performance trajectory."
        elif urgency_score >= 0.25 or predicted_risk >= 0.35:
            band = UrgencyBand.MODERATE
            window = "Mid-Term Review (Within 60 days)"
            rationale = "Emerging risk signals; student should be placed on active monitoring caseload."
        else:
            band = UrgencyBand.LOW
            window = "Regular Academic Cycle"
            rationale = "Performance indicators within normal baseline parameters."

        return {
            "urgency_score": round(urgency_score, 4),
            "urgency_band": band.value,
            "recommended_action_window": window,
            "urgency_rationale": rationale,
            "velocity_factors": {
                "gpa_decline_velocity": round(gpa_slope, 4),
                "attendance_decline_velocity": round(att_slope, 4),
                "consecutive_drop_streak": gpa_drops + att_drops,
                "current_term_failures": failed_now
            }
        }
