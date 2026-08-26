# 02 — v0 tech stack (what each piece is *for*)

**Pause after reading.** This is the architecture meeting. We still do not write feature screens until you say the stack is fine.

v0 question: *Maya can generate, edit, accept, on her laptop and via `docker compose up`.* Everything else is a later container, not a later framework rewrite.

```
  Maya's browser
        |
        | HTTPS (dev: Vite proxy)
        v
  [web] React + TypeScript     <-- UI, a11y, loading/error, edit/accept
        |
        | REST JSON  /api/...
        v
  [api] FastAPI (Python)       <-- validation, versions, prompt, never the browser→model
        |
        | Provider interface
        v
  [llm] Stub (v0) → Ollama later   <-- generate prose only; numbers stay in JSON
        |
        v
  [data] SQLite file           <-- cases, drafts, accept/reject, edit snapshots
```

Compose wraps `web` + `api` (+ later `llm`). Kubernetes later runs **the same images**. That is why we pick boring, container-friendly tools.

---

## UI — React + TypeScript + Vite

| Tool | Job |
|---|---|
| **React 18** | The gap on your resume. Components for intake form, split pane (facts \| draft), accept/reject. |
| **TypeScript** | Same discipline as Angular: the `CaseFacts` type is the contract. The model does not invent fields that are not on the type. |
| **Vite** | Dev server + production bundle. Fast, standard for React SPAs. |
| **React Router** | Three routes only: `/` list+new, `/cases/:id` draft, `/cases/:id` includes decision. |
| **CSS modules or plain CSS** | No UI-kit rabbit hole in v0. Readable, keyboard-visible focus. |

**Why not Angular?** You already have that at work. This repo exists to make React interviewable.

**Why not Next.js?** We do not need SSR/SEO for an internal tool. Next would mix “React learning” with a framework EvenUp may or may not use. Vite SPA + FastAPI is a clean split (UI team vs API team) — closer to your MFE/host mental model.

**Why the browser never calls the LLM:** CORS, keys, prompt injection, no audit. The UI calls **our** API. That is the platform lesson.

### Accessibility (ARIA) — not Grafana

You said “accessibility like Grafana.” Those are **two different jobs**:

| Word | Meaning here |
|---|---|
| **Accessibility** | Keyboard, labels, contrast, `aria-*` so Maya can use the form without a mouse / with a reader. You already did ARIA at CVS. Cheap to do in React from day one. |
| **Observability** | Grafana, metrics, traces — *is the generate call slow, did accepts drop?* Comes after Compose. |

v0 a11y bar: labeled inputs, focus on errors, buttons that are real `<button>`s, reject reason required and announced.

---

## Backend — FastAPI (Python)

| Tool | Job |
|---|---|
| **FastAPI** | HTTP API: create case, generate, save draft, accept, reject. Pydantic models = the JSON contract. |
| **Python 3.12** | Matches your master’s work; LLM ecosystem (later Ollama client) is native here. |
| **Uvicorn** | Process that serves FastAPI. |

**Why not Node?** You could. One language (TS everywhere) is nice. FastAPI wins because: LLM later is Python, Pydantic mirrors TypeScript types, and EvenUp-like AI teams are often Python-backed. The **resume story** is “I put a React frontend on an LLM service,” not “I wrote Express.”

**Why not Java/Spring?** That is CVS. This project should not look like a clone of work.

API sketch (names can move, jobs cannot):

- `POST /cases` — intake facts  
- `POST /cases/:id/generate` — calls LLM provider, stores model draft  
- `PUT /cases/:id/draft` — Maya’s edits  
- `POST /cases/:id/accept` \| `reject` — decision + snapshot  

---

## LLM — stub first, Ollama later

| Phase | What | Why |
|---|---|---|
| **v0 stub** | Python function: fill a template from JSON facts (no network) | UI + API + tests do not depend on a GPU or API key |
| **Next** | Ollama in Compose (`llama3.2` or similar) behind the **same** `generate(facts) -> text` interface | Swap provider, do not rewrite React |
| **Not v0** | OpenAI/Anthropic | Optional later if you want a cloud model; keys do not belong in the frontend |

The stub is allowed to be slightly dumb. It must **copy bills and dates from JSON**, not invent them. That encodes the product rule: **model writes prose, ledger stays in data.**

---

## Data — SQLite

| Tool | Job |
|---|---|
| **SQLite** | One file in a volume: cases, model_draft, user_draft, status, reject_reason, timestamps. |

**Why not Postgres in v0?** Zero ops. Compose mounts a volume. When K8s arrives, the *schema* can move to Postgres; the API should not care beyond a connection string.

No Redis, no vector DB, no Kafka in v0.

---

## Workflow locally (your CVS analog)

| Step at work | Here |
|---|---|
| Dev | `npm run dev` + `uvicorn --reload` (or Compose override) |
| Unit tests | Vitest (React) + pytest (API) |
| E2E | Playwright against the loop (you already know POM) |
| Promote | `docker compose up --build` = “it runs the same in a box” |

GitHub Actions (step 7): lint, unit, Playwright, build images. Not in this pause.

---

## Cloud / containers

| When | Tool | Job |
|---|---|---|
| **v0** | **Docker Compose** | One command: web + api + sqlite volume. This is “dev / QA-like” parity. |
| **Later** | **kind** (K8s on your machine) | Same images: Deployments + Service. The EvenUp “plus.” |
| **Later** | **Public host** (Fly.io / Railway / a small VPS) | Recruiter can click. Not AWS-from-scratch unless you want that resume line. |

**Why not Kubernetes now?** You asked for Compose first. K8s does not change Maya’s screens. It changes how the **same** containers are scheduled.

**Why not AWS/GCP as the learning goal?** You already list AWS. The gap is K8s + LLM-on-a-frontend, not “another S3 bucket.”

---

## Observability (Grafana *later*)

| v0 | Later |
|---|---|
| API logs: `case_id`, duration_ms, stub vs real | Prometheus metrics: generate latency, token count (0 on stub), accept rate, **edit rate** |
| | Grafana dashboard — same muscle as CVS: a graph that makes you change the product |
| | OpenTelemetry trace: click → API → provider |

v0 does **not** install Grafana. Shipping a dashboard before the loop works is theater.

---

## Repo layout (so Compose/K8s stay obvious)

```
casedraft/
  apps/web/          React (Vite)
  apps/api/          FastAPI
  docs/              this series
  compose.yaml       v0 runtime
  k8s/               empty until step 8
```

Two apps, two Dockerfiles, one compose file. That maps 1:1 to two Deployments later.

---

## What we are *not* adding in v0

Angular, Next.js, Redux, NgRx, Kubernetes, Grafana, Ollama, OpenAI, Postgres, auth/OIDC, RAG, GPU.

---

## Decision log

| Choice | Reason |
|---|---|
| React + Vite | Close the React gap; simple SPA |
| FastAPI | LLM-shaped API, typed contract |
| Stub LLM | Unblock UI; same interface as Ollama |
| SQLite | Persistence without a database product |
| Compose | Your chosen first deploy target |
| Playwright + pytest + Vitest | Test the loop, not the framework |

When this feels right, **next pause is a vertical slice in React with fake in-memory data** (no Docker yet): Maya can click through the three screens on fixtures. API and stub come right after so we do not paint a UI we cannot plug in.
