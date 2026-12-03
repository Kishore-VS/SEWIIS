"""
Intervention Recommendation Engine
==================================
Evaluates individual student profiles and feature vectors against intervention
eligibility rules to generate personalized, ranked intervention recommendations.
"""

from typing import List, Dict, Any
import numpy as np
import pandas as pd
from src.data.canonical_schema import InterventionCategory
from src.intervention.rules import INTERVENTION_REGISTRY, InterventionRule


class InterventionRecommendationEngine:
    def __init__(self):
        self.registry = {r.category: r for r in INTERVENTION_REGISTRY}

    def recommend_for_student(
        self,
        student_features: pd.Series,
        predicted_risk: float,
        urgency_score: float
    ) -> List[Dict[str, Any]]:
        """
        Generates ranked intervention recommendations based on student performance signals.
        """
        recommendations: List[Dict[str, Any]] = []

        gpa_slope = float(student_features.get("gpa_slope", 0.0))
        gpa_current = float(student_features.get("gpa_current", 70.0))
        failed_courses = int(student_features.get("failed_courses_current_year", 0)) + int(student_features.get("cumulative_failed_courses", 0))
        
        att_rate = float(student_features.get("attendance_rate_current", 0.95))
        att_slope = float(student_features.get("attendance_slope", 0.0))
        
        suspensions = int(student_features.get("total_suspensions", 0))
        infractions = int(student_features.get("total_infractions", 0))
        
        mobility = int(student_features.get("total_mobility", 0))
        ses = str(student_features.get("socioeconomic_status", "MIDDLE"))
        repeats = int(student_features.get("cumulative_repeats", 0))

        # 1. Check Academic Tutoring
        if gpa_current < 65.0 or gpa_slope < -0.5 or failed_courses > 0:
            rule = self.registry[InterventionCategory.ACADEMIC_TUTORING]
            match_score = (
                (max(0.0, (70.0 - gpa_current) / 30.0) * 0.4) +
                (min(1.0, failed_courses * 0.25) * 0.4) +
                (predicted_risk * 0.2)
            )
            recommendations.append(self._build_rec(rule, match_score, [
                f"Current GPA ({gpa_current:.1f}) below proficiency benchmark",
                f"{failed_courses} cumulative course failure(s)"
            ]))

        # 2. Check Attendance Outreach
        if att_rate < 0.88 or att_slope < -0.02:
            rule = self.registry[InterventionCategory.ATTENDANCE_OUTREACH]
            match_score = (
                (max(0.0, (0.95 - att_rate) / 0.3) * 0.5) +
                (max(0.0, -att_slope * 2.0) * 0.3) +
                (urgency_score * 0.2)
            )
            recommendations.append(self._build_rec(rule, match_score, [
                f"Attendance rate ({att_rate*100:.1f}%) is in danger zone",
                f"Negative attendance trajectory ({att_slope:.3f}/term)"
            ]))

        # 3. Check Counselor Mentoring
        if suspensions > 0 or infractions >= 2 or predicted_risk >= 0.70:
            rule = self.registry[InterventionCategory.COUNSELOR_MENTORING]
            match_score = (
                (min(1.0, suspensions * 0.4 + infractions * 0.2) * 0.6) +
                (urgency_score * 0.4)
            )
            recommendations.append(self._build_rec(rule, match_score, [
                f"{suspensions} disciplinary suspension(s) and {infractions} infraction(s)",
                "Elevated distress score requiring social-emotional counseling"
            ]))

        # 4. Check Transport & Material Aid
        if (ses == "LOW" and (att_rate < 0.90 or mobility > 0)) or mobility >= 2:
            rule = self.registry[InterventionCategory.TRANSPORT_MATERIAL_AID]
            match_score = (
                (0.5 if ses == "LOW" else 0.0) +
                (min(0.5, mobility * 0.25))
            )
            recommendations.append(self._build_rec(rule, match_score, [
                "Economic/transit barrier identified affecting attendance",
                f"Student experienced {mobility} school transfer(s)"
            ]))

        # 5. Check Family Engagement
        if repeats > 0 or (att_rate < 0.85 and gpa_current < 65.0):
            rule = self.registry[InterventionCategory.FAMILY_ENGAGEMENT]
            match_score = (
                (min(1.0, repeats * 0.4) * 0.5) +
                (predicted_risk * 0.5)
            )
            recommendations.append(self._build_rec(rule, match_score, [
                f"Student has repeated {repeats} grade level(s)",
                "Multi-factor academic and attendance risk profile"
            ]))

        # Sort recommendations by match_score descending
        recommendations = sorted(recommendations, key=lambda x: -x["match_score"])
        return recommendations

    def _build_rec(self, rule: InterventionRule, match_score: float, trigger_reasons: List[str]) -> Dict[str, Any]:
        return {
            "category": rule.category.value,
            "title": rule.title,
            "description": rule.description,
            "match_score": round(float(np.clip(match_score, 0.0, 1.0)), 3),
            "estimated_cost": rule.estimated_cost,
            "capacity_type": rule.unit_capacity_type,
            "trigger_reasons": trigger_reasons
        }
