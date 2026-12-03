"""
Schools Router
==============
Provides endpoints for school-level performance, risk distribution,
and context indicators.
"""

import json
import os
from typing import List, Dict, Any
from fastapi import APIRouter, HTTPException
import pandas as pd
import numpy as np

from src.api.schemas import SchoolSummary

router = APIRouter(prefix="/schools", tags=["schools"])

SCHOOLS_PARQUET = "data/feature_store/canonical_schools.parquet"
STUDENTS_JSON = "data/feature_store/student_predictions.json"


@router.get("", response_model=List[SchoolSummary])
def list_schools():
    if not os.path.exists(SCHOOLS_PARQUET) or not os.path.exists(STUDENTS_JSON):
        raise HTTPException(status_code=500, detail="Data artifacts not found. Run pipeline first.")

    schools_df = pd.read_parquet(SCHOOLS_PARQUET)
    with open(STUDENTS_JSON, "r", encoding="utf-8") as f:
        students = json.load(f)

    students_by_school: Dict[str, List[Dict[str, Any]]] = {}
    for s in students:
        sch_id = s.get("school_id", "SCH_001")
        students_by_school.setdefault(sch_id, []).append(s)

    summaries = []
    for _, row in schools_df.iterrows():
        sid = str(row["school_id"])
        sch_students = students_by_school.get(sid, [])
        total_stus = len(sch_students)

        elevated_count = sum(1 for s in sch_students if s.get("risk_band") in ["ELEVATED", "HIGH", "CRITICAL"])
        urgent_count = sum(1 for s in sch_students if s.get("urgency_band") in ["HIGH", "CRITICAL"])
        avg_risk = float(np.mean([s.get("predicted_risk", 0.0) for s in sch_students])) if total_stus > 0 else 0.0
        
        avg_att = float(np.mean([s.get("metrics_snapshot", {}).get("attendance_rate_current", 0.95) for s in sch_students])) if total_stus > 0 else 0.95
        avg_gpa = float(np.mean([s.get("metrics_snapshot", {}).get("gpa_current", 70.0) for s in sch_students])) if total_stus > 0 else 70.0

        summaries.append(SchoolSummary(
            school_id=sid,
            name=str(row["name"]),
            region=str(row.get("region", "URBAN")),
            urban_rural=str(row.get("urban_rural", "URBAN")),
            student_count=int(row.get("student_count", total_stus or 500)),
            teacher_count=int(row.get("teacher_count", 35)),
            resource_index=float(row.get("resource_index", 0.5)),
            elevated_risk_count=elevated_count,
            urgent_count=urgent_count,
            avg_risk=round(avg_risk, 4),
            avg_attendance=round(avg_att, 4),
            avg_gpa=round(avg_gpa, 2)
        ))

    return summaries


@router.get("/{school_id}")
def get_school_detail(school_id: str):
    schools = list_schools()
    school = next((s for s in schools if s.school_id == school_id), None)
    if not school:
        raise HTTPException(status_code=404, detail=f"School {school_id} not found")

    with open(STUDENTS_JSON, "r", encoding="utf-8") as f:
        students = json.load(f)

    sch_stus = [s for s in students if s.get("school_id") == school_id]

    return {
        "school": school,
        "student_count_in_model": len(sch_stus),
        "students": sch_stus[:50]
    }
