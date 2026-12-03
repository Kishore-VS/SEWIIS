"""
Interventions Router
====================
Provides endpoints for assigning, listing, and tracking the status of
student intervention programs throughout their lifecycle.
"""

import json
import os
import uuid
from datetime import datetime, timezone
from typing import Optional, List, Dict, Any
from fastapi import APIRouter, HTTPException, Query
from pydantic import BaseModel, Field

router = APIRouter(prefix="/interventions", tags=["interventions"])

ASSIGNMENTS_PATH = "data/feature_store/intervention_assignments.json"

VALID_STATUSES = ["ASSIGNED", "IN_PROGRESS", "MONITORING", "COMPLETED", "CANCELLED"]

STATUS_TRANSITIONS = {
    "ASSIGNED": ["IN_PROGRESS", "CANCELLED"],
    "IN_PROGRESS": ["MONITORING", "CANCELLED"],
    "MONITORING": ["COMPLETED", "CANCELLED"],
    "COMPLETED": [],
    "CANCELLED": [],
}


# --- Schemas ---

class AssignInterventionRequest(BaseModel):
    student_id: str
    category: str
    title: str
    match_score: float = Field(ge=0.0, le=1.0)


class UpdateStatusRequest(BaseModel):
    status: str


class InterventionAssignment(BaseModel):
    id: str
    student_id: str
    category: str
    title: str
    match_score: float
    status: str
    assigned_at: str
    updated_at: str


# --- Persistence Helpers ---

def _load_assignments() -> List[Dict[str, Any]]:
    if not os.path.exists(ASSIGNMENTS_PATH):
        return []
    with open(ASSIGNMENTS_PATH, "r", encoding="utf-8") as f:
        return json.load(f)


def _save_assignments(assignments: List[Dict[str, Any]]) -> None:
    os.makedirs(os.path.dirname(ASSIGNMENTS_PATH), exist_ok=True)
    with open(ASSIGNMENTS_PATH, "w", encoding="utf-8") as f:
        json.dump(assignments, f, indent=2, ensure_ascii=False)


# --- Endpoints ---

@router.get("", response_model=List[InterventionAssignment])
def list_interventions(
    student_id: Optional[str] = None,
    status: Optional[str] = None,
):
    """List all intervention assignments, optionally filtered."""
    assignments = _load_assignments()

    if student_id:
        assignments = [a for a in assignments if a["student_id"] == student_id]
    if status:
        assignments = [a for a in assignments if a["status"] == status.upper()]

    # Most recent first
    assignments = sorted(assignments, key=lambda x: x.get("updated_at", ""), reverse=True)
    return assignments


@router.post("/assign", response_model=InterventionAssignment, status_code=201)
def assign_intervention(req: AssignInterventionRequest):
    """Assign an intervention program to a student."""
    assignments = _load_assignments()

    # Prevent duplicate active assignment of same category for same student
    existing = [
        a for a in assignments
        if a["student_id"] == req.student_id
        and a["category"] == req.category
        and a["status"] not in ("COMPLETED", "CANCELLED")
    ]
    if existing:
        raise HTTPException(
            status_code=409,
            detail=f"Student {req.student_id} already has an active '{req.category}' intervention."
        )

    now = datetime.now(timezone.utc).isoformat()
    record = {
        "id": str(uuid.uuid4())[:8],
        "student_id": req.student_id,
        "category": req.category,
        "title": req.title,
        "match_score": req.match_score,
        "status": "ASSIGNED",
        "assigned_at": now,
        "updated_at": now,
    }

    assignments.append(record)
    _save_assignments(assignments)
    return record


@router.patch("/{assignment_id}/status", response_model=InterventionAssignment)
def update_intervention_status(assignment_id: str, req: UpdateStatusRequest):
    """Advance or cancel an intervention's status."""
    new_status = req.status.upper()
    if new_status not in VALID_STATUSES:
        raise HTTPException(status_code=400, detail=f"Invalid status '{new_status}'. Valid: {VALID_STATUSES}")

    assignments = _load_assignments()
    record = next((a for a in assignments if a["id"] == assignment_id), None)
    if not record:
        raise HTTPException(status_code=404, detail=f"Intervention assignment '{assignment_id}' not found.")

    allowed = STATUS_TRANSITIONS.get(record["status"], [])
    if new_status not in allowed:
        raise HTTPException(
            status_code=422,
            detail=f"Cannot transition from '{record['status']}' to '{new_status}'. Allowed: {allowed}"
        )

    record["status"] = new_status
    record["updated_at"] = datetime.now(timezone.utc).isoformat()
    _save_assignments(assignments)
    return record
