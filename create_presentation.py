"""
Generate a professional PowerPoint presentation for the
Student Early Warning & Intervention Intelligence System project.
"""

from pptx import Presentation
from pptx.util import Inches, Pt, Emu
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.dml.color import RGBColor
from pptx.enum.shapes import MSO_SHAPE
import os

# ──────────────────────────── Color Palette ────────────────────────────
BG_DARK      = RGBColor(0x0F, 0x17, 0x2A)   # Deep navy background
BG_CARD      = RGBColor(0x16, 0x21, 0x3E)   # Card / content bg
ACCENT_BLUE  = RGBColor(0x3B, 0x82, 0xF6)   # Primary accent
ACCENT_CYAN  = RGBColor(0x06, 0xB6, 0xD4)   # Secondary accent
ACCENT_GREEN = RGBColor(0x10, 0xB9, 0x81)   # Success / positive
ACCENT_AMBER = RGBColor(0xF5, 0x9E, 0x0B)   # Warning / highlight
ACCENT_RED   = RGBColor(0xEF, 0x44, 0x44)   # Critical / alert
TEXT_WHITE    = RGBColor(0xF1, 0xF5, 0xF9)   # Primary text
TEXT_GRAY     = RGBColor(0x94, 0xA3, 0xB8)   # Secondary text
TEXT_LIGHT    = RGBColor(0xCB, 0xD5, 0xE1)   # Tertiary text
GOLD         = RGBColor(0xFF, 0xD7, 0x00)   # Title highlight

SLIDE_WIDTH  = Inches(13.333)
SLIDE_HEIGHT = Inches(7.5)


def set_slide_bg(slide, color):
    """Set solid background color for a slide."""
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_shape_bg(slide, left, top, width, height, color, alpha=None):
    """Add a rounded rectangle background shape."""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.ROUNDED_RECTANGLE, left, top, width, height
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    shape.rotation = 0.0
    if alpha is not None:
        from lxml import etree
        nsmap = {'a': 'http://schemas.openxmlformats.org/drawingml/2006/main'}
        solid = shape.fill._fill.find('.//a:solidFill', nsmap)
        if solid is not None:
            clr = solid[0]
            alpha_elem = etree.SubElement(clr, '{http://schemas.openxmlformats.org/drawingml/2006/main}alpha')
            alpha_elem.set('val', str(int(alpha * 1000)))
    return shape


def add_accent_bar(slide, left, top, width, height, color):
    """Add a thin accent bar."""
    shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, left, top, width, height)
    shape.fill.solid()
    shape.fill.fore_color.rgb = color
    shape.line.fill.background()
    return shape


def add_textbox(slide, left, top, width, height, text, font_size=18,
                color=TEXT_WHITE, bold=False, alignment=PP_ALIGN.LEFT, font_name="Calibri"):
    """Add a text box with formatted text."""
    txbox = slide.shapes.add_textbox(left, top, width, height)
    tf = txbox.text_frame
    tf.word_wrap = True
    p = tf.paragraphs[0]
    p.text = text
    p.font.size = Pt(font_size)
    p.font.color.rgb = color
    p.font.bold = bold
    p.font.name = font_name
    p.alignment = alignment
    return txbox


def add_bullet_list(slide, left, top, width, height, items, font_size=14,
                    color=TEXT_LIGHT, bullet_color=ACCENT_CYAN, font_name="Calibri",
                    spacing=Pt(6)):
    """Add a bulleted list."""
    txbox = slide.shapes.add_textbox(left, top, width, height)
    tf = txbox.text_frame
    tf.word_wrap = True

    for i, item in enumerate(items):
        if i == 0:
            p = tf.paragraphs[0]
        else:
            p = tf.add_paragraph()

        # Handle sub-items (indented with spaces/tabs)
        if isinstance(item, tuple):
            text, level = item
        else:
            text = item
            level = 0

        p.text = text
        p.font.size = Pt(font_size - (level * 1))
        p.font.color.rgb = color if level == 0 else TEXT_GRAY
        p.font.name = font_name
        p.level = level
        p.space_after = spacing

    return txbox


def add_flow_step(slide, left, top, width, height, text, color, num=None):
    """Add a flow diagram step box."""
    shape = add_shape_bg(slide, left, top, width, height, color)
    shape.text_frame.word_wrap = True
    p = shape.text_frame.paragraphs[0]
    p.alignment = PP_ALIGN.CENTER
    if num:
        run = p.add_run()
        run.text = f"{num}. "
        run.font.size = Pt(11)
        run.font.bold = True
        run.font.color.rgb = TEXT_WHITE
        run.font.name = "Calibri"
    run = p.add_run()
    run.text = text
    run.font.size = Pt(11)
    run.font.color.rgb = TEXT_WHITE
    run.font.name = "Calibri"
    run.font.bold = True
    shape.text_frame.paragraphs[0].space_before = Pt(4)
    shape.text_frame.paragraphs[0].space_after = Pt(4)
    return shape


