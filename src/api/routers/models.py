"""
Models & Benchmark Router
=========================
Exposes model leaderboard, Top-K curves, calibration curves, and metrics.
"""

import json
import os
from typing import List, Dict, Any
from fastapi import APIRouter, HTTPException

router = APIRouter(prefix="/models", tags=["models"])

LEADERBOARD_JSON = "reports/model_leaderboard.json"
MONITORING_JSON = "reports/model_monitoring.json"


@router.get("/leaderboard")
def get_model_leaderboard():
    if not os.path.exists(LEADERBOARD_JSON):
        raise HTTPException(status_code=500, detail="Leaderboard report not found.")

    with open(LEADERBOARD_JSON, "r", encoding="utf-8") as f:
        leaderboard = json.load(f)

    return leaderboard


@router.get("/monitoring")
def get_monitoring_report():
    if not os.path.exists(MONITORING_JSON):
        raise HTTPException(status_code=500, detail="Monitoring report not found.")

    with open(MONITORING_JSON, "r", encoding="utf-8") as f:
        report = json.load(f)

    return report
