from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

OUT = "Surya_Thatee_Resume_Apple_Marcom.docx"
NAVY = RGBColor(0x1F, 0x29, 0x33)
BODY = RGBColor(0x22, 0x22, 0x22)
MUTED = RGBColor(0x44, 0x44, 0x44)


def set_run(run, *, size=9.5, bold=False, color=BODY, name="Calibri"):
    run.font.name = name
    run.font.size = Pt(size)
    run.bold = bold
    run.font.color.rgb = color
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.append(rFonts)
    rFonts.set(qn("w:ascii"), name)
    rFonts.set(qn("w:hAnsi"), name)
    rFonts.set(qn("w:eastAsia"), name)


def tight(p, before=0, after=1, line=1.05):
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line
    pf.line_spacing_rule = WD_LINE_SPACING.MULTIPLE


def add_bottom_border(p, color="1F2933"):
    pPr = p._p.get_or_add_pPr()
    pBdr = OxmlElement("w:pBdr")
    bottom = OxmlElement("w:bottom")
    bottom.set(qn("w:val"), "single")
    bottom.set(qn("w:sz"), "10")
    bottom.set(qn("w:space"), "1")
    bottom.set(qn("w:color"), color)
    pBdr.append(bottom)
    pPr.append(pBdr)


def heading(doc, text):
    p = doc.add_paragraph()
    tight(p, before=7, after=3, line=1.0)
    add_bottom_border(p)
    set_run(p.add_run(text.upper()), size=10.5, bold=True, color=NAVY)


def skill_line(doc, label, rest):
    p = doc.add_paragraph()
    tight(p, before=0, after=1, line=1.05)
    set_run(p.add_run(label), size=9.5, bold=True)
    set_run(p.add_run(rest), size=9.5)


def bullet_parts(doc, parts, size=9.5):
    p = doc.add_paragraph(style="List Bullet")
    tight(p, before=0, after=2, line=1.08)
    p.paragraph_format.left_indent = Inches(0.18)
    p.paragraph_format.first_line_indent = Inches(-0.14)
    p.clear()
    for text, bold in parts:
        set_run(p.add_run(text), size=size, bold=bold)


doc = Document()
for section in doc.sections:
    section.top_margin = Inches(0.45)
    section.bottom_margin = Inches(0.4)
    section.left_margin = Inches(0.6)
    section.right_margin = Inches(0.6)

p = doc.add_paragraph()
tight(p, before=0, after=1, line=1.0)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
set_run(p.add_run("SURYA THATEE"), size=18, bold=True, color=NAVY)

p = doc.add_paragraph()
tight(p, before=0, after=2, line=1.0)
p.alignment = WD_ALIGN_PARAGRAPH.CENTER
for text, muted in [
    ("Louisville, KY", False),
    ("  |  ", True),
    ("+1 312-342-0734", False),
    ("  |  ", True),
    ("thateesurya@gmail.com", False),
    ("  |  ", True),
    ("linkedin.com/in/surya-thatee-66b201a2", False),
    ("  |  ", True),
    ("github.com/suryat9988", False),
]:
    set_run(p.add_run(text), size=9, color=MUTED if muted else BODY)

heading(doc, "Summary")
p = doc.add_paragraph()
tight(p, before=0, after=2, line=1.08)
for text, bold in [
    ("Software engineer with 7 years building ", False),
    ("TypeScript/JavaScript web applications and internal platform systems", True),
    (", integrating ", False),
    ("React and Angular", True),
    (" frontends with ", False),
    ("Node.js, Java, and Python REST services", True),
    (". Experienced in ", False),
    ("component architecture, shared UI tooling, LLM-assisted workflows, performance optimization, CI/CD, and Docker/Kubernetes delivery", True),
    (". M.S. in Data Science.", False),
]:
    set_run(p.add_run(text), size=9.5, bold=bold)

heading(doc, "Skills")
skill_line(
    doc,
    "Languages:  ",
    "TypeScript, JavaScript, Python, Java, SQL",
)
skill_line(
    doc,
    "Frontend:  ",
    "React, Angular 16–20, RxJS, NgRx, HTML/CSS, responsive design, Webpack Module Federation, component-based architecture",
)
skill_line(
    doc,
    "Backend / Services:  ",
    "Node.js, FastAPI, Spring Boot, REST APIs, typed API contracts",
)
skill_line(
    doc,
    "Platform / Delivery:  ",
    "Docker, Docker Compose, Kubernetes, GitHub Actions, CI/CD, multi-environment deployment",
)
skill_line(
    doc,
    "AI / Workflows:  ",
    "LLM integration, human-in-the-loop review flows",
)
skill_line(
    doc,
    "Quality / Performance:  ",
    "Playwright, Spectator, OpenTelemetry, Grafana, production debugging",
)
skill_line(
    doc,
    "Security:  ",
    "OAuth2, OIDC, OIDC/PKCE, IAM concepts",
)
skill_line(
    doc,
    "Data:  ",
    "SQL, MongoDB, SQLite, relational databases",
)