def add_arrow_down(slide, cx, top, length):
    """Add a downward arrow connector."""
    shape = slide.shapes.add_shape(
        MSO_SHAPE.DOWN_ARROW, cx - Inches(0.15), top, Inches(0.3), length
    )
    shape.fill.solid()
    shape.fill.fore_color.rgb = ACCENT_CYAN
    shape.line.fill.background()
    return shape


def add_table(slide, left, top, rows, cols, width, height, data, col_widths=None):
    """Add a formatted table."""
    table_shape = slide.shapes.add_table(rows, cols, left, top, width, height)
    table = table_shape.table

    if col_widths:
        for i, w in enumerate(col_widths):
            table.columns[i].width = w

    for r in range(rows):
        for c in range(cols):
            cell = table.cell(r, c)
            cell.text = str(data[r][c])
            for paragraph in cell.text_frame.paragraphs:
                paragraph.font.size = Pt(10)
                paragraph.font.name = "Calibri"
                if r == 0:
                    paragraph.font.bold = True
                    paragraph.font.color.rgb = TEXT_WHITE
                    paragraph.alignment = PP_ALIGN.CENTER
                else:
                    paragraph.font.color.rgb = TEXT_LIGHT
                    paragraph.alignment = PP_ALIGN.LEFT if c == 0 else PP_ALIGN.CENTER

            if r == 0:
                cell.fill.solid()
                cell.fill.fore_color.rgb = ACCENT_BLUE
            else:
                cell.fill.solid()
                cell.fill.fore_color.rgb = BG_CARD if r % 2 == 1 else RGBColor(0x1A, 0x28, 0x47)

    return table_shape


# ═══════════════════════════════════════════════════════════════════════
# BUILD PRESENTATION
# ═══════════════════════════════════════════════════════════════════════
prs = Presentation()
prs.slide_width = SLIDE_WIDTH
prs.slide_height = SLIDE_HEIGHT
blank_layout = prs.slide_layouts[6]  # Blank layout


# ────────────────────── SLIDE 1: TITLE ──────────────────────
slide = prs.slides.add_slide(blank_layout)
set_slide_bg(slide, BG_DARK)

# Accent bar at top
add_accent_bar(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(0.06), ACCENT_BLUE)

# Gradient-like overlay strip
add_shape_bg(slide, Inches(0), Inches(2.2), SLIDE_WIDTH, Inches(3.2), BG_CARD, alpha=60)

# Title
add_textbox(slide, Inches(1), Inches(2.4), Inches(11.3), Inches(1.2),
            "Student Early Warning &\nIntervention Intelligence System",
            font_size=38, color=TEXT_WHITE, bold=True, alignment=PP_ALIGN.CENTER)

# Subtitle line
add_accent_bar(slide, Inches(5.5), Inches(3.8), Inches(2.3), Inches(0.04), ACCENT_CYAN)

# Department & Course
add_textbox(slide, Inches(1), Inches(4.0), Inches(11.3), Inches(0.5),
            "Department of Computer Science & Engineering",
            font_size=18, color=ACCENT_CYAN, bold=False, alignment=PP_ALIGN.CENTER)

add_textbox(slide, Inches(1), Inches(4.5), Inches(11.3), Inches(0.5),
            "B.Tech \u2014 Computer Science & Engineering  |  Academic Year 2025\u20132026",
            font_size=14, color=TEXT_GRAY, alignment=PP_ALIGN.CENTER)

# Team Members & Mentor
add_textbox(slide, Inches(1.5), Inches(5.5), Inches(5), Inches(1.2),
            "Team Members:",
            font_size=13, color=ACCENT_CYAN, bold=True)
add_textbox(slide, Inches(1.5), Inches(5.85), Inches(5), Inches(1.2),
            "Member 1  \u2022  Member 2  \u2022  Member 3  \u2022  Member 4",
            font_size=12, color=TEXT_GRAY)

add_textbox(slide, Inches(8), Inches(5.5), Inches(4), Inches(1.2),
            "Project Mentor:",
            font_size=13, color=ACCENT_CYAN, bold=True)
add_textbox(slide, Inches(8), Inches(5.85), Inches(4), Inches(1.2),
            "Prof. [Mentor Name]",
            font_size=12, color=TEXT_GRAY)

# Bottom accent
add_accent_bar(slide, Inches(0), Inches(7.44), SLIDE_WIDTH, Inches(0.06), ACCENT_BLUE)


# ────────────────────── SLIDE 2: PROBLEM IDENTIFICATION ──────────────────────
slide = prs.slides.add_slide(blank_layout)
set_slide_bg(slide, BG_DARK)
add_accent_bar(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(0.06), ACCENT_BLUE)

add_textbox(slide, Inches(0.6), Inches(0.3), Inches(12), Inches(0.7),
            "Problem Identification & Outcomes",
            font_size=30, color=TEXT_WHITE, bold=True)
add_accent_bar(slide, Inches(0.6), Inches(0.95), Inches(3), Inches(0.04), ACCENT_CYAN)

# Card 1 — Existing Problems
add_shape_bg(slide, Inches(0.4), Inches(1.3), Inches(4), Inches(5.6), BG_CARD)
add_textbox(slide, Inches(0.6), Inches(1.45), Inches(3.6), Inches(0.5),
            "Existing Problems", font_size=16, color=ACCENT_AMBER, bold=True)
