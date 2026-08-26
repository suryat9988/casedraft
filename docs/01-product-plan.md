# 01 — Product plan

**Pause here.** This is the document a PM + eng lead would agree before anyone opens VS Code for a “real” feature.

## Why we plan before code

At CVS you already live this: business + UX + consuming teams decide the contract, then you implement. Resume interviewers for EvenUp will ask the same thing: *who is the user, what is the smallest thing that ships, what is out of scope?*

If we skip this, we get a tutorial repo (todo list + ChatGPT wrapper). That does not close the React / LLM / Kubernetes gap on a senior resume.

## Problem

Personal-injury staff spend hours turning messy facts (crash, injuries, bills) into a first draft. Models can draft fast. Models also hallucinate dates, dollar amounts, and medical claims. Shipping raw model text to a client or opposing counsel is the failure mode.

**Job to be done:** get a usable draft *faster*, with a human still owning the last mile.

## User (one persona for MVP)

**Maya, paralegal at a small PI firm.** She has intake notes. She does not want a chatbot. She wants: paste facts → get a draft → fix the lies → mark it ready for the attorney.

We are not building a lawyer copilot with 40 screens. We are building Maya’s one loop.

## Product: CaseDraft

Three screens only:

1. **New case** — structured intake (incident date, venue, injuries, medical bills, fault story). Not a blank prompt box. Structured input is how you keep an LLM from inventing fields you never collected.
2. **Draft** — model output on the right, facts on the left. Edit the draft in place.
3. **Decision** — Accept (locks the draft, stores versions) or Reject (reason required, can regenerate).

That loop is the EvenUp-shaped skill: **frontend system that deploys an LLM service, with a human gate.**

## What “done” means for v0 (resume-worthy)

A stranger can:

1. Open the app in a browser.
2. Fill a fake case (we ship 2 demo fixtures: rear-end crash, slip-and-fall).
3. Click Generate and see a draft (real local model later; **stubbed LLM first** so UI is testable).
4. Edit two sentences, Accept, see a version history row.
5. Run `docker compose up` and get the same flow.

If we cannot demo that on a call, the Kubernetes cluster does not matter.

## Explicit non-goals (say no in interviews)

| Not in v0 | Why |
|---|---|
| Real medical records / OCR | That’s EvenUp’s core; we would be faking their product |
| Multi-tenant auth, law-firm orgs | Auth is a later slice; you already have OIDC at work |
| Fine-tuning / RAG over case law | Resume bait; not needed to learn React + serve an LLM |
| Kubernetes on day one | You chose Compose first — correct. K8s is a *hosting* concern, not a product concern |
| Mobile app | Desktop review workflow |

## Success metrics (even for a toy)

Companies measure these. We will log them even if the dashboard is just JSON:

- Time from “Generate” to “Accept”
- Reject rate and reject reasons
- Whether the user edited the draft before accept (if they never edit, the UI is a rubber stamp — bad)

## How this closes your gaps

| Gap | Where it shows up in *this* product |
|---|---|
| React | Intake form, split-pane editor, version list, loading/error states for a slow model |
| LLM | API owns prompts, timeouts, JSON-vs-prose, stub vs real provider — UI never talks to the model directly |
| Kubernetes (later) | Same API + web images Compose already built, moved to pods + a Service + Ingress |

## Delivery sequence (we stop after each step)

| Step | Artifact | Why this order |
|---|---|---|
| 1 | This plan | Shared target |
| 2 | Architecture (containers, APIs, data) | So Compose/K8s are not a surprise |
| 3 | React shell + fake data | Prove the UX loop with zero model |
| 4 | API + stub LLM | Contract between UI and “model” |
| 5 | Real LLM behind the same contract | Swap provider, not rewrite UI |
| 6 | Docker Compose | Dev/prod parity, your CVS promote-path analog |
| 7 | GitHub Actions | Test + image build |
| 8 | Kubernetes (kind) | The plus on the EvenUp JD |
| 9 | Public host | Something a recruiter can click |

## Resume line we are aiming at (do not add until step 6+)

> **CaseDraft (React, FastAPI, Docker):** Human-in-the-loop PI draft reviewer — structured intake, LLM generation behind an API, edit/accept/reject with version history; Compose now, Kubernetes next.

GitHub: will live under your account once we push.

## Decision log

- **Name:** casedraft (your pick).
- **Compose before Kubernetes:** your pick. Matches how most teams grow: ship on Compose/ECS, k8s when you need it.
- **Stub LLM before Ollama/OpenAI:** so React work is not blocked on a GPU or an API key.

When you are good with this plan, next pause is **architecture only** (boxes and request flow, still almost no feature code).
