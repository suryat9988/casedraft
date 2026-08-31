from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Inches, Pt, RGBColor

OUT = r"C:\Users\thate\Downloads\Surya_Thatee_Resume_Glean.docx"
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
    ("Frontend-focused engineer with 7 years building ", False),
    ("fast, maintainable web products", True),
    (" and platform infrastructure. Deep ", False),
    ("TypeScript / Angular", True),
    (" production experience plus hands-on ", False),
    ("React / TypeScript", True),
    (" delivery; partners with product, design, and backend teams to own features from ", False),
    ("idea through launch", True),
    (" with a focus on accessible UX, performance, testing, and reliable iteration.", False),
]:
    set_run(p.add_run(text), size=9.5, bold=bold)

heading(doc, "Skills")
skill_line(
    doc,
    "Frontend:  ",
    "React, TypeScript, JavaScript, Vite, Angular 16–20, NgRx, RxJS, HTML5/CSS, responsive and accessible UX",
)
skill_line(
    doc,
    "UI infrastructure:  ",
    "Component architecture, state management, Webpack Module Federation, lazy loading, code splitting, API integration",
)
skill_line(
    doc,
    "Quality / performance:  ",
    "Playwright, Spectator, ESLint, Prettier, TypeScript CI gates, browser performance diagnosis, OpenTelemetry, Grafana",
)
skill_line(
    doc,
    "Backend / delivery:  ",
    "Java (Spring Boot), Python, FastAPI, Node.js, REST, SQL, MongoDB, SQLite, GitHub Actions, Docker, Kubernetes, OIDC/OAuth2",
)
skill_line(
    doc,
    "Product / collaboration:  ",
    "Feature ownership, design partnership, technical documentation, cross-team enablement, troubleshooting, iterative delivery",
)

heading(doc, "Experience")
p = doc.add_paragraph()
tight(p, before=1, after=3, line=1.0)
set_run(p.add_run("Frontend Engineer"), size=10.5, bold=True)
set_run(
    p.add_run("  ·  CVS Health — Enterprise Cloud & Platform Products (Consultant)"),
    size=9.5,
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
        ("Cross-functional product delivery: ", True),
        (
            "Partnered with business, UX, and consuming engineering teams to turn requirements into secure, "
            "responsive UI flows and integration standards across a complex enterprise platform.",
            False,
        ),
    ],
    [
        ("Frontend infrastructure: ", True),
        (
            "Designed Module Federation contracts, shared-dependency singletons, config-driven remote URLs, "
            "and dynamic-import routes so teams could experiment and release independently across environments.",
            False,
        ),
    ],
    [
        ("Performance: ", True),
        (
            "Halved initial shell load times by decoupling MFE bundle execution, lazy-loading routes, and eliminating "
            "redundant library loading across remotes.",
            False,
        ),
    ],
    [
        ("Engineering quality: ", True),
        (
            "Eliminated broken post-merge builds across 11 MFE repositories with unified GitHub Actions workflows "
            "and strict compilation, linting, and type-checking gates.",
            False,
        ),
    ],
    [
        ("Testing and production diagnosis: ", True),
        (
            "Introduced Playwright cross-app E2E flows and Spectator component suites; used OpenTelemetry, Grafana, "
            "session correlation, and HTTP spans to diagnose incidents and drive post-release fixes.",
            False,
        ),
    ],
    [
        ("Secure, environment-aware integration: ", True),
        (
            "Implemented OIDC/PKCE route protection and config-driven remote URLs so the same frontend platform "
            "could move safely across environments without rebuilds.",
            False,
        ),
    ],
    [
        ("Cross-application troubleshooting: ", True),
        (
            "Added per-tab x-clientrefid correlation and a server-side member snapshot cache to reduce duplicate "
            "API calls and give support a traceable path across frontend and backend services.",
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
        " — React · TypeScript · Vite · FastAPI · Docker/Kubernetes  ·  github.com/suryat9988/casedraft"
    ),
    size=9.5,
)
for parts in [
    [
        ("React product delivery: ", True),
        (
            "Built a polished, typed SPA for structured intake and document review, with reusable components, "
            "route-level flows, responsive browser UX, and clear loading, empty, and error states.",
            False,
        ),
    ],
    [
        ("Human-centered AI workflow: ", True),
        (
            "Designed intake → draft → edit / accept / reject interactions that keep a human in control while "
            "integrating an LLM behind a stable API contract.",
            False,
        ),
    ],
    [
        ("Frontend infrastructure: ", True),
        (
            "Implemented typed API boundaries, client state transitions, practice scenarios for async pagination "
            "and dropdown behavior, plus Docker Compose and Kubernetes packaging for repeatable delivery.",
            False,
        ),
    ],
    [
        ("Reliable AI integration: ", True),
        (
            "Connected the React workflow to FastAPI and SQLite through a stable contract, allowing the LLM "
            "implementation to switch between a deterministic stub and local Ollama without changing the UI.",
            False,
        ),
    ],
]:
    bullet_parts(doc, parts)

p = doc.add_paragraph()
tight(p, before=4, after=1, line=1.08)
set_run(p.add_run("PulseBoard"), size=9.5, bold=True)
set_run(
    p.add_run(
        " — Angular · TypeScript · Python  ·  Analytics dashboard for turning user behavior into prioritized "
        "product and UI improvements."
    ),
    size=9.5,
)
for parts in [
    [
        ("Information-rich UI: ", True),
        (
            "Visualized funnels, drop-offs, and usage patterns so teams could move from raw activity to focused "
            "product decisions without losing the user story.",
            False,
        ),
    ],
    [
        ("Performance-minded delivery: ", True),
        (
            "Applied lazy routes, efficient state updates, and API aggregation patterns to keep dashboard interactions "
            "responsive as datasets grow.",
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