add_bullet_list(slide, Inches(0.6), Inches(2.0), Inches(3.6), Inches(4.8), [
    "Each high school dropout incurs $300K\u2013$500K in lifetime societal costs",
    "Traditional systems rely on static threshold rules (GPA < 2.0, Attendance < 80%)",
    "Reactive identification \u2014 students flagged only after severe disengagement has set in",
    "No mechanism to prioritize limited counselor time and resources among flagged students",
    "Dropout rates exceed 25% in under-resourced districts without early intervention",
], font_size=12)

# Card 2 — Identified Gaps
add_shape_bg(slide, Inches(4.65), Inches(1.3), Inches(4), Inches(5.6), BG_CARD)
add_textbox(slide, Inches(4.85), Inches(1.45), Inches(3.6), Inches(0.5),
            "Identified Gaps", font_size=16, color=ACCENT_RED, bold=True)
add_bullet_list(slide, Inches(4.85), Inches(2.0), Inches(3.6), Inches(4.8), [
    "No explainability \u2014 teachers don't know WHY a student is flagged",
    "No urgency estimation \u2014 all at-risk students treated equally regardless of timeline",
    "No intervention mapping \u2014 prediction without action recommendation",
    "No resource optimization \u2014 naive ranking wastes limited budgets",
    "No fairness auditing \u2014 potential bias across gender, ethnicity, and SES groups",
], font_size=12)

# Card 3 — Proposed Solutions
add_shape_bg(slide, Inches(8.9), Inches(1.3), Inches(4), Inches(5.6), BG_CARD)
add_textbox(slide, Inches(9.1), Inches(1.45), Inches(3.6), Inches(0.5),
            "Proposed Solutions", font_size=16, color=ACCENT_GREEN, bold=True)
add_bullet_list(slide, Inches(9.1), Inches(2.0), Inches(3.6), Inches(4.8), [
    "ML-based calibrated risk scoring with 88% Precision@10%",
    "SHAP-based dual-direction explainability (Risk Drivers + Protective Factors)",
    "Urgency velocity estimator with action time windows",
    "Evidence-based intervention recommendation engine (5 categories)",
    "Multi-constraint knapsack optimizer with +26.2% efficiency gain",
    "Aequitas-style demographic fairness auditing",
], font_size=12)


# ────────────────────── SLIDE 3: PROBLEM STATEMENT ──────────────────────
slide = prs.slides.add_slide(blank_layout)
set_slide_bg(slide, BG_DARK)
add_accent_bar(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(0.06), ACCENT_BLUE)

add_textbox(slide, Inches(0.6), Inches(0.3), Inches(12), Inches(0.7),
            "Problem Statement",
            font_size=30, color=TEXT_WHITE, bold=True)
add_accent_bar(slide, Inches(0.6), Inches(0.95), Inches(2.5), Inches(0.04), ACCENT_CYAN)

# Current Problem
add_shape_bg(slide, Inches(0.4), Inches(1.3), Inches(12.5), Inches(1.6), BG_CARD)
add_textbox(slide, Inches(0.7), Inches(1.4), Inches(1.0), Inches(0.5),
            "01", font_size=28, color=ACCENT_BLUE, bold=True)
add_textbox(slide, Inches(1.6), Inches(1.4), Inches(11), Inches(0.4),
            "Current Dropout Identification Problem",
            font_size=18, color=TEXT_WHITE, bold=True)
add_textbox(slide, Inches(1.6), Inches(1.85), Inches(11), Inches(0.9),
            "Educational institutions currently rely on static threshold heuristics and reactive identification methods. "
            "By the time a student's GPA drops below 2.0 or attendance falls below 80%, disengagement has often become "
            "deeply entrenched, requiring expensive and often ineffective recovery interventions. These methods identify "
            "too many students (capacity blindness) or too few (late detection), with no guidance on prioritization.",
            font_size=12, color=TEXT_GRAY)

# Need for Early Identification
add_shape_bg(slide, Inches(0.4), Inches(3.15), Inches(12.5), Inches(1.6), BG_CARD)
add_textbox(slide, Inches(0.7), Inches(3.25), Inches(1.0), Inches(0.5),
            "02", font_size=28, color=ACCENT_CYAN, bold=True)
add_textbox(slide, Inches(1.6), Inches(3.25), Inches(11), Inches(0.4),
            "Need for Early Identification",
            font_size=18, color=TEXT_WHITE, bold=True)
add_textbox(slide, Inches(1.6), Inches(3.7), Inches(11), Inches(0.9),
            "Research shows that early intervention (within 30\u201360 days of initial risk signal) increases student retention "
            "rates by up to 40%. A proactive system that identifies deteriorating trajectories using multi-term longitudinal "
            "patterns (GPA slopes, attendance velocity, consecutive drops) can detect at-risk students 1\u20132 semesters earlier "
            "than traditional methods, enabling timely and targeted support.",
            font_size=12, color=TEXT_GRAY)

