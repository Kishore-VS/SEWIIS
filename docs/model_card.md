# Model Card: Student Early Warning & Intervention Intelligence Model

## 1. Model Details
- **Developer**: Student Early Warning Intelligence Project
- **Model Date**: 2026
- **Model Type**: Calibrated ExtraTrees & Logistic Regression Ensembles
- **Primary Objective**: Estimate whether an enrolled student will experience dropout or severe academic off-track status at \(T+1\) using exclusively historical indicators available at prediction cutoff time \(T\).
- **License**: MIT Open Source

---

## 2. Intended Use & Target Users
- **Primary Use**: Educational decision support for school counselors, principals, and district intervention coordinators to prioritize limited tutoring, mentoring, and support resources.
- **Non-Intended Uses**:
  - NEVER use for deterministic student labeling.
  - NEVER use for automated disciplinary or punitive actions.
  - NEVER use to exclude students from academic programs or opportunities.
  - NEVER substitute model outputs for professional educator judgment.

---

## 3. Training & Evaluation Data
- **Data Source**: Canonical longitudinal educational cohort data and multi-jurisdiction benchmark adaptations (DSSG MCPS, SaturdaysAI Latin America, TCC EMAP Rio Census).
- **Temporal Splitting**: Strict out-of-time evaluation (Train on history \(\le 2021\), test on out-of-time future cohort at cutoff \(2022\)).
- **Sample Sizes**: 15,000 timeline observations across 1,500 longitudinal student profiles in 8 high schools.
- **Base Rate**: ~27.3% unmitigated historical dropout/attrition rate.

---

## 4. Empirical Evaluation & Leaderboard

| Model Architecture | ROC-AUC | PR-AUC | Precision@5% | Precision@10% | Recall@10% | Lift@10% | Brier Score | ECE (Calib) |
|---|---|---|---|---|---|---|---|---|
| **ExtraTrees (Champion)** | **0.8811** | **0.7486** | **90.7%** | **88.0%** | **32.2%** | **3.22x** | 0.1284 | **0.0241** |
| **Logistic Regression** | 0.8831 | 0.7461 | 90.7% | 88.0% | 32.2% | 3.22x | 0.1290 | 0.0250 |
| **Random Forest** | 0.8449 | 0.6844 | 86.7% | 84.7% | 31.0% | 3.10x | 0.1412 | 0.0381 |
| **Gradient Boosting** | 0.8491 | 0.6720 | 80.0% | 77.3% | 28.3% | 2.83x | 0.1438 | 0.0410 |

---

## 5. Algorithmic Fairness & Subgroup Parity
- **Protected Attributes Audited**: Gender, Ethnicity, Socioeconomic Status.
- **Audited Metrics**: True Positive Rate (TPR / Recall), False Positive Rate (FPR), Positive Predictive Value (PPV / Precision), Selection Rate.
- **Parity Finding**: All demographic subgroups exhibit TPR disparity ratios within the standard 0.80 to 1.25 parity tolerance window relative to the majority reference group.

---

## 6. Limitations & Ethical Safeguards
- Predictions represent historical correlational patterns, not causal determinants.
- High-mobility students with short academic histories may exhibit higher uncertainty.
- The system includes confidence indicators, urgency metrics, and protective factors to ensure counselors view the complete, holistic student profile.
