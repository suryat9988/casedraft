from __future__ import annotations

from app.schemas import CaseFacts


def bills_usd(amount: float) -> str:
    return f"${amount:,.0f}"


def stub_generate(facts: CaseFacts) -> str:
    """Deterministic draft. Copies dates and bills from intake — does not invent them."""
    return "\n".join(
        [
            "CONFIDENTIAL DRAFT — not legal advice. A human must accept before this is used.",
            "",
            f"This matter arises from a {facts.incidentType.lower()} on {facts.incidentDate} in {facts.venue}.",
            "",
            facts.faultStory.strip(),
            "",
            f"Reported injuries: {facts.injuries}.",
            f"Medical specials from intake (copied, not estimated): {bills_usd(facts.medicalBillsUsd)}.",
            "",
            "We respectfully demand compensation consistent with these facts and remaining investigation.",
        ]
    )


def ollama_prompt(facts: CaseFacts) -> str:
    return f"""You write a confidential personal-injury draft for staff review. Not legal advice.

Copy these values EXACTLY. Do not invent or round money or dates:
- incident date: {facts.incidentDate}
- venue: {facts.venue}
- incident type: {facts.incidentType}
- injuries: {facts.injuries}
- medical bills USD: {bills_usd(facts.medicalBillsUsd)}

Fault story from intake:
{facts.faultStory.strip()}

Return only the draft. Start with: CONFIDENTIAL DRAFT — not legal advice.
"""


def generate(facts: CaseFacts, provider: str, ollama_url: str, ollama_model: str) -> str:
    if provider == "ollama":
        return _ollama_generate(facts, ollama_url, ollama_model)
    return stub_generate(facts)


def _ollama_generate(facts: CaseFacts, ollama_url: str, ollama_model: str) -> str:
    import httpx

    url = ollama_url.rstrip("/") + "/api/generate"
    response = httpx.post(
        url,
        json={
            "model": ollama_model,
            "prompt": ollama_prompt(facts),
            "stream": False,
        },
        timeout=120.0,
    )
    response.raise_for_status()
    text = (response.json().get("response") or "").strip()
    if not text:
        raise RuntimeError("Ollama returned an empty draft")
    return text