# Objectives
add_shape_bg(slide, Inches(0.4), Inches(5.0), Inches(12.5), Inches(2.2), BG_CARD)
add_textbox(slide, Inches(0.7), Inches(5.1), Inches(1.0), Inches(0.5),
            "03", font_size=28, color=ACCENT_GREEN, bold=True)
add_textbox(slide, Inches(1.6), Inches(5.1), Inches(11), Inches(0.4),
            "Objectives of the Proposed System",
            font_size=18, color=TEXT_WHITE, bold=True)
add_bullet_list(slide, Inches(1.6), Inches(5.55), Inches(11), Inches(1.5), [
    "Predict student dropout risk using calibrated ML models with temporal cross-validation (ROC-AUC > 0.88)",
    "Provide SHAP-based explainability isolating risk drivers and protective factors for each student",
    "Estimate urgency velocity to classify intervention windows (Immediate, 30-day, 60-day, Routine)",
    "Map risk profiles to 5 evidence-based intervention categories with personalized recommendations",
    "Optimize resource allocation under budget constraints using integer/knapsack optimization (+26% efficiency)",
], font_size=12)


# ────────────────────── SLIDE 4: ABSTRACT ──────────────────────
slide = prs.slides.add_slide(blank_layout)
set_slide_bg(slide, BG_DARK)
add_accent_bar(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(0.06), ACCENT_BLUE)

add_textbox(slide, Inches(0.6), Inches(0.3), Inches(12), Inches(0.7),
            "Abstract",
            font_size=30, color=TEXT_WHITE, bold=True)
add_accent_bar(slide, Inches(0.6), Inches(0.95), Inches(1.5), Inches(0.04), ACCENT_CYAN)

# Main abstract card
add_shape_bg(slide, Inches(0.4), Inches(1.3), Inches(12.5), Inches(5.8), BG_CARD)

add_textbox(slide, Inches(0.7), Inches(1.45), Inches(12), Inches(0.4),
            "Project Overview", font_size=16, color=ACCENT_BLUE, bold=True)
add_textbox(slide, Inches(0.7), Inches(1.9), Inches(12), Inches(1.0),
            "The Student Early Warning & Intervention Intelligence System (SEWIIS) is a research-grade, production-oriented "
            "platform that predicts longitudinal student dropout and off-track attrition risk. It answers five core decision "
            "questions: WHO is at risk, WHY, HOW URGENT, WHAT intervention is needed, and WHO to PRIORITIZE under limited "
            "resources. The system transitions educational analytics from reactive deficit tracking to proactive, calibrated, "
            "resource-constrained decision intelligence.",
            font_size=12, color=TEXT_LIGHT)

add_textbox(slide, Inches(0.7), Inches(2.95), Inches(12), Inches(0.4),
            "Methodology", font_size=16, color=ACCENT_CYAN, bold=True)
add_textbox(slide, Inches(0.7), Inches(3.4), Inches(12), Inches(1.0),
            "Strict temporal cross-validation ensures zero future data leakage. Multi-horizon rolling features (1y, 2y, 3y) "
            "capture academic trajectories, attendance patterns, and behavioral indicators across 24 engineered features. "
            "Four ML architectures (ExtraTrees, Logistic Regression, Random Forest, Gradient Boosting) are benchmarked with "
            "Isotonic/Platt probability calibration. SHAP-based explainability, urgency velocity estimation, rule-based "
            "intervention mapping, and constrained optimization complete the end-to-end pipeline.",
            font_size=12, color=TEXT_LIGHT)

add_textbox(slide, Inches(0.7), Inches(4.45), Inches(12), Inches(0.4),
            "Dataset", font_size=16, color=ACCENT_GREEN, bold=True)
add_textbox(slide, Inches(0.7), Inches(4.9), Inches(12), Inches(0.6),
            "Canonical longitudinal educational cohort: 15,000 timeline observations across 1,500 student profiles in "
            "8 high schools, spanning 5 academic years (2018\u20132022). Multi-jurisdiction benchmark adaptations from DSSG MCPS, "
            "SaturdaysAI Latin America, and TCC EMAP Rio Census datasets.",
            font_size=12, color=TEXT_LIGHT)

add_textbox(slide, Inches(0.7), Inches(5.6), Inches(12), Inches(0.4),
            "Expected Performance", font_size=16, color=ACCENT_AMBER, bold=True)
add_textbox(slide, Inches(0.7), Inches(6.05), Inches(12), Inches(0.6),
            "Champion Model: ROC-AUC 0.88, PR-AUC 0.75, Precision@10% = 88.0%, Lift@10% = 3.22\u00d7, "
            "ECE = 0.024 (well-calibrated). Resource optimization delivers +26.2% efficiency gain over naive risk ranking. "
            "All demographic subgroups pass fairness parity audits (TPR disparity ratio within 0.80\u20131.25).",
            font_size=12, color=TEXT_LIGHT)


# ────────────────────── SLIDE 5: SYSTEM ARCHITECTURE ──────────────────────
slide = prs.slides.add_slide(blank_layout)
set_slide_bg(slide, BG_DARK)
add_accent_bar(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(0.06), ACCENT_BLUE)

