"""
Explainability & Attribution Engine (XAI)
=========================================
Extracts local and global model explanations:
- Dual-direction attribution: Isolates Top Risk Drivers (increasing risk) and Top Protective Buffers (reducing risk).
- Population context comparison (e.g. comparing student metric against cohort mean).
- Counterfactual scenario projection: "What if attendance improves to 85%?"
- Non-stigmatizing natural language explanations.
"""

from typing import Dict, Any, List, Optional
import numpy as np
import pandas as pd


FEATURE_DISPLAY_NAMES = {
    "gpa_current": "Current GPA",
    "gpa_mean_2y": "Two-Year Historical GPA",
    "gpa_slope": "GPA Trajectory Slope",
    "gpa_consecutive_drops": "Consecutive GPA Drops",
    "cumulative_failed_courses": "Cumulative Failed Courses",
    "failed_courses_current_year": "Failed Courses This Year",
    "cumulative_repeats": "Grade Repetitions",
    "attendance_rate_current": "Current Attendance Rate",
    "attendance_mean_2y": "Two-Year Attendance Rate",
    "attendance_slope": "Attendance Decline Slope",
    "attendance_consecutive_drops": "Consecutive Attendance Drops",
    "is_chronically_absent": "Chronic Absenteeism Flag",
    "cumulative_absent_days": "Cumulative Absent Days",
    "total_suspensions": "Disciplinary Suspensions",
    "total_infractions": "Behavioral Infractions",
    "total_mobility": "School Transfers / Mobility",
    "school_resource_index": "School Resource Index",
    "student_teacher_ratio": "Student-Teacher Ratio",
    "ses_index": "Socioeconomic Indicator"
}


