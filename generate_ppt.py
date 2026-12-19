import os
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN, MSO_ANCHOR
from pptx.enum.shapes import MSO_SHAPE

# Brand Palette
NAVY = RGBColor(0x0F, 0x17, 0x2A)       # Deep Slate Sidebar
DARK_ALT = RGBColor(0x1E, 0x29, 0x3B)
INDIGO = RGBColor(0x4F, 0x46, 0xE5)     # Primary Accent
CYAN = RGBColor(0x06, 0xB6, 0xD4)       # Secondary Accent
EMERALD = RGBColor(0x05, 0x96, 0x69)
AMBER = RGBColor(0xD9, 0x77, 0x06)
RED = RGBColor(0xDC, 0x26, 0x26)
BG_LIGHT = RGBColor(0xF4, 0xF6, 0xFA)
WHITE = RGBColor(0xFF, 0xFF, 0xFF)
TEXT_DARK = RGBColor(0x0F, 0x17, 0x2A)
TEXT_MUTED = RGBColor(0x64, 0x74, 0x8B)
BORDER = RGBColor(0xE2, 0xE8, 0xF0)

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
SHOTS = os.path.join(BASE_DIR, "screenshots")
OUT_PATH = os.path.join(BASE_DIR, "ShadowBase_Presentation.pptx")

prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)
BLANK = prs.slide_layouts[6]


def set_bg(slide, color):
    bg = slide.background
    fill = bg.fill
    fill.solid()
    fill.fore_color.rgb = color


def add_rect(slide, left, top, width, height, fill_color, border_color=None, rounded=False):
    shape_type = MSO_SHAPE.ROUNDED_RECTANGLE if rounded else MSO_SHAPE.RECTANGLE
    s = slide.shapes.add_shape(shape_type, Inches(left), Inches(top), Inches(width), Inches(height))
    s.fill.solid()
    s.fill.fore_color.rgb = fill_color
    if border_color:
        s.line.color.rgb = border_color
        s.line.width = Pt(1)
    else:
        s.line.fill.background()
    if rounded and hasattr(s, "adjustments") and len(s.adjustments) > 0:
        s.adjustments[0] = 0.06
    return s


def add_text(slide, left, top, width, height, text, size=14, bold=False, color=TEXT_DARK,
             align=PP_ALIGN.LEFT, font="Segoe UI", anchor=MSO_ANCHOR.TOP):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    tf.vertical_anchor = anchor
    tf.margin_left = Pt(2)
    tf.margin_right = Pt(2)
    tf.margin_top = Pt(2)
    tf.margin_bottom = Pt(2)
    p = tf.paragraphs[0]
    p.alignment = align
    r = p.add_run()
    r.text = text
    r.font.name = font
    r.font.size = Pt(size)
    r.font.bold = bold
    r.font.color.rgb = color
    return tb


def add_bullets(slide, left, top, width, height, items, size=14, color=TEXT_DARK, space_after=8):
    tb = slide.shapes.add_textbox(Inches(left), Inches(top), Inches(width), Inches(height))
    tf = tb.text_frame
    tf.word_wrap = True
    for i, item in enumerate(items):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.space_after = Pt(space_after)
        if isinstance(item, tuple):
            title, body = item
            r1 = p.add_run()
            r1.text = "• " + title + ": "
            r1.font.name = "Segoe UI"
            r1.font.size = Pt(size)
            r1.font.bold = True
            r1.font.color.rgb = INDIGO
            r2 = p.add_run()
            r2.text = body
            r2.font.name = "Segoe UI"
            r2.font.size = Pt(size)
            r2.font.color.rgb = color
        else:
            r = p.add_run()
            r.text = "• " + item
            r.font.name = "Segoe UI"
            r.font.size = Pt(size)
            r.font.color.rgb = color
    return tb