add_textbox(slide, Inches(0.6), Inches(0.3), Inches(12), Inches(0.7),
            "Proposed System Architecture",
            font_size=30, color=TEXT_WHITE, bold=True)
add_accent_bar(slide, Inches(0.6), Inches(0.95), Inches(3.5), Inches(0.04), ACCENT_CYAN)

# Flow diagram — vertical chain
flow_steps = [
    ("Data Collection\n(Longitudinal Cohorts, Multi-Source Adapters)", ACCENT_BLUE),
    ("Data Preprocessing\n(Quality Audit, Leakage Detection, Validation)", RGBColor(0x1E, 0x40, 0x8A)),
    ("ML Model Training\n(ExtraTrees, LR, RF, GBDT + Calibration)", ACCENT_CYAN),
    ("Dropout Risk Prediction\n(Calibrated Probabilities, Risk Bands)", RGBColor(0x0E, 0x7C, 0x86)),
    ("SHAP-Based Explainability\n(Risk Drivers + Protective Buffers)", ACCENT_GREEN),
    ("Interactive Dashboard\n(React + TypeScript + Tailwind CSS)", RGBColor(0x65, 0x7F, 0x18)),
    ("Personalized Recommendations\n(5 Evidence-Based Intervention Types)", ACCENT_AMBER),
    ("Intervention & Actions\n(Resource Optimizer, Fairness Audit)", ACCENT_RED),
]

box_w = Inches(3.2)
box_h = Inches(0.65)
start_x = Inches(5.05)
start_y = Inches(1.2)
gap_y = Inches(0.18)
arrow_h = Inches(0.18)

for i, (text, color) in enumerate(flow_steps):
    y = start_y + i * (box_h + gap_y)
    add_flow_step(slide, start_x, y, box_w, box_h, text, color, num=i+1)
    if i < len(flow_steps) - 1:
        add_arrow_down(slide, start_x + box_w / 2, y + box_h, arrow_h)

# Side annotations
add_shape_bg(slide, Inches(0.4), Inches(1.2), Inches(4.2), Inches(2.8), BG_CARD)
add_textbox(slide, Inches(0.6), Inches(1.3), Inches(3.8), Inches(0.4),
            "Data Layer", font_size=14, color=ACCENT_BLUE, bold=True)
add_bullet_list(slide, Inches(0.6), Inches(1.7), Inches(3.8), Inches(2.0), [
    "15,000 timeline records, 1,500 students, 8 schools",
    "24 engineered temporal features",
    "Strict prediction-time cutoff enforcement",
    "Schema validation & null analysis",
    "Multi-dataset canonical adapters",
], font_size=11)

add_shape_bg(slide, Inches(0.4), Inches(4.2), Inches(4.2), Inches(2.9), BG_CARD)
add_textbox(slide, Inches(0.6), Inches(4.3), Inches(3.8), Inches(0.4),
            "Intelligence Layer", font_size=14, color=ACCENT_GREEN, bold=True)
add_bullet_list(slide, Inches(0.6), Inches(4.7), Inches(3.8), Inches(2.2), [
    "4 benchmark ML architectures",
    "Isotonic & Platt probability calibration",
    "Dual-direction SHAP explainability",
    "Urgency velocity estimation",
    "5-category intervention mapping",
    "Multi-constraint knapsack optimizer",
], font_size=11)

# Right side — tech stack
add_shape_bg(slide, Inches(8.7), Inches(1.2), Inches(4.2), Inches(5.9), BG_CARD)
add_textbox(slide, Inches(8.9), Inches(1.3), Inches(3.8), Inches(0.4),
            "Technology Stack", font_size=14, color=ACCENT_AMBER, bold=True)
add_bullet_list(slide, Inches(8.9), Inches(1.7), Inches(3.8), Inches(5.2), [
    "Backend: Python 3.11, FastAPI, Uvicorn",
    "ML: Scikit-Learn, NumPy, Pandas, SciPy",
    "Frontend: React 18, TypeScript, Vite",
    "Styling: Tailwind CSS 3.4",
    "Visualization: Recharts",
    "Data: Parquet, JSON Feature Store",
    "Deployment: Docker, Docker Compose",
    "Testing: Pytest, HTTPX",
    "API Docs: OpenAPI / Swagger UI",
], font_size=11)


# ────────────────────── SLIDE 6: NOVELTY ──────────────────────
slide = prs.slides.add_slide(blank_layout)
set_slide_bg(slide, BG_DARK)
add_accent_bar(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(0.06), ACCENT_BLUE)

add_textbox(slide, Inches(0.6), Inches(0.3), Inches(12), Inches(0.7),
            "Novelty of Proposed Work",
            font_size=30, color=TEXT_WHITE, bold=True)
add_accent_bar(slide, Inches(0.6), Inches(0.95), Inches(3), Inches(0.04), ACCENT_CYAN)

