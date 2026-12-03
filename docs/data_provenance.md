# Data Provenance & Lineage Registry

This document records the data provenance, licensing, privacy status, original schema, transformations, and known limitations for all datasets ingested into the **Student Early Warning & Intervention Intelligence System**.

---

## Ingested Data Sources

### 1. DSSG Student Early Warning (Montgomery County Public Schools Simulation)
- **Dataset ID**: `dssg_student_early_warning_v1`
- **Origin / Source**: University of Chicago / Data Science for Social Good (2014-2018)
- **Jurisdiction**: Montgomery County, MD, USA
- **Unit of Analysis**: Student longitudinal tracking across Grades 6 to 12.
- **Time Horizons**: Multi-grade annual records with quarterly GPA (MPA 1-4), absence rates, suspension counts, and mobility indicators.
- **Target Definition**: `nograd` (1 = did not graduate high school on-time / dropped out, 0 = on-time graduation).
- **Privacy Status**: Simulated benchmark distribution derived from real anonymized district statistics.
- **License**: UChicago Academic Non-Commercial Research License.
- **Transformations Applied**:
  - Unpivoted wide-format grade columns into canonical longitudinal `(student_id, school_year, term)` structure.
  - Scaled 4.0 GPA to 0-100 numeric grade equivalent.
  - Converted raw absence percentages into normalized attendance rates \([0.0, 1.0]\).
- **Known Limitations**: Anonymized/simulated values omit granular course-specific titles.

---

### 2. SaturdaysAI High School Cohorts
- **Dataset ID**: `saturdays_ai_dropout_v1`
- **Origin / Source**: SaturdaysAI Team 2 (2020)
- **Jurisdiction**: Latin America (High School System)
- **Unit of Analysis**: Student-term enrollment across 504 course and classroom groups (2017–2019).
- **Time Horizons**: 6 consecutive semesters with subject-level grades (`ALG`, `ING`, `QUI`, `TEC`, `LEC`), absence tallies (`Faltas`), and repeat flags.
- **Target Definition**: `Abandono` (1 = student abandoned school during or following semester, 0 = retained).
- **Privacy Status**: De-identified student IDs and subject codes.
- **License**: MIT License.
- **Transformations Applied**:
  - Merged 504 CSV cycle files into consolidated student timeline records.
  - Aggregated subject grades into average GPA, count of failed courses, and semester absence sums.
  - Mapped categorical gender and repeat indicators to standard canonical schemas.
- **Known Limitations**: Some missing elective course evaluations across early semesters.

---

### 3. TCC EMAP Rio de Janeiro High School Census
- **Dataset ID**: `tcc_emap_rio_v1`
- **Origin / Source**: Fernanda Scovino / FGV EMAP (2018)
- **Jurisdiction**: Rio de Janeiro, Brazil (School Census 2016-2017)
- **Unit of Analysis**: 1st year state high school students joined with school and favela geographic indicators.
- **Target Definition**: Dropout at end of 1st year transition.
- **Privacy Status**: Public educational census aggregate data.
- **License**: MIT License.
- **Transformations Applied**:
  - Extracted school resource indices, student-teacher ratios, and regional urban indicators.
  - Ingested as contextual hierarchical features linked to school identifiers.

---

### 4. Longitudinal Synthetic District Benchmark
- **Dataset ID**: `synthetic_district_cohort_v1`
- **Origin / Source**: Internal research-grade generator (`src/data/synthetic_generator.py`)
- **Jurisdiction**: Multi-school simulated metropolitan district
- **Unit of Analysis**: 1,500 students tracked longitudinally across 8 schools over 5 academic years (10 terms).
- **Target Definition**: Outcome at \(T+1\) based on latent socio-academic fragility, multi-term deterioration, and school resource buffers without synthetic data leakage.
- **Privacy Status**: Fully synthetic, no PII.
- **License**: Open Source (Internal System Component).
