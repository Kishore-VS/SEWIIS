"""
Resource Optimization Router
============================
Provides dynamic constrained resource allocation optimization under district budgets.
"""

import json
import os
from fastapi import APIRouter, HTTPException

from src.api.schemas import OptimizationRequest, OptimizationResponse
from src.optimization.resource_optimizer import DistrictResourceOptimizer

router = APIRouter(prefix="/allocation", tags=["allocation"])

STUDENTS_JSON = "data/feature_store/student_predictions.json"


@router.post("/optimize", response_model=OptimizationResponse)
def run_optimization(req: OptimizationRequest):
    if not os.path.exists(STUDENTS_JSON):
        raise HTTPException(status_code=500, detail="Student dataset not found.")

    with open(STUDENTS_JSON, "r", encoding="utf-8") as f:
        students = json.load(f)

    optimizer = DistrictResourceOptimizer()
    results = optimizer.optimize_allocation(
        student_records=students,
        resource_capacities=req.capacities,
        total_budget=req.total_budget
    )

    return OptimizationResponse(
        total_students_evaluated=results["total_students_evaluated"],
        total_budget_limit=results["total_budget_limit"],
        naive_strategy=results["naive_strategy"],
        optimized_strategy=results["optimized_strategy"],
        allocated_students_sample=results["allocated_students_sample"]
    )
