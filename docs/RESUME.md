# CaseDraft — resume mapping

Use this when an interviewer opens the GitHub repo.

## Verifiable in github.com/suryat9988/casedraft

| Resume / cover letter claim | Where to look |
|---|---|
| React + TypeScript SPA | `apps/web/src/` |
| FastAPI + typed API boundary | `apps/api/app/main.py`, `schemas.py` |
| SQLite persistence | `apps/api/app/db.py` |
| Human-in-the-loop AI workflow | `CasePage.tsx`, accept/reject routes |
| LLM behind stable contract (stub/Ollama) | `apps/api/app/llm.py`, `compose.llm.yaml` |
| Docker Compose | `compose.yaml` |
| Kubernetes manifests (local kind) | `k8s/app.yaml` |
| Version history | `case_versions` table, `/api/cases/{id}/history`, CasePage history panel |
| Paginated data loading | `/api/cases?page=`, HomePage Load more |
| Request correlation | `middleware.py`, `api.ts` (`X-ClientRefId`) |
| Local diagnostics / structured logging | `/api/diagnostics`, stdout logs |
| Optional API-key gate (not production IAM) | `auth.py`, `CASEDRAFT_API_KEY` |
| CI (pytest + build) | `.github/workflows/ci.yml` |
| Async pagination UX drill | `practice/Scenario2LoadMore.tsx` |

## Employment context only (not in this repo)

- Angular Module Federation / 11+ MFE remotes
- OIDC/PKCE in production, enterprise IAM
- OpenTelemetry + Grafana in production
- x-clientrefid + member snapshot cache at CVS scale
- Playwright/Spectator cross-app E2E at enterprise scale
- GCP, Terraform, petabyte-scale ingestion, web crawlers

## Separate repos

- **De-Pois:** github.com/suryat9988/De-Pois — Python ML, dataset prep, evaluation
- **PulseBoard:** concept only; no public repo in this workspace

## Honest resume line

**CaseDraft (React, TypeScript, FastAPI, Docker):** Human-in-the-loop draft reviewer with structured intake, LLM behind a typed API, SQLite with version snapshots, paginated case list, request correlation, Docker Compose, and kind Kubernetes manifests.
