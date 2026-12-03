"""
Fairness & Subgroup Disparity Router
====================================
Exposes demographic fairness audits, TPR/FPR parity, and disparity ratios.
"""

import json
import os
from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/fairness", tags=["fairness"])

FAIRNESS_JSON = "reports/fairness_report.json"
DATA_QUALITY_JSON = "reports/data_quality_report.json"


@router.get("/report")
def get_fairness_report():
    if not os.path.exists(FAIRNESS_JSON):
        raise HTTPException(status_code=500, detail="Fairness report not found.")

    with open(FAIRNESS_JSON, "r", encoding="utf-8") as f:
        report = json.load(f)

    return report


@router.get("/data-quality")
def get_data_quality_report():
    if not os.path.exists(DATA_QUALITY_JSON):
        raise HTTPException(status_code=500, detail="Data quality report not found.")

    with open(DATA_QUALITY_JSON, "r", encoding="utf-8") as f:
        report = json.load(f)

    return report
