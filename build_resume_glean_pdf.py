from html import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import (
    HRFlowable,
    Paragraph,
    SimpleDocTemplate,
    Spacer,
)

OUT = r"C:\Users\thate\Downloads\Surya_Thatee_Resume_Glean.pdf"
NAVY = colors.HexColor("#1F2933")
BODY = colors.HexColor("#222222")
MUTED = colors.HexColor("#444444")

styles = getSampleStyleSheet()
name_style = ParagraphStyle(
    "Name", parent=styles["Normal"], fontName="Helvetica-Bold",
    fontSize=18, leading=20, textColor=NAVY, alignment=TA_CENTER,
)
contact_style = ParagraphStyle(
    "Contact", parent=styles["Normal"], fontName="Helvetica",
    fontSize=8.5, leading=10, textColor=MUTED, alignment=TA_CENTER,
)
section_style = ParagraphStyle(
    "Section", parent=styles["Normal"], fontName="Helvetica-Bold",
    fontSize=10.5, leading=12, textColor=NAVY, spaceBefore=6, spaceAfter=3,
)
body_style = ParagraphStyle(
    "Body", parent=styles["Normal"], fontName="Helvetica",
    fontSize=8.6, leading=10.2, textColor=BODY, spaceAfter=2,
)
skill_style = ParagraphStyle(
    "Skill", parent=body_style, fontSize=8.5, leading=10,
)
role_style = ParagraphStyle(
    "Role", parent=body_style, fontName="Helvetica-Bold",
    fontSize=9.5, leading=11, spaceBefore=1, spaceAfter=2,
)
project_style = ParagraphStyle(
    "Project", parent=body_style, fontSize=8.6, leading=10.2,
    spaceBefore=2, spaceAfter=1,
)
bullet_style = ParagraphStyle(
    "Bullet", parent=body_style, leftIndent=11, firstLineIndent=-8,
    bulletIndent=0, fontSize=8.6, leading=10.2, spaceAfter=1.5,
)


def text(value):
    return escape(value)


def rich(parts):
    return "".join(
        f"<b>{text(value)}</b>" if bold else text(value)
        for value, bold in parts
    )


def section(title):
    return [
        Paragraph(text(title.upper()), section_style),
        HRFlowable(width="100%", thickness=0.7, color=NAVY, spaceBefore=0, spaceAfter=3),
    ]


def bullet(parts):
    return Paragraph("• " + rich(parts), bullet_style)


story = [
    Paragraph("SURYA THATEE", name_style),
    Spacer(1, 1),
    Paragraph(
        "Louisville, KY  |  +1 312-342-0734  |  thateesurya@gmail.com  |  "
        "linkedin.com/in/surya-thatee-66b201a2  |  github.com/suryat9988",
        contact_style,
    ),
]

story += section("Summary")
story.append(
    Paragraph(
        rich([
            ("Frontend-focused engineer with 7 years building ", False),
            ("fast, maintainable web products", True),
            (" and platform infrastructure. Deep ", False),
            ("TypeScript / Angular", True),
            (" production experience plus hands-on ", False),
            ("React / TypeScript", True),
            (" delivery; partners with product, design, and backend teams to own features from ", False),
            ("idea through launch", True),
            (" with a focus on accessible UX, performance, testing, and reliable iteration.", False),
        ]),
        body_style,
    )
)

story += section("Skills")
for label, value in [
    ("Frontend:  ", "React, TypeScript, JavaScript, Vite, Angular 16–20, NgRx, RxJS, HTML5/CSS, responsive and accessible UX"),
    ("UI infrastructure:  ", "Component architecture, state management, Webpack Module Federation, lazy loading, code splitting, API integration"),
    ("Quality / performance:  ", "Playwright, Spectator, ESLint, Prettier, TypeScript CI gates, browser performance diagnosis, OpenTelemetry, Grafana"),
    ("Backend / delivery:  ", "Java (Spring Boot), Python, FastAPI, Node.js, REST, SQL, MongoDB, SQLite, GitHub Actions, Docker, Kubernetes, OIDC/OAuth2"),
    ("Product / collaboration:  ", "Feature ownership, design partnership, technical documentation, cross-team enablement, troubleshooting, iterative delivery"),
]:
    story.append(Paragraph(f"<b>{text(label)}</b>{text(value)}", skill_style))

