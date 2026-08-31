from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

OUT = r"C:\Users\thate\Downloads\Surya_Thatee_Resume_Microsoft_Ads.docx"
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
    ("Senior frontend engineer (7 years) building ", False),
    ("production UI packages and multi-component web systems", True),
    (" in ", False),
    ("TypeScript, Angular, and React", True),
    (". Partners with ", False),
    ("Design/PM", True),
    (" on UX; ships reusable rendering patterns across host apps; uses ", False),
    ("monitoring and performance data", True),
    (" to improve the full stack across ", False),
    ("dev, staging, and production", True),
    (".", False),
]:
    set_run(p.add_run(text), size=9.5, bold=bold)

heading(doc, "Skills")
skill_line(
    doc,
    "Frontend:  ",
    "TypeScript, JavaScript, Angular 16–20, React, NgRx, RxJS, Webpack Module Federation, reusable UI packages, HTML/CSS",
)
skill_line(
    doc,
    "Backend / Languages:  ",
    "Java (Spring Boot), Python, FastAPI, Node.js, C# familiarity via enterprise stacks, REST",
)
skill_line(
    doc,
    "Data / Monitoring:  ",
    "SQL, relational DBs, MongoDB, DynamoDB, Neptune · Grafana, OpenTelemetry · Hadoop, large-scale event/data concepts",
)
skill_line(
    doc,
    "Delivery:  ",
    "GitHub Actions, Docker, Kubernetes, multi-env promote (dev/QA/UAT/prod), Playwright, Spectator, OIDC/OAuth2, ARIA",
)

heading(doc, "Experience")
p = doc.add_paragraph()
tight(p, before=1, after=0, line=1.0)
set_run(p.add_run("Frontend Engineer"), size=10.5, bold=True)
set_run(
    p.add_run("  ·  CVS Health — Enterprise Cloud & Platform Products (Consultant)"),
    size=9.5,
    color=MUTED,
)
p = doc.add_paragraph()
tight(p, before=0, after=3, line=1.0)
set_run(
    p.add_run(
        "Primary production stack: Angular/TypeScript multi-component platforms. React project work in CaseDraft."
    ),
    size=8.5,
    color=MUTED,
)

# Stable experience — same substance as locked CVS bullets
for parts in [
    [
        ("Frontend platform systems: ", True),
        (
            "Architected Angular (v16–v20) Webpack Module Federation with 11+ independently deployable remotes "
            "on two enterprise host applications, enabling team-level releases without redeploying shells.",
            False,
        ),
    ],
    [
        ("Cross-team enablement: ", True),
        (
            "Partnered with business, UX, and consuming engineering teams on architecture, OIDC/PKCE route protection, "
            "and config-driven remote URLs so hosts switch environments without a rebuild.",
            False,
        ),
    ],
    [
        ("Eliminated broken post-merge builds ", True),
        (
            "across 11 MFE repositories by architecting a unified GitHub Actions workflow with strict automated "
            "compilation, linting, and type-checking gates before promote.",
            False,
        ),
    ],
    [
        ("Halved initial shell load times ", True),
        (
            "by decoupling MFE bundle execution, implementing dynamic-import routes, and establishing shared "
            "dependency singletons to eliminate redundant library loading across remotes.",
            False,
        ),
    ],
    [
        ("Distributed session correlation: ", True),
        (
            "Per-tab x-clientrefid plus a server-side member snapshot cache across MFE boundaries reduced duplicate "
            "API calls and gave support one traceable identifier across backend services.",
            False,
        ),
    ],
    [
        ("Zero-regression safety net ", True),
        (
            "across independent release cycles by introducing Playwright cross-app E2E flows and Spectator component "
            "suites enforced at the pull-request level for regression prevention.",
            False,
        ),
    ],
    [
        ("Production monitoring → improvement: ", True),
        (
            "Contributed OpenTelemetry browser instrumentation (W3C trace context, HTTP spans) and used Grafana "
            "dashboards to diagnose incidents and drive post-release UX and reliability fixes.",
            False,
        ),
    ],
]:
    bullet_parts(doc, parts)

# Projects tailored to Microsoft Ads UX JD
heading(doc, "Selected Projects")

p = doc.add_paragraph()
tight(p, before=0, after=1, line=1.08)
set_run(p.add_run("PulseBoard"), size=9.5, bold=True)
set_run(
    p.add_run(
        " — Angular · TypeScript · Python  ·  Performance & behavior analytics UI that mirrors ads-stack "
        "monitoring: measure UX/system signals and drive full-stack improvements."
    ),
    size=9.5,
)

for parts in [
    [
        ("Data → UX improvement: ", True),
        (
            "Processes usage/performance event datasets, visualizes bottlenecks and drop-offs, and recommends "
            "high-impact layout/UX changes for Design/PM prioritization.",
            False,
        ),
    ],
    [
        ("Monitoring-driven iteration: ", True),
        (
            "Connects dashboard metrics to actionable frontend fixes (load, rendering paths, API fan-out) — "
            "the same loop used to improve serving UX when latency or engagement regresses.",
            False,
        ),
    ],
    [
        ("Production-minded web app: ", True),
        (
            "Built and debugged across local/dev-style and packaged environments with documented schemas and "
            "API contracts for multi-component data flows.",
            False,
        ),
    ],
]:
    bullet_parts(doc, parts)

p = doc.add_paragraph()
tight(p, before=4, after=1, line=1.08)
set_run(p.add_run("CaseDraft"), size=9.5, bold=True)
set_run(
    p.add_run(
        " — React · TypeScript · FastAPI · Docker/Kubernetes  ·  github.com/suryat9988/casedraft"
    ),
    size=9.5,
)

for parts in [
    [
        ("Versatile rendering UX package: ", True),
        (
            "Componentized intake → render → review flow as a reusable UI package pattern — structured layout, "
            "editable surface, accept/reject controls — designed to embed in host applications.",
            False,
        ),
    ],
    [
        ("Design/PM-aligned UX: ", True),
        (
            "Human trust gate (edit/accept/reject) and typed API contract so partners can change model/backends "
            "without rewriting the rendering UX; Compose + Kubernetes for multi-env packaging.",
            False,
        ),
    ],
]:
    bullet_parts(doc, parts)

p = doc.add_paragraph()
tight(p, before=3, after=1, line=1.08)
set_run(p.add_run("De-Pois"), size=9.5, bold=True)
set_run(
    p.add_run(
        " (M.S., Python) — ML pipeline for data-poisoning detection. github.com/suryat9988/De-Pois"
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

p = doc.add_paragraph()
tight(p, before=0, after=0, line=1.05)
set_run(
    p.add_run("Coursework: Business Ethics, Business Strategy, Organizational Theory"),
    size=9,
    color=MUTED,
)

doc.save(OUT)
print("Wrote", OUT)
