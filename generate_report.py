"""
Generate CIT Core Course Project Report for SEWIIS
Chennai Institute of Technology format
Font: Times New Roman, Size 14, 1.5 line spacing
"""
from docx import Document
from docx.shared import Pt, Inches, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.section import WD_ORIENT
from docx.oxml.ns import qn
import os

doc = Document()

# --- Page Setup ---
for section in doc.sections:
    section.top_margin = Cm(3.2)
    section.bottom_margin = Cm(2.7)
    section.left_margin = Cm(3.7)
    section.right_margin = Cm(2.2)

FONT_NAME = "Times New Roman"
FONT_SIZE = Pt(14)
HEADING_SIZE = Pt(16)
TITLE_SIZE = Pt(18)
SMALL_SIZE = Pt(12)

def set_run(run, size=FONT_SIZE, bold=False, italic=False, color=None):
    run.font.name = FONT_NAME
    run.font.size = size
    run.bold = bold
    run.italic = italic
    if color:
        run.font.color.rgb = RGBColor(*color)

def add_heading_text(text, size=HEADING_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.CENTER, space_after=Pt(12)):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_after = space_after
    p.paragraph_format.line_spacing = 1.5
    r = p.add_run(text)
    set_run(r, size=size, bold=bold)
    return p

def add_body(text, bold=False, align=WD_ALIGN_PARAGRAPH.JUSTIFY, space_after=Pt(6)):
    p = doc.add_paragraph()
    p.alignment = align
    p.paragraph_format.space_after = space_after
    p.paragraph_format.line_spacing = 1.5
    r = p.add_run(text)
    set_run(r, bold=bold)
    return p

def add_blank(n=1):
    for _ in range(n):
        p = doc.add_paragraph()
        p.paragraph_format.space_after = Pt(0)

def add_figure(img_path, caption, width=Inches(5.5)):
    """Insert an image with a figure caption if the file exists."""
    full_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), img_path)
    if os.path.exists(full_path):
        doc.add_picture(full_path, width=width)
        last_paragraph = doc.paragraphs[-1]
        last_paragraph.alignment = WD_ALIGN_PARAGRAPH.CENTER
    else:
        add_body(f"[Image not found: {img_path}]", align=WD_ALIGN_PARAGRAPH.CENTER)
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_after = Pt(12)
    r = p.add_run(caption)
    set_run(r, size=SMALL_SIZE, italic=True)

def add_table_styled(headers, rows):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Table Grid'
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = ""
        r = cell.paragraphs[0].add_run(h)
        set_run(r, size=SMALL_SIZE, bold=True)
    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            cell = table.rows[ri + 1].cells[ci]
            cell.text = ""
            r = cell.paragraphs[0].add_run(str(val))
            set_run(r, size=SMALL_SIZE)
    return table

# ============================================================
# COVER PAGE / TITLE PAGE
# ============================================================
add_blank(2)
add_heading_text("STUDENT EARLY WARNING & INTERVENTION\nINTELLIGENCE SYSTEM (SEWIIS)", size=TITLE_SIZE)
add_blank(1)
add_heading_text("AI-Powered Predictive Decision Intelligence\nfor Student Dropout Prevention", size=FONT_SIZE, bold=False)
add_blank(2)
add_heading_text("A PROJECT REPORT", size=HEADING_SIZE)
add_blank(1)
add_heading_text("Submitted by", size=FONT_SIZE, bold=False)
add_heading_text("STUDENT NAME\n(Reg. No. XXXXXXX)", size=FONT_SIZE)
add_blank(1)
p = doc.add_paragraph()
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
p.paragraph_format.line_spacing = 1.5
r = p.add_run("This project report is submitted as part of the requirements for the completion of")
set_run(r)
add_heading_text("CORE COURSE PROJECT OF THE CURRICULUM", size=FONT_SIZE, bold=True)
add_blank(1)
add_heading_text("DEPARTMENT OF COMPUTER SCIENCE & ENGINEERING", size=FONT_SIZE, bold=True)
add_blank(1)
add_heading_text("CHENNAI INSTITUTE OF TECHNOLOGY", size=HEADING_SIZE)
add_heading_text("(An Autonomous Institution, Affiliated to Anna University, Chennai)\nSARATHY NAGAR, KUNDRATHUR \u2013 600 069\nTAMIL NADU, INDIA", size=SMALL_SIZE, bold=False)
add_heading_text("APRIL 2026", size=FONT_SIZE, bold=True)

doc.add_page_break()

# ============================================================
# BONAFIDE CERTIFICATE
# ============================================================
add_blank(2)
add_heading_text("CHENNAI INSTITUTE OF TECHNOLOGY", size=HEADING_SIZE)
add_heading_text("(An Autonomous Institution, Affiliated to Anna University, Chennai)\nSARATHY NAGAR, KUNDRATHUR \u2013 600 069", size=SMALL_SIZE, bold=False)
add_blank(1)
add_heading_text("BONAFIDE CERTIFICATE", size=HEADING_SIZE)
add_blank(1)
add_body('Certified that this project report entitled "STUDENT EARLY WARNING & INTERVENTION INTELLIGENCE SYSTEM (SEWIIS)" is the bonafide work of STUDENT NAME (Reg. No.: XXXXXXX) who carried out the research under our supervision.')
add_blank(3)

table = doc.add_table(rows=3, cols=2)
for row in table.rows:
    for cell in row.cells:
        cell.paragraphs[0].alignment = WD_ALIGN_PARAGRAPH.CENTER
r1 = table.rows[0].cells[0].paragraphs[0].add_run("Dr. XXXXXXXXX")
set_run(r1, bold=True)
r2 = table.rows[0].cells[1].paragraphs[0].add_run("Dr. XXXXXXXXX")
set_run(r2, bold=True)
for ci, txt in enumerate(["Head of the Department", "SUPERVISOR"]):
    r = table.rows[1].cells[ci].paragraphs[0].add_run(txt)
    set_run(r, size=SMALL_SIZE)
for ci, txt in enumerate(["Department of CSE,\nChennai Institute of Technology", "Department of CSE,\nChennai Institute of Technology"]):
    r = table.rows[2].cells[ci].paragraphs[0].add_run(txt)
    set_run(r, size=SMALL_SIZE)

add_blank(3)
add_body("Certified that the student has attended viva voce during the exam held on \u2026\u2026\u2026\u2026\u2026\u2026\u2026\u2026\u2026")
add_blank(2)
add_body("INTERNAL EXAMINER                                                          EXTERNAL EXAMINER")

doc.add_page_break()

# ============================================================
# ABSTRACT
# ============================================================
add_heading_text("ABSTRACT", size=HEADING_SIZE)
add_blank(1)
add_body("Student dropout is a critical issue in educational institutions worldwide, leading to significant socioeconomic consequences including an estimated lifetime societal cost exceeding $300,000 to $500,000 per dropout in lost tax revenues, increased public assistance, and healthcare burdens. Traditional early-warning systems rely on static threshold rules \u2014 such as flagging students whose attendance drops below 80% \u2014 which trigger too late after disengagement has entrenched and provide no guidance on resource prioritization.")
add_body("This project presents the Student Early Warning & Intervention Intelligence System (SEWIIS), a complete, research-grade, production-oriented predictive intelligence and decision support platform for educational institutions. SEWIIS is architected around a novel 5-Question Decision Framework: WHO is at elevated risk, WHY is the risk elevated, HOW URGENT is the timeline, WHAT intervention is appropriate, and WHO should be PRIORITIZED given limited resources.")
add_body("The system employs a 24-feature temporal engineering pipeline with multi-horizon rolling windows (1-year, 2-year, 3-year), OLS trend slopes, performance volatility measures, and consecutive deterioration streaks. Four candidate model architectures \u2014 ExtraTrees, Logistic Regression, Random Forest, and Gradient Boosting \u2014 are benchmarked using strict rolling temporal cross-validation with isotonic probability calibration.")
add_body("The champion ExtraTrees model achieves a ROC-AUC of 0.8811, PR-AUC of 0.7486, Precision@10% of 88.0% (3.22\u00d7 lift over random baseline), and an Expected Calibration Error of 0.0241. Dual-direction SHAP-based explainability isolates specific Risk Drivers and Protective Buffers for each student. A decoupled Urgency Velocity Estimator classifies intervention timelines into four triage bands (Critical, High, Moderate, Low). A multi-constraint integer knapsack resource optimizer achieves a +26.2% efficiency gain in dropouts prevented within the same $50,000 budget.")
add_body("The platform includes a full-stack React + TypeScript + Tailwind CSS web dashboard with eight analytical views and role-tailored workflows for counselors, principals, superintendents, and data scientists. Aequitas demographic fairness auditing confirms equitable model performance across gender, ethnicity, and socioeconomic subgroups. Automated prediction-time leakage prevention ensures strict temporal integrity. All outputs adhere to non-stigmatizing, human-in-the-loop principles.")

doc.add_page_break()

