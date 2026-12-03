# System Architecture

The **Student Early Warning & Intervention Intelligence System** is an integrated, research-grade predictive intelligence and decision support platform.

```
┌────────────────────────────────────────────────────────────────────────┐
│                          PRESENTATION LAYER                            │
│  Next.js / React / TypeScript / Tailwind CSS Intelligence Dashboard     │
│  - Executive Overview   - Student Explorer 360  - Intervention Center  │
│  - Resource Optimizer   - Schools & District    - Model Benchmark & XAI│
│  - Fairness & Quality   - Live "What-If" Counterfactual Simulator      │
└───────────────────────────────────┬────────────────────────────────────┘
                                    │ HTTP / JSON
┌───────────────────────────────────▼────────────────────────────────────┐
│                             API LAYER                                  │
│  FastAPI Asynchronous Microservice (Python 3.11)                       │
│  - /api/v1/dashboard/summary    - /api/v1/students/{id}/counterfactual │
│  - /api/v1/students             - /api/v1/allocation/optimize          │
│  - /api/v1/schools              - /api/v1/models/leaderboard           │
└───────────────────────────────────┬────────────────────────────────────┘
                                    │
┌───────────────────────────────────▼────────────────────────────────────┐
│                      DECISION SUPPORT ENGINE                           │
│  - Intervention Recommendation Rule Engine (5 Core Categories)         │
│  - Constrained Integer/Knapsack Resource Optimizer (Multi-Budget)      │
│  - Urgency & Time-to-Event Estimator (CRITICAL / HIGH / MODERATE / LOW)│
│  - Dual-Direction XAI Attribution (Risk Drivers vs Protective Buffers) │
└───────────────────────────────────┬────────────────────────────────────┘
                                    │
┌───────────────────────────────────▼────────────────────────────────────┐
│                         MACHINE LEARNING LAYER                         │
│  - Strict Rolling Temporal Cross-Validation Splitter (Timechop)       │
│  - Multi-Horizon Temporal Feature Extractors (1y, 2y, 3y History)      │
│  - Benchmark Models: LogisticRegression, RandomForest, ExtraTrees, GBDT│
│  - Probability Calibration: Isotonic Regression & Platt Scaling        │
│  - Top-K Policy Evaluation: Precision@K, Recall@K, Lift@K Curves       │
│  - Aequitas Subgroup Fairness & Population Stability Drift Monitor     │
└───────────────────────────────────┬────────────────────────────────────┘
                                    │
┌───────────────────────────────────▼────────────────────────────────────┐
│                        DATA & VALIDATION LAYER                         │
│  - Canonical Educational Schema (Pydantic / Parquet)                   │
│  - Multi-Dataset Adapters (DSSG MCPS, SaturdaysAI, TCC EMAP Census)    │
│  - Pre-Flight Data Quality Validator (Schema, Nulls, Boundaries)       │
│  - Prediction-Time Leakage Prevention Engine (Temporal Cutoff T Check) │
│  - Longitudinal Synthetic District Cohort Generator (Dev / CI / Demo) │
└────────────────────────────────────────────────────────────────────────┘
```

---

## The 5 Core Decision Questions
1. **WHO** is at elevated risk?
   - Answered via calibrated risk scoring, risk bands, and Top-K ranking.
2. **WHY** is the model considering them at elevated risk?
   - Answered via SHAP-based directional feature attribution separating Risk Drivers from Protective Buffers.
3. **HOW URGENT** is the situation?
   - Answered via the Urgency & Time-to-Off-Track Estimator which measures multi-indicator performance decay velocity.
4. **WHAT** intervention categories are appropriate?
   - Answered via the Rule-Based Intervention Recommendation Engine.
5. **GIVEN LIMITED RESOURCES, WHO SHOULD BE PRIORITIZED?**
   - Answered via the Multi-Constraint Resource Allocation Optimizer.
