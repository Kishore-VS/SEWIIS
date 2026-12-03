# License Matrix & Legal Reuse Guidelines

This document provides a thorough audit of the open-source licenses, copyright notices, permissions, and restrictions across all 8 reference repositories.

---

## License Audit Table

| Repository | Detected License | Copyright Holder | Commercial Use | Modification | Distribution | Attribution Required | Strategy & Permitted Action |
|---|---|---|---|---|---|---|---|
| **DSSG El Salvador** (`el-salvador-mined-public`) | MIT License | University of Chicago / DSSG (2018) | Permitted | Permitted | Permitted | Yes (Include MIT Notice) | **Permitted for Direct Reuse & Adaptation**: Port core algorithms into modern Python stack with attribution notice. |
| **DSSG Student Early Warning** (`student-early-warning`) | Academic / Non-Commercial Research License | The University of Chicago (2018) | Restricted (Requires commercial license from Polsky Center) | Permitted for research | Permitted for non-commercial research | Yes | **Independent Algorithmic Reproduction & Adaptation**: Reproduce urgency/survival concepts and risk scoring independently in modern Python. Cite as methodological inspiration. |
| **Bridgit Donnelly** (`school-dropout-predictions`) | MIT License | Bridgit Donnelly (2015) | Permitted | Permitted | Permitted | Yes | **Permitted for Direct Reuse & Adaptation**: Modernize Top-K evaluation calculations and precision-recall curves. |
| **TCC EMAP** (`tcc_emap`) | MIT License | Fernanda Scovino (2018) | Permitted | Permitted | Permitted | Yes | **Permitted for Direct Reuse & Adaptation**: Adapt hierarchical/school-level aggregation patterns and feature structures. |
| **SaturdaysAI Project T2** (`SaturdaysAI_Project_T2`) | MIT License | SaturdaysAI Team 2 (2020) | Permitted | Permitted | Permitted | Yes | **Permitted for Direct Reuse & Adaptation**: Adapt multi-cycle academic CSV ingestion logic. |
| **Paper School Dropout** (`paper_school_dropout`) | MIT License | Elvis Melo et al. (2021) | Permitted | Permitted | Permitted | Yes | **Permitted for Direct Reuse & Adaptation**: Adapt SHAP-based feature importance, summary plots, and XAI workflows. |
| **School Dropout Agent** (`school-dropout-agent`) | MIT / Open Source | Heswant (2024) | Permitted | Permitted | Permitted | Yes | **Permitted for Direct Reuse & Adaptation**: Adapt intervention category definitions and constrained resource allocation concepts. |
| **School-edges** (`School-edges-SchoolEdge`) | MIT License | Bikmandjuma (2020) | Permitted | Permitted | Permitted | Yes | **Permitted for Direct Reuse & Adaptation**: Adopt student entity modeling and dashboard information architecture. |

---

## Legal & Compliance Directives
1. **Clean-Room & Modernized Implementation**: All adapted code is refactored, modernized to Python 3.11+, typed with Pydantic / mypy typing, formatted, documented, and decoupled from legacy frameworks.
2. **Attribution**: Full attribution is maintained in docstrings and recorded in `docs/research/adaptation_log.md`.
3. **Restricted License Handling**: For `student-early-warning` (UChicago Non-Commercial), we independently reproduce the mathematical formulation of urgency and time-to-off-track analysis using standard survival/logistic principles, ensuring no proprietary UChicago code is copied verbatim.