# Comparison table
table_data = [
    ["Dimension", "Existing Systems", "Our Proposed System"],
    ["Temporal Modeling", "Static random train/test split\n(causes data leakage)", "Strict rolling temporal CV\nwith multi-horizon features (1y, 2y, 3y)"],
    ["Evaluation", "Standard ROC-AUC / Accuracy", "Top-K Policy Metrics:\nPrecision@K, Recall@K, Lift@K"],
    ["Explainability", "Global feature importances\nor no explanation", "Dual-direction SHAP:\nRisk Drivers + Protective Buffers"],
    ["Urgency", "Conflated with risk probability\nor absent", "Decoupled Urgency Velocity Score\nwith action time windows"],
    ["Intervention", "Prediction only \u2014\nno actionable guidance", "Rule-based recommendation engine\n(5 evidence-based categories)"],
    ["Resource Allocation", "Naive risk-score ranking", "Multi-constraint knapsack optimizer\n(+26.2% efficiency gain)"],
    ["Fairness", "Ignored or basic checks", "Aequitas-style subgroup auditing\nacross gender, ethnicity, SES"],
    ["User Interface", "Static charts / Jupyter\nnotebooks", "Full-stack React + Tailwind\ndashboard with live simulator"],
]

add_table(slide, Inches(0.4), Inches(1.2), len(table_data), 3,
          Inches(12.5), Inches(5.8), table_data,
          col_widths=[Inches(2.2), Inches(5.15), Inches(5.15)])


# ────────────────────── SLIDE 7: FUTURE SCOPE & CONCLUSION ──────────────────────
slide = prs.slides.add_slide(blank_layout)
set_slide_bg(slide, BG_DARK)
add_accent_bar(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(0.06), ACCENT_BLUE)

add_textbox(slide, Inches(0.6), Inches(0.3), Inches(12), Inches(0.7),
            "Future Scope & Conclusion",
            font_size=30, color=TEXT_WHITE, bold=True)
add_accent_bar(slide, Inches(0.6), Inches(0.95), Inches(3), Inches(0.04), ACCENT_CYAN)

# Future Improvements
add_shape_bg(slide, Inches(0.4), Inches(1.3), Inches(6.2), Inches(2.6), BG_CARD)
add_textbox(slide, Inches(0.6), Inches(1.4), Inches(5.8), Inches(0.4),
            "Future Improvements", font_size=16, color=ACCENT_CYAN, bold=True)
add_bullet_list(slide, Inches(0.6), Inches(1.85), Inches(5.8), Inches(2.0), [
    "Deep learning models (LSTM/Transformer) for sequential trajectory modeling",
    "Real-time streaming ingestion from Student Information Systems (SIS)",
    "Causal inference methods (DoWhy, EconML) for intervention impact estimation",
    "Federated learning for multi-district deployments preserving data privacy",
], font_size=12)

# Possible Extensions
add_shape_bg(slide, Inches(6.9), Inches(1.3), Inches(6.0), Inches(2.6), BG_CARD)
add_textbox(slide, Inches(7.1), Inches(1.4), Inches(5.6), Inches(0.4),
            "Possible Extensions", font_size=16, color=ACCENT_AMBER, bold=True)
add_bullet_list(slide, Inches(7.1), Inches(1.85), Inches(5.6), Inches(2.0), [
    "Integration with LMS platforms (Google Classroom, Canvas, Moodle)",
    "Mobile companion app for counselors with push notifications",
    "Natural Language Generation for automated parent communication",
    "Multi-outcome prediction (dropout, grade retention, chronic absenteeism)",
], font_size=12)

# Conclusion
add_shape_bg(slide, Inches(0.4), Inches(4.15), Inches(12.5), Inches(3.0), BG_CARD)
add_textbox(slide, Inches(0.6), Inches(4.25), Inches(12), Inches(0.4),
            "Conclusion", font_size=16, color=ACCENT_GREEN, bold=True)
add_textbox(slide, Inches(0.6), Inches(4.7), Inches(12), Inches(2.3),
            "The Student Early Warning & Intervention Intelligence System represents a comprehensive, research-grade approach "
            "to student dropout prevention. By integrating calibrated machine learning (ROC-AUC 0.88, Precision@10% = 88%), "
            "SHAP-based explainability, urgency velocity estimation, evidence-based intervention recommendations, and "
            "constrained resource optimization (+26.2% efficiency gain), the system bridges the critical gap between "
            "prediction and actionable decision support.\n\n"
            "The platform ensures ethical safeguards through non-stigmatizing language, protective factor highlighting, "
            "demographic fairness auditing, and strict human-in-the-loop design \u2014 ensuring model outputs serve as supportive "
            "guidance for professional educators rather than deterministic labels.",
            font_size=13, color=TEXT_LIGHT)


# ────────────────────── SLIDE 8: LITERATURE SURVEY PART 1 ──────────────────────
slide = prs.slides.add_slide(blank_layout)
set_slide_bg(slide, BG_DARK)
add_accent_bar(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(0.06), ACCENT_BLUE)

add_textbox(slide, Inches(0.6), Inches(0.3), Inches(12), Inches(0.7),
            "Literature Survey \u2014 Part 1",
            font_size=30, color=TEXT_WHITE, bold=True)