def add_header(slide, kicker, title, slide_num):
    set_bg(slide, BG_LIGHT)
    add_rect(slide, 0, 0, 13.333, 0.08, INDIGO)
    add_text(slide, 0.65, 0.32, 8, 0.3, kicker.upper(), size=10, bold=True, color=INDIGO)
    add_text(slide, 0.65, 0.58, 11.2, 0.55, title, size=26, bold=True, color=TEXT_DARK)
    add_rect(slide, 0.65, 1.18, 12.03, 0.02, BORDER)
    # Footer
    add_text(slide, 0.65, 7.05, 8, 0.3,
             "ShadowBase  |  Infotact Solutions  |  Associate L1 Intern — Java Development",
             size=9.5, color=TEXT_MUTED)
    add_text(slide, 11.7, 7.05, 0.98, 0.3, f"{slide_num} / 12",
             size=9.5, bold=True, color=TEXT_MUTED, align=PP_ALIGN.RIGHT)


def add_image_framed(slide, img_name, left, top, max_w, max_h):
    path = os.path.join(SHOTS, img_name)
    if not os.path.exists(path):
        add_rect(slide, left, top, max_w, max_h, WHITE, BORDER, rounded=True)
        add_text(slide, left, top + max_h / 2 - 0.2, max_w, 0.4, f"[Missing: {img_name}]",
                 size=12, color=TEXT_MUTED, align=PP_ALIGN.CENTER)
        return
    # Add outer subtle frame
    pic = slide.shapes.add_picture(path, Inches(left), Inches(top), width=Inches(max_w))
    if pic.height > Inches(max_h):
        scale = Inches(max_h) / pic.height
        pic.height = Inches(max_h)
        pic.width = int(pic.width * scale)
    # Thin border frame around actual image size
    frame = slide.shapes.add_shape(
        MSO_SHAPE.RECTANGLE, pic.left - Pt(1), pic.top - Pt(1), pic.width + Pt(2), pic.height + Pt(2))
    frame.fill.background()
    frame.line.color.rgb = BORDER
    frame.line.width = Pt(1.2)


# ============================================================
# SLIDE 1 — TITLE SLIDE
# ============================================================
s1 = prs.slides.add_slide(BLANK)
set_bg(s1, NAVY)
add_rect(s1, 0, 0, 0.16, 7.5, INDIGO)
add_rect(s1, 9.6, 0, 3.733, 7.5, DARK_ALT)

# Decorative database rings on right panel
for idx, y in enumerate([2.2, 2.9, 3.6]):
    oval = s1.shapes.add_shape(MSO_SHAPE.OVAL, Inches(10.4), Inches(y), Inches(2.1), Inches(0.85))
    oval.fill.solid()
    oval.fill.fore_color.rgb = INDIGO if idx == 0 else (CYAN if idx == 1 else DARK_ALT)
    oval.line.color.rgb = CYAN if idx == 2 else WHITE
    oval.line.width = Pt(2)

add_text(s1, 10.1, 4.9, 2.7, 0.6, "EXPAND → MIGRATE\n→ CONTRACT", size=12, bold=True, color=CYAN, align=PP_ALIGN.CENTER)

add_rect(s1, 0.85, 1.55, 2.4, 0.42, INDIGO, rounded=True)
add_text(s1, 0.85, 1.57, 2.4, 0.38, "INFOTACT SOLUTIONS", size=11, bold=True, color=WHITE,
         align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)

add_text(s1, 0.85, 2.25, 8.2, 1.3, "ShadowBase", size=54, bold=True, color=WHITE)
add_text(s1, 0.85, 3.3, 8.3, 0.9, "Zero-Downtime Schema Migration Sandbox", size=26, bold=False, color=CYAN)
add_text(s1, 0.85, 4.25, 8.0, 0.85,
         "An enterprise educational platform demonstrating safe, backward-compatible "
         "relational schema evolution with Java 21, Spring Boot, Spring JDBC, and PostgreSQL.",
         size=15, color=RGBColor(0xCB, 0xD5, 0xE1))

add_rect(s1, 0.85, 5.55, 7.6, 0.02, RGBColor(0x33, 0x41, 0x55))
add_text(s1, 0.85, 5.75, 4.5, 0.8,
         "Role: Associate L1 Intern — Java Development\nTimeline: 3-Day Intensive Capstone",
         size=12.5, color=RGBColor(0x94, 0xA3, 0xB8))
add_text(s1, 5.2, 5.75, 3.6, 0.8,
         "Stack: Java 21 • Spring Boot 3.4\nH2 / PostgreSQL • Docker • Render",
         size=12.5, color=RGBColor(0x94, 0xA3, 0xB8), align=PP_ALIGN.RIGHT)


