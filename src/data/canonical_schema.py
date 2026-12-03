"""
Canonical Educational Data Schema
=================================
Defines the standard entities, schemas, and validation rules for the
Student Early Warning & Intervention Intelligence System.
All raw datasets from different jurisdictions and references are mapped
to this canonical representation before entering the feature store and ML pipeline.
"""

from datetime import date
from enum import Enum
from typing import Dict, List, Optional
from pydantic import BaseModel, Field, field_validator


class RiskBand(str, Enum):
    LOW = "LOW"
    MODERATE = "MODERATE"
    ELEVATED = "ELEVATED"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"


class UrgencyBand(str, Enum):
    LOW = "LOW"
    MODERATE = "MODERATE"
    HIGH = "HIGH"
    CRITICAL = "CRITICAL"


class StudentStatus(str, Enum):
    ENROLLED = "ENROLLED"
    ON_TRACK = "ON_TRACK"
    RETAINED = "RETAINED"
    DROPPED_OUT = "DROPPED_OUT"
    GRADUATED = "GRADUATED"
    TRANSFERRED = "TRANSFERRED"


class InterventionCategory(str, Enum):
    ACADEMIC_TUTORING = "ACADEMIC_TUTORING"
    ATTENDANCE_OUTREACH = "ATTENDANCE_OUTREACH"
    COUNSELOR_MENTORING = "COUNSELOR_MENTORING"
    TRANSPORT_MATERIAL_AID = "TRANSPORT_MATERIAL_AID"
    FAMILY_ENGAGEMENT = "FAMILY_ENGAGEMENT"


# --- Canonical Entity Models ---

class School(BaseModel):
    school_id: str
    name: str
    school_type: str = "HIGH_SCHOOL"
    region: str = "URBAN"
    urban_rural: str = "URBAN"
    student_count: int = Field(default=500, ge=1)
    teacher_count: int = Field(default=30, ge=1)
    resource_index: float = Field(default=0.5, ge=0.0, le=1.0)
    latitude: Optional[float] = None
    longitude: Optional[float] = None


class Student(BaseModel):
    student_id: str
    school_id: str
    gender: str = "UNKNOWN"
    ethnicity: str = "UNKNOWN"
    socioeconomic_status: str = "MIDDLE"  # LOW, MIDDLE, HIGH
    first_language: str = "ENGLISH"
    special_education: bool = False
    admission_year: int = Field(default=2020, ge=1990, le=2030)
    cohort_year: int = Field(default=2020, ge=1990, le=2030)
    birth_year: Optional[int] = None


class AcademicRecord(BaseModel):
    student_id: str
    school_id: str
    school_year: int
    term: int = Field(default=1, ge=1, le=4)
    subject_code: str
    subject_name: str
    grade_numeric: float = Field(ge=0.0, le=100.0)
    credits_attempted: float = 1.0
    credits_earned: float = 1.0
    is_passed: bool = True
    is_repeated: bool = False

    @field_validator("grade_numeric")
    def validate_grade(cls, v):
        if v < 0 or v > 100:
            raise ValueError(f"Grade numeric {v} must be between 0 and 100")
        return v


class AttendanceRecord(BaseModel):
    student_id: str
    school_id: str
    school_year: int
    term: int = Field(default=1, ge=1, le=4)
    enrolled_days: int = Field(ge=1)
    present_days: int = Field(ge=0)
    unexcused_absences: int = Field(default=0, ge=0)
    excused_absences: int = Field(default=0, ge=0)
    attendance_rate: float = Field(ge=0.0, le=1.0)

    @field_validator("attendance_rate")
    def validate_rate(cls, v, info):
        if v < 0.0 or v > 1.0:
            raise ValueError("Attendance rate must be between 0.0 and 1.0")
        return v


class BehaviorRecord(BaseModel):
    student_id: str
    school_id: str
    school_year: int
    term: int = Field(default=1, ge=1, le=4)
    infractions_count: int = Field(default=0, ge=0)
    suspensions_count: int = Field(default=0, ge=0)
    counselor_referrals: int = Field(default=0, ge=0)


class LongitudinalOutcome(BaseModel):
    student_id: str
    prediction_year: int
    outcome_year: int
    status: StudentStatus
    is_dropout: int = Field(ge=0, le=1)