add_accent_bar(slide, Inches(0.6), Inches(0.95), Inches(3), Inches(0.04), ACCENT_CYAN)

lit_survey_1 = [
    ["#", "Research Work", "Year", "Method", "Key Findings", "Limitations"],
    ["1", "DSSG El Salvador\n(el-salvador-mined-public)", "2016", "Temporal rolling windows,\nTimechop CV, Aequitas\nfairness auditing",
     "Multi-horizon feature engineering\n(1y\u20135y) with Precision@K\nevaluation under capacity constraints",
     "Legacy Python 2/3 syntax,\ndepends on obsolete\nTriage/PostgreSQL extensions"],
    ["2", "DSSG Student Early\nWarning (MCPS)", "2015", "Multi-classifier benchmark\n(LR, RF, ExtraTrees, GBDT),\nSurvival urgency analysis",
     "Separated risk probability from\ntemporal urgency (time-to-off-track);\nrealistic simulated schema",
     "Uses deprecated sklearn\ncross_validation module;\nolder R Shiny dashboard"],
    ["3", "BridgitD School Dropout\nPredictions", "2017", "End-to-end sklearn pipeline,\nPrecision-Recall vs.\npopulation sizing curves",
     "Clear formulation of intervention\ncapacity trade-offs showing\ndropouts caught at 5%, 10%, 20%",
     "Older sklearn syntax;\nno explainability;\nno fairness auditing"],
]

add_table(slide, Inches(0.3), Inches(1.3), len(lit_survey_1), 6,
          Inches(12.7), Inches(5.5), lit_survey_1,
          col_widths=[Inches(0.4), Inches(2.2), Inches(0.7), Inches(2.6), Inches(3.4), Inches(3.4)])


# ────────────────────── SLIDE 9: LITERATURE SURVEY PART 2 ──────────────────────
slide = prs.slides.add_slide(blank_layout)
set_slide_bg(slide, BG_DARK)
add_accent_bar(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(0.06), ACCENT_BLUE)

add_textbox(slide, Inches(0.6), Inches(0.3), Inches(12), Inches(0.7),
            "Literature Survey \u2014 Part 2",
            font_size=30, color=TEXT_WHITE, bold=True)
add_accent_bar(slide, Inches(0.6), Inches(0.95), Inches(3), Inches(0.04), ACCENT_CYAN)

lit_survey_2 = [
    ["#", "Research Work", "Year", "Method", "Key Findings", "Limitations"],
    ["4", "TCC EMAP\n(Rio Census)", "2019", "Multilevel / hierarchical\nmodeling with school-level\n& neighborhood features",
     "School environment context is\ncritical \u2014 student risk cannot\nbe isolated from institutional factors",
     "External census datasets;\nexploratory notebooks only;\nno production pipeline"],
    ["5", "Paper School Dropout\n(XAI Focus)", "2021", "SHAP KernelExplainer,\nLIME, SMOTE for\nimbalanced data",
     "Dual-class SHAP feature attributions\nprovide actionable clarity for\neducational counselors",
     "Computationally expensive\nKernelExplainer; no separate\nprotective factor extraction"],
    ["6", "School Dropout Agent\n(RL-based)", "2023", "Dynamic intervention agent,\nmulti-resource simulation\n(scholarships, tutors, etc.)",
     "Bridges prediction and action;\nmodels finite budget constraints\nfor resource allocation",
     "Toy grid-world RL demo;\nnot production-grade\noptimization engine"],
]

add_table(slide, Inches(0.3), Inches(1.3), len(lit_survey_2), 6,
          Inches(12.7), Inches(3.8), lit_survey_2,
          col_widths=[Inches(0.4), Inches(2.2), Inches(0.7), Inches(2.6), Inches(3.4), Inches(3.4)])

# Research Gap
add_shape_bg(slide, Inches(0.4), Inches(5.3), Inches(12.5), Inches(2.0), BG_CARD)
add_textbox(slide, Inches(0.6), Inches(5.4), Inches(12), Inches(0.4),
            "Research Gap Identified & How Our Work Addresses It", font_size=16, color=ACCENT_AMBER, bold=True)
add_textbox(slide, Inches(0.6), Inches(5.85), Inches(12), Inches(1.3),
            "Existing works address individual aspects of the dropout prediction pipeline in isolation \u2014 temporal modeling, "
            "explainability, resource allocation, or fairness \u2014 but no single system integrates ALL of these into a "
            "unified, production-ready platform.\n\n"
            "Our system uniquely synthesizes: (1) strict temporal integrity with leakage prevention, (2) calibrated "
            "probabilistic scoring, (3) dual-direction SHAP explainability, (4) decoupled urgency estimation, "
            "(5) rule-based intervention mapping, (6) constrained optimization, and (7) demographic fairness auditing "
            "into a single full-stack decision intelligence platform with a modern web interface.",
            font_size=12, color=TEXT_LIGHT)


# ────────────────────── SLIDE 10: QUERIES / DISCUSSION ──────────────────────
slide = prs.slides.add_slide(blank_layout)
set_slide_bg(slide, BG_DARK)
add_accent_bar(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(0.06), ACCENT_BLUE)

