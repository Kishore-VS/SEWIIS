# Reference Map: Mapping Reference Repositories to Target System Components

This document defines the architectural mapping between the concepts, methodologies, algorithms, and code in the 8 local reference repositories and the target modular architecture of our **Student Early Warning & Intervention Intelligence System**.

---

## Mapping Matrix

| Reference Repository | Key Concepts & Patterns in Reference | Target System Module | Target Implementation Details |
|---|---|---|---|
| **DSSG El Salvador** (`el-salvador-mined-public`) | Temporal rolling windows, multi-year feature history (1y, 2y, 3y, 5y), Precision@K, Recall@K, Aequitas bias auditing | `src/ml/temporal_split.py`<br>`src/ml/features/temporal_trends.py`<br>`src/ml/metrics_topk.py`<br>`src/ml/fairness.py` | Rolling-window time splits (\(\le T\) to train, \(T+1\) to evaluate), feature extraction across multiple historical lookback horizons, resource-constrained Top-K evaluation, and demographic subgroup parity checks. |
| **DSSG Student Early Warning** (`student-early-warning`) | Longitudinal student modeling, urgency / time-to-off-track analysis, student risk score extraction, baseline student metrics | `src/ml/urgency_survival.py`<br>`src/data/adapters/dssg_early_warning.py`<br>`src/api/routers/students.py` | Separation of *probability of risk* from *urgency / time-to-event*, extraction of multi-grade risk trajectories, student profile API endpoints. |
| **Bridgit Donnelly** (`school-dropout-predictions`) | Intervention ranking curves, precision-recall vs intervention population curves, cohort evaluation | `src/ml/metrics_topk.py`<br>`src/optimization/scenario_simulator.py` | Implementation of Precision-Recall vs. Population Percentage curves (\(k \in [1\%, 50\%]\)) simulating real district intervention constraints. |
| **TCC EMAP** (`tcc_emap`) | Hierarchical contextual modeling, school-level aggregation, regional/socioeconomic indicators | `src/ml/features/school_context.py`<br>`src/data/adapters/tcc_emap.py` | Hierarchical feature aggregation combining individual student records with school average metrics (attendance, repetition rate) using out-of-fold/leave-one-out calculations to avoid target leakage. |
| **SaturdaysAI Project T2** (`SaturdaysAI_Project_T2`) | Real longitudinal student CSV processing, multi-semester grade and absence records, course failure tracking | `src/data/adapters/saturdays_ai.py`<br>`src/ml/features/academic.py`<br>`src/ml/features/attendance.py` | Multi-semester grade calculus (GPA slope, consecutive drops, failed courses count), attendance tracking, and clean data normalization. |
| **Paper School Dropout** (`paper_school_dropout`) | Model interpretability via SHAP, dual-class feature contributions, imbalanced class handling | `src/ml/explainability.py`<br>`src/ml/models/benchmark.py` | Individual student SHAP/attribution breakdown, extraction of both elevated Risk Drivers and Protective Buffer Factors, class-weighted learning. |
| **School Dropout Agent** (`school-dropout-agent`) | Multi-intervention categories (scholarships, tutors, counselors, transport), constrained resource allocation | `src/intervention/rules.py`<br>`src/intervention/recommendation_engine.py`<br>`src/optimization/resource_optimizer.py` | Rule-based mapping of primary risk drivers to actionable intervention categories, plus multi-constraint knapsack/linear optimization under strict district resource ceilings. |
| **School-edges** (`School-edges-SchoolEdge`) | Educational management platform entity models, student 360 views, school and district administrative roles | `src/data/canonical_schema.py`<br>`src/api/schemas.py`<br>`frontend/src/app/` | Domain entity definitions, RESTful API contract, and multi-tier user interface (Counselor, Principal, District, Researcher). |

---

## Architectural Dataflow

```
[Reference Datasets & Adapters]
           │
           ▼
[Canonical Schema & Validation Engine] (Data Quality + Leakage Check)
           │
           ▼
[Temporal Feature Store] (1y/2y/3y Trends, Academic, Attendance, School Context)
           │
           ▼
[Benchmark Models & Calibration] (LR, RF, ExtraTrees, GBDT + Isotonic/Platt)
           │
     ┌─────┴──────────────────────────┬────────────────────────┐
     ▼                                ▼                        ▼
[Top-K Policy Eval]          [Explainability Engine]   [Urgency & Survival]
(Precision/Recall@K)         (SHAP Risk & Protective)  (Time-to-Event)
     │                                │                        │
     └────────────────────────┬───────┴────────────────────────┘
                              ▼
                 [Intervention Recommender]
                              │
                              ▼
                 [Constrained Resource Optimizer]
                              │
                              ▼
              [FastAPI Backend & Next.js UI]
```