story += section("Experience")
story.append(
    Paragraph(
        "<b>Frontend Engineer</b>  ·  CVS Health — Enterprise Cloud &amp; Platform Products (Consultant)",
        role_style,
    )
)
for parts in [
    [
        ("Frontend platform systems: ", True),
        ("Architected Angular (v16–v20) Webpack Module Federation with 11+ independently deployable remotes on two enterprise host applications, enabling team-level releases without redeploying shells.", False),
    ],
    [
        ("Cross-functional product delivery: ", True),
        ("Partnered with business, UX, and consuming engineering teams to turn requirements into secure, responsive UI flows and integration standards across a complex enterprise platform.", False),
    ],
    [
        ("Frontend infrastructure: ", True),
        ("Designed Module Federation contracts, shared-dependency singletons, config-driven remote URLs, and dynamic-import routes so teams could experiment and release independently across environments.", False),
    ],
    [
        ("Performance: ", True),
        ("Halved initial shell load times by decoupling MFE bundle execution, lazy-loading routes, and eliminating redundant library loading across remotes.", False),
    ],
    [
        ("Engineering quality: ", True),
        ("Eliminated broken post-merge builds across 11 MFE repositories with unified GitHub Actions workflows and strict compilation, linting, and type-checking gates.", False),
    ],
    [
        ("Testing and production diagnosis: ", True),
        ("Introduced Playwright cross-app E2E flows and Spectator component suites; used OpenTelemetry, Grafana, session correlation, and HTTP spans to diagnose incidents and drive post-release fixes.", False),
    ],
    [
        ("Secure, environment-aware integration: ", True),
        ("Implemented OIDC/PKCE route protection and config-driven remote URLs so the same frontend platform could move safely across environments without rebuilds.", False),
    ],
    [
        ("Cross-application troubleshooting: ", True),
        ("Added per-tab x-clientrefid correlation and a server-side member snapshot cache to reduce duplicate API calls and give support a traceable path across frontend and backend services.", False),
    ],
]:
    story.append(bullet(parts))

story += section("Selected Projects")
story.append(
    Paragraph(
        "<b>CaseDraft</b> — React · TypeScript · Vite · FastAPI · Docker/Kubernetes  ·  "
        "github.com/suryat9988/casedraft",
        project_style,
    )
)
for parts in [
    [
        ("React product delivery: ", True),
        ("Built a polished, typed SPA for structured intake and document review, with reusable components, route-level flows, responsive browser UX, and clear loading, empty, and error states.", False),
    ],
    [
        ("Human-centered AI workflow: ", True),
        ("Designed intake → draft → edit / accept / reject interactions that keep a human in control while integrating an LLM behind a stable API contract.", False),
    ],
    [
        ("Frontend infrastructure: ", True),
        ("Implemented typed API boundaries, client state transitions, practice scenarios for async pagination and dropdown behavior, plus Docker Compose and Kubernetes packaging for repeatable delivery.", False),
    ],
    [
        ("Reliable AI integration: ", True),
        ("Connected the React workflow to FastAPI and SQLite through a stable contract, allowing the LLM implementation to switch between a deterministic stub and local Ollama without changing the UI.", False),
    ],
]:
    story.append(bullet(parts))

story.append(
    Paragraph(
        "<b>PulseBoard</b> — Angular · TypeScript · Python  ·  Analytics dashboard for turning user behavior into prioritized product and UI improvements.",
        project_style,
    )
)
for parts in [
    [
        ("Information-rich UI: ", True),
        ("Visualized funnels, drop-offs, and usage patterns so teams could move from raw activity to focused product decisions without losing the user story.", False),
    ],
    [
        ("Performance-minded delivery: ", True),
        ("Applied lazy routes, efficient state updates, and API aggregation patterns to keep dashboard interactions responsive as datasets grow.", False),
    ],
]:
    story.append(bullet(parts))

story.append(
    Paragraph(
        "<b>De-Pois</b> (M.S., Python) — ML system for data-poisoning detection. "
        "github.com/suryat9988/De-Pois",
        project_style,
    )
)

story += section("Education")
story.append(
    Paragraph(
        "<b>M.S. Data Science</b> — Illinois Institute of Technology  ·  ML, TensorFlow, Hadoop; AWS (S3, DynamoDB, Neptune); SQL/MongoDB",
        body_style,
    )
)
story.append(
    Paragraph("<b>Professional MBA</b> — Campbellsville University", body_style)
)
story.append(
    Paragraph(
        "Coursework: Business Ethics, Business Strategy, Organizational Theory",
        ParagraphStyle("Muted", parent=body_style, fontSize=8.2, textColor=MUTED),
    )
)

doc = SimpleDocTemplate(
    OUT,
    pagesize=letter,
    rightMargin=0.48 * inch,
    leftMargin=0.48 * inch,
    topMargin=0.38 * inch,
    bottomMargin=0.34 * inch,
)
doc.build(story)
print("Wrote", OUT)