add_shape_bg(slide, Inches(0), Inches(2.0), SLIDE_WIDTH, Inches(3.5), BG_CARD, alpha=60)

add_textbox(slide, Inches(1), Inches(2.3), Inches(11.3), Inches(1.0),
            "Questions & Discussion",
            font_size=36, color=TEXT_WHITE, bold=True, alignment=PP_ALIGN.CENTER)
add_accent_bar(slide, Inches(5.5), Inches(3.3), Inches(2.3), Inches(0.04), ACCENT_CYAN)

add_textbox(slide, Inches(1), Inches(3.6), Inches(11.3), Inches(0.8),
            "We welcome your questions, review discussion, and suggestions.",
            font_size=18, color=TEXT_GRAY, alignment=PP_ALIGN.CENTER)

# Key metrics strip at bottom
add_shape_bg(slide, Inches(1.5), Inches(5.0), Inches(2.2), Inches(1.2), BG_CARD)
add_textbox(slide, Inches(1.5), Inches(5.1), Inches(2.2), Inches(0.4),
            "ROC-AUC", font_size=12, color=TEXT_GRAY, alignment=PP_ALIGN.CENTER)
add_textbox(slide, Inches(1.5), Inches(5.45), Inches(2.2), Inches(0.6),
            "0.88", font_size=28, color=ACCENT_BLUE, bold=True, alignment=PP_ALIGN.CENTER)

add_shape_bg(slide, Inches(4.2), Inches(5.0), Inches(2.2), Inches(1.2), BG_CARD)
add_textbox(slide, Inches(4.2), Inches(5.1), Inches(2.2), Inches(0.4),
            "Precision@10%", font_size=12, color=TEXT_GRAY, alignment=PP_ALIGN.CENTER)
add_textbox(slide, Inches(4.2), Inches(5.45), Inches(2.2), Inches(0.6),
            "88.0%", font_size=28, color=ACCENT_CYAN, bold=True, alignment=PP_ALIGN.CENTER)

add_shape_bg(slide, Inches(6.9), Inches(5.0), Inches(2.2), Inches(1.2), BG_CARD)
add_textbox(slide, Inches(6.9), Inches(5.1), Inches(2.2), Inches(0.4),
            "Lift@10%", font_size=12, color=TEXT_GRAY, alignment=PP_ALIGN.CENTER)
add_textbox(slide, Inches(6.9), Inches(5.45), Inches(2.2), Inches(0.6),
            "3.22\u00d7", font_size=28, color=ACCENT_GREEN, bold=True, alignment=PP_ALIGN.CENTER)

add_shape_bg(slide, Inches(9.6), Inches(5.0), Inches(2.2), Inches(1.2), BG_CARD)
add_textbox(slide, Inches(9.6), Inches(5.1), Inches(2.2), Inches(0.4),
            "Efficiency Gain", font_size=12, color=TEXT_GRAY, alignment=PP_ALIGN.CENTER)
add_textbox(slide, Inches(9.6), Inches(5.45), Inches(2.2), Inches(0.6),
            "+26.2%", font_size=28, color=ACCENT_AMBER, bold=True, alignment=PP_ALIGN.CENTER)


# ────────────────────── SLIDE 11: THANK YOU ──────────────────────
slide = prs.slides.add_slide(blank_layout)
set_slide_bg(slide, BG_DARK)
add_accent_bar(slide, Inches(0), Inches(0), SLIDE_WIDTH, Inches(0.06), ACCENT_BLUE)

add_shape_bg(slide, Inches(0), Inches(2.2), SLIDE_WIDTH, Inches(3.2), BG_CARD, alpha=60)

add_textbox(slide, Inches(1), Inches(2.5), Inches(11.3), Inches(1.0),
            "Thank You",
            font_size=44, color=TEXT_WHITE, bold=True, alignment=PP_ALIGN.CENTER)
add_accent_bar(slide, Inches(5.5), Inches(3.5), Inches(2.3), Inches(0.04), GOLD)

add_textbox(slide, Inches(1), Inches(3.8), Inches(11.3), Inches(0.8),
            "Student Early Warning & Intervention Intelligence System",
            font_size=18, color=ACCENT_CYAN, alignment=PP_ALIGN.CENTER)

add_textbox(slide, Inches(1), Inches(4.6), Inches(11.3), Inches(0.5),
            "We appreciate your time and welcome any questions or feedback.",
            font_size=14, color=TEXT_GRAY, alignment=PP_ALIGN.CENTER)

add_accent_bar(slide, Inches(0), Inches(7.44), SLIDE_WIDTH, Inches(0.06), ACCENT_BLUE)


# ═══════════════════════════════════════════════════════════════════════
# SAVE
# ═══════════════════════════════════════════════════════════════════════
output_path = r"d:\Downloads\Student dropout\Student dropout\reports\Student_Early_Warning_System_Presentation.pptx"
prs.save(output_path)
print(f"Presentation saved to: {output_path}")
print(f"Total slides: {len(prs.slides)}")