# ============================================================
# SLIDE 2 — PROBLEM STATEMENT
# ============================================================
s2 = prs.slides.add_slide(BLANK)
add_header(s2, "Context & Motivation", "Why Traditional Schema Migrations Cause Downtime", 2)

cards = [
    ("Breaking Running Code", RED,
     "Adding a mandatory NOT NULL column or renaming a field immediately breaks live application instances still querying old SQL."),
    ("Table Locks & Failed Reads", AMBER,
     "Unguarded ALTER TABLE operations can block concurrent user traffic, increase latency spikes, and trigger timeout errors."),
    ("No Safe Rollback Path", INDIGO,
     "Manual SQL edits rarely store before/after snapshots, checksums, or dependency checks—making recovery slow and error-prone."),
    ("Training Gap for Interns", EMERALD,
     "Junior developers lack a risk-free visual sandbox to practice backward-compatible migrations before touching production databases.")
]

for i, (title, accent, desc) in enumerate(cards):
    col = i % 2
    row = i // 2
    x = 0.65 + col * 6.18
    y = 1.65 + row * 2.15
    add_rect(s2, x, y, 5.85, 1.85, WHITE, BORDER, rounded=True)
    add_rect(s2, x, y, 0.11, 1.85, accent)
    add_text(s2, x + 0.35, y + 0.25, 5.2, 0.4, title, size=18, bold=True, color=TEXT_DARK)
    add_text(s2, x + 0.35, y + 0.72, 5.2, 0.9, desc, size=14, color=TEXT_MUTED)

add_rect(s2, 0.65, 6.08, 12.03, 0.7, RGBColor(0xEE, 0xF2, 0xFF), INDIGO, rounded=True)
add_text(s2, 0.9, 6.15, 11.5, 0.55,
         "Goal: Build a safe, interactive, deployed sandbox that teaches and verifies zero-downtime migration patterns step by step.",
         size=14, bold=True, color=INDIGO, anchor=MSO_ANCHOR.MIDDLE)


# ============================================================
# SLIDE 3 — SOLUTION OVERVIEW
# ============================================================
s3 = prs.slides.add_slide(BLANK)
add_header(s3, "Solution Overview", "Introducing ShadowBase — 7 Integrated Modules", 3)

modules = [
    ("1. Dashboard", "Live counts, schema version, DB latency, phase distribution & activity feed."),
    ("2. Zero-Downtime Demo", "7-step automated EMC walkthrough with multi-threaded concurrent read tests."),
    ("3. Schema Manager", "Database-agnostic table viewer, safe Add/Modify column & before/after diffs."),
    ("4. Migration Engine", "Versioned catalog & custom safe builder, duplicate guard & failure simulation."),
    ("5. Validation Engine", "Connectivity, table integrity, legacy read checks, checksums & drift detection."),
    ("6. Rollback Manager", "Eligibility matrix, dependency checks, reversible DDL & rollback history."),
    ("7. Migration History", "Searchable audit log with snapshot diff modal, checksums & error details."),
]

for i, (name, desc) in enumerate(modules):
    col = i % 2
    row = i // 2
    x = 0.65 + col * 6.18
    y = 1.55 + row * 1.18
    w = 5.85 if i < 6 else 12.03
    add_rect(s3, x, y, w, 0.98, WHITE, BORDER, rounded=True)
    add_rect(s3, x + 0.16, y + 0.24, 0.08, 0.5, CYAN if i == 1 else INDIGO)
    add_text(s3, x + 0.36, y + 0.14, w - 0.6, 0.33, name, size=15, bold=True, color=TEXT_DARK)
    add_text(s3, x + 0.36, y + 0.49, w - 0.6, 0.4, desc, size=12.5, color=TEXT_MUTED)

add_text(s3, 0.65, 6.32, 12.03, 0.5,
         "Educational Note: ShadowBase teaches compatible migration patterns; it does not guarantee production zero downtime without operational controls.",
         size=11.5, color=TEXT_MUTED, align=PP_ALIGN.CENTER)


