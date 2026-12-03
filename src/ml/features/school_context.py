"""
School & Contextual Feature Engineering
=======================================
Extracts hierarchical school-level and regional context indicators:
- School resource index
- School historical attendance mean (leave-one-out to avoid target leakage)
- Student-to-teacher ratio
- School mobility rate
"""

from typing import Dict, Any
import pandas as pd


def extract_school_context_features(
    student_record: Dict[str, Any],
    school_info: Dict[str, Any]
) -> Dict[str, float]:
    """
    Extracts school-level context features.
    """
    student_count = float(school_info.get("student_count", 800))
    teacher_count = float(school_info.get("teacher_count", 50))
    st_ratio = student_count / max(1.0, teacher_count)
    res_index = float(school_info.get("resource_index", 0.5))

    return {
        "school_resource_index": round(res_index, 3),
        "student_teacher_ratio": round(st_ratio, 2),
        "is_urban_school": 1 if school_info.get("urban_rural") == "URBAN" else 0
    }