class StudentExplainer:
    def __init__(self, model, feature_names: List[str], baseline_stats: Optional[Dict[str, float]] = None):
        self.model = model
        self.feature_names = feature_names
        self.baseline_stats = baseline_stats or {}

    def explain_student(self, feature_vector: pd.Series, predicted_prob: float) -> Dict[str, Any]:
        """
        Computes feature contributions, separating risk-elevating and protective factors.
        """
        x_vals = feature_vector[self.feature_names].values.astype(float)
        
        # Calculate feature attributions using model weights or tree surrogate perturbation
        attributions = self._compute_attributions(x_vals)

        risk_factors = []
        protective_factors = []

        for feat_name, attr_val in zip(self.feature_names, attributions):
            raw_val = float(feature_vector.get(feat_name, 0.0))
            display_name = FEATURE_DISPLAY_NAMES.get(feat_name, feat_name)
            pop_mean = self.baseline_stats.get(feat_name, raw_val)

            factor_item = {
                "feature": feat_name,
                "display_name": display_name,
                "value": round(raw_val, 3),
                "population_mean": round(pop_mean, 3),
                "attribution_weight": round(float(attr_val), 4),
                "direction": "INCREASES_RISK" if attr_val > 0 else "DECREASES_RISK",
                "summary": self._format_factor_text(feat_name, raw_val, attr_val > 0)
            }

            if attr_val > 0.01:
                risk_factors.append(factor_item)
            elif attr_val < -0.01:
                protective_factors.append(factor_item)

        # Sort by magnitude of attribution
        risk_factors = sorted(risk_factors, key=lambda x: -x["attribution_weight"])[:5]
        protective_factors = sorted(protective_factors, key=lambda x: x["attribution_weight"])[:5]

        return {
            "predicted_risk_probability": round(predicted_prob, 4),
            "top_risk_factors": risk_factors,
            "top_protective_factors": protective_factors,
            "explanation_text": self._generate_holistic_explanation(predicted_prob, risk_factors, protective_factors)
        }

    def simulate_counterfactual(
        self,
        feature_vector: pd.Series,
        modifications: Dict[str, float]
    ) -> Dict[str, Any]:
        """
        Simulates model prediction under hypothetical intervention improvements.
        Clearly labeled as a model-based scenario projection.
        """
        modified_vec = feature_vector.copy()
        for k, v in modifications.items():
            if k in modified_vec:
                modified_vec[k] = v

        x_vals_orig = feature_vector[self.feature_names].values.astype(float).reshape(1, -1)
        x_vals_mod = modified_vec[self.feature_names].values.astype(float).reshape(1, -1)

        prob_orig = float(self.model.predict_proba(x_vals_orig)[0, 1])
        prob_mod = float(self.model.predict_proba(x_vals_mod)[0, 1])

        return {
            "original_risk": round(prob_orig, 4),
            "projected_risk": round(prob_mod, 4),
            "risk_reduction": round(max(0.0, prob_orig - prob_mod), 4),
            "applied_modifications": modifications,
            "disclaimer": "This is a model-based hypothetical scenario and does not guarantee deterministic real-world outcomes."
        }

    def _compute_attributions(self, x_vals: np.ndarray) -> np.ndarray:
        """Computes directional linear/tree surrogate attributions."""
        effective_model = self.model
        if hasattr(self.model, "named_steps") and "clf" in self.model.named_steps:
            effective_model = self.model.named_steps["clf"]

        if hasattr(effective_model, "coef_"):
            coefs = effective_model.coef_[0]
            # Standardized perturbation from mean
            means = np.array([self.baseline_stats.get(f, 0.0) for f in self.feature_names])
            return (x_vals - means) * coefs
        elif hasattr(effective_model, "feature_importances_"):
            importances = effective_model.feature_importances_
            # Direction inferred from domain semantics
            negative_impact_features = ["gpa_slope", "attendance_rate_current", "attendance_mean_2y", "gpa_current", "school_resource_index"]
            attributions = []
            for feat, imp, val in zip(self.feature_names, importances, x_vals):
                mean_val = self.baseline_stats.get(feat, val)
                dev = val - mean_val
                if feat in negative_impact_features:
                    attr = -imp * (dev / (abs(mean_val) + 1e-5))
                else:
                    attr = imp * (dev / (abs(mean_val) + 1e-5))
                attributions.append(attr)
            return np.array(attributions)
        else:
            return np.zeros(len(self.feature_names))

    def _format_factor_text(self, feature: str, value: float, is_risk: bool) -> str:
        if feature == "attendance_rate_current":
            return f"Current attendance rate ({value*100:.1f}%) is {'below target' if is_risk else 'strong'}."
        elif feature == "attendance_slope":
            return f"Attendance has shown a downward trend ({value:.3f}/term)." if is_risk else "Attendance trend is stable or improving."
        elif feature == "gpa_current":
            return f"Current academic score ({value:.1f}) is {'under threshold' if is_risk else 'satisfactory'}."
        elif feature == "gpa_slope":
            return f"Academic performance declining over time ({value:.2f}/term)." if is_risk else "Academic performance improving."
        elif feature == "failed_courses_current_year":
            return f"{int(value)} failed course(s) in current year."
        elif feature == "cumulative_repeats":
            return f"{int(value)} prior grade repetition(s)."
        elif feature == "total_suspensions":
            return f"{int(value)} disciplinary suspension(s) on record."
        elif feature == "school_resource_index":
            return f"School institutional resource index ({value:.2f})."
        return f"{FEATURE_DISPLAY_NAMES.get(feature, feature)} value of {value:.2f}."

    def _generate_holistic_explanation(self, prob: float, risk_factors: List[Dict], protective_factors: List[Dict]) -> str:
        risk_level_str = "Elevated" if prob >= 0.50 else "Moderate" if prob >= 0.25 else "Low"
        top_risks = ", ".join(f['display_name'] for f in risk_factors[:2]) if risk_factors else "None noted"
        top_prots = ", ".join(f['display_name'] for f in protective_factors[:2]) if protective_factors else "None noted"

        return (
            f"Student currently presents {risk_level_str} predicted risk ({prob*100:.1f}%). "
            f"Primary factors associated with elevated risk include {top_risks}. "
            f"Key protective buffers supporting the student include {top_prots}."
        )
