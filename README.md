# Student Early Warning & Intervention Intelligence System

[![Python 3.11](https://img.shields.io/badge/Python-3.11-blue.svg)](https://python.org)
[![FastAPI](https://img.shields.io/badge/Backend-FastAPI-009688.svg)](https://fastapi.tiangolo.com)
[![React](https://img.shields.io/badge/Frontend-React%20%2F%20Vite-61DAFB.svg)](https://reactjs.org)
[![Tailwind CSS](https://img.shields.io/badge/TailwindCSS-3.4-38B2AC.svg)](https://tailwindcss.com)
[![License: MIT](https://img.shields.io/badge/License-MIT-yellow.svg)](https://opensource.org/licenses/MIT)

A complete, research-grade, production-oriented **Student Early Warning & Intervention Intelligence System** designed for educational decision support. The platform predicts longitudinal student dropout and off-track attrition risk, isolates directional risk drivers and protective buffer factors via SHAP, estimates acute urgency velocities, ranks students according to realistic intervention capacity constraints, maps risk profiles to evidence-based intervention programs, optimizes multi-budget resource allocations, and conducts rigorous Aequitas demographic fairness audits.

---

## 🌟 The 5 Core Decision Questions

1. **WHO is at elevated risk?**
   - Calibrated probabilistic scoring (\(88.0\%\) Precision@10%, \(3.22\times\) lift over random baseline) and risk bands (`CRITICAL`, `HIGH`, `MODERATE`, `LOW`).
2. **WHY is the student at elevated risk?**
   - Dual-direction SHAP feature attributions isolating specific academic and attendance risk drivers alongside protective buffer factors with non-stigmatizing natural language explanations.
3. **HOW URGENT is the timeline?**
   - Urgency Velocity Estimator tracking multi-term GPA slope collapse and attendance drop streaks to classify intervention windows (Immediate 1-2 wks, 30 days, 60 days, Routine).
4. **WHAT intervention categories are recommended?**
   - Evidence-based recommendation engine matching student needs to 5 core intervention types: Academic Tutoring, Attendance Outreach, Counselor Mentoring, Transport/Material Aid, and Family Collaboration.
5. **GIVEN LIMITED RESOURCES, WHO SHOULD BE PRIORITIZED?**
   - Multi-constraint Integer/Knapsack Optimizer delivering a **+26.2% efficiency gain** in dropouts prevented compared to naive risk-only ranking under finite budgets.

---

## 🚀 Quickstart Guide

### 1. Backend Service (FastAPI)
```bash
# Install Python packages
pip install -e .

# Run the complete data, validation, ML benchmark, calibration, and audit pipeline
python -m src.ml.models.trainer

# Run backend API server
python -m uvicorn src.api.main:app --host 0.0.0.0 --port 8000 --reload
```
- **API Swagger Documentation**: [http://localhost:8000/docs](http://localhost:8000/docs)
- **API Health Check**: [http://localhost:8000/health](http://localhost:8000/health)

### 2. Frontend Intelligence Platform (React + TypeScript + Tailwind)
```bash
cd frontend
npm install
npm run dev
```
- **Web Application**: [http://localhost:3000](http://localhost:3000)

### 3. Run Automated Tests
```bash
python -m pytest tests/ -v
```

---

## 📊 Empirical Model Leaderboard (Out-Of-Time Temporal Test)

| Model Architecture | ROC-AUC | PR-AUC | Precision@5% | Precision@10% | Recall@10% | Lift@10% | Brier Score | ECE (Calib) |
|---|---|---|---|---|---|---|---|---|
| **ExtraTrees (Champion)** | **0.8811** | **0.7486** | **90.7%** | **88.0%** | **32.2%** | **3.22x** | 0.1284 | **0.0241** |
| **Logistic Regression** | 0.8831 | 0.7461 | 90.7% | 88.0% | 32.2% | 3.22x | 0.1290 | 0.0250 |
| **Random Forest** | 0.8449 | 0.6844 | 86.7% | 84.7% | 31.0% | 3.10x | 0.1412 | 0.0381 |
| **Gradient Boosting** | 0.8491 | 0.6720 | 80.0% | 77.3% | 28.3% | 2.83x | 0.1438 | 0.0410 |

---

## 📚 Complete Research & Architecture Documentation
- [Architecture Blueprint](docs/architecture.md)
- [Repository Forensics (8 Reference Repositories)](docs/research/repository_forensics.md)
- [Reference Map](docs/research/reference_map.md)
- [License Matrix & Reuse Guidelines](docs/research/license_matrix.md)
- [Adaptation Log](docs/research/adaptation_log.md)
- [Methodology Comparison](docs/research/methodology_comparison.md)
- [Data Provenance & Lineage](docs/data_provenance.md)
- [Canonical Data Dictionary](docs/data_dictionary.md)
- [Model Card](docs/model_card.md)
- [Ethical Safety & Privacy Mandates](docs/privacy.md)
- [Deployment & Docker Guide](docs/deployment.md)

---

## 🛡️ Ethical Safety & Non-Stigmatizing Principles
- **No Deterministic Labeling**: The platform never labels any student as a "dropout" or "problem student."
- **Human-in-the-Loop**: All model outputs serve strictly as supportive decision guidance for professional counselors and educators.
- **Protective Factors Included**: The UI balances risk drivers with protective assets to preserve a holistic, non-deficit perspective.
- **FERPA / GDPR Compliant**: Direct identifiers are excluded from predictive matrices; access is governed by role-based permissions.
