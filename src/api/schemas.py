"""
Pydantic API Schemas
====================
Defines API request/response models for FastAPI backend.
"""

from typing import List, Dict, Any, Optional
from pydantic import BaseModel, Field


class FactorDetail(BaseModel):
    feature: str
    display_name: str
    value: float
    population_mean: float
    attribution_weight: float
    direction: str
    summary: str


class RecommendationItem(BaseModel):
    category: str
    title: str
    description: str
    match_score: float
    estimated_cost: float
    capacity_type: str
    trigger_reasons: List[str]


class StudentSummary(BaseModel):
    student_id: str
    school_id: str
    gender: str
    ethnicity: str
    socioeconomic_status: str
    cutoff_year: int
    predicted_risk: float
    risk_band: str
    urgency_score: float
    urgency_band: str
    action_window: str
    explanation_text: str
    gpa_current: float
    attendance_rate_current: float
    failed_courses: int
    suspensions: int
    top_risk_factors: List[FactorDetail] = []
    top_protective_factors: List[FactorDetail] = []
    recommendations: List[RecommendationItem] = []


class StudentListResponse(BaseModel):
    total_count: int
    page: int
    page_size: int
    students: List[StudentSummary]


class CounterfactualRequest(BaseModel):
    target_attendance_rate: Optional[float] = Field(default=None, ge=0.0, le=1.0)
    target_gpa: Optional[float] = Field(default=None, ge=0.0, le=100.0)
    failed_courses_reduction: Optional[int] = Field(default=None, ge=0)


class CounterfactualResponse(BaseModel):
    original_risk: float
    projected_risk: float
    risk_reduction: float
    applied_modifications: Dict[str, Any]
    disclaimer: str


class SchoolSummary(BaseModel):
    school_id: str
    name: str
    region: str
    urban_rural: str
    student_count: int
    teacher_count: int
    resource_index: float
    elevated_risk_count: int
    urgent_count: int
    avg_risk: float
    avg_attendance: float
    avg_gpa: float


class DistrictSummary(BaseModel):
    total_students: int
    total_schools: int
    elevated_risk_students: int
    urgent_students: int
    average_district_risk: float
    risk_distribution: Dict[str, int]
    urgency_distribution: Dict[str, int]
    top_district_risk_drivers: List[Dict[str, Any]]
    champion_model_name: str
    champion_model_prec_10: float


class OptimizationRequest(BaseModel):
    total_budget: float = 50000.0
    capacities: Optional[Dict[str, int]] = None


class OptimizationResponse(BaseModel):
    total_students_evaluated: int
    total_budget_limit: float
    naive_strategy: Dict[str, Any]
    optimized_strategy: Dict[str, Any]
    allocated_students_sample: List[Dict[str, Any]]
