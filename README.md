# CaseDraft

Personal-injury **draft review** demo: structured facts in, LLM (or stub) writes a draft, a human edits then **Accept** or **Reject**. Not legal advice. Not affiliated with EvenUp.

```
Browser (React) → FastAPI → stub LLM or Ollama
                      ↓
                   SQLite (+ version snapshots)
```

**Repo:** https://github.com/suryat9988/casedraft

## What is implemented

| Area | Evidence in this repo |
|---|---|
| React + TypeScript + Vite SPA | `apps/web/` |
| Structured intake → generate → edit → accept/reject | `HomePage.tsx`, `CasePage.tsx` |
| FastAPI + typed Pydantic models | `apps/api/app/` |
| SQLite persistence | `apps/api/app/db.py` |
| **Version history** (snapshots on create/generate/save/accept/reject) | `case_versions` table, `/api/cases/{id}/history` |
| **Paginated case list** | `GET /api/cases?page=&limit=` + Load more in UI |
| LLM adapter (deterministic stub or local Ollama) | `apps/api/app/llm.py` |
| Request correlation (`X-ClientRefId`, `X-Request-Id`) + structured logs | `apps/api/app/middleware.py` |
| Local diagnostics endpoint | `GET /api/diagnostics` |
| Optional local API-key gate (not production IAM) | `CASEDRAFT_API_KEY` env var |
| Docker Compose + kind Kubernetes manifests | `compose.yaml`, `k8s/app.yaml` |
| GitHub Actions CI (pytest + web build) | `.github/workflows/ci.yml` |
| Frontend practice drills (dropdown, async pagination) | `apps/web/src/practice/` |

## What is **not** claimed here

- Production OIDC/PKCE or enterprise IAM (those are employment-context skills)
- Grafana/OpenTelemetry dashboards (stdout logging + `/api/diagnostics` only)
- Version history UI for every field diff — history stores action snapshots, not full diffs
- Public hosting, OCR, multi-user auth, or petabyte-scale data pipelines

## Run locally (two terminals)

**API:**

```bash
cd apps/api
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload --port 8000
```

**UI:**

```bash
cd apps/web
npm install
npm run dev
```

Open http://localhost:5173 — Vite proxies `/api` to port 8000.

## Docker Compose

```bash
docker compose up --build
```

Open http://localhost:8080

Optional real model:

```bash
docker compose -f compose.yaml -f compose.llm.yaml up --build
docker compose exec ollama ollama pull llama3.2
```

## Optional local API key

Mutating routes can require a demo key when `CASEDRAFT_API_KEY` is set on the API and `VITE_CASEDRAFT_API_KEY` on the web build. Read routes stay open. This is a **local development boundary**, not production identity management.

## Tests / CI

```bash
cd apps/api && pytest
cd apps/web && npm run build
```

GitHub Actions runs both on push (`.github/workflows/ci.yml`).

## Kubernetes (kind, local only)

```bash
kind create cluster --name casedraft
docker build -t casedraft-api:local ./apps/api
docker build -t casedraft-web:local ./apps/web
kind load docker-image casedraft-api:local --name casedraft
kind load docker-image casedraft-web:local --name casedraft
kubectl apply -f k8s/app.yaml
kubectl port-forward svc/web 8080:80
```

Manifest uses one replica and ephemeral `emptyDir` for SQLite — suitable for local demos, not production durability.

## Resume-safe one-liner

**CaseDraft (React, TypeScript, FastAPI, Docker):** Human-in-the-loop draft reviewer with structured intake, LLM behind a typed API (stub or Ollama), SQLite persistence with version snapshots, paginated case list, request correlation, Docker Compose, and kind Kubernetes manifests. github.com/suryat9988/casedraft

## Related projects (separate repos)

- **De-Pois** — Python ML project for data-poisoning detection: github.com/suryat9988/De-Pois
- **PulseBoard** — analytics dashboard concept (not in this repo)

## Docs

- [Who / why](docs/00-what-and-why.md)
- [Plan](docs/01-product-plan.md)
- [Stack](docs/02-tech-stack.md)
- [Future scope](docs/03-future-scope.md)
- [React slice](docs/04-react-slice.md)
- [Runbook](docs/05-runbook.md)
- [API README](apps/api/README.md)
- [Web README](apps/web/README.md)
