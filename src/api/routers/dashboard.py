"""
Executive Dashboard Summary Router
==================================
Provides district-level KPIs, risk distribution breakdown, and priority metrics.
"""

import json
import os
from fastapi import APIRouter, HTTPException
import numpy as np

from src.api.schemas import DistrictSummary

router = APIRouter(prefix="/dashboard", tags=["dashboard"])

STUDENTS_JSON = "data/feature_store/student_predictions.json"
LEADERBOARD_JSON = "reports/model_leaderboard.json"


@router.get("/summary", response_model=DistrictSummary)
def get_dashboard_summary():
    if not os.path.exists(STUDENTS_JSON):
        raise HTTPException(status_code=500, detail="Student dataset not found.")

    with open(STUDENTS_JSON, "r", encoding="utf-8") as f:
        students = json.load(f)

    total_stus = len(students)
    schools = set(s.get("school_id") for s in students)
    
    elevated_count = sum(1 for s in students if s.get("risk_band") in ["ELEVATED", "HIGH", "CRITICAL"])
    urgent_count = sum(1 for s in students if s.get("urgency_band") in ["HIGH", "CRITICAL"])
    avg_risk = float(np.mean([s.get("predicted_risk", 0.0) for s in students])) if total_stus > 0 else 0.0

    risk_dist = {"LOW": 0, "MODERATE": 0, "HIGH": 0, "CRITICAL": 0}
    urgency_dist = {"LOW": 0, "MODERATE": 0, "HIGH": 0, "CRITICAL": 0}

    for s in students:
        rb = s.get("risk_band", "LOW")
        ub = s.get("urgency_band", "LOW")
        risk_dist[rb] = risk_dist.get(rb, 0) + 1
        urgency_dist[ub] = urgency_dist.get(ub, 0) + 1

    # Aggregate top district risk drivers
    driver_counts = {}
    for s in students:
        for rf in s.get("top_risk_factors", []):
            dname = rf.get("display_name", rf.get("feature"))
            driver_counts[dname] = driver_counts.get(dname, 0) + 1

    sorted_drivers = sorted(
        [{"driver": k, "affected_students": v, "percentage": round((v / total_stus) * 100, 1)} for k, v in driver_counts.items()],
        key=lambda x: -x["affected_students"]
    )[:6]

    champion_name = "ExtraTrees"
    champion_prec10 = 0.88
    if os.path.exists(LEADERBOARD_JSON):
        with open(LEADERBOARD_JSON, "r", encoding="utf-8") as f:
            lb = json.load(f)
            if lb:
                best = max(lb, key=lambda x: x.get("precision_at_10", 0.0))
                champion_name = best.get("model_name", "ExtraTrees")
                champion_prec10 = best.get("precision_at_10", 0.88)

    return DistrictSummary(
        total_students=total_stus,
        total_schools=len(schools),
        elevated_risk_students=elevated_count,
        urgent_students=urgent_count,
        average_district_risk=round(avg_risk, 4),
        risk_distribution=risk_dist,
        urgency_distribution=urgency_dist,
        top_district_risk_drivers=sorted_drivers,
        champion_model_name=champion_name,
        champion_model_prec_10=round(champion_prec10, 4)
    )
