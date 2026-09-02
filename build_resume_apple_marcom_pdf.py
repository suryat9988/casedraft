from html import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import HRFlowable, Paragraph, SimpleDocTemplate, Spacer

OUT = "Surya_Thatee_Resume_Apple_Marcom.pdf"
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
skill_style = ParagraphStyle("Skill", parent=body_style, fontSize=8.5, leading=10)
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
            ("Software engineer with 7 years building ", False),
            ("TypeScript/JavaScript web applications and internal platform systems", True),
            (", integrating ", False),
            ("React and Angular", True),
            (" frontends with ", False),
            ("Node.js, Java, and Python REST services", True),
            (". Experienced in ", False),
            ("component architecture, shared UI tooling, LLM-assisted workflows, performance optimization, CI/CD, and Docker/Kubernetes delivery", True),
            (". M.S. in Data Science.", False),
        ]),
        body_style,
    )
)

story += section("Skills")
for label, value in [
    ("Languages:  ", "TypeScript, JavaScript, Python, Java, SQL"),
    ("Frontend:  ", "React, Angular 16–20, RxJS, NgRx, HTML/CSS, responsive design, Webpack Module Federation, component-based architecture"),
    ("Backend / Services:  ", "Node.js, FastAPI, Spring Boot, REST APIs, typed API contracts"),
    ("Platform / Delivery:  ", "Docker, Docker Compose, Kubernetes, GitHub Actions, CI/CD, multi-environment deployment"),
    ("AI / Workflows:  ", "LLM integration, human-in-the-loop review flows"),
    ("Quality / Performance:  ", "Playwright, Spectator, OpenTelemetry, Grafana, production debugging"),
    ("Security:  ", "OAuth2, OIDC, OIDC/PKCE, IAM concepts"),
    ("Data:  ", "SQL, MongoDB, SQLite, relational databases"),
]:
    story.append(Paragraph(f"<b>{text(label)}</b>{text(value)}", skill_style))

story += section("Experience")
story.append(
    Paragraph(
        "<b>Software Engineer (Frontend / Platform)</b>  ·  CVS Health — Enterprise Cloud &amp; Platform Products (Consultant)",
        role_style,
    )
)
for parts in [
    [
        ("Internal platform architecture: ", True),
        ("Engineered a Webpack Module Federation platform with 11+ independently deployable TypeScript application components across two host shells, enabling partner teams to release features without redeploying shared hosts — shared tooling and component boundaries that accelerate delivery for consuming teams.", False),
    ],
    [
        ("Full-stack integration: ", True),
        ("Built TypeScript/Angular (v16–v20) applications integrated with Node.js, Java Spring Boot, and Python REST services, using typed API contracts, OIDC/PKCE authentication, and environment-aware configuration across dev through production.", False),
    ],
    [
        ("Performance optimization: ", True),
        ("Halved initial shell load time by profiling dependency loading, implementing dynamic-import routes, and establishing shared dependency singletons to reduce redundant runtime work in customer-facing web experiences.", False),
    ],
    [
        ("Release reliability: ", True),
        ("Standardized GitHub Actions CI/CD across 11 repositories with blocking compilation, linting, and TypeScript checks, eliminating broken post-merge builds and improving safe promotion across environments.", False),
    ],
    [
        ("Production debugging: ", True),
        ("Instrumented applications with OpenTelemetry (W3C trace context, HTTP spans) and used Grafana to diagnose incidents; implemented request correlation and server-side caching to reduce duplicate API calls and improve cross-service traceability.", False),
    ],
    [
        ("Quality and regression prevention: ", True),
        ("Introduced Playwright cross-application E2E and Spectator component suites at the pull-request level to protect independent release cycles across the platform.", False),
    ],
]:
    story.append(bullet(parts))

story += section("Selected Projects")
story.append(
    Paragraph(
        "<b>CaseDraft</b> — React · TypeScript · Python FastAPI · SQLite · Docker/Kubernetes  ·  "
        "github.com/suryat9988/casedraft",
        project_style,
    )
)
story.append(
    bullet([
        ("Full-stack LLM workflow: ", True),
        ("React component UI, typed REST API, structured intake → AI-assisted draft generation → human edit/accept/reject workflow, version history, request correlation, and Docker/Kubernetes packaging.", False),
    ])
)
story.append(
    Paragraph(
        "<b>PulseBoard</b> — Angular · TypeScript · Python  ·  Analytics dashboard turning usage and performance signals into prioritized UI and system improvements.",
        project_style,
    )
)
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
story.append(Paragraph("<b>Professional MBA</b> — Campbellsville University", body_style))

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
