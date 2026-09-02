from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

OUT = r"C:\Users\thate\Downloads\Surya_Thatee_Resume_Ramp.docx"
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
    ("Frontend-strong engineer (7 years) who owns products ", False),
    ("end-to-end across UI, APIs, and delivery", True),
    (". Deep ", False),
    ("TypeScript / Angular platform", True),
    (" experience plus hands-on ", False),
    ("React / TypeScript", True),
    (" product work; partners with design and other teams; cares about ", False),
    ("performance, usable UX, and engineering systems", True),
    (" that scale.", False),
]:
    set_run(p.add_run(text), size=9.5, bold=bold)

heading(doc, "Skills")
skill_line(
    doc,
    "Frontend:  ",
    "TypeScript, JavaScript, React, Vite, Angular 16–20, NgRx, RxJS, Webpack Module Federation, HTML/CSS, accessible UX",
)
skill_line(
    doc,
    "Performance / Quality:  ",
    "Lazy loading, code splitting, shared singletons, Playwright, Spectator, ESLint, Prettier, TypeScript CI gates",
)
skill_line(
    doc,
    "Backend / Data:  ",
    "Java (Spring Boot), Python, FastAPI, Node.js, REST · SQL, MongoDB, DynamoDB, Neptune",
)
skill_line(
    doc,
    "Delivery:  ",
    "GitHub Actions, Docker, Kubernetes, Grafana, OpenTelemetry, OIDC/OAuth2, multi-env promote (dev → prod)",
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
        "Primary production stack: Angular/TypeScript. React + Vite work is in CaseDraft (below)."
    ),
    size=8.5,
    color=MUTED,
)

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

# Ramp: CaseDraft (React) + Project-M (fintech) + short De-Pois
heading(doc, "Selected Projects")

p = doc.add_paragraph()
tight(p, before=0, after=1, line=1.08)
set_run(p.add_run("Project-M"), size=9.5, bold=True)
set_run(
    p.add_run(
        " — Stock insights product with pattern detection and price prediction; focused on turning dense "
        "market/financial data into usable decision surfaces."
    ),
    size=9.5,
)

for parts in [
    [
        ("Financial-data UX: ", True),
        (
            "Built flows that summarize complex market signals so users can act — the same challenge as making "
            "spend, risk, and workflow data intuitive in fintech products.",
            False,
        ),
    ],
    [
        ("Zero-to-product ownership: ", True),
        (
            "Took the idea from concept through implementation and iteration as an independent builder, "
            "not only as a ticket-taker on a large platform.",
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
        " — React · TypeScript · Vite · FastAPI · Docker/Kubernetes  ·  github.com/suryat9988/casedraft"
    ),
    size=9.5,
)

for parts in [
    [
        ("Hands-on React / TypeScript: ", True),
        (
            "Shipped a production-shaped SPA with React, TypeScript, and Vite — typed API boundary, "
            "performant client structure, and clear component model for complex workflows.",
            False,
        ),
    ],
    [
        ("Usable UI + end-to-end build: ", True),
        (
            "Intake → draft → edit / accept / reject with loading/error states; owned UI, API, and packaging "
            "(Compose/Kubernetes) from idea through a runnable product.",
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

p = doc.add_paragraph()
tight(p, before=0, after=0, line=1.05)
set_run(
    p.add_run("Coursework: Business Ethics, Business Strategy, Organizational Theory"),
    size=9,
    color=MUTED,
)

doc.save(OUT)
print("Wrote", OUT)
