# Reference Repository Forensics Report

This document provides a deep, technical forensic inspection of the 8 reference repositories provided locally in `reference/`. Every repository has been analyzed across directory trees, source code, data assets, dependencies, modeling strategies, limitations, and reusability.

---

## 1. Reference A: DSSG El Salvador (`el-salvador-mined-public`)
- **Source**: [https://github.com/dssg/el-salvador-mined-public](https://github.com/dssg/el-salvador-mined-public)
- **Local Path**: `reference/el-salvador-mined-public-master/el-salvador-mined-public-master`
- **Primary Purpose**: Longitudinal student dropout prediction, temporal cross-validation matrices, multi-window feature generation (1y, 2y, 3y, 5y), Precision@K evaluation under limited intervention capacity, Aequitas algorithmic fairness auditing.
- **Key Files & Assets**:
  - `experiments/dropouts_mined.yaml`: Configuration of temporal windows, prediction frequencies, feature start/end bounds.
  - `timechop_plot.py`: Temporal cross-validation matrix visualizer and validation slicer.
  - `sql/generate_features.sql`: Robust SQL queries aggregating historical indicators across expanding time horizons.
  - `postmodeling/audition_seln_rules.py`: Rules for selecting models based on metric stability across multiple temporal cohorts.
  - `aequitas/aequitas_mined.ipynb` & `.yaml`: Bias auditing across student gender, department, and school type.
- **Forensic Assessment**:
  - **What actually works**: The temporal modeling paradigm (Timechop), multi-horizon windowing, and top-K resource-constrained metrics are methodologically state-of-the-art for social sector ML.
  - **What is obsolete / incomplete**: Heavy dependency on obsolete versions of `triage` / older PostgreSQL extensions, and legacy Python 2/3 transition syntax in some scripts.
  - **Reusability / Adaptation**: High. We port the temporal rolling-split logic and multi-window feature calculus directly into modern Python/Pandas/Scikit-Learn without depending on legacy monolithic frameworks.

---

## 2. Reference B: DSSG Student Early Warning (`student-early-warning`)
- **Source**: [https://github.com/dssg/student-early-warning](https://github.com/dssg/student-early-warning)
- **Local Path**: `reference/student-early-warning-master/student-early-warning-master`
- **Primary Purpose**: Early identification of high school students at risk of not graduating on time (Montgomery County Public Schools), student risk scoring, urgency / survival time-to-off-track analysis.
- **Key Files & Assets**:
  - `model/classification.py`: Supervised learning pipeline evaluating multiple classifiers (Logistic Regression, Random Forest, Extra Trees, AdaBoost, GBDT).
  - `model/studentRiskScores.py`: Cross-validation risk score generator for top at-risk percentiles.
  - `survival/UrgencyScore.R`: Algorithm calculating when a student is likely to go off-track (predicting specific upcoming grade/semester of retention or dropout).
  - `data/simulated_data.csv`: Longitudinal cohort data structure with student academic performance, attendance, and graduation indicators.
  - `dashboard/`: R Shiny interactive dashboard demonstrating student risk profiles.
- **Forensic Assessment**:
  - **What actually works**: The separation of *risk probability* from *temporal urgency* (time-to-event) is crucial for education decision makers. The simulated schema represents real school district data semantics.
  - **What is obsolete / incomplete**: Uses legacy `sklearn.cross_validation` (deprecated in Scikit-Learn 0.18+), and the Shiny app uses older R Shiny idioms.
  - **Reusability / Adaptation**: Algorithm and simulated schema adapted in clean, modernized Python 3.11 with Scikit-Learn.

---

## 3. Reference C: BridgitD School Dropout Predictions (`school-dropout-predictions`)
- **Source**: [https://github.com/BridgitD/school-dropout-predictions](https://github.com/BridgitD/school-dropout-predictions)
- **Local Path**: `reference/school-dropout-predictions-master/school-dropout-predictions-master`
- **Primary Purpose**: Policy-oriented high school dropout prediction, intervention ranking curves, precision-recall vs. target intervention population sizing.
- **Key Files & Assets**:
  - `pipeline/final_pipeline.py`: End-to-end scikit-learn evaluation pipeline across multiple classification algorithms.
  - `pipeline/precision_recall_population graph.py`: Visualization and computation of precision/recall as a function of the intervention population size \(k\).
  - `db_creation/`: SQL definitions of school and student schema tables.
- **Forensic Assessment**:
  - **What actually works**: Clear formulation of intervention capacity trade-offs: showing school administrators exactly how many dropouts will be caught if capacity is capped at 5%, 10%, or 20% of the student body.
  - **What is obsolete**: Older Scikit-Learn syntax (`train_test_split`, `KFold` imports from `cross_validation`).
  - **Reusability / Adaptation**: We modernize the Top-K precision/recall/lift evaluation functions into `src/ml/metrics_topk.py`.

---

## 4. Reference D: TCC EMAP (`tcc_emap`)
- **Source**: [https://github.com/fernandascovino/tcc_emap](https://github.com/fernandascovino/tcc_emap)
- **Local Path**: `reference/tcc_emap-master/tcc_emap-master`
- **Primary Purpose**: Multilevel / hierarchical modeling of student dropout in Rio de Janeiro, integrating student features with school-level and neighborhood/favela geolocation indicators.
- **Key Files & Assets**:
  - `notebooks/0_clean_tables.ipynb` to `7_final_reviews.ipynb`: Data cleaning, merging census files, feature encoding, and exploratory analysis.
  - `scripts/lme_bal.R` & `lme_str.R`: Linear mixed-effects (multilevel) models accounting for school clustering.
  - `config.py`: Path configurations and feature encoders.
- **Forensic Assessment**:
  - **What actually works**: Demonstrates the vital importance of hierarchical context: a student's risk profile cannot be isolated from their school environment (resource index, school average attendance, mobility rate).
  - **What is obsolete**: Raw census datasets are referenced externally; notebooks are exploratory.
  - **Reusability / Adaptation**: We implement hierarchical contextual feature extraction in `src/ml/features/school_context.py` using robust leave-one-out aggregation to prevent data leakage.

---

## 5. Reference E: SaturdaysAI Project T2 (`SaturdaysAI_Project_T2`)
- **Source**: [https://github.com/marcos862/SaturdaysAI_Project_T2](https://github.com/marcos862/SaturdaysAI_Project_T2)
- **Local Path**: `reference/SaturdaysAI_Project_T2-main/SaturdaysAI_Project_T2-main`
- **Primary Purpose**: Real anonymized longitudinal multi-semester school datasets (504 CSV files) tracking individual student grades, absences, repeat status, and final dropout outcome (`Abandono`).
- **Key Files & Assets**:
  - `Raw_Datasets_Anonymous/`: 504 CSV files organized by semester cycles and student class groups.
  - `Model/PreProcessingData.py`: Cleans raw multi-cycle school data, maps categorical values, handles missing values, and formats timeline features.
  - `Utils/JoiningData.py` & `LabelingDatasetUsingCycles.py`: Aggregates multi-cycle student records across semesters.
- **Forensic Assessment**:
  - **What actually works**: Provides real-world educational data semantics: grade trajectories across semesters, failed subject counts, cumulative absences, and retention flags.
  - **What is incomplete**: Hardcoded file paths, monolithic preprocessing loops.
  - **Reusability / Adaptation**: We build a high-performance canonical adapter `src/data/adapters/saturdays_ai.py` that parses and aggregates the dataset cleanly into our canonical schema.

---

## 6. Reference F: Paper School Dropout XAI (`paper_school_dropout`)
- **Source**: [https://github.com/elvismelo/paper_school_dropout](https://github.com/elvismelo/paper_school_dropout)
- **Local Path**: `reference/paper_school_dropout-main/paper_school_dropout-main`
- **Primary Purpose**: Explainable AI (XAI) for student dropout prediction, black-box model interpretation using SHAP (KernelExplainer, summary plots, dependence plots, force plots) and LIME.
- **Key Files & Assets**:
  - `pipeline.ipynb`: Complete notebook handling imbalanced data (SMOTE / balanced sampling), deep & tree model training, and SHAP value generation for individual student risk factor breakdowns.
- **Forensic Assessment**:
  - **What actually works**: The feature contribution breakdowns (both risk factors and protective factors) provide actionable clarity to educational counselors.
  - **What is incomplete**: Computational bottleneck with brute-force `KernelExplainer` on large samples; lack of separate protective factor extraction logic in production.
  - **Reusability / Adaptation**: We implement a fast Tree/Linear SHAP and attribution explainability engine in `src/ml/explainability.py` with dual-direction factor extraction (Risk Drivers vs Protective Buffers).

---

## 7. Reference G: School Dropout Agent (`school-dropout-agent`)
- **Source**: [https://github.com/Heswant/school-dropout-agent](https://github.com/Heswant/school-dropout-agent)
- **Local Path**: `reference/school-dropout-agent-main/school-dropout-agent-main`
- **Primary Purpose**: Dynamic intervention decision making and constrained resource allocation (scholarships, tutors, counselors, transport assistance) under school budget constraints.
- **Key Files & Assets**:
  - `environment.py`: Multi-resource simulation environment tracking school needs, intervention types, and budget constraints.
  - `inference.py` & `server/app.py`: FastAPI server serving agent actions and resource allocation decisions.
- **Forensic Assessment**:
  - **What actually works**: Addresses the critical bridge between *prediction* and *action*: how to distribute finite counselor time, tutoring slots, and financial assistance across a district to maximize retention.
  - **What is incomplete**: Built as a toy grid-world RL demo rather than a linear/knapsack multi-constraint optimization engine for real district operations.
  - **Reusability / Adaptation**: We translate the domain concepts into a research-grade Constrained Optimization Engine (`src/optimization/resource_optimizer.py`) supporting multi-budget constraints and scenario simulation.

---

## 8. Reference H: School-edges (`School-edges-SchoolEdge`)
- **Source**: [https://github.com/Bikmandjuma/School-edges](https://github.com/Bikmandjuma/School-edges)
- **Local Path**: `reference/School-edges-SchoolEdge/School-edges-SchoolEdge`
- **Primary Purpose**: Educational management platform architecture, student information schema, attendance tracking, and school/district views.
- **Key Files & Assets**:
  - `laravel_api/`: REST API schemas for student profiles, enrollments, attendance, and administrative units.
- **Forensic Assessment**:
  - **What actually works**: Realistic student management entity relationships (students, classes, guardians, attendance, grades).
  - **What is obsolete / incomplete**: Heavy monolithic PHP/Laravel backend structure with minimal ML integration.
  - **Reusability / Adaptation**: We adopt its clean educational entity design into our FastAPI / Pydantic schemas and Next.js user experience.
