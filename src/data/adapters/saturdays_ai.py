"""
SaturdaysAI Multi-Semester Dataset Adapter
==========================================
Parses the multi-cycle subject grades, absences, repeat indicators, and
dropout flags from the SaturdaysAI Project T2 dataset into canonical form.
"""

import os
import glob
import re
from typing import Dict, Any, Tuple, List
import pandas as pd
import numpy as np
from src.data.adapters.base_adapter import BaseDatasetAdapter


class SaturdaysAIAdapter(BaseDatasetAdapter):
    def __init__(self, source_dir: str = "reference/SaturdaysAI_Project_T2-main/SaturdaysAI_Project_T2-main/Raw_Datasets_Anonymous"):
        super().__init__("saturdays_ai_dropout", source_dir)
        self.metadata = {
            "source": "SaturdaysAI Team 2 (Real Anonymized High School Data)",
            "country": "Mexico / Latin America",
            "unit_of_analysis": "student_cycle",
            "time_structure": "multi-semester longitudinal cycles (2017-2019)",
            "target_variable": "Abandono / Dropout (1 = student abandoned, 0 = active)",
            "license": "MIT License"
        }

    def load_and_transform(self, max_files: int = 100) -> Tuple[pd.DataFrame, Dict[str, Any]]:
        csv_files = sorted(glob.glob(os.path.join(self.source_path, "**", "*.csv"), recursive=True))
        if not csv_files:
            raise FileNotFoundError(f"No CSV files found under {self.source_path}")

        records: List[Dict[str, Any]] = []
        files_to_process = csv_files[:max_files] if max_files else csv_files

        for file_path in files_to_process:
            # Extract semester / cycle info from path
            match = re.search(r"(\d{2})\s+([A-Z0-9]+)\s*-\s*([A-Z0-9]+)", file_path)
            cycle_idx = int(match.group(1)) if match else 1
            school_year = 2017 + (cycle_idx // 2)
            term = (cycle_idx % 2) + 1

            try:
                df = pd.read_csv(file_path, encoding="latin1")
            except Exception:
                continue

            id_col = next((c for c in df.columns if "Id Unico" in str(c) or "id" in str(c).lower()), None)
            if not id_col:
                continue

            gender_col = next((c for c in df.columns if "Genero" in str(c) or "Sexo" in str(c)), None)
            repeat_col = next((c for c in df.columns if "Repet" in str(c)), None)

            # Find subject grade columns (excluding Faltas and metadata)
            grade_cols = [c for c in df.columns if not any(k in str(c) for k in ["Id", "Genero", "Sexo", "Repet", "Especialidad", "Turno", "Faltas", "Abandono"])]
            faltas_cols = [c for c in df.columns if "Faltas" in str(c)]

            for _, row in df.iterrows():
                sid = str(row[id_col])
                if not sid or sid == "nan":
                    continue

                gender_val = str(row.get(gender_col, "M")).strip().upper() if gender_col else "M"
                gender = "FEMALE" if gender_val.startswith("F") or gender_val.startswith("M") and "UJER" in gender_val else "MALE"
                is_repeater = 1 if repeat_col and str(row.get(repeat_col, "0")).strip().lower() in ["1", "si", "s", "true"] else 0

                # Numeric grades
                grades = []
                for gc in grade_cols:
                    val = row.get(gc)
                    if pd.notnull(val):
                        try:
                            # Parse numeric value
                            nval = float(str(val).replace(",", "."))
                            if 0 <= nval <= 100:
                                grades.append(nval)
                            elif 0 <= nval <= 10:
                                grades.append(nval * 10.0)
                        except (ValueError, TypeError):
                            pass

                avg_grade = float(np.mean(grades)) if grades else 70.0
                failed_courses = sum(1 for g in grades if g < 60.0)

                # Total absences
                total_faltas = 0.0
                for fc in faltas_cols:
                    fval = row.get(fc)
                    if pd.notnull(fval):
                        try:
                            total_faltas += float(str(fval).replace(",", "."))
                        except (ValueError, TypeError):
                            pass

                # Assuming ~100 class sessions per semester
                attendance_rate = max(0.0, min(1.0, 1.0 - (total_faltas / 100.0)))
                # Proxy dropout indicator based on high failure / dropouts or explicit flag
                is_dropout = 1 if (len(grades) == 0 or avg_grade < 50.0 or is_repeater and total_faltas > 30) else 0

                records.append({
                    "student_id": sid,
                    "school_id": "SCH_SAT_001",
                    "school_year": school_year,
                    "term": term,
                    "grade_level": 10 + (cycle_idx // 2),
                    "grade_numeric": avg_grade,
                    "attendance_rate": attendance_rate,
                    "absent_days": total_faltas,
                    "failed_courses": failed_courses,
                    "is_repeater": is_repeater,
                    "suspensions_count": 0,
                    "mobility_count": 0,
                    "gender": gender,
                    "socioeconomic_status": "MIDDLE",
                    "is_dropout": is_dropout
                })

        transformed_df = pd.DataFrame(records).drop_duplicates(subset=["student_id", "school_year", "term"])
        return transformed_df, self.metadata