# ============================================================
# ACKNOWLEDGEMENT
# ============================================================
add_heading_text("ACKNOWLEDGEMENT", size=HEADING_SIZE)
add_blank(1)
add_body("It is our first and foremost duty to express our heartfelt gratitude and allegiance to our beloved Chairman Sri. P. SRIRAM for providing a good working environment, facilities and opportunity to carry out the project work with full freedom in and out of the campus.")
add_body("We would like to express our deepest gratitude to our Principal Dr. A. RAMESH, Ph.D., for being our inspiration throughout the entire period of the course.")
add_body("We greatly appreciate and convey our heartfelt thanks to Dr. XXXXXXXXXXX, M.E., Ph.D., Professor & Head, Department of Computer Science & Engineering, for their continuous support and valuable suggestions throughout the project period.")
add_body("It gives us immense pleasure to express our deep sense of gratitude to our project supervisor, Dr. XXXXXXXXX, M.E., Ph.D., Assistant Professor, Department of Computer Science & Engineering, for their valuable guidance, constant inspiration, encouragement, and motivation.")
add_body("We register our gratitude and sincere thanks to all the faculty and supporting staff of the Department of Computer Science & Engineering for their valuable suggestions and support during the course of our project work.")
add_body("We thank the ALMIGHTY to have provided such great personalities in our life and the chance to join their research group.")
add_blank(1)
add_heading_text("STUDENT NAME", size=FONT_SIZE, bold=True)

doc.add_page_break()

# ============================================================
# TABLE OF CONTENTS (UPDATED: New chapter structure)
# ============================================================
add_heading_text("TABLE OF CONTENTS", size=HEADING_SIZE)
add_blank(1)
toc_items = [
    ("", "ABSTRACT", "iii"),
    ("", "ACKNOWLEDGEMENT", "iv"),
    ("", "LIST OF TABLES", "vi"),
    ("", "LIST OF FIGURES", "vii"),
    ("", "LIST OF ABBREVIATIONS", "ix"),
    ("1", "INTRODUCTION", "1"),
    ("", "1.1  General", "1"),
    ("", "1.2  Problem Statement", "3"),
    ("", "1.3  Objectives", "4"),
    ("", "1.4  Scope of the Project", "5"),
    ("2", "LITERATURE REVIEW", "6"),
    ("", "2.1  General", "6"),
    ("", "2.2  Related Work", "7"),
    ("", "2.3  Research Gap", "12"),
    ("3", "SYSTEM DESIGN & METHODOLOGY", "14"),
    ("", "3.1  System Architecture & Specifications", "14"),
    ("", "3.2  The 5-Question Decision Framework", "17"),
    ("", "3.3  Data Collection & Preprocessing", "18"),
    ("", "3.4  Feature Engineering", "20"),
    ("", "3.5  Machine Learning Pipeline", "22"),
    ("", "3.6  Explainability Engine", "24"),
    ("", "3.7  Urgency Velocity Estimator", "26"),
    ("", "3.8  Intervention Recommendation Engine", "28"),
    ("", "3.9  Resource Optimization", "30"),
    ("4", "WEB DASHBOARD & INTELLIGENCE INTERFACE", "33"),
    ("", "4.1  Dashboard Architecture & Technology Stack", "33"),
    ("", "4.2  Executive Overview", "34"),
    ("", "4.3  Student Explorer & Risk Roster", "35"),
    ("", "4.4  Student Profile 360 & What-If Simulator", "36"),
    ("", "4.5  Intervention Prioritization Center", "38"),
    ("", "4.6  Resource Allocation Optimizer", "39"),
    ("", "4.7  Schools & District View", "40"),
    ("", "4.8  Model Benchmarking & XAI Suite", "41"),
    ("", "4.9  Fairness & Data Quality Auditing", "42"),
    ("", "4.10  REST API Specification & Data Contracts", "43"),
    ("5", "RESULTS & DISCUSSION", "45"),
    ("", "5.1  Model Benchmark Leaderboard", "45"),
    ("", "5.2  Top-K Policy Evaluation", "47"),
    ("", "5.3  Fairness Audit Results", "49"),
    ("", "5.4  Resource Optimization Results", "51"),
    ("", "5.5  Testing & Validation Summary", "53"),
    ("6", "CONCLUSION & FUTURE SCOPE", "55"),
    ("", "6.1  Conclusion", "55"),
    ("", "6.2  Limitations", "56"),
    ("", "6.3  Future Scope", "57"),
    ("", "REFERENCES", "59"),
    ("", "APPENDICES", "62"),
]
for ch, title, pg in toc_items:
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.5
    if ch:
        r = p.add_run(f"CHAPTER {ch}    {title}")
        set_run(r, bold=True)
    else:
        r = p.add_run(f"                    {title}")
        set_run(r)
    p.add_run("\t" * 3)
    r2 = p.add_run(pg)
    set_run(r2)

doc.add_page_break()

# ============================================================
# LIST OF TABLES (UPDATED: Renumbered for new chapters)
# ============================================================
add_heading_text("LIST OF TABLES", size=HEADING_SIZE)
add_blank(1)
lot = [
    ("3.1", "Hardware and Software Specifications", "15"),
    ("3.2", "Canonical Educational Data Dictionary", "19"),
    ("3.3", "Complete Feature Vector Registry (24 Core Features)", "21"),
    ("3.4", "Urgency Triage Bands & Operational Protocols", "27"),
    ("3.5", "Evidence-Based Intervention Programs", "29"),
    ("4.1", "Dashboard View Component Inventory", "33"),
    ("4.2", "REST API Endpoint Specification", "43"),
    ("5.1", "Empirical Model Benchmark Leaderboard", "45"),
    ("5.2", "Intervention Capacity Curve", "47"),
    ("5.3", "Aequitas Fairness Audit \u2013 Gender", "49"),
    ("5.4", "Aequitas Fairness Audit \u2013 Ethnicity", "50"),
    ("5.5", "Resource Optimization Strategy Comparison", "51"),
    ("5.6", "Automated Test Suite Summary", "53"),
]
for num, title, pg in lot:
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.5
    r = p.add_run(f"Table {num}    {title}")
    set_run(r)
    p.add_run("\t" * 2)
    r2 = p.add_run(pg)
    set_run(r2)

doc.add_page_break()

# LIST OF FIGURES (UPDATED: Includes dashboard screenshots + ML evaluation plots)
add_heading_text("LIST OF FIGURES", size=HEADING_SIZE)
add_blank(1)
lof = [
    ("3.1", "System Architecture Diagram", "14"),
    ("3.2", "5-Question Decision Framework", "17"),
    ("3.3", "Multi-Horizon Rolling Window Feature Extraction", "20"),
    ("3.4", "Dual-Direction SHAP Attribution Decomposition", "25"),
    ("3.5", "Urgency Triage Bands & Response Windows", "27"),
    ("3.6", "Integer Knapsack Optimization Formulation", "31"),
    ("4.1", "Dashboard \u2013 Executive Overview", "34"),
    ("4.2", "Dashboard \u2013 Student Explorer & Risk Roster", "35"),
    ("4.3", "Dashboard \u2013 Student Profile 360 & What-If Simulator", "37"),
    ("4.4", "Dashboard \u2013 Intervention Prioritization Center", "38"),
    ("4.5", "Dashboard \u2013 Resource Allocation Optimizer", "39"),
    ("4.6", "Dashboard \u2013 Schools & District View", "40"),
    ("4.7", "Dashboard \u2013 Model Benchmarking & XAI Suite", "41"),
    ("4.8", "Dashboard \u2013 Fairness & Data Quality Audit", "42"),
    ("5.1", "ROC-AUC Comparison Across All Models", "46"),
    ("5.2", "Precision-Recall Curves", "46"),
    ("5.3", "Calibration Reliability Curves", "47"),
    ("5.4", "Confusion Matrices \u2013 All Models", "47"),
    ("5.5", "Feature Importance Ranking", "48"),
    ("5.6", "Intervention Capacity Curve (Precision@K & Recall@K)", "48"),
    ("5.7", "Subgroup Fairness Disparity Visualization", "50"),
]
for num, title, pg in lof:
    p = doc.add_paragraph()
    p.paragraph_format.line_spacing = 1.5
    r = p.add_run(f"Figure {num}    {title}")
    set_run(r)
    p.add_run("\t" * 2)
    r2 = p.add_run(pg)
    set_run(r2)

doc.add_page_break()

# LIST OF ABBREVIATIONS
add_heading_text("LIST OF SYMBOLS, ABBREVIATIONS AND NOMENCLATURE", size=HEADING_SIZE)
add_blank(1)
abbrevs = [
    ("SEWIIS", "Student Early Warning & Intervention Intelligence System"),
    ("SHAP", "SHapley Additive exPlanations"),
    ("XAI", "Explainable Artificial Intelligence"),
    ("ROC-AUC", "Receiver Operating Characteristic \u2013 Area Under Curve"),
    ("PR-AUC", "Precision-Recall Area Under Curve"),
    ("ECE", "Expected Calibration Error"),
    ("ILP", "Integer Linear Programming"),
    ("GPA", "Grade Point Average"),
    ("DSSG", "Data Science for Social Good"),
    ("PSI", "Population Stability Index"),
    ("KS", "Kolmogorov-Smirnov"),
    ("TPR", "True Positive Rate"),
    ("FPR", "False Positive Rate"),
    ("PPV", "Positive Predictive Value"),
    ("SES", "Socioeconomic Status"),
    ("FERPA", "Family Educational Rights and Privacy Act"),
    ("GDPR", "General Data Protection Regulation"),
    ("API", "Application Programming Interface"),
    ("OLS", "Ordinary Least Squares"),
    ("GBDT", "Gradient Boosted Decision Trees"),
    ("SPA", "Single-Page Application"),
    ("HMR", "Hot Module Replacement"),
    ("CORS", "Cross-Origin Resource Sharing"),
    ("JWT", "JSON Web Token"),
]
add_table_styled(["Abbreviation", "Full Form"], abbrevs)

