# CaseDraft

Personal-injury **draft review** app: structured facts in, LLM (or stub) writes a draft, a human edits then **Accept** or **Reject**. Not legal advice. Not affiliated with EvenUp.

```
Browser (React) → FastAPI → stub LLM or Ollama
                      ↓
                   SQLite
```

## Run locally (two terminals)

API:

```bash
cd apps/api
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload --port 8000
```

UI:

```bash
cd apps/web
npm install
npm run dev
```

Open http://localhost:5173 — Vite proxies `/api` to port 8000.

## Docker Compose (same images you will put on Kubernetes)

```bash
docker compose up --build
```

Open http://localhost:8080

Optional real model:

```bash
docker compose -f compose.yaml -f compose.llm.yaml up --build
docker compose exec ollama ollama pull llama3.2
```

Then Generate uses Ollama. Same React, same API routes.

## Tests / CI

```bash
cd apps/api && pytest
cd apps/web && npm run build
```

GitHub Actions runs both on push (`.github/workflows/ci.yml`).

## Kubernetes (kind)

```bash
kind create cluster --name casedraft
docker build -t casedraft-api:local ./apps/api
docker build -t casedraft-web:local ./apps/web
kind load docker-image casedraft-api:local --name casedraft
kind load docker-image casedraft-web:local --name casedraft
kubectl apply -f k8s/app.yaml
kubectl port-forward svc/web 8080:80
```

Web pods talk to Service `api` the same way Compose DNS works.

## Hosting

Push the repo to GitHub. On [Render](https://render.com) or [Fly.io](https://fly.io), deploy **from the Compose file** or two Docker services (`apps/api`, `apps/web`). You need a persistent volume for SQLite (or switch `DATABASE_PATH` to Postgres later). A recruiter can then open a public URL.

## Resume line (add after the repo is public)

**CaseDraft (React, FastAPI, Docker):** Human-in-the-loop PI draft reviewer — structured intake, LLM behind an API (stub or Ollama), edit/accept/reject with SQLite history; Compose locally, Kubernetes manifests for kind.

Keep De-Pois as the master’s ML project. This is the frontend-platform project.

## Docs

- [Who / why](docs/00-what-and-why.md)
- [Plan](docs/01-product-plan.md)
- [Stack](docs/02-tech-stack.md)
- [Future scope](docs/03-future-scope.md)
- [React slice](docs/04-react-slice.md)
- [Runbook](docs/05-runbook.md)