# ============================================================
# SLIDE 4 — TECHNOLOGY STACK
# ============================================================
s4 = prs.slides.add_slide(BLANK)
add_header(s4, "Technology Stack", "Modern, Stable, Production-Ready Java Stack", 4)

stacks = [
    ("Backend", INDIGO, [
        ("Java 21 LTS", "Compiled with --release 21"),
        ("Spring Boot 3.4.5", "REST APIs, Validation, Actuator"),
        ("Spring JDBC", "Direct DDL & metadata control"),
        ("HikariCP", "Tuned connection pooling")
    ]),
    ("Database (Dual Dialect)", CYAN, [
        ("H2 Database", "Local dev & isolated testing"),
        ("Neon PostgreSQL", "Managed cloud production DB"),
        ("DatabaseMetaData", "Vendor-agnostic introspection"),
        ("Idempotent SQL", "Safe restarts without data loss")
    ]),
    ("Frontend & UX", EMERALD, [
        ("HTML5 / CSS3", "Responsive enterprise layout"),
        ("Vanilla JavaScript", "Zero build-step SPA client"),
        ("Light / Dark Mode", "CSS variables & persistence"),
        ("Single Deployment", "Served from Spring Boot JAR")
    ]),
    ("Testing & DevOps", AMBER, [
        ("JUnit 5 + MockMvc", "15 automated passing tests"),
        ("Maven 3.9", "Repeatable clean build"),
        ("Docker (Alpine JRE)", "Multi-stage non-root image"),
        ("GitHub + Render", "CI/CD cloud hosting & healthcheck")
    ])
]

