"""
Students Router
==============
Provides endpoints for student risk explorer, student 360 profile, explanations,
historical trajectory, and counterfactual intervention simulations.
"""

import json
import os
import pickle
from typing import Optional, List, Dict, Any
from fastapi import APIRouter, HTTPException, Query
import pandas as pd
import numpy as np

from src.api.schemas import StudentListResponse, StudentSummary, CounterfactualRequest, CounterfactualResponse

router = APIRouter(prefix="/students", tags=["students"])

DATA_PATH = "data/feature_store/student_predictions.json"
MODEL_PATH = "data/feature_store/champion_model.pkl"
TIMELINE_PATH = "data/feature_store/canonical_timeline.parquet"


def load_students_data() -> List[Dict[str, Any]]:
    if not os.path.exists(DATA_PATH):
        raise HTTPException(status_code=500, detail="Student prediction dataset not found. Run training pipeline first.")
    with open(DATA_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


@router.get("", response_model=StudentListResponse)
def list_students(
    page: int = Query(default=1, ge=1),
    page_size: int = Query(default=25, ge=1, le=100),
    school_id: Optional[str] = None,
    risk_band: Optional[str] = None,
    urgency_band: Optional[str] = None,
    search: Optional[str] = None,
    sort_by: str = Query(default="predicted_risk", pattern="^(predicted_risk|urgency_score|gpa_current|attendance_rate_current)$"),
    sort_order: str = Query(default="desc", pattern="^(asc|desc)$")
):
    students = load_students_data()

    # Filtering
    filtered = students
    if school_id:
        filtered = [s for s in filtered if s.get("school_id") == school_id]
    if risk_band:
        filtered = [s for s in filtered if s.get("risk_band") == risk_band.upper()]
    if urgency_band:
        filtered = [s for s in filtered if s.get("urgency_band") == urgency_band.upper()]
    if search:
        search_lower = search.lower()
        filtered = [s for s in filtered if search_lower in s.get("student_id", "").lower()]

    # Sorting
    reverse = sort_order == "desc"
    filtered = sorted(filtered, key=lambda x: x.get(sort_by, 0.0) if sort_by in x else x.get("metrics_snapshot", {}).get(sort_by, 0.0), reverse=reverse)

    total_count = len(filtered)
    start_idx = (page - 1) * page_size
    end_idx = start_idx + page_size
    paginated = filtered[start_idx:end_idx]

    # Convert to response format
    result_items = []
    for s in paginated:
        snap = s.get("metrics_snapshot", {})
        result_items.append(StudentSummary(
            student_id=s["student_id"],
            school_id=s["school_id"],
            gender=s.get("gender", "UNKNOWN"),
            ethnicity=s.get("ethnicity", "UNKNOWN"),
            socioeconomic_status=s.get("socioeconomic_status", "MIDDLE"),
            cutoff_year=s.get("cutoff_year", 2022),
            predicted_risk=s["predicted_risk"],
            risk_band=s["risk_band"],
            urgency_score=s["urgency_score"],
            urgency_band=s["urgency_band"],
            action_window=s["action_window"],
            explanation_text=s.get("explanation_text", ""),
            gpa_current=snap.get("gpa_current", 70.0),
            attendance_rate_current=snap.get("attendance_rate_current", 0.95),
            failed_courses=snap.get("failed_courses", 0),
            suspensions=snap.get("suspensions", 0),
            top_risk_factors=s.get("top_risk_factors", []),
            top_protective_factors=s.get("top_protective_factors", []),
            recommendations=s.get("recommendations", [])
        ))

    return StudentListResponse(
        total_count=total_count,
        page=page,
        page_size=page_size,
        students=result_items
    )


@router.get("/{student_id}")
def get_student_profile(student_id: str):
    students = load_students_data()
    student = next((s for s in students if s["student_id"] == student_id), None)
    if not student:
        raise HTTPException(status_code=404, detail=f"Student {student_id} not found")

    # Load history if available
    history = []
    if os.path.exists(TIMELINE_PATH):
        timeline_df = pd.read_parquet(TIMELINE_PATH)
        stu_df = timeline_df[timeline_df["student_id"] == student_id].sort_values(["school_year", "term"])
        history = stu_df.to_dict("records")

    return {
        "profile": student,
        "historical_timeline": history
    }


@router.post("/{student_id}/counterfactual", response_model=CounterfactualResponse)
def simulate_counterfactual(student_id: str, req: CounterfactualRequest):
    students = load_students_data()
    student = next((s for s in students if s["student_id"] == student_id), None)
    if not student:
        raise HTTPException(status_code=404, detail=f"Student {student_id} not found")

    if not os.path.exists(MODEL_PATH):
        raise HTTPException(status_code=500, detail="Champion model artifact not found.")

    with open(MODEL_PATH, "rb") as f:
        model_pack = pickle.load(f)

    calibrator = model_pack["calibrator"]
    feature_cols = model_pack["feature_cols"]
    baseline_stats = model_pack["baseline_stats"]

    # Construct baseline feature vector
    x_orig = np.array([baseline_stats.get(col, 0.0) for col in feature_cols], dtype=float)
    
    # Update known fields from student snapshot
    snap = student.get("metrics_snapshot", {})
    if "gpa_current" in feature_cols:
        x_orig[feature_cols.index("gpa_current")] = snap.get("gpa_current", 70.0)
    if "attendance_rate_current" in feature_cols:
        x_orig[feature_cols.index("attendance_rate_current")] = snap.get("attendance_rate_current", 0.95)
    if "failed_courses_current_year" in feature_cols:
        x_orig[feature_cols.index("failed_courses_current_year")] = snap.get("failed_courses", 0)

    # Make modified copy
    x_mod = x_orig.copy()
    mods_applied = {}

    if req.target_attendance_rate is not None and "attendance_rate_current" in feature_cols:
        idx = feature_cols.index("attendance_rate_current")
        x_mod[idx] = req.target_attendance_rate
        mods_applied["attendance_rate"] = f"{snap.get('attendance_rate_current', 0.9)*100:.1f}% -> {req.target_attendance_rate*100:.1f}%"

    if req.target_gpa is not None and "gpa_current" in feature_cols:
        idx = feature_cols.index("gpa_current")
        x_mod[idx] = req.target_gpa
        mods_applied["gpa"] = f"{snap.get('gpa_current', 70):.1f} -> {req.target_gpa:.1f}"

    if req.failed_courses_reduction is not None and "failed_courses_current_year" in feature_cols:
        idx = feature_cols.index("failed_courses_current_year")
        current_f = snap.get("failed_courses", 0)
        new_f = max(0, current_f - req.failed_courses_reduction)
        x_mod[idx] = new_f
        mods_applied["failed_courses"] = f"{current_f} -> {new_f}"

    prob_orig = float(calibrator.predict_proba(x_orig.reshape(1, -1))[0])
    prob_mod = float(calibrator.predict_proba(x_mod.reshape(1, -1))[0])
    risk_reduc = max(0.0, prob_orig - prob_mod)

    return CounterfactualResponse(
        original_risk=round(prob_orig, 4),
        projected_risk=round(prob_mod, 4),
        risk_reduction=round(risk_reduc, 4),
        applied_modifications=mods_applied,
        disclaimer="This is a model-based hypothetical scenario and does not guarantee deterministic real-world outcomes."
    )
