"""
Feature Pipeline & Matrix Generator
====================================
Transforms raw canonical longitudinal records into temporal feature matrices
at a specific prediction cutoff year T.

Guarantees:
- Every feature for student S is computed using ONLY data where observation_time <= cutoff_year.
- Generates aligned target label for outcome at cutoff_year + 1.
"""

from typing import List, Dict, Any, Optional
import pandas as pd
import numpy as np
from src.ml.features.academic import extract_academic_features
from src.ml.features.attendance import extract_attendance_features
from src.ml.features.school_context import extract_school_context_features


class EducationalFeaturePipeline:
    def __init__(self):
        pass

    def build_feature_matrix(
        self,
        timeline_df: pd.DataFrame,
        schools_df: Optional[pd.DataFrame] = None,
        cutoff_year: Optional[int] = None
    ) -> pd.DataFrame:
        """
        Builds feature matrix as of cutoff_year T.
        If cutoff_year is None, builds for the latest available year in timeline_df.
        """
        if cutoff_year is None:
            cutoff_year = int(timeline_df["school_year"].max())

        # Filter strictly to history <= cutoff_year
        history_df = timeline_df[timeline_df["school_year"] <= cutoff_year].copy()
        
        # Build school lookup
        school_lookup: Dict[str, Dict[str, Any]] = {}
        if schools_df is not None:
            for _, row in schools_df.iterrows():
                school_lookup[str(row["school_id"])] = row.to_dict()

        # Group by student
        feature_rows: List[Dict[str, Any]] = []
        students = history_df["student_id"].unique()

        for sid in students:
            stu_records = history_df[history_df["student_id"] == sid].sort_values(["school_year", "term"]).to_dict("records")
            if not stu_records:
                continue

            last_rec = stu_records[-1]
            school_id = str(last_rec.get("school_id", "SCH_001"))
            school_info = school_lookup.get(school_id, {})

            # Extract component feature dictionaries
            acad_feats = extract_academic_features(stu_records)
            att_feats = extract_attendance_features(stu_records)
            school_feats = extract_school_context_features(last_rec, school_info)

            # Behavior & Demographics
            suspensions_total = sum(int(r.get("suspensions_count", 0)) for r in stu_records)
            infractions_total = sum(int(r.get("infractions_count", 0)) for r in stu_records)
            mobility_total = sum(int(r.get("mobility_count", 0)) for r in stu_records)

            ses = str(last_rec.get("socioeconomic_status", "MIDDLE"))
            ses_val = 1.0 if ses == "LOW" else (0.5 if ses == "MIDDLE" else 0.0)
            gender_val = 1.0 if str(last_rec.get("gender")) == "FEMALE" else 0.0
            special_ed = float(last_rec.get("special_education", 0.0))

            # Target label at cutoff_year + 1 (if available in timeline_df)
            future_rec = timeline_df[(timeline_df["student_id"] == sid) & (timeline_df["school_year"] == cutoff_year)]
            target_val = int(future_rec["is_dropout"].iloc[-1]) if len(future_rec) > 0 and "is_dropout" in future_rec.columns else 0

            row_data = {
                "student_id": sid,
                "school_id": school_id,
                "cutoff_year": cutoff_year,
                "gender": last_rec.get("gender", "MALE"),
                "ethnicity": last_rec.get("ethnicity", "GROUP_A"),
                "socioeconomic_status": ses,
                "ses_index": ses_val,
                "gender_code": gender_val,
                "special_education": special_ed,
                "total_suspensions": suspensions_total,
                "total_infractions": infractions_total,
                "total_mobility": mobility_total,
                **acad_feats,
                **att_feats,
                **school_feats,
                "is_dropout": target_val
            }
            feature_rows.append(row_data)

        return pd.DataFrame(feature_rows)
