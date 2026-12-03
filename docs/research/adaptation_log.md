# Adaptation Log

This log tracks every algorithm, design pattern, and logic segment adapted or modernized from the reference repositories.

---

### Entry 1: Temporal Validation & Multi-Window Aggregation
- **Source Repository**: `dssg/el-salvador-mined-public`
- **Source Path / File**: `experiments/dropouts_mined.yaml`, `timechop_plot.py`, `sql/generate_features.sql`
- **Original Purpose**: Temporal cross-validation matrices and multi-horizon historical feature extraction (1y, 2y, 3y, 5y).
- **License**: MIT
- **Whether Code was Reused**: Adapted & modernized.
- **Modifications Made**: Replaced PostgreSQL-specific SQL queries and Triage YAML configs with native Python/Pandas feature extractors and temporal cross-validation splitters. Added rolling trend slopes, acceleration, and streak analysis.
- **Reason for Modification**: Make the pipeline self-contained, high-performance, and compatible with Python 3.11 / Scikit-Learn without requiring a multi-node PostgreSQL/Triage cluster.
- **Dependencies Introduced**: `pandas`, `numpy`, `scipy`, `scikit-learn`
- **Attribution Requirement**: Yes (DSSG El Salvador).
- **Final Destination in Project**: `src/ml/temporal_split.py`, `src/ml/features/temporal_trends.py`

---

### Entry 2: Urgency & Time-to-Off-Track Estimator
- **Source Repository**: `dssg/student-early-warning`
- **Source Path / File**: `survival/UrgencyScore.R`, `model/classification.py`
- **Original Purpose**: Estimating the time horizon (upcoming semester/grade) when an at-risk student is expected to drop out or be retained.
- **License**: Academic Non-Commercial (UChicago)
- **Whether Code was Reused**: Concept independently reproduced in Python.
- **Modifications Made**: Ported the mathematical hazard / rate-of-deterioration formulation from R into a clean Python 3.11 survival & urgency engine. Implemented discrete urgency bands (`CRITICAL`, `HIGH`, `MODERATE`, `LOW`) with documented thresholds.
- **Reason for Modification**: Ensure full open-source compliance and zero dependency on R runtimes.
- **Dependencies Introduced**: `scikit-learn`, `numpy`, `scipy`
- **Attribution Requirement**: Methodological inspiration cited.
- **Final Destination in Project**: `src/ml/urgency_survival.py`

---

### Entry 3: Top-K Policy Evaluation & Capacity Curves
- **Source Repository**: `BridgitD/school-dropout-predictions` & `dssg/el-salvador-mined-public`
- **Source Path / File**: `pipeline/precision_recall_population graph.py`
- **Original Purpose**: Calculating Precision@K and Recall@K across arbitrary population percentages to simulate school intervention capacities.
- **License**: MIT
- **Whether Code was Reused**: Adapted & extended.
- **Modifications Made**: Modernized deprecated scikit-learn imports; added Lift@K, intervention capacity curves, and automated JSON/HTML report generation.
- **Reason for Modification**: Enhance evaluation rigor and directly provide visualization data for the interactive frontend.
- **Dependencies Introduced**: `scikit-learn`, `numpy`, `pandas`
- **Attribution Requirement**: Yes.
- **Final Destination in Project**: `src/ml/metrics_topk.py`

---

### Entry 4: Hierarchical Context Aggregator
- **Source Repository**: `fernandascovino/tcc_emap`
- **Source Path / File**: `scripts/lme_bal.R`, `notebooks/4_preprocessing.ipynb`
- **Original Purpose**: Multilevel modeling combining individual student data with school and neighborhood context.
- **License**: MIT
- **Whether Code was Reused**: Adapted & modernized.
- **Modifications Made**: Implemented leave-one-out and out-of-fold hierarchical feature extraction to prevent data leakage from school-level target aggregations.
- **Reason for Modification**: Support production-grade feature pipelines in Python with strict leakage prevention.
- **Dependencies Introduced**: `pandas`, `numpy`
- **Attribution Requirement**: Yes.
- **Final Destination in Project**: `src/ml/features/school_context.py`

---

### Entry 5: Multi-Cycle Academic & Absence Ingestion
- **Source Repository**: `marcos862/SaturdaysAI_Project_T2`
- **Source Path / File**: `Model/PreProcessingData.py`, `Utils/JoiningData.py`
- **Original Purpose**: Ingesting multi-semester grades, course failures, and absence records.
- **License**: MIT
- **Whether Code was Reused**: Adapted.
- **Modifications Made**: Built a robust adapter that normalizes diverse semester tables into the canonical educational schema.
- **Reason for Modification**: Decouple raw CSV quirks from core ML feature pipelines.
- **Dependencies Introduced**: `pandas`
- **Attribution Requirement**: Yes.
- **Final Destination in Project**: `src/data/adapters/saturdays_ai.py`

---

### Entry 6: Explainable AI & Protective Factor Extraction
- **Source Repository**: `elvismelo/paper_school_dropout`
- **Source Path / File**: `pipeline.ipynb`
- **Original Purpose**: Using SHAP to interpret student dropout models.
- **License**: MIT
- **Whether Code was Reused**: Adapted & extended.
- **Modifications Made**: Built dual-direction factor extraction in production Python: separating risk drivers from protective buffer factors with non-stigmatizing natural language explanations.
- **Reason for Modification**: Empower school counselors with clear, actionable insights without causal overreach.
- **Dependencies Introduced**: `numpy`, `scikit-learn`
- **Attribution Requirement**: Yes.
- **Final Destination in Project**: `src/ml/explainability.py`

---

### Entry 7: Constrained Resource Allocation Optimizer
- **Source Repository**: `Heswant/school-dropout-agent`
- **Source Path / File**: `environment.py`, `inference.py`
- **Original Purpose**: Matching school dropout needs with constrained resources (scholarships, tutors, counselors, devices).
- **License**: MIT / Open Source
- **Whether Code was Reused**: Concept ported to Linear/Knapsack Constrained Optimization.
- **Modifications Made**: Replaced grid-world toy RL environment with a mathematical optimization solver that takes real district constraints (counselor hours, tutoring slots, scholarship budgets) and maximizes saved student outcomes.
- **Reason for Modification**: Deliver realistic decision support for district superintendents and school principals.
- **Dependencies Introduced**: `scipy.optimize`, `numpy`
- **Attribution Requirement**: Yes.
- **Final Destination in Project**: `src/optimization/resource_optimizer.py`
