"""
Intervention Rules & Eligibility Engine
=======================================
Maps quantitative risk drivers and student indicators to specific, actionable,
evidence-based educational intervention categories.
"""

from typing import List, Dict, Any
import pandas as pd
from src.data.canonical_schema import InterventionCategory


class InterventionRule:
    def __init__(
        self,
        category: InterventionCategory,
        title: str,
        description: str,
        estimated_cost: float,
        unit_capacity_type: str,
        priority_weight: float
    ):
        self.category = category
        self.title = title
        self.description = description
        self.estimated_cost = estimated_cost
        self.unit_capacity_type = unit_capacity_type  # e.g. "tutor_slots", "counselor_hours", "transport_grants", "family_liaisons"
        self.priority_weight = priority_weight


INTERVENTION_REGISTRY = [
    InterventionRule(
        category=InterventionCategory.ACADEMIC_TUTORING,
        title="Targeted Academic Tutoring & Subject Mentoring",
        description="Individualized 1-on-1 and small group academic tutoring in core subjects.",
        estimated_cost=150.0,
        unit_capacity_type="tutoring_slots",
        priority_weight=1.2
    ),
    InterventionRule(
        category=InterventionCategory.ATTENDANCE_OUTREACH,
        title="Direct Attendance Outreach & Case Management",
        description="Daily attendance check-ins, transportation barrier audits, and home contact.",
        estimated_cost=75.0,
        unit_capacity_type="attendance_outreach_hours",
        priority_weight=1.4
    ),
    InterventionRule(
        category=InterventionCategory.COUNSELOR_MENTORING,
        title="Social-Emotional & Behavioral Counseling",
        description="Weekly structured counselor mentoring sessions addressing behavioral and social-emotional challenges.",
        estimated_cost=200.0,
        unit_capacity_type="counselor_hours",
        priority_weight=1.3
    ),
    InterventionRule(
        category=InterventionCategory.TRANSPORT_MATERIAL_AID,
        title="Transportation & Learning Material Subsidies",
        description="Provision of monthly transit passes, uniform assistance, and educational supplies.",
        estimated_cost=100.0,
        unit_capacity_type="material_grants",
        priority_weight=1.1
    ),
    InterventionRule(
        category=InterventionCategory.FAMILY_ENGAGEMENT,
        title="Family & Caregiver Collaborative Partnership",
        description="Structured multi-stakeholder family meetings and bilingual family liaison support.",
        estimated_cost=120.0,
        unit_capacity_type="family_liaison_hours",
        priority_weight=1.0
    )
]