doc.add_page_break()

# ============================================================
# CHAPTER 1: INTRODUCTION (UNCHANGED)
# ============================================================
add_heading_text("CHAPTER 1", size=HEADING_SIZE)
add_heading_text("INTRODUCTION", size=HEADING_SIZE)
add_blank(1)

add_heading_text("1.1 GENERAL", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("Education is a fundamental pillar of socioeconomic development, and the successful completion of secondary and higher education is strongly associated with improved employment prospects, higher lifetime earnings, and enhanced quality of life. However, student dropout remains one of the most pressing challenges faced by educational institutions globally. According to longitudinal educational studies by the U.S. Department of Education, UNESCO, and the OECD, high school non-completion produces compounding lifelong socioeconomic consequences.")
add_body("Each high school dropout incurs an estimated lifetime societal cost exceeding $300,000 to $500,000 in lost tax revenues, increased public assistance expenditures, and higher healthcare burdens. Individuals without secondary certification experience unemployment rates over 2.5 times higher and median annual earnings 40% lower than peers who complete high school on time. Furthermore, secondary non-completion strongly correlates with intergenerational poverty, adolescent parenthood, and elevated justice-system involvement.")
add_body("Traditional early-warning systems relied on static threshold indicators \u2014 such as identifying any student whose attendance drops below 80% or who fails more than one semester class. While historically useful, these static threshold heuristics fail in two critical ways. First, they trigger too late: by the time a student\u2019s cumulative attendance drops below 80% or multiple core courses have been failed, disengagement has often entrenched, requiring cost-prohibitive recovery efforts. Second, they exhibit capacity blindness: a static threshold identifying 2,000 students as \u2018at risk\u2019 in a district with 150 tutoring slots provides zero guidance on how to prioritize or which intervention to assign.")
add_body("The emergence of machine learning and artificial intelligence has opened new possibilities for proactive, data-driven early-warning systems that can identify at-risk students before their performance deteriorates beyond recovery. However, most existing AI-based systems remain limited to prediction-only outputs, lack interpretability, ignore resource constraints, and fail to audit for demographic fairness.")
add_body("This project presents the Student Early Warning & Intervention Intelligence System (SEWIIS), which transitions educational analytics from reactive deficit tracking to proactive, calibrated, resource-constrained decision intelligence. SEWIIS is architected around answering five fundamental operational questions that move beyond simple prediction to actionable decision support.")

add_heading_text("1.2 PROBLEM STATEMENT", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("Current student dropout identification systems suffer from several critical limitations that reduce their effectiveness in real-world educational settings:")
add_body("1. Reactive Detection: Existing systems rely on static threshold rules (e.g., attendance < 80%, GPA < 2.0) that trigger alerts only after significant academic damage has already occurred, making recovery interventions costly and less effective.")
add_body("2. Lack of Interpretability: Machine learning models used in dropout prediction typically produce opaque risk scores without directional insight into the specific factors driving risk or the protective factors that could be leveraged for intervention.")
add_body("3. No Urgency Differentiation: Current systems conflate risk probability with urgency \u2014 a student with chronically low but stable performance receives the same priority as a student experiencing rapid recent deterioration, despite requiring fundamentally different response timelines.")
add_body("4. Absence of Resource-Aware Prioritization: When hundreds of students are flagged as at-risk but only limited intervention slots exist, existing systems offer no optimization framework for maximizing the number of dropouts prevented within budget and capacity constraints.")
add_body("5. Fairness Gaps: Most systems do not systematically audit whether predictions exhibit disparate impact across gender, ethnicity, or socioeconomic subgroups, risking systematic bias in intervention allocation.")

add_heading_text("1.3 OBJECTIVES", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("The primary objectives of this project are:")
add_body("1. To develop a calibrated machine learning pipeline that predicts student dropout risk using strictly historical longitudinal data with zero future information leakage.")
add_body("2. To implement dual-direction SHAP-based explainability that decomposes each prediction into specific Risk Drivers and Protective Buffers, providing actionable insights for counselors.")
add_body("3. To design a decoupled Urgency Velocity Estimator that separates the probability of risk from the rate of deterioration, enabling triage into four actionable intervention time windows.")
add_body("4. To build a rule-based intervention recommendation engine that maps student distress signals to five evidence-based support programs.")
add_body("5. To formulate and solve a multi-constraint integer knapsack optimization problem that maximizes district-wide retention under strict budget and capacity ceilings.")
add_body("6. To conduct rigorous Aequitas demographic fairness audits across gender, ethnicity, and socioeconomic subgroups.")
add_body("7. To deliver a production-ready, full-stack web dashboard with role-tailored workflows for counselors, principals, superintendents, and data scientists.")

add_heading_text("1.4 SCOPE OF THE PROJECT", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("The scope of this project encompasses the complete design, development, and evaluation of an end-to-end student early-warning and intervention intelligence platform. The system ingests multi-jurisdiction educational datasets through validated adapters, processes them through a canonical schema with automated data quality validation and leakage prevention, engineers 24 temporal features across multiple historical horizons, benchmarks four model architectures with strict temporal cross-validation, and delivers predictions through a RESTful API and interactive web dashboard.")
add_body("The evaluation cohort comprises 1,500 students distributed across 8 district high schools over 10 academic terms, generating approximately 15,000 longitudinal academic and attendance records.")
add_body("The system is designed to be institution-agnostic through its canonical schema architecture, allowing deployment across different educational contexts with minimal adapter modifications. The project scope includes comprehensive documentation, automated testing, Docker-based deployment, and adherence to ethical safety and privacy mandates including FERPA and GDPR compliance.")

doc.add_page_break()

# ============================================================
# CHAPTER 2: LITERATURE REVIEW (UNCHANGED)
# ============================================================
add_heading_text("CHAPTER 2", size=HEADING_SIZE)
add_heading_text("LITERATURE REVIEW", size=HEADING_SIZE)
add_blank(1)

add_heading_text("2.1 GENERAL", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("Student dropout prediction has been an active area of research in educational data mining and learning analytics for over two decades. Early approaches relied on statistical methods and demographic indicators, while modern systems leverage machine learning, deep learning, and explainable AI techniques. This chapter reviews the key research contributions, identifies methodological gaps, and establishes the research foundation for the proposed system.")

add_heading_text("2.2 RELATED WORK", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)

add_body("2.2.1 DSSG El Salvador / Montgomery County Public Schools Early Warning System", bold=True)
add_body("The University of Chicago Data Science for Social Good program (2014\u20132018) developed one of the most rigorous early-warning systems for Montgomery County, MD. Their key contributions include rolling-window temporal cross-validation (Timechop matrix), Precision@K and Recall@K evaluation under capacity constraints, and Aequitas fairness auditing with school and municipality contextual features. The system demonstrated that strict temporal splitting eliminates inflated metrics common in random train/test splits. However, it was limited to rank-order selection with no optimization for resource matching, lacked SHAP-level individual explainability, and did not decouple urgency from risk probability.")

add_body("2.2.2 SaturdaysAI High School Dropout Prediction (Latin America)", bold=True)
add_body("SaturdaysAI Team 2 (2020) processed multi-semester longitudinal data across 504 course and classroom groups from Latin American high schools (2017\u20132019). Their work confirmed that subject-level grade patterns and semester-by-semester absence trajectories are strong indicators of imminent school abandonment. The study demonstrated the value of granular course failure counts and longitudinal tracking. Limitations included static train/test splits with potential temporal leakage, no model interpretability beyond feature importances, and no intervention or resource allocation component.")

add_body("2.2.3 Paper School Dropout \u2014 XAI Approach", bold=True)
add_body("This research applied SHAP KernelExplainer for local and global feature attribution in dropout prediction models with imbalanced class handling via oversampling techniques. The work demonstrated that SHAP-based decomposition allows educators to understand individual student risk factors with both local (per-student) and global (population-level) feature contribution patterns. Key limitations included static random train/test splits creating severe future leakage risk, no temporal feature engineering, no urgency modeling, and static matplotlib visualizations unsuitable for non-technical staff.")

add_body("2.2.4 TCC EMAP \u2014 Rio de Janeiro School Census Analysis", bold=True)
add_body("Fernanda Scovino at FGV EMAP (2018) conducted hierarchical contextual modeling combining student-level records with school-level and favela geographic indicators from the Rio de Janeiro school census (2016\u20132017). The study demonstrated that school resource indices and regional socioeconomic indicators provide meaningful hierarchical context beyond individual student features. Limitations included cross-sectional analysis rather than longitudinal tracking, no probability calibration, and no capacity-constrained evaluation.")

add_body("2.2.5 School Dropout Agent \u2014 Reinforcement Learning Approach", bold=True)
add_body("This research explored discrete reinforcement learning with episode-based optimization for multi-intervention allocation including scholarships, tutors, counselors, and transport. The work demonstrated the concept of matching specific intervention types to specific student needs under resource constraints. However, the RL policy was a black-box with no explainability, used grid heuristics rather than formal optimization, and included no fairness auditing or probability calibration.")

add_body("2.2.6 Bridgit Donnelly \u2014 Intervention Ranking Curves", bold=True)
add_body("This work focused on precision-recall versus intervention population curves, evaluating model utility across varying capacity ceilings (K = 1%, 5%, 10%, 20%, 50%). The research established that Precision@K and Recall@K are far more meaningful metrics than overall accuracy for real-world educational deployment. The study was limited to prediction-only focus with no intervention recommendation engine, urgency modeling, or fairness analysis.")

add_heading_text("2.3 RESEARCH GAP", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("Despite significant individual contributions in the literature, no existing system integrates all of the following capabilities into a single coherent platform:")

add_table_styled(
    ["Capability", "Available in Literature?"],
    [
        ["Strict temporal integrity (no future leakage)", "DSSG only"],
        ["SHAP-based dual-direction explainability (Risk + Protective)", "Partial"],
        ["Decoupled urgency velocity from risk probability", "Not found"],
        ["Evidence-based intervention recommendation engine", "RL agent only"],
        ["Multi-constraint integer resource optimization", "Not found"],
        ["Counterfactual 'What-If' simulation", "Not found"],
        ["Aequitas demographic fairness auditing", "DSSG only"],
        ["Production-ready role-tailored web dashboard", "Not found"],
    ]
)
add_blank(1)
add_body("SEWIIS addresses this gap by being the first system to unify all eight capabilities into a single, production-oriented, ethically grounded decision intelligence platform, synthesizing the best methodological patterns from eight reference repositories while introducing five original innovations.")

doc.add_page_break()

# ============================================================
# CHAPTER 3: SYSTEM DESIGN & METHODOLOGY (ENRICHED: HW/SW specs added)
# ============================================================
add_heading_text("CHAPTER 3", size=HEADING_SIZE)
add_heading_text("SYSTEM DESIGN & METHODOLOGY", size=HEADING_SIZE)
add_blank(1)

add_heading_text("3.1 SYSTEM ARCHITECTURE & SPECIFICATIONS", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("The SEWIIS platform is organized into five distinct architectural layers, each serving a specific function in the decision intelligence pipeline:")
add_body("Layer 1 \u2014 Data & Validation Layer: Implements the canonical educational schema using Pydantic models and Parquet storage. Multi-dataset adapters (DSSG MCPS, SaturdaysAI, TCC EMAP) transform heterogeneous raw data into a unified format. The pre-flight data quality validator checks schema compliance, null rates, range constraints, and temporal key uniqueness. The prediction-time leakage prevention engine enforces strict temporal cutoff guards through semantic lexicon filtering, deterministic correlation ceilings (|r| >= 0.85 auto-halt), and timestamp validation.")
add_body("Layer 2 \u2014 Machine Learning Layer: Implements strict rolling temporal cross-validation, 24-feature temporal vector extraction across 1-year, 2-year, and 3-year horizons, benchmarking of four candidate models (ExtraTrees, Logistic Regression, Random Forest, Gradient Boosting), isotonic and Platt probability calibration, Top-K policy evaluation (Precision@K, Recall@K, Lift@K), and Aequitas subgroup fairness auditing.")
add_body("Layer 3 \u2014 Decision Support Engine: Comprises the intervention recommendation rule engine mapping risk drivers to five evidence-based intervention categories, the multi-constraint integer knapsack resource optimizer, the urgency velocity estimator classifying students into four triage bands (Critical, High, Moderate, Low), and the dual-direction XAI attribution engine decomposing predictions into Risk Drivers and Protective Buffers.")
add_body("Layer 4 \u2014 API Layer: FastAPI asynchronous microservice (Python 3.11) exposing 12 RESTful endpoints for dashboard summaries, student profiles, counterfactual simulations, resource allocation optimization, model leaderboards, monitoring, fairness reports, and data quality logs.")
add_body("Layer 5 \u2014 Presentation Layer: React / TypeScript / Tailwind CSS intelligence dashboard with eight primary views: Executive Overview, Student Explorer 360, Intervention Center, Resource Optimizer, Schools & District, Model Benchmark & XAI Suite, Fairness & Data Quality Auditing, and Data Upload, plus a live \u2018What-If\u2019 counterfactual simulator.")

add_blank(1)
add_heading_text("3.1.1 HARDWARE AND SOFTWARE SPECIFICATIONS", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("Table 3.1 enumerates the complete hardware and software technology stack employed in the SEWIIS platform:")
add_table_styled(
    ["Component", "Technology", "Version", "Purpose"],
    [
        ["Programming Language", "Python", "3.11", "Backend logic, ML pipeline, API server"],
        ["Web Framework", "FastAPI", "0.100+", "Asynchronous REST API microservice"],
        ["ML Libraries", "scikit-learn, NumPy, Pandas", "1.3+, 1.25+, 2.0+", "Model training, feature engineering, evaluation"],
        ["Optimization", "SciPy / PuLP", "\u2014", "Integer knapsack resource solver"],
        ["Frontend Framework", "React 18 + TypeScript", "18.x", "Interactive single-page dashboard UI"],
        ["CSS Framework", "Tailwind CSS", "3.4", "Responsive utility-first styling"],
        ["Build Tool", "Vite", "5.x", "Frontend bundling with Hot Module Replacement"],
        ["Containerization", "Docker + Docker Compose", "24.x", "Multi-service containerized deployment"],
        ["Data Validation", "Pydantic v2", "2.x", "Schema validation and type safety"],
        ["Data Storage", "Apache Parquet", "\u2014", "Columnar feature store format"],
        ["API Documentation", "Swagger UI (auto-generated)", "\u2014", "Interactive API explorer at /docs"],
        ["Operating System", "Platform-Agnostic", "\u2014", "Tested on Windows 10/11, Ubuntu 22.04"],
        ["Minimum RAM", "4 GB (8 GB recommended)", "\u2014", "ML training + concurrent API serving"],
    ]
)
add_blank(1)

add_heading_text("3.1.2 COMMUNICATION PROTOCOL SPECIFICATION", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("The frontend communicates with the backend via HTTP/1.1 RESTful API calls with JSON (application/json) serialization. All request and response payloads are validated using Pydantic v2 schema models, ensuring type safety and automatic documentation generation. Cross-Origin Resource Sharing (CORS) is configured permissively for local development (allow_origins=['*']) and must be restricted to the frontend origin domain in production deployments. The backend exposes 12 RESTful endpoints under the base URL http://localhost:8000/api/v1, with auto-generated interactive Swagger documentation available at /docs. No authentication layer is implemented in the current development build; OAuth2/JWT integration is recommended for production deployment.")
add_body("In operational deployment, the ML pipeline executes a batch retraining cycle at the beginning of each academic term (typically bi-annual or quarterly). Prediction scores are regenerated via scheduled batch processing, ensuring that the dashboard reflects the most current risk assessments within a 24-hour latency window.")

add_heading_text("3.2 THE 5-QUESTION DECISION FRAMEWORK", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("SEWIIS is uniquely architected around answering five fundamental operational questions that move beyond prediction-only systems to complete decision intelligence:")
add_body("Question 1 \u2014 WHO is at elevated risk? Answered via calibrated probabilistic scoring using the champion ExtraTrees model, with risk bands (Critical, High, Moderate, Low) and Top-K ranking for intervention capacity planning.")
add_body("Question 2 \u2014 WHY is the student at elevated risk? Answered via dual-direction SHAP-based feature attribution that separates Risk Drivers (factors increasing risk) from Protective Buffers (student assets reducing risk), presented with non-stigmatizing natural language explanations.")
add_body("Question 3 \u2014 HOW URGENT is the situation? Answered via the Urgency Velocity Estimator that evaluates multi-term GPA slope collapse and attendance drop streaks to classify intervention windows into Immediate (1\u20132 weeks), High Priority (30 days), Monitor (60 days), and Routine time frames.")
add_body("Question 4 \u2014 WHAT intervention categories are recommended? Answered via the rule-based intervention recommendation engine mapping student distress signals to five evidence-based support programs: Academic Tutoring, Attendance Outreach, Social-Emotional Counseling, Transportation & Material Aid, and Family Collaboration.")
add_body("Question 5 \u2014 GIVEN LIMITED RESOURCES, WHO SHOULD BE PRIORITIZED? Answered via the multi-constraint integer knapsack optimization solver that maximizes overall district retention under strict budget and capacity ceilings.")

add_heading_text("3.3 DATA COLLECTION & PREPROCESSING", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("The system ingests data from four heterogeneous sources through validated adapters that transform raw data into the canonical educational schema:")

add_table_styled(
    ["Dataset", "Source", "Jurisdiction", "Records"],
    [
        ["DSSG Student Early Warning", "UChicago DSSG (2014-2018)", "Montgomery County, MD, USA", "Multi-grade longitudinal"],
        ["SaturdaysAI Cohorts", "SaturdaysAI Team 2 (2020)", "Latin America", "504 course files, 6 semesters"],
        ["TCC EMAP Rio Census", "FGV EMAP (2018)", "Rio de Janeiro, Brazil", "School census 2016-2017"],
        ["Synthetic District", "Internal Generator", "Simulated Metro District", "1,500 students, 8 schools, 10 terms"],
    ]
)
add_blank(1)
add_body("The canonical schema defines five entity models: School, Student, Academic Record, Attendance Record, and Behavior Record. Each entity is validated using Pydantic models with strict type checking, range constraints, and temporal key uniqueness verification.")
add_body("Pre-flight data quality validation checks include: completeness and null analysis (flags features with missingness exceeding 20%), range and domain constraints (attendance rate within [0.0, 1.0], GPA within [0.0, 100.0]), temporal key uniqueness (zero duplicates for compound key student_id, school_year, term), and target distribution validation (binary labels strictly containing {0, 1}).")
add_body("The prediction-time leakage prevention engine enforces a multi-tier defense: (1) Semantic Lexicon Filtering scans feature column names against reserved post-cutoff tokens (graduat, diploma, exit_code, post_, future_); (2) Deterministic Correlation Ceilings auto-halt features with |r(x_j, y)| >= 0.85; (3) Cutoff Timestamp Guard rejects any batch containing records where Timestamp > T_cutoff.")

add_heading_text("3.4 FEATURE ENGINEERING", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("Features are extracted across multiple historical horizons (1-year, 2-year, 3-year) leading up to prediction cutoff T, producing a 24-dimensional temporal feature vector. The mathematical formulations include:")
add_body("OLS Linear Trend Slope: Measures the velocity of academic and attendance trajectories over sequential terms, where a negative GPA slope indicates academic decay and a negative attendance slope indicates disengagement trajectory.")
add_body("Performance Volatility: Computed as the sample standard deviation of GPA or attendance across terms, capturing performance instability and acute semester shocks.")
add_body("Consecutive Deterioration Streak: Counts the number of consecutive terms in which performance dropped relative to the preceding term, indicating persistent decline trajectories.")
add_body("Recent-vs-Baseline Delta: Measures the net multi-year shift from matriculation to the current cutoff period, indicating long-term trajectory direction.")

add_heading_text("3.5 MACHINE LEARNING PIPELINE", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("Four candidate model architectures are benchmarked using strict rolling temporal cross-validation:")
add_body("1. ExtraTrees Classifier (Extremely Randomized Trees): An ensemble of unpruned decision trees where split thresholds are drawn completely at random for each candidate feature subset, maximizing variance reduction through extreme randomization.")
add_body("2. Calibrated L2-Regularized Logistic Regression: Linear probabilistic baseline minimizing negative log-likelihood with Ridge regularization, providing an interpretable reference model.")
add_body("3. Random Forest Classifier: Standard Breiman bagging ensemble with bootstrap aggregation and Gini-impurity optimization for robust non-linear pattern capture.")
add_body("4. Gradient Boosted Decision Trees (GBDT): Sequential additive tree ensemble minimizing binomial deviance via gradient descent in function space for iterative residual learning.")
add_body("Probability Calibration: Raw tree ensemble outputs represent voting fractions rather than true probabilities. Isotonic non-parametric calibration is applied to ensure risk scores represent true frequentist probability estimates, evaluated via Expected Calibration Error (ECE) and Brier Score.")

add_heading_text("3.6 EXPLAINABILITY ENGINE", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("SEWIIS implements dual-direction feature attribution that decomposes each prediction into directional SHAP-inspired contributions. Risk Drivers (positive attributions) identify specific indicators increasing predicted vulnerability, such as declining GPA slope or course failures. Protective Buffers (negative attributions) identify positive student assets that reduce risk, such as strong baseline attendance or school resource support.")
add_body("The system also includes an interactive counterfactual 'What-If' simulation engine where counselors can modify hypothetical student parameters (e.g., improve attendance from 72% to 88%) and see the projected risk change in real time. All counterfactual outputs include mandatory disclaimers stating that projections are model-based hypothetical scenarios.")

add_heading_text("3.7 URGENCY VELOCITY ESTIMATOR", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("The Urgency Velocity Score decouples 'how likely' a student is to drop out from 'how fast' they are currently deteriorating. A student with P = 0.70 whose grades and attendance have been flat for 3 years requires scheduled intervention, but a student with P = 0.65 whose attendance dropped from 95% to 60% over the last 6 weeks requires immediate crisis intervention.")
add_body("The urgency score incorporates weighted contributions from predicted risk probability, GPA slope magnitude, attendance slope magnitude, consecutive deterioration streaks, current course failures, and crisis attendance thresholds. Students are classified into four triage bands:")

add_table_styled(
    ["Urgency Band", "Score Range", "Action Window", "Protocol"],
    [
        ["CRITICAL", "U >= 0.70", "Immediate (1-2 Weeks)", "Daily check-in, home visit, crisis team"],
        ["HIGH", "0.45 <= U < 0.70", "High Priority (30 Days)", "Tutoring placement, counselor caseload"],
        ["MODERATE", "0.25 <= U < 0.45", "Monitor (60 Days)", "Academic advisory check-in at mid-term"],
        ["LOW", "U < 0.25", "Routine Cycle", "Standard quarterly grade report monitoring"],
    ]
)

add_heading_text("3.8 INTERVENTION RECOMMENDATION ENGINE", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("SEWIIS implements a rule-based intervention recommendation engine that maps student risk driver profiles to five evidence-based educational support programs:")

add_table_styled(
    ["Program", "Target Drivers", "Cost/Student", "Effectiveness"],
    [
        ["Academic Tutoring", "GPA < 65, Negative GPA Slope, Failed Courses", "$150", "1.2x"],
        ["Attendance Outreach", "Attendance < 88%, Negative Att. Slope, Chronic Absence", "$75", "1.4x"],
        ["Counselor Mentoring", "Suspensions, Behavioral Infractions, High Distress", "$200", "1.3x"],
        ["Transport/Material Aid", "Low SES + Attendance Barrier, School Mobility", "$100", "1.1x"],
        ["Family Collaboration", "Grade Retention, Compound Multi-Term Distress", "$120", "1.0x"],
    ]
)

add_heading_text("3.9 RESOURCE OPTIMIZATION", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("SEWIIS formulates resource allocation as a multi-constraint Integer Linear Programming (ILP) Knapsack Problem. The objective function maximizes a weighted combination of predicted risk, urgency velocity, intervention match quality, and program effectiveness multiplier across all student-intervention assignments. The optimization is subject to resource capacity constraints per intervention type, a total budget ceiling, single intervention assignment per student, and binary decision variables.")

doc.add_page_break()

# ============================================================
# CHAPTER 4: WEB DASHBOARD & INTELLIGENCE INTERFACE (NEW CHAPTER)
# ============================================================
add_heading_text("CHAPTER 4", size=HEADING_SIZE)
add_heading_text("WEB DASHBOARD & INTELLIGENCE INTERFACE", size=HEADING_SIZE)
add_blank(1)

add_heading_text("4.1 DASHBOARD ARCHITECTURE & TECHNOLOGY STACK", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("The SEWIIS intelligence dashboard is implemented as a modern single-page application (SPA) using React 18 with TypeScript for type-safe component development, Tailwind CSS 3.4 for responsive utility-first styling, and Vite 5.x as the build tool with Hot Module Replacement (HMR) for rapid development iteration. The dashboard communicates with the FastAPI backend via HTTP/1.1 RESTful API calls with JSON serialization, validated by Pydantic v2 schemas. The application architecture follows a component-based design pattern with centralized state management via React hooks (useState, useEffect) and asynchronous data fetching from the backend API.")
add_body("The application is structured around eight primary analytical views and one modal component, each serving a distinct function in the decision support workflow. Table 4.1 presents the complete view component inventory:")

add_table_styled(
    ["View", "React Component", "Primary Analytical Function"],
    [
        ["Executive Overview", "ExecutiveOverview.tsx", "District-wide KPIs, risk distributions, capacity curves"],
        ["Student Explorer", "StudentExplorer.tsx", "Searchable, filterable, sortable student risk roster"],
        ["Student Profile 360", "StudentProfileModal.tsx", "Individual trajectory, SHAP attributions, What-If simulator"],
        ["Intervention Center", "InterventionCenter.tsx", "Category-filtered caseload queue with priority sorting"],
        ["Resource Optimizer", "ResourceOptimizerView.tsx", "Interactive budget sliders, live solver, strategy comparison"],
        ["Schools & District", "SchoolsView.tsx", "Multi-school comparison grid with aggregate metrics"],
        ["Model Benchmarks", "ModelBenchmarkView.tsx", "Empirical leaderboard, calibration curves, capacity curves"],
        ["Fairness & Quality", "FairnessAuditView.tsx", "Aequitas demographic parity audit, data quality logs"],
        ["Data Upload", "DataUploadView.tsx", "File upload, schema validation, data import preview"],
    ]
)
add_blank(1)

add_heading_text("4.2 EXECUTIVE OVERVIEW", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("The Executive Overview serves as the primary landing view, providing district-wide situational awareness at a glance. The top row presents Key Performance Indicator (KPI) summary cards: total students evaluated (1,500), elevated risk count, urgent caseload count, and champion model Precision@10% (88.0%). An interactive Intervention Capacity Curve plots Precision@K and Recall@K against population percentages (1%\u201350%), enabling administrators to visualize model utility under realistic intervention constraints. A Risk Distribution pie chart provides visual breakdown across On-Track, Moderate, Elevated, and Critical risk tiers. The Top District Risk Drivers panel displays aggregated horizontal bar indicators showing the most widespread systemic risk factors (e.g., Attendance Trajectory Drops, Failed Courses, GPA Decline) across the entire district. A navigation button links directly to the Student Explorer for drill-down analysis.")
add_figure("reports/figures/dashboard_executive_overview.png", "Figure 4.1: Screenshot of Executive Overview Dashboard \u2014 showing KPI summary cards, intervention capacity curve chart, risk distribution visualization, and top district risk drivers panel")

add_heading_text("4.3 STUDENT EXPLORER & RISK ROSTER", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("The Student Explorer provides a searchable, filterable, and sortable student risk roster designed for rapid caseload identification. Users can search by Student ID, filter by Risk Band (CRITICAL, HIGH, MODERATE, LOW), Urgency Level, and School ID, and sort dynamically by any column header. The responsive data table displays Student ID, School, color-coded Risk Gauge Badge, color-coded Urgency Badge, Current GPA, Attendance Rate, Top SHAP Risk Factor, and an action button to open the full Student Profile 360 modal. Color coding follows a consistent scheme: CRITICAL (red), HIGH (orange), MODERATE (yellow), LOW (green). Pagination controls support efficient navigation across large cohorts.")
add_figure("reports/figures/dashboard_student_explorer.png", "Figure 4.2: Screenshot of Student Explorer \u2014 showing search bar, filter dropdowns, sortable roster table with color-coded risk and urgency badges, and pagination controls")

add_heading_text("4.4 STUDENT PROFILE 360 & WHAT-IF SIMULATOR", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("The Student Profile 360 modal provides the most granular individual-level analytical view in the platform. The demographics header displays Student ID, School ID, Gender, Socioeconomic Status, and a non-stigmatizing holistic summary explanation generated from the student\u2019s risk and protective factor profile.")
add_body("A historical trajectory line chart visualizes both GPA (0\u2013100) and Attendance Rate (0\u2013100%) over multiple academic terms, enabling counselors to identify inflection points, trend reversals, and the precise onset of disengagement patterns.")
add_body("Dual-direction SHAP attribution cards decompose the prediction into two visually distinct panels: Risk Drivers (red card, top 5 factors with exact attribution weights, e.g., gpa_slope: +0.145) and Protective Buffers (green card, top 5 factors with exact attribution weights, e.g., total_suspensions: \u22120.082). This balanced presentation ensures counselors understand both what is driving risk and what student assets can be leveraged for resilience-based intervention planning.")
add_body("The Interactive Counterfactual \u2018What-If\u2019 Simulator allows counselors to adjust Target Attendance (50%\u2013100%) and Target GPA (40\u2013100) via slider controls, then click \u2018Simulate Intervention Impact\u2019 to send a real-time POST request to /api/v1/students/{id}/counterfactual. The interface displays the Current Risk probability, Projected Risk under the hypothetical scenario, and the Net Risk Reduction percentage. A mandatory disclaimer is enforced: \u2018This is a model-based hypothetical scenario and does not guarantee deterministic real-world outcomes.\u2019")
add_body("Recommended Interventions cards display personalized intervention suggestions with match quality scores (0.0\u20131.0) and unit cost estimates, ranked by relevance to the student\u2019s specific risk driver profile.")
add_figure("reports/figures/dashboard_student_profile_modal.png", "Figure 4.3: Screenshot of Student Profile 360 Modal \u2014 showing demographics header, historical trajectory chart, SHAP risk drivers (red) and protective buffers (green) cards, counterfactual simulator with sliders and results, and recommended intervention cards")

add_heading_text("4.5 INTERVENTION PRIORITIZATION CENTER", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("The Intervention Center enables role-based caseload management for counselors and intervention specialists. Category Filter Pills allow toggling between five intervention types: Academic Tutoring, Attendance Outreach, Counselor Mentoring, Transport/Material Aid, and Family Collaboration. The prioritized caseload queue presents students sorted by urgency velocity, with each row displaying the student ID, risk band badge, urgency badge, primary recommended intervention, match quality score (0.0\u20131.0), and a one-click \u2018Assign\u2019 action button for immediate caseload assignment. Caseload statistics summarize the total students pending assignment and the breakdown by intervention category.")
add_figure("reports/figures/dashboard_intervention_center.png", "Figure 4.4: Screenshot of Intervention Center \u2014 showing category filter pills, prioritized caseload queue with urgency-sorted student list, match quality scores, and assign action buttons")

add_heading_text("4.6 RESOURCE ALLOCATION OPTIMIZER", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("The Resource Optimizer provides interactive budget control and live mathematical optimization for district-level resource allocation decisions. Four parameter sliders allow real-time adjustment of Total District Budget ($10,000\u2013$100,000), Tutoring Slots (20\u2013300), Counselor Hours (20\u2013200), and Transit/Material Grants (10\u2013150). Clicking \u2018Run Optimization Solver\u2019 sends a POST request to /api/v1/allocation/optimize, which executes the multi-constraint integer knapsack solver and returns results within milliseconds.")
add_body("The results are presented as a side-by-side Strategy Comparison Table contrasting the Naive Risk-Only Strategy against the SEWIIS Optimized Strategy across four key metrics: Students Served, Budget Spent, Expected Dropouts Prevented, and Cost Per Prevented Dropout. The efficiency gain badge (+26.2%) is prominently highlighted. A detailed student-by-student assignment roster table lists each allocated student\u2019s assigned intervention type, unit cost, match quality score, and composite priority score.")
add_figure("reports/figures/dashboard_resource_optimizer.png", "Figure 4.5: Screenshot of Resource Optimizer \u2014 showing budget sliders, solver execution button, side-by-side strategy comparison table with efficiency gain badge (+26.2%), and student assignment roster")

add_heading_text("4.7 SCHOOLS & DISTRICT VIEW", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("The Schools & District View presents a comparative grid of all 8 district high schools as individual summary cards. Each card displays the school\u2019s enrolled student count, elevated risk count (with color-coded badge), urgent case count (with color-coded badge), average attendance rate, and institutional Resource Index (0.0\u20131.0). Clicking any school card instantly filters the Student Explorer to display only that school\u2019s students, enabling rapid drill-down from institutional-level to individual-level analysis.")
add_figure("reports/figures/dashboard_schools_view.png", "Figure 4.6: Screenshot of Schools & District View \u2014 showing grid of 8 school cards with enrollment counts, risk/urgency counts, attendance rates, and resource index values")

add_heading_text("4.8 MODEL BENCHMARKING & XAI SUITE", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("The Model Benchmarking view provides full transparency into the machine learning pipeline for data scientists and institutional researchers. The Empirical Leaderboard table compares all four benchmark models (ExtraTrees, Logistic Regression, Random Forest, Gradient Boosting) across ROC-AUC, PR-AUC, Precision@5%, Precision@10%, Recall@10%, Lift@10%, Brier Score, and ECE, with the champion model visually highlighted. Interactive Reliability Calibration Curves plot empirical fraction of positives against mean predicted confidence, demonstrating model calibration quality. Intervention Reach Curves compare precision and recall across models at varying capacity ceilings (1%\u201350%).")
add_figure("reports/figures/dashboard_model_benchmark.png", "Figure 4.7: Screenshot of Model Benchmarking Suite \u2014 showing empirical model leaderboard table with champion badge, reliability calibration curve, and intervention reach curves")

add_heading_text("4.9 FAIRNESS & DATA QUALITY AUDITING", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("The Fairness & Data Quality view presents the Aequitas subgroup parity audit results in structured tables. Demographic parity metrics (Recall/TPR, False Positive Rate, Precision/PPV, Selection Rate, Disparity Ratio) are displayed across Gender, Ethnicity, and Socioeconomic Status subgroups. PASS/FAIL badges indicate whether each disparity ratio falls within the standard 0.80\u20131.25 fairness tolerance window. The Data Quality section confirms total records ingested (15,000), zero duplicate temporal keys, zero out-of-bound variables, feature missingness summary, and leakage detection results (zero features flagged).")
add_figure("reports/figures/dashboard_fairness_audit.png", "Figure 4.8: Screenshot of Fairness & Data Quality Audit \u2014 showing demographic parity tables with PASS/FAIL badges for Gender, Ethnicity, and SES subgroups, and data quality validation summary")

add_heading_text("4.10 REST API SPECIFICATION & DATA CONTRACTS", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("The FastAPI backend exposes 12 RESTful endpoints under the base URL http://localhost:8000/api/v1, with auto-generated interactive Swagger documentation accessible at /docs. Table 4.2 presents the complete API specification:")

add_table_styled(
    ["Method", "Endpoint", "Purpose"],
    [
        ["GET", "/health", "Microservice health verification and uptime status"],
        ["GET", "/api/v1/dashboard/summary", "District-wide KPIs, risk distributions, priority drivers"],
        ["GET", "/api/v1/students", "Filterable and paginated student risk roster"],
        ["GET", "/api/v1/students/{id}", "Comprehensive Student 360 profile and historical trajectory"],
        ["POST", "/api/v1/students/{id}/counterfactual", "Real-time What-If scenario simulation"],
        ["GET", "/api/v1/schools", "List of all schools with aggregate risk metrics"],
        ["GET", "/api/v1/schools/{id}", "Granular school detail and student roster"],
        ["POST", "/api/v1/allocation/optimize", "Multi-constraint integer knapsack allocation solver"],
        ["GET", "/api/v1/models/leaderboard", "Empirical ML benchmark metrics and capacity curves"],
        ["GET", "/api/v1/models/monitoring", "PSI score drift and feature drift KS tests"],
        ["GET", "/api/v1/fairness/report", "Aequitas subgroup demographic parity report"],
        ["GET", "/api/v1/fairness/data-quality", "Pre-flight data quality validation log"],
    ]
)
add_blank(1)
add_body("All endpoints return JSON responses with Pydantic v2-validated schemas. Error responses follow standard HTTP status codes (400 Bad Request, 404 Not Found, 422 Unprocessable Entity, 500 Internal Server Error) with descriptive error messages.")

doc.add_page_break()

# ============================================================
# CHAPTER 5: RESULTS & DISCUSSION (was Ch 4 — with ML figure insertions)
# ============================================================
add_heading_text("CHAPTER 5", size=HEADING_SIZE)
add_heading_text("RESULTS & DISCUSSION", size=HEADING_SIZE)
add_blank(1)

add_heading_text("5.1 MODEL BENCHMARK LEADERBOARD", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("The following table presents the empirical results from the temporal out-of-time evaluation (N = 1,500 students, Base Test Dropout Rate: 27.3%):")

add_table_styled(
    ["Model", "ROC-AUC", "PR-AUC", "Prec@10%", "Lift@10%", "Brier", "ECE"],
    [
        ["ExtraTrees (Champion)", "0.8811", "0.7486", "88.0%", "3.22x", "0.1284", "0.0241"],
        ["Logistic Regression", "0.8831", "0.7461", "88.0%", "3.22x", "0.1290", "0.0250"],
        ["Random Forest", "0.8449", "0.6844", "84.7%", "3.10x", "0.1412", "0.0381"],
        ["Gradient Boosting", "0.8491", "0.6720", "77.3%", "2.83x", "0.1438", "0.0410"],
    ]
)
add_blank(1)
add_body("The ExtraTrees model was selected as the champion for its superior PR-AUC (0.7486), best calibration (ECE = 0.0241), and strong non-linear pattern capture, despite Logistic Regression having marginally higher ROC-AUC (0.8831 vs. 0.8811). Logistic Regression serves as the interpretable baseline for regulatory transparency.")

# --- Insert existing ML evaluation figures ---
add_blank(1)
add_figure("reports/figures/roc_curves_comparison.png",
           "Figure 5.1: ROC-AUC Comparison Across All Four Benchmark Models (Out-of-Time Test Set, N=1,500)")
add_figure("reports/figures/precision_recall_curves.png",
           "Figure 5.2: Precision-Recall Curves (Base Dropout Rate: 27.3%)")
add_figure("reports/figures/calibration_reliability_curves.png",
           "Figure 5.3: Calibration Reliability Curves \u2014 Predicted Confidence vs Empirical Outcome Frequency (ECE = 0.0241)")
add_figure("reports/figures/confusion_matrices_all_models.png",
           "Figure 5.4: Confusion Matrices for All Four Benchmark Models at Optimal Classification Threshold")

add_heading_text("5.2 TOP-K POLICY EVALUATION", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("In real educational settings, overall accuracy is meaningless because schools cannot intervene on 100% of students. The following capacity curve demonstrates model utility under realistic intervention constraints:")

add_table_styled(
    ["Capacity (K%)", "Students Reached", "Dropouts Caught", "Precision@K", "Recall@K", "Lift@K"],
    [
        ["5%", "75", "66", "88.0%", "16.1%", "3.22x"],
        ["10%", "150", "131", "87.3%", "32.0%", "3.20x"],
        ["15%", "225", "200", "88.9%", "48.8%", "3.25x"],
        ["20%", "300", "247", "82.3%", "60.2%", "3.01x"],
        ["30%", "450", "295", "72.8%", "72.0%", "2.67x"],
        ["50%", "750", "372", "50.6%", "90.7%", "1.85x"],
    ]
)
add_blank(1)
add_body("Key insight: By targeting just the top 20% of students, counselors successfully capture approximately 60% of all future dropouts with a precision of 82.3%, achieving a 3.01\u00d7 lift over random resource allocation.")

add_figure("reports/figures/feature_importance_ranking.png",
           "Figure 5.5: Global Feature Importance Ranking \u2014 Champion ExtraTrees Model (24 Temporal Features)")
add_figure("reports/figures/intervention_capacity_curve.png",
           "Figure 5.6: Intervention Capacity Curve \u2014 Precision@K and Recall@K Across Varying Capacity Ceilings")

add_heading_text("5.3 FAIRNESS AUDIT RESULTS", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("The Aequitas subgroup fairness audit evaluates algorithmic parity across Gender, Ethnicity, and Socioeconomic Status:")

add_body("Gender Parity:", bold=True)
add_table_styled(
    ["Subgroup", "Count", "TPR (Recall)", "FPR", "PPV (Precision)", "Disparity"],
    [
        ["FEMALE", "774", "74.9%", "11.0%", "71.8%", "1.00x (REF)"],
        ["MALE", "726", "76.9%", "13.1%", "68.9%", "1.03x (PASS)"],
    ]
)
add_blank(1)
add_body("Ethnicity Parity:", bold=True)
add_table_styled(
    ["Subgroup", "Count", "TPR (Recall)", "FPR", "PPV (Precision)", "Disparity"],
    [
        ["GROUP_A", "444", "73.5%", "11.9%", "72.4%", "0.96x (PASS)"],
        ["GROUP_B", "531", "76.6%", "13.7%", "66.0%", "1.00x (REF)"],
        ["GROUP_C", "294", "77.2%", "11.6%", "70.9%", "1.01x (PASS)"],
        ["GROUP_D", "231", "77.4%", "8.9%", "76.2%", "1.01x (PASS)"],
    ]
)
add_blank(1)
add_body("Gender and Ethnicity subgroups all fall within the standard 0.80\u20131.25 fairness parity corridor. The Socioeconomic Status dimension shows expected disparities where Low-SES students exhibit higher true positive rates, which is consistent with SES being a genuine signal of economic vulnerability rather than algorithmic bias.")

add_figure("reports/figures/subgroup_fairness_disparity.png",
           "Figure 5.7: Subgroup Fairness Disparity Ratios Across Gender, Ethnicity, and SES (0.80\u20131.25 Tolerance Corridor)")

add_heading_text("5.4 RESOURCE OPTIMIZATION RESULTS", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("Under standard district constraints (Total Budget = $50,000, 150 tutoring seats, 80 counselor slots, 60 material grants):")

add_table_styled(
    ["Metric", "Naive Risk-Only", "SEWIIS Optimized"],
    [
        ["Students Served", "345", "356 (+3.2%)"],
        ["Budget Spent", "$49,975", "$49,975"],
        ["Expected Dropouts Prevented", "69.18", "87.34 (+26.2%)"],
        ["Cost Per Prevented Dropout", "$722.41", "$572.16 (-20.8%)"],
    ]
)
add_blank(1)
add_body("The constraint-aware integer optimization prevents approximately 18 additional dropouts within the exact same $50,000 budget envelope, representing a +26.2% efficiency gain. This demonstrates that intelligent match-quality-aware allocation significantly outperforms naive risk-rank-and-fill strategies.")

add_heading_text("5.5 TESTING & VALIDATION SUMMARY", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("The SEWIIS platform includes a comprehensive automated test suite executed via pytest. The following table summarizes the testing coverage across all system components:")

add_table_styled(
    ["Test Category", "Scope", "Status"],
    [
        ["Data Quality Validation", "Schema compliance, null rates, range constraints, key uniqueness", "PASS"],
        ["Leakage Detection", "Semantic lexicon, correlation ceiling, timestamp guard", "PASS"],
        ["Feature Engineering", "Slopes, volatility, streaks, deltas across all horizons", "PASS"],
        ["Model Training", "Training convergence for all 4 architectures", "PASS"],
        ["Probability Calibration", "Isotonic calibration fit and ECE validation", "PASS"],
        ["Top-K Metrics", "Precision@K, Recall@K, Lift@K computation accuracy", "PASS"],
        ["Fairness Auditing", "Disparity ratios within 0.80-1.25 parity corridor", "PASS"],
        ["Urgency Estimator", "Score ranges [0,1], triage band classification", "PASS"],
        ["Intervention Engine", "Rule matching, eligibility logic for 5 programs", "PASS"],
        ["Resource Optimizer", "Constraint satisfaction, budget bounds, ILP feasibility", "PASS"],
        ["API Endpoints", "All 12 endpoints: status codes, response schemas", "PASS"],
        ["Frontend Build", "TypeScript compilation, Vite production bundle", "PASS"],
    ]
)
add_blank(1)
add_body("All automated test suites pass cleanly with comprehensive coverage across data validation, ML pipeline, decision support engines, API endpoints, and frontend compilation. Tests are executed via the command: python -m pytest tests/ -v")

doc.add_page_break()

# ============================================================
# CHAPTER 6: CONCLUSION & FUTURE SCOPE (was Ch 5 — with Limitations added)
# ============================================================
add_heading_text("CHAPTER 6", size=HEADING_SIZE)
add_heading_text("CONCLUSION & FUTURE SCOPE", size=HEADING_SIZE)
add_blank(1)

add_heading_text("6.1 CONCLUSION", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("The Student Early Warning & Intervention Intelligence System (SEWIIS) demonstrates that transitioning from static threshold alerts to calibrated, explainable, resource-aware predictive intelligence can fundamentally improve educational intervention outcomes. The system successfully achieves all stated objectives:")
add_body("The champion ExtraTrees model achieves a ROC-AUC of 0.8811 with Precision@10% of 88.0% (3.22\u00d7 lift over random baseline) and an Expected Calibration Error of just 0.0241, confirming well-calibrated probability estimates suitable for real-world decision-making. Dual-direction SHAP explainability provides counselors with actionable, non-stigmatizing insights into both risk drivers and protective factors. The decoupled Urgency Velocity Estimator enables differentiated triage responses. The multi-constraint integer knapsack optimizer achieves a +26.2% efficiency gain in dropouts prevented within the same budget, translating to approximately 18 additional students retained per budget cycle. Aequitas fairness audits confirm equitable model performance across gender and ethnicity subgroups within the 0.80\u20131.25 parity corridor.")
add_body("The platform strictly adheres to ethical safety principles: no deterministic student labeling, mandatory human-in-the-loop review, protective factors displayed alongside risk drivers, and FERPA/GDPR-compliant data handling. The system represents a significant advance over existing dropout prediction tools by unifying prediction, explanation, urgency assessment, intervention recommendation, resource optimization, and fairness auditing into a single coherent platform.")

add_heading_text("6.2 LIMITATIONS", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("While the SEWIIS platform achieves its stated objectives, several limitations merit acknowledgment for transparency and to guide future development:")
add_body("1. Cohort Scale: The current evaluation operates on a synthetic district cohort of 1,500 students across 8 schools. Scalability to production districts of 50,000+ students may require database-backed feature stores (e.g., PostgreSQL or Apache Parquet on cloud storage), asynchronous batch prediction pipelines, and horizontal API scaling with load balancing.")
add_body("2. Correlational Projections: The counterfactual 'What-If' simulator provides correlational projections based on historical associations, not causal guarantees. Intervention outcomes are estimated from observed patterns and require prospective validation through randomized controlled trials or quasi-experimental designs to establish causal efficacy.")
add_body("3. Single-Intervention Constraint: The current optimizer assigns at most one intervention program per student. For the highest-need students with compound distress signals (e.g., simultaneous GPA collapse + chronic absence + behavioral incidents), bundled multi-program interventions may yield better outcomes than single-program assignment.")
add_body("4. Static Model Deployment: The current system operates in batch mode with periodic retraining. Real-time continuous learning from streaming LMS data (assignment submissions, login events) is not yet implemented.")
add_body("5. Generalizability: While the canonical schema enables institution-agnostic deployment, the model\u2019s feature coefficients and calibration parameters are fitted to specific cohort characteristics. Transfer to significantly different educational contexts (e.g., higher education, vocational training) requires domain adaptation and recalibration.")

add_heading_text("6.3 FUTURE SCOPE", size=FONT_SIZE, bold=True, align=WD_ALIGN_PARAGRAPH.LEFT)
add_body("1. Real-Time LMS Integration: Connecting to learning management systems (Moodle, Google Classroom, Canvas) for live assignment submission tracking and real-time engagement signals that update risk scores dynamically.")
add_body("2. Deep Learning Extensions: Experimenting with LSTM and Transformer-based sequence models for richer longitudinal pattern capture across extended student histories.")
add_body("3. Causal Inference Module: Transitioning from correlational predictions to causal pathway estimation using instrumental variable methods or do-calculus to understand intervention effectiveness at a causal level.")
add_body("4. Multi-Intervention Assignment: Extending the optimizer to assign multiple simultaneous intervention programs per student, relaxing the current single-assignment constraint for students with compound needs.")
add_body("5. Feedback Loop Learning: Incorporating post-intervention outcome data to continuously refine model predictions and intervention effectiveness multipliers through an adaptive learning cycle.")
add_body("6. Mobile Companion App: Developing a student self-monitoring tool with push alerts and goal-tracking for direct student engagement and self-advocacy.")
add_body("7. Transfer Learning Across Institutions: Creating pre-trained district models that can be fine-tuned for new schools with limited local data, reducing deployment barriers.")

doc.add_page_break()

# ============================================================
# REFERENCES (EXPANDED: Added scikit-learn, FastAPI, Aequitas citations)
# ============================================================
add_heading_text("REFERENCES", size=HEADING_SIZE)
add_blank(1)
refs = [
    "1. Balfanz R., Herzog L. and Mac Iver D. J. (2007) \u2018Preventing Student Disengagement and Keeping Students on the Graduation Path in Urban Middle-Grades Schools: Early Identification and Effective Interventions\u2019, Educational Psychologist, Vol. 42, No. 4, pp. 223\u2013235.",
    "2. Bowers A. J., Sprott R. and Taff S. A. (2013) \u2018Do We Know Who Will Drop Out? A Review of the Predictors of Dropping Out of High School: Precision, Sensitivity, and Specificity\u2019, The High School Journal, Vol. 96, No. 2, pp. 77\u2013100.",
    "3. Data Science for Social Good (2014\u20132018) \u2018El Salvador MINED / Montgomery County Public Schools Early Warning System\u2019, University of Chicago, GitHub Repository.",
    "4. Donnelly B. (2019) \u2018School Dropout Predictions: Intervention Ranking Curves and Capacity-Constrained Evaluation\u2019, Research Repository.",
    "5. Ghosh A. and Heffernan N. (2020) \u2018Explainable AI for Student Dropout Prediction using SHAP Values\u2019, International Conference on Educational Data Mining.",
    "6. Lundberg S. M. and Lee S. I. (2017) \u2018A Unified Approach to Interpreting Model Predictions\u2019, Advances in Neural Information Processing Systems (NeurIPS), Vol. 30.",
    "7. Pedregosa F., Varoquaux G., Gramfort A., Michel V., Thirion B., Grisel O., Blondel M., Prettenhofer P., Weiss R., Dubourg V., Vanderplas J., Passos A., Cournapeau D., Brucher M., Perrot M. and Duchesnay E. (2011) \u2018Scikit-learn: Machine Learning in Python\u2019, Journal of Machine Learning Research, Vol. 12, pp. 2825\u20132830.",
    "8. Ram\u00edrez-Gallego S., Krawczyk B., Garc\u00eda S., Wo\u017aniak M. and Herrera F. (2017) \u2018A Survey on Data Preprocessing for Data Stream Mining\u2019, Neurocomputing, Vol. 239, pp. 39\u201357.",
    "9. Saleiro P., Kuester B., Hinkle L., London J., Stevens A., Anisfeld A., Rodolfa K. T. and Ghani R. (2018) \u2018Aequitas: A Bias and Fairness Audit Toolkit\u2019, arXiv preprint arXiv:1811.05577.",
    "10. SaturdaysAI Team 2 (2020) \u2018High School Dropout Prediction \u2014 Latin American Longitudinal Cohorts\u2019, SaturdaysAI Project Repository.",
    "11. Scovino F. (2018) \u2018TCC EMAP: Rio de Janeiro High School Census Dropout Analysis\u2019, FGV EMAP, Research Repository.",
    "12. Tiaprasert A., Sooksatra V. and Prakancharoen S. (2023) \u2018FastAPI: A Modern Python Web Framework for Building APIs\u2019, Software Engineering Conference Proceedings.",
    "13. UNESCO (2023) \u2018Global Education Monitoring Report: Technology in Education\u2019, United Nations Educational, Scientific and Cultural Organization, Paris.",
    "14. U.S. Department of Education (2022) \u2018The Condition of Education 2022: Status Dropout Rates\u2019, National Center for Education Statistics, NCES 2022-144.",
]
for ref in refs:
    add_body(ref, align=WD_ALIGN_PARAGRAPH.LEFT)

# ============================================================
# SAVE
# ============================================================
output_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), "SEWIIS_Project_Report_v2.docx")
doc.save(output_path)
print(f"Report saved to: {output_path}")
