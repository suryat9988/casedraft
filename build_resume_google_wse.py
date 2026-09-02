from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

OUT = r"C:\Users\thate\Downloads\Surya_Thatee_Resume_Google_WSE.docx"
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
    ("Web solutions engineer with 7 years building ", False),
    ("TypeScript/Angular UIs", True),
    (" and ", False),
    ("Java/Python backends", True),
    (" for large enterprise platforms. Designs ", False),
    ("scalable architectures", True),
    (", documents integration standards, and drives ", False),
    ("root-cause diagnosis", True),
    (" with observability. Partners with product and business to ship high-impact web features end-to-end.", False),
]:
    set_run(p.add_run(text), size=9.5, bold=bold)

heading(doc, "Skills")
skill_line(
    doc,
    "UI:  ",
    "TypeScript, Angular 16–20, NgRx, RxJS, Webpack Module Federation, HTML/CSS, React (project)",
)
skill_line(
    doc,
    "Backend:  ",
    "Java (Spring Boot), Python, FastAPI, Node.js, REST APIs",
)
skill_line(
    doc,
    "Data / Cloud:  ",
    "SQL, relational database design, MongoDB, DynamoDB, Neptune, SQLite; AWS S3; Hadoop; large-scale data concepts",
)
skill_line(
    doc,
    "Systems / Quality:  ",
    "Architecture & documentation, GitHub Actions, Docker, Kubernetes, Playwright, Spectator, Grafana, OpenTelemetry, OIDC/OAuth2",
)

heading(doc, "Experience")
p = doc.add_paragraph()
tight(p, before=1, after=3, line=1.0)
set_run(p.add_run("Frontend / Web Solutions Engineer"), size=10.5, bold=True)
set_run(
    p.add_run("  ·  CVS Health — Enterprise Cloud & Platform Products (Consultant)"),
    size=9.5,
    color=MUTED,
)

# Map to Google WSE: Angular+TS UI, Java/Python, architecture, standards, RCA, PM collab, FE optimize, lifecycle
for parts in [
    [
        ("TypeScript & Angular at scale: ", True),
        (
            "Built enterprise UIs in TypeScript/Angular (v16–v20) on a Webpack Module Federation platform with 11+ "
            "independently deployable remotes consumed by two host applications — team releases without redeploying shells.",
            False,
        ),
    ],
    [
        ("Scalable system architecture: ", True),
        (
            "Designed and documented Module Federation contracts, shared-dependency singletons, and config-driven remote "
            "loading so consuming teams integrate remotes safely across environments without host rebuilds.",
            False,
        ),
    ],
    [
        ("Backend integration (Java / Python APIs): ", True),
        (
            "Delivered web features against Java Spring Boot and Node/Python REST services with typed contracts, auth "
            "(OIDC/PKCE), and HTTP correlation for reliable large-scale data exchange.",
            False,
        ),
    ],
    [
        ("Engineering standards & CI: ", True),
        (
            "Eliminated broken post-merge builds across 11 MFE repositories with a unified GitHub Actions workflow — "
            "strict compilation, linting, and type-checking gates; authored architecture/integration patterns for peer teams.",
            False,
        ),
    ],
    [
        ("Front-end optimization: ", True),
        (
            "Halved initial shell load times by decoupling MFE bundles, dynamic-import routes, and shared dependency "
            "singletons — cutting redundant library loads and improving responsiveness for operators.",
            False,
        ),
    ],
    [
        ("Cross-functional delivery: ", True),
        (
            "Collaborated with product managers, UX, and business stakeholders to translate requirements into prioritized "
            "web features; guided work through design, implementation, Playwright/Spectator testing, and risk-aware promote paths.",
            False,
        ),
    ],
    [
        ("Issue diagnosis & root cause analysis: ", True),
        (
            "Used Grafana and OpenTelemetry (W3C traces, HTTP spans) plus session correlation (x-clientrefid, member "
            "snapshot cache) to diagnose production defects, reduce duplicate API calls, and drive post-release fixes.",
            False,
        ),
    ],
]:
    bullet_parts(doc, parts)

heading(doc, "Selected Projects")
p = doc.add_paragraph()
tight(p, before=0, after=1, line=1.08)
set_run(p.add_run("PulseBoard"), size=9.5, bold=True)
set_run(
    p.add_run(
        " — Angular · TypeScript · Python  ·  Web analytics / operator dashboard that turns user-behavior "
        "datasets into prioritized UI feature opportunities (Google WSE-aligned)."
    ),
    size=9.5,
)

for parts in [
    [
        ("Behavior → features: ", True),
        (
            "Ingests event/usage datasets, visualizes funnels and drop-offs in an Angular UI, and surfaces "
            "high-impact improvement opportunities for product and engineering prioritization.",
            False,
        ),
    ],
    [
        ("Data model & APIs: ", True),
        (
            "Designs schemas for large event volumes (relational + document patterns) and Python services "
            "that aggregate metrics for the dashboard without blocking the UI thread.",
            False,
        ),
    ],
    [
        ("Web solutions engineering: ", True),
        (
            "Documents architecture and integration steps; applies FE performance patterns (lazy routes, "
            "efficient state) and supports root-cause review when metrics regress after a release.",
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
        " — React/TypeScript UI + Python FastAPI; typed API contracts, Docker/Kubernetes packaging, "
        "human-gated workflow. github.com/suryat9988/casedraft"
    ),
    size=9.5,
)

p = doc.add_paragraph(style="List Bullet")
tight(p, before=0, after=2, line=1.08)
p.paragraph_format.left_indent = Inches(0.18)
p.paragraph_format.first_line_indent = Inches(-0.14)
p.clear()
set_run(p.add_run("De-Pois"), size=9.5, bold=True)
set_run(
    p.add_run(
        " (M.S., Python) — ML system for data-poisoning detection (CGAN, mimic model). github.com/suryat9988/De-Pois"
    ),
    size=9.5,
)

heading(doc, "Education")
p = doc.add_paragraph()
tight(p, before=0, after=1, line=1.05)
set_run(p.add_run("M.S. Data Science"), size=9.5, bold=True)
set_run(
    p.add_run(
        " — Illinois Institute of Technology  ·  Meets Google Master’s pathway; ML, TensorFlow, Hadoop; "
        "AWS (S3, DynamoDB, Neptune)"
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