for i, (cat, accent, items) in enumerate(stacks):
    x = 0.65 + (i % 2) * 6.18
    y = 1.65 + (i // 2) * 2.55
    add_rect(s4, x, y, 5.85, 2.25, WHITE, BORDER, rounded=True)
    add_rect(s4, x, y, 5.85, 0.48, accent)
    add_text(s4, x + 0.25, y + 0.08, 5.3, 0.34, cat, size=15, bold=True, color=WHITE)
    add_bullets(s4, x + 0.28, y + 0.65, 5.3, 1.45, items, size=13, space_after=8)


# ============================================================
# SLIDE 5 — SYSTEM ARCHITECTURE
# ============================================================
s5 = prs.slides.add_slide(BLANK)
add_header(s5, "Architecture", "Clean Layered Single-Deployment Architecture", 5)

layers = [
    ("Presentation Layer (Browser)", "HTML5  •  CSS3 (Light/Dark)  •  api.js  •  app.js  •  Responsive Desktop & Mobile UI", RGBColor(0x02, 0x84, 0xC7)),
    ("Controller Layer (REST APIs)", "Health  •  Dashboard  •  Schema  •  Migration  •  Validation  •  Rollback  •  Demo  •  Student", INDIGO),
    ("Service & Safety Layer", "SqlIdentifierValidator  •  DatabaseDialectService  •  MigrationEngine  •  ValidationEngine  •  RollbackManager  •  DemoService", RGBColor(0x6D, 0x28, 0xD9)),
    ("Repository Layer (Spring JDBC)", "SchemaInspectorRepository (DatabaseMetaData)  •  MigrationRepo  •  RollbackRepo  •  SnapshotRepo  •  ActivityLogRepo  •  StudentRepo", EMERALD),
    ("Database Layer (Dual Environment)", "Local / Test: H2 (PostgreSQL Mode)    |    Production: Managed Neon PostgreSQL (SSL via env vars)", NAVY),
]

for i, (lname, ldesc, lcol) in enumerate(layers):
    y = 1.55 + i * 1.05
    add_rect(s5, 1.1, y, 11.1, 0.78, WHITE, lcol, rounded=True)
    add_rect(s5, 1.1, y, 3.1, 0.78, lcol)
    add_text(s5, 1.25, y + 0.05, 2.8, 0.68, lname, size=12.5, bold=True, color=WHITE,
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    add_text(s5, 4.4, y + 0.05, 7.6, 0.68, ldesc, size=12.5, color=TEXT_DARK, anchor=MSO_ANCHOR.MIDDLE)
    if i < len(layers) - 1:
        add_text(s5, 6.45, y + 0.75, 0.4, 0.3, "▼", size=14, bold=True, color=TEXT_MUTED, align=PP_ALIGN.CENTER)


# ============================================================
# SLIDE 6 — EXPAND–MIGRATE–CONTRACT STRATEGY
# ============================================================
s6 = prs.slides.add_slide(BLANK)
add_header(s6, "Core Engineering Pattern", "Expand–Migrate–Contract Migration Strategy", 6)

phases = [
    ("1. EXPAND", INDIGO, "Additive & Compatible", [
        "Add nullable email column",
        "Keep old columns untouched",
        "Legacy V1 SELECTs stay online",
        "Reversible via DROP COLUMN"
    ]),
    ("2. MIGRATE", CYAN, "Safe Data Backfill", [
        "Populate existing rows safely",
        "Run concurrent read workers",
        "Verify 100% read availability",
        "Capture before/after snapshots"
    ]),
    ("3. VALIDATE", EMERALD, "Consistency Audit", [
        "Confirm column existence & type",
        "Check nullability & row counts",
        "Verify migration checksums",
        "Detect any schema drift"
    ]),
    ("4. CONTRACT", AMBER, "Cutover Readiness", [
        "Confirm all rows backfilled",
        "App switches to new schema",
        "Enforce NOT NULL later in prod",
        "Avoid premature column drops"
    ]),
]

for i, (ptitle, pcol, sub, bullets) in enumerate(phases):
    x = 0.65 + i * 3.1
    add_rect(s6, x, 1.7, 2.8, 3.6, WHITE, BORDER, rounded=True)
    add_rect(s6, x, 1.7, 2.8, 0.58, pcol)
    add_text(s6, x, 1.76, 2.8, 0.46, ptitle, size=14, bold=True, color=WHITE,
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    add_text(s6, x + 0.15, 2.4, 2.5, 0.35, sub, size=12, bold=True, color=pcol, align=PP_ALIGN.CENTER)
    add_bullets(s6, x + 0.2, 2.85, 2.45, 2.2, bullets, size=12, space_after=10)
    if i < 3:
        add_text(s6, x + 2.8, 3.25, 0.3, 0.4, "→", size=18, bold=True, color=TEXT_MUTED, align=PP_ALIGN.CENTER)

add_rect(s6, 0.65, 5.65, 12.03, 0.95, WHITE, BORDER, rounded=True)
add_text(s6, 0.95, 5.78, 11.4, 0.7,
         "Example Walkthrough:   students (baseline: id, student_code, full_name, department, semester)  "
         "→  Add nullable email VARCHAR(150)  →  Backfill *@infotact.edu during live reads  "
         "→  Validate & Record V2 History",
         size=13, color=TEXT_DARK, anchor=MSO_ANCHOR.MIDDLE, font="Consolas")


# ============================================================
# SLIDE 7 — LIVE DASHBOARD SHOWCASE
# ============================================================
s7 = prs.slides.add_slide(BLANK)
add_header(s7, "Application Showcase", "Real-Time Operations Dashboard", 7)
add_image_framed(s7, "01_dashboard.png", 0.65, 1.45, 8.6, 5.3)

add_rect(s7, 9.5, 1.45, 3.18, 5.3, WHITE, BORDER, rounded=True)
add_text(s7, 9.75, 1.65, 2.7, 0.4, "Dashboard Highlights", size=15, bold=True, color=INDIGO)
add_bullets(s7, 9.75, 2.15, 2.7, 4.3, [
    "Live KPI cards queried directly from SQL metadata tables.",
    "Database engine, version, ping latency & active Spring profile.",
    "Expand–Migrate–Contract phase distribution bars.",
    "Recent migrations & real-time activity audit feed.",
    "Built-in Light / Dark theme toggle & mobile sidebar."
], size=12.5, space_after=12)


# ============================================================
# SLIDE 8 — ZERO-DOWNTIME DEMONSTRATION
# ============================================================
s8 = prs.slides.add_slide(BLANK)
add_header(s8, "Core Demonstration", "Interactive Zero-Downtime Demo & Concurrent Reads", 8)
add_image_framed(s8, "03_zero_downtime_demo.png", 0.65, 1.45, 8.6, 5.3)

add_rect(s8, 9.5, 1.45, 3.18, 5.3, WHITE, BORDER, rounded=True)
add_text(s8, 9.75, 1.65, 2.7, 0.4, "Verified Demo Metrics", size=15, bold=True, color=EMERALD)

add_rect(s8, 9.75, 2.18, 2.68, 0.9, RGBColor(0xEC, 0xFD, 0xF5), EMERALD, rounded=True)
add_text(s8, 9.75, 2.26, 2.68, 0.42, "72 / 72", size=24, bold=True, color=EMERALD, align=PP_ALIGN.CENTER)
add_text(s8, 9.75, 2.68, 2.68, 0.3, "Concurrent Reads Succeeded", size=10.5, bold=True, color=TEXT_DARK, align=PP_ALIGN.CENTER)

add_bullets(s8, 9.75, 3.3, 2.7, 3.2, [
    "Real Java ExecutorService runs 6 worker threads × 12 reads during backfill.",
    "100% read availability observed with 0 failed SELECT queries.",
    "Live students table updates dynamically with NEW email badge.",
    "One-click Reset Demo rolls back cleanly for repeatable presentations."
], size=12, space_after=10)


# ============================================================
# SLIDE 9 — SCHEMA MANAGER & MIGRATION ENGINE
# ============================================================
s9 = prs.slides.add_slide(BLANK)
add_header(s9, "Schema & Migration Modules", "Schema Manager & Migration Engine", 9)

add_text(s9, 0.65, 1.38, 5.8, 0.32, "Schema Manager — Tables, Columns & Safe Edits", size=13, bold=True, color=INDIGO)
add_image_framed(s9, "04_schema_manager.png", 0.65, 1.72, 5.85, 3.8)

add_text(s9, 6.83, 1.38, 5.8, 0.32, "Migration Engine — Approved EMC Catalog", size=13, bold=True, color=CYAN)
add_image_framed(s9, "05_migration_engine.png", 6.83, 1.72, 5.85, 3.8)

add_rect(s9, 0.65, 5.75, 12.03, 1.0, WHITE, BORDER, rounded=True)
add_bullets(s9, 0.9, 5.88, 11.5, 0.78, [
    ("Before/After Preview", "Generates exact safe DDL & rollback DDL before executing changes."),
    ("Duplicate & Safety Guards", "Blocks duplicate keys, existing columns, narrowing edits, and internal sb_* table changes.")
], size=12.5, space_after=4)


# ============================================================
# SLIDE 10 — ROLLBACK & AUDIT HISTORY
# ============================================================
s10 = prs.slides.add_slide(BLANK)
add_header(s10, "Safety & Auditing", "Rollback Manager & Complete Migration History", 10)

add_text(s10, 0.65, 1.38, 5.8, 0.32, "Rollback Manager — Eligibility & History", size=13, bold=True, color=AMBER)
add_image_framed(s10, "06_rollback_manager.png", 0.65, 1.72, 5.85, 3.8)

add_text(s10, 6.83, 1.38, 5.8, 0.32, "Migration History — Audit Table & Snapshots", size=13, bold=True, color=INDIGO)
add_image_framed(s10, "07_migration_history.png", 6.83, 1.72, 5.85, 3.8)

add_rect(s10, 0.65, 5.75, 12.03, 1.0, WHITE, BORDER, rounded=True)
add_bullets(s10, 0.9, 5.88, 11.5, 0.78, [
    ("Dependency Protection", "Prevents reversing migrations if a newer active migration depends on the same column."),
    ("Forensic Traceability", "Stores SHA-256 checksums, execution duration, error messages, and JSON schema diffs.")
], size=12.5, space_after=4)


# ============================================================
# SLIDE 11 — TESTING, SECURITY & DEPLOYMENT
# ============================================================
s11 = prs.slides.add_slide(BLANK)
add_header(s11, "Quality & DevOps", "Testing, Security Hardening & Cloud Deployment", 11)

cols_11 = [
    ("Automated Testing", EMERALD, [
        "15 / 15 tests passing (BUILD SUCCESS)",
        "5 unit tests: SqlIdentifierValidator",
        "10 integration tests via MockMvc",
        "Covers Demo, Validation, Rollback & Guards",
        "Verified 100% concurrent read success"
    ]),
    ("Security Controls", INDIGO, [
        "ZERO arbitrary raw SQL execution",
        "Regex allowlist: ^[a-z][a-z0-9_]{1,40}$",
        "Protects primary keys & sb_* metadata",
        "H2 console disabled in prod profile",
        "No hardcoded DB passwords or secrets"
    ]),
    ("Production Deployment", CYAN, [
        "Single Spring Boot JAR (~30 MB)",
        "Multi-stage Java 21 Alpine Dockerfile",
        "Non-root container user + healthcheck",
        "Neon PostgreSQL URI auto-normalized",
        "Render Blueprint (render.yaml) ready"
    ])
]

for i, (ctitle, ccol, bullets) in enumerate(cols_11):
    x = 0.65 + i * 4.1
    add_rect(s11, x, 1.65, 3.82, 3.9, WHITE, BORDER, rounded=True)
    add_rect(s11, x, 1.65, 3.82, 0.52, ccol)
    add_text(s11, x, 1.7, 3.82, 0.42, ctitle, size=14.5, bold=True, color=WHITE,
             align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE)
    add_bullets(s11, x + 0.22, 2.38, 3.4, 2.95, bullets, size=12.5, space_after=11)

add_rect(s11, 0.65, 5.85, 12.03, 0.85, NAVY, rounded=True)
add_text(s11, 0.9, 5.95, 11.5, 0.65,
         "Health Endpoint: GET /api/health    |    Env Vars: SPRING_PROFILES_ACTIVE=prod, DATABASE_URL, DB_USERNAME, DB_PASSWORD",
         size=12.5, bold=True, color=CYAN, align=PP_ALIGN.CENTER, anchor=MSO_ANCHOR.MIDDLE, font="Consolas")


# ============================================================
# SLIDE 12 — CONCLUSION & THANK YOU
# ============================================================
s12 = prs.slides.add_slide(BLANK)
set_bg(s12, NAVY)
add_rect(s12, 0, 0, 0.16, 7.5, CYAN)

add_text(s12, 0.85, 1.15, 8, 0.35, "SUMMARY & ROADMAP", size=11, bold=True, color=CYAN)
add_text(s12, 0.85, 1.55, 10, 0.7, "Conclusion & Future Enhancements", size=34, bold=True, color=WHITE)

add_rect(s12, 0.85, 2.55, 5.6, 3.1, DARK_ALT, RGBColor(0x33, 0x41, 0x55), rounded=True)
add_text(s12, 1.15, 2.75, 5.0, 0.4, "What Was Delivered", size=17, bold=True, color=EMERALD)
add_bullets(s12, 1.15, 3.25, 5.0, 2.2, [
    "Complete Java 21 + Spring Boot + Spring JDBC app",
    "All 7 functional modules with zero dummy buttons",
    "15 passing JUnit 5 / MockMvc tests",
    "Docker + Neon PostgreSQL + Render blueprint",
    "Docs, Report, API Guide, Demo Script & PPT"
], size=13, color=RGBColor(0xE2, 0xE8, 0xF0), space_after=8)

add_rect(s12, 6.85, 2.55, 5.6, 3.1, DARK_ALT, RGBColor(0x33, 0x41, 0x55), rounded=True)
add_text(s12, 7.15, 2.75, 5.0, 0.4, "Future Enhancements", size=17, bold=True, color=CYAN)
add_bullets(s12, 7.15, 3.25, 5.0, 2.2, [
    "Role-Based Access Control (Admin / Viewer)",
    "Scheduled drift alerts via Slack & email",
    "Multi-database targets (MySQL, Oracle, SQL Server)",
    "Exportable CSV / PDF compliance audit reports",
    "GitHub Actions CI/CD automated staging checks"
], size=13, color=RGBColor(0xE2, 0xE8, 0xF0), space_after=8)

add_text(s12, 0.85, 6.0, 11.6, 0.85,
         "Thank You!  Questions & Live Demo Welcome\nInfotact Solutions  •  ShadowBase — Zero-Downtime Schema Migration Sandbox",
         size=16, bold=True, color=WHITE, align=PP_ALIGN.CENTER)

prs.save(OUT_PATH)
print("Generated:", OUT_PATH, "| Slides:", len(prs.slides))
