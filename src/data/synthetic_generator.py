"""
Realistic Longitudinal Educational Synthetic Generator
======================================================
Generates synthetic longitudinal educational cohort data mirroring real-world
district dynamics across multiple schools, academic years, terms, and latent
trajectory drivers.

Used strictly for development, integration testing, CI, and UI demonstration.
All synthetic generation respects prediction-time causal order without temporal leakage.
"""

import numpy as np
import pandas as pd
from typing import Dict, List, Tuple


class LongitudinalSyntheticGenerator:
    def __init__(self, seed: int = 42):
        self.rng = np.random.RandomState(seed)

    def generate_schools(self, num_schools: int = 8) -> pd.DataFrame:
        """Generates school-level context records."""
        regions = ["North District", "South District", "East Urban", "West Valley", "Metro Core", "Suburban Heights", "Central District", "Riverfront"]
        urban_rurals = ["URBAN", "SUBURBAN", "RURAL"]
        
        schools = []
        for i in range(num_schools):
            sid = f"SCH_{i+1:03d}"
            schools.append({
                "school_id": sid,
                "name": f"{regions[i % len(regions)]} High School",
                "region": regions[i % len(regions)],
                "urban_rural": urban_rurals[i % len(urban_rurals)],
                "student_count": int(self.rng.randint(400, 1800)),
                "teacher_count": int(self.rng.randint(25, 110)),
                "resource_index": round(float(self.rng.uniform(0.25, 0.95)), 2),
                "latitude": round(float(40.7128 + self.rng.uniform(-0.15, 0.15)), 4),
                "longitude": round(float(-74.0060 + self.rng.uniform(-0.15, 0.15)), 4)
            })
        return pd.DataFrame(schools)

    def generate_cohort(
        self,
        num_students: int = 1500,
        start_year: int = 2018,
        num_years: int = 5,
        schools_df: pd.DataFrame = None
    ) -> Tuple[pd.DataFrame, pd.DataFrame]:
        """
        Generates longitudinal student timelines across years.
        Returns:
            Tuple[pd.DataFrame, pd.DataFrame]: Student timeline records and School records.
        """
        if schools_df is None:
            schools_df = self.generate_schools()

        school_ids = schools_df["school_id"].tolist()
        school_resources = dict(zip(schools_df["school_id"], schools_df["resource_index"]))

        genders = ["FEMALE", "MALE"]
        ethnicities = ["GROUP_A", "GROUP_B", "GROUP_C", "GROUP_D"]
        ses_levels = ["LOW", "MIDDLE", "HIGH"]

        timeline_records: List[Dict] = []

        for s_idx in range(num_students):
            sid = f"STU_{s_idx+1:05d}"
            assigned_school = self.rng.choice(school_ids)
            school_res = school_resources[assigned_school]

            gender = self.rng.choice(genders, p=[0.51, 0.49])
            ethnicity = self.rng.choice(ethnicities, p=[0.30, 0.35, 0.20, 0.15])
            ses = self.rng.choice(ses_levels, p=[0.35, 0.45, 0.20])
            first_lang = "SPANISH" if self.rng.rand() < 0.25 else "ENGLISH"
            special_ed = bool(self.rng.rand() < 0.12)

            # Baseline latent student capability and resilience
            ses_factor = 0.8 if ses == "LOW" else (1.0 if ses == "MIDDLE" else 1.15)
            latent_ability = self.rng.normal(loc=75.0 * ses_factor, scale=10.0)
            latent_attendance = self.rng.normal(loc=0.92, scale=0.06)

            # Latent shock trajectory (e.g. personal, economic, health shock over time)
            has_shock = self.rng.rand() < 0.22
            shock_year = self.rng.randint(start_year + 1, start_year + num_years) if has_shock else 9999
            shock_severity = self.rng.uniform(0.15, 0.45) if has_shock else 0.0

            cumulative_repeats = 0
            mobility_events = 0
            dropped_out = False

            for y_offset in range(num_years):
                year = start_year + y_offset
                if dropped_out:
                    break

                for term in [1, 2]:
                    # Apply shock dynamics if active
                    decay = shock_severity if (year > shock_year or (year == shock_year and term == 2)) else 0.0

                    # GPA generation (0-100 scale)
                    noise_gpa = self.rng.normal(loc=0, scale=3.5)
                    gpa = max(10.0, min(100.0, latent_ability - (decay * 35.0) + (school_res * 5.0) + noise_gpa))

                    # Attendance rate generation (0.0 to 1.0)
                    noise_att = self.rng.normal(loc=0, scale=0.03)
                    att_rate = max(0.20, min(1.0, latent_attendance - (decay * 0.40) + noise_att))
                    absent_days = round((1.0 - att_rate) * 90)

                    # Behavioral infractions
                    infraction_prob = 0.05 + (0.30 * decay) + (0.10 if ses == "LOW" else 0.0)
                    infractions = int(self.rng.poisson(lam=infraction_prob * 3))
                    suspensions = 1 if (infractions > 2 and self.rng.rand() < 0.4) else 0

                    # Course failures & repeats
                    failed_courses = sum(1 for _ in range(6) if self.rng.rand() > (gpa / 100.0) * 1.1)
                    is_repeated = False
                    if failed_courses >= 3 and term == 2:
                        cumulative_repeats += 1
                        is_repeated = True

                    # Mobility
                    if self.rng.rand() < 0.08:
                        mobility_events += 1
                        if self.rng.rand() < 0.3:
                            assigned_school = self.rng.choice(school_ids)
                            school_res = school_resources[assigned_school]

                    # Future dropout target (evaluated for T+1 outcome)
                    # Dropout occurs if student experiences compound severe distress:
                    # low attendance + failing grades + multiple repeats
                    distress_score = (
                        (1.0 - att_rate) * 2.5 +
                        max(0.0, (65.0 - gpa) / 25.0) * 2.0 +
                        cumulative_repeats * 1.5 +
                        suspensions * 0.8 +
                        (0.5 if ses == "LOW" else 0.0) -
                        (school_res * 1.0)
                    )
                    prob_dropout_next = 1.0 / (1.0 + np.exp(-(distress_score - 2.8)))
                    is_future_dropout = 1 if (self.rng.rand() < prob_dropout_next) else 0

                    timeline_records.append({
                        "student_id": sid,
                        "school_id": assigned_school,
                        "school_year": year,
                        "term": term,
                        "grade_level": 9 + y_offset,
                        "grade_numeric": round(gpa, 2),
                        "attendance_rate": round(att_rate, 4),
                        "absent_days": absent_days,
                        "failed_courses": failed_courses,
                        "cumulative_repeats": cumulative_repeats,
                        "is_repeated": int(is_repeated),
                        "infractions_count": infractions,
                        "suspensions_count": suspensions,
                        "mobility_count": mobility_events,
                        "gender": gender,
                        "ethnicity": ethnicity,
                        "socioeconomic_status": ses,
                        "first_language": first_lang,
                        "special_education": int(special_ed),
                        "is_dropout": is_future_dropout
                    })

                    # If student drops out, they stop appearing in subsequent years
                    if is_future_dropout == 1 and year == (start_year + num_years - 1) and term == 2:
                        dropped_out = True

        return pd.DataFrame(timeline_records), schools_df
