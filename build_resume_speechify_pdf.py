from html import escape

from reportlab.lib import colors
from reportlab.lib.enums import TA_CENTER
from reportlab.lib.pagesizes import letter
from reportlab.lib.styles import ParagraphStyle, getSampleStyleSheet
from reportlab.lib.units import inch
from reportlab.platypus import HRFlowable, Paragraph, SimpleDocTemplate, Spacer

OUT = r"C:\Users\thate\Downloads\Surya_Thatee_Resume_Speechify.pdf"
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
            ("production platforms, APIs, and distributed applications", True),
            (", with hands-on ", False),
            ("Python, TypeScript, Docker, cloud, data, and machine-learning experience", True),
            (". M.S. in Data Science with a growing focus on data infrastructure and AI systems. "
             "Experienced in production reliability, observability, automation, API integration, and solving unfamiliar technical problems across distributed systems.", False),
        ]),
        body_style,
    )
)

story += section("Skills")
for label, value in [
    ("Languages:  ", "Python, TypeScript/JavaScript, Java, SQL, Bash/Linux familiarity"),
    ("Data & AI:  ", "Data preparation and processing, SQL, MongoDB, SQLite, Hadoop exposure, TensorFlow, ML experimentation, dataset preparation/evaluation, LLM integration"),
    ("Infrastructure & cloud:  ", "Docker, Docker Compose, Kubernetes manifests, GitHub Actions, CI/CD, AWS S3, DynamoDB, Neptune"),
    ("Backend / platform:  ", "FastAPI, Spring Boot, Node.js, REST APIs, API contracts, caching, distributed application integration"),
    ("Observability:  ", "OpenTelemetry, Grafana, HTTP tracing, production diagnostics"),
    ("Security / frontend:  ", "IAM concepts, OIDC/OAuth2, OIDC/PKCE, React, Angular, Playwright, Spectator"),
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
        ("Distributed platform architecture: ", True),
        ("Built and supported an enterprise platform spanning 11+ independently deployable applications and two host shells, integrating TypeScript applications with Java Spring Boot and Python/Node REST services.", False),
    ],
    [
        ("Reliable delivery: ", True),
        ("Eliminated broken post-merge builds across 11 repositories with shared GitHub Actions workflows and blocking compilation, linting, and type-checking gates before promotion.", False),
    ],
    [
        ("Performance and reliability: ", True),
        ("Halved initial shell load time through dynamic imports, lazy-loaded routes, and shared dependency singletons, reducing redundant work across distributed applications.", False),
    ],
    [
        ("Identity and access: ", True),
        ("Implemented OIDC/PKCE route protection and environment-aware configuration, applying IAM concepts to secure access across distributed application boundaries.", False),
    ],
    [
        ("Data access and caching: ", True),
        ("Added per-tab x-clientrefid correlation and a server-side member snapshot cache to reduce duplicate API calls and make cross-service troubleshooting traceable.", False),
    ],
    [
        ("Operations and quality: ", True),
        ("Introduced Playwright cross-app E2E flows and Spectator suites; used OpenTelemetry, Grafana, and HTTP spans to diagnose production issues and guide fixes.", False),
    ],
]:
    story.append(bullet(parts))

story += section("Selected Projects")
story.append(
    Paragraph(
        "<b>De-Pois</b> — Python · Machine Learning  ·  ML system for data-poisoning detection. "
        "github.com/suryat9988/De-Pois",
        project_style,
    )
)
for parts in [
    [
        ("ML experimentation: ", True),
        ("Built a research-oriented system around data-poisoning detection, including CGAN and mimic-model experimentation, dataset preparation, and evaluation workflows.", False),
    ],
    [
        ("Data-quality mindset: ", True),
        ("Worked directly with the relationship between dataset quality, model behavior, and evaluation results—relevant to building trustworthy training-data workflows.", False),
    ],
]:
    story.append(bullet(parts))

story.append(
    Paragraph(
        "<b>CaseDraft</b> — React · TypeScript · Python FastAPI · SQLite · Docker/Kubernetes  ·  "
        "github.com/suryat9988/casedraft",
        project_style,
    )
)
for parts in [
    [
        ("AI application architecture: ", True),
        ("Built a human-in-the-loop drafting application with a React client, typed API boundary, FastAPI service, SQLite persistence, and an LLM adapter supporting a deterministic stub or local Ollama.", False),
    ],
    [
        ("Repeatable infrastructure: ", True),
        ("Packaged the application with Docker Compose and Kubernetes manifests, with explicit loading, error, pagination, and acceptance states in the client workflow.", False),
    ],
]:
    story.append(bullet(parts))

story.append(
    Paragraph(
        "<b>PulseBoard</b> — Angular · TypeScript · Python  ·  Analytics dashboard that turns user-behavior datasets into prioritized product and UI improvements.",
        project_style,
    )
)
for parts in [
    [
        ("Data-backed product surface: ", True),
        ("Designed dashboard flows for funnels, drop-offs, and usage patterns, helping teams turn event data into focused product decisions.", False),
    ],
    [
        ("Scalable interaction: ", True),
        ("Applied API aggregation, efficient state updates, and lazy routes to keep data-heavy dashboard interactions responsive as datasets grow.", False),
    ],
]:
    story.append(bullet(parts))

story += section("Education")
story.append(
    Paragraph(
        "<b>M.S. Data Science</b> — Illinois Institute of Technology  ·  ML, TensorFlow, Hadoop; AWS (S3, DynamoDB, Neptune); SQL/MongoDB",
        body_style,
    )
)
story.append(Paragraph("<b>Professional MBA</b> — Campbellsville University", body_style))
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