heading(doc, "Experience")
p = doc.add_paragraph()
tight(p, before=1, after=0, line=1.0)
set_run(p.add_run("Software Engineer (Frontend / Platform)"), size=10.5, bold=True)
set_run(
    p.add_run("  ·  CVS Health — Enterprise Cloud & Platform Products (Consultant)"),
    size=9.5,
    color=MUTED,
)

for parts in [
    [
        ("Internal platform architecture: ", True),
        (
            "Engineered a Webpack Module Federation platform with 11+ independently deployable TypeScript "
            "application components across two host shells, enabling partner teams to release features without "
            "redeploying shared hosts — shared tooling and component boundaries that accelerate delivery for consuming teams.",
            False,
        ),
    ],
    [
        ("Full-stack integration: ", True),
        (
            "Built TypeScript/Angular (v16–v20) applications integrated with Node.js, Java Spring Boot, and Python "
            "REST services, using typed API contracts, OIDC/PKCE authentication, and environment-aware configuration "
            "across dev through production.",
            False,
        ),
    ],
    [
        ("Performance optimization: ", True),
        (
            "Halved initial shell load time by profiling dependency loading, implementing dynamic-import routes, "
            "and establishing shared dependency singletons to reduce redundant runtime work in customer-facing web experiences.",
            False,
        ),
    ],
    [
        ("Release reliability: ", True),
        (
            "Standardized GitHub Actions CI/CD across 11 repositories with blocking compilation, linting, and "
            "TypeScript checks, eliminating broken post-merge builds and improving safe promotion across environments.",
            False,
        ),
    ],
    [
        ("Production debugging: ", True),
        (
            "Instrumented applications with OpenTelemetry (W3C trace context, HTTP spans) and used Grafana to "
            "diagnose incidents; implemented request correlation and server-side caching to reduce duplicate API "
            "calls and improve cross-service traceability.",
            False,
        ),
    ],
    [
        ("Quality and regression prevention: ", True),
        (
            "Introduced Playwright cross-application E2E and Spectator component suites at the pull-request level "
            "to protect independent release cycles across the platform.",
            False,
        ),
    ],
]:
    bullet_parts(doc, parts)

heading(doc, "Selected Projects")
p = doc.add_paragraph()
tight(p, before=0, after=1, line=1.08)
set_run(p.add_run("CaseDraft"), size=9.5, bold=True)
set_run(
    p.add_run(
        " — React · TypeScript · Python FastAPI · SQLite · Docker/Kubernetes  ·  github.com/suryat9988/casedraft"
    ),
    size=9.5,
)
for parts in [
    [
        ("Full-stack LLM workflow: ", True),
        (
            "React component UI, typed REST API, structured intake → AI-assisted draft generation → human "
            "edit/accept/reject workflow, version history, request correlation, and Docker/Kubernetes packaging.",
            False,
        ),
    ],
]:
    bullet_parts(doc, parts)

p = doc.add_paragraph()
tight(p, before=3, after=1, line=1.08)
set_run(p.add_run("PulseBoard"), size=9.5, bold=True)
set_run(
    p.add_run(
        " — Angular · TypeScript · Python  ·  Analytics dashboard turning usage and performance signals into "
        "prioritized UI and system improvements."
    ),
    size=9.5,
)

p = doc.add_paragraph()
tight(p, before=2, after=1, line=1.08)
set_run(p.add_run("De-Pois"), size=9.5, bold=True)
set_run(
    p.add_run(
        " (M.S., Python) — ML system for data-poisoning detection. github.com/suryat9988/De-Pois"
    ),
    size=9.5,
)

heading(doc, "Education")
p = doc.add_paragraph()
tight(p, before=0, after=1, line=1.05)
set_run(p.add_run("M.S. Data Science"), size=9.5, bold=True)
set_run(
    p.add_run(
        " — Illinois Institute of Technology  ·  ML, TensorFlow, Hadoop; AWS (S3, DynamoDB, Neptune); SQL/MongoDB"
    ),
    size=9.5,
)

p = doc.add_paragraph()
tight(p, before=2, after=0, line=1.05)
set_run(p.add_run("Professional MBA"), size=9.5, bold=True)
set_run(p.add_run(" — Campbellsville University"), size=9.5)

doc.save(OUT)
print("Wrote", OUT)
