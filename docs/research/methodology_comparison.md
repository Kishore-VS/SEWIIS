# Methodology Comparison Across Reference Systems

This document compares the methodological approaches taken across the reference literature and explains how our integrated system synthesizes and improves upon them.

---

## Comparative Analysis

| Dimension | Typical Baseline Project | DSSG El Salvador / MCPS | TCC EMAP / Brazil | Paper School Dropout (XAI) | School Dropout Agent | Our Integrated System |
|---|---|---|---|---|---|---|
| **Temporal Modeling** | Static random train/test split (severe temporal leakage) | Rolling-window timechop matrix (\(\le T\) train, \(T+1\) test) | 2-year cross-sectional census merge | Static train/test split | Episode-based discrete steps | **Strict rolling temporal cross-validation with multi-horizon feature history (1y, 2y, 3y, 5y)** |
| **Leakage Defense** | None (uses future GPA, graduation exams) | SQL-based cutoff checks | Feature exclusion by date | Minimal | Implicit | **Automated pre-flight leakage detector with schema-enforced availability metadata** |
| **Hierarchical Context** | Student-only features | School and municipality crime statistics | School level + favela proximity | Student-only features | District grid zones | **Hierarchical student + school + regional context with leave-one-out target protection** |
| **Evaluation Metrics** | Standard ROC-AUC / Accuracy | Precision@K, Recall@K (K=5%, 10%, 20%) | Accuracy, F1, Log-loss | Accuracy, Confusion matrix | Cumulative RL reward | **Multi-tier evaluation: ROC-AUC, PR-AUC, Brier score, ECE, Precision@K, Recall@K, Lift@K** |
| **Calibration** | Uncalibrated probabilities | Empirical binning | Logistic link function | Softmax outputs | Softmax logits | **Platt scaling & Isotonic regression with Reliability Curves and Expected Calibration Error** |
| **Explainability** | Global feature importances | Post-modeling variable correlations | Coefficients of mixed models | SHAP KernelExplainer (local + global) | None (black box RL) | **Dual-direction factor decomposition: Risk Drivers vs Protective Factors + Counterfactuals** |
| **Urgency Modeling** | Conflated with risk probability | Survival analysis (time-to-off-track) | None | None | None | **Decoupled Risk Probability vs Temporal Urgency Score (`CRITICAL`, `HIGH`, `MODERATE`, `LOW`)** |
| **Intervention Strategy** | None (prediction only) | Threshold targeting | Policy discussion | Feature insights | Discrete agent actions | **Rule-based recommendation engine mapping risk drivers to 5 vetted intervention categories** |
| **Resource Allocation** | Naive ranking | Rank-order selection | None | None | Grid heuristic | **Multi-constraint linear/knapsack optimizer maximizing retention under budget constraints** |
| **Algorithmic Fairness** | Ignored | Aequitas disparity metrics | Demographic subgroup checks | None | None | **Aequitas-style subgroup audit: TPR/FPR parity, precision parity, calibration across protected groups** |
| **User Interface** | Static charts or Jupyter | Basic R Shiny | Static PDF / plots | Static matplotlib figures | Streamlit / API | **Full-stack Next.js + Tailwind web application with role-tailored workflows and live simulator** |

---

## Core Methodological Innovations in Our System
1. **The 5-Question Decision Framework**:
   - **WHO**: Calibrated student risk ranking and Top-K identification.
   - **WHY**: SHAP/attribution breakdown isolating top risk drivers and protective buffers.
   - **HOW URGENT**: Urgency score estimating time-to-off-track and trajectory deterioration.
   - **WHAT**: Automated mapping to actionable intervention categories with counselor review.
   - **HOW TO PRIORITIZE**: Multi-budget constrained optimization maximizing district-wide impact.
2. **Strict Temporal Integrity**:
   - Total elimination of future leakage via formal prediction cutoff timestamps \(T\).
3. **Actionable & Non-Stigmatizing UX**:
   - Reframing predictions from "problem students" to "students needing immediate supportive resources".
