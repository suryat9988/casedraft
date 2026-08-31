# CaseDraft API

FastAPI service for the CaseDraft human-in-the-loop drafting demo.

## Architecture

```
Client (React) ──HTTP──► FastAPI ──► SQLite
                              │
                              └──► LLM adapter (stub | Ollama)
```

## Routes

| Method | Path | Auth* | Description |
|---|---|---|---|
| GET | `/api/health` | — | Liveness + provider |
| GET | `/api/diagnostics` | — | Local demo diagnostics |
| GET | `/api/cases?page=&limit=` | — | Paginated case list |
| POST | `/api/cases` | key | Create case |
| GET | `/api/cases/{id}` | — | Get case |
| GET | `/api/cases/{id}/history` | — | Version snapshots |
| POST | `/api/cases/{id}/generate` | key | Generate draft |
| PUT | `/api/cases/{id}/draft` | key | Save user draft |
| POST | `/api/cases/{id}/accept` | key | Accept draft |
| POST | `/api/cases/{id}/reject` | key | Reject with reason |

\* When `CASEDRAFT_API_KEY` is set, mutating routes require header `X-CaseDraft-Key`. This is a local demo gate, not production IAM/OIDC.

## Environment variables

| Variable | Default | Purpose |
|---|---|---|
| `DATABASE_PATH` | `./data/casedraft.db` | SQLite file path |
| `LLM_PROVIDER` | `stub` | `stub` or `ollama` |
| `OLLAMA_URL` | `http://127.0.0.1:11434` | Ollama base URL |
| `OLLAMA_MODEL` | `llama3.2` | Model name |
| `CASEDRAFT_API_KEY` | _(unset)_ | Optional local API key for mutations |

## Correlation / observability

- Middleware reads or generates `X-Request-Id` and passes through `X-ClientRefId`.
- Structured request logs go to stdout (`method`, `path`, `status`, `ms`, IDs).
- `/api/diagnostics` exposes case count and request count for local inspection.
- No Grafana/OpenTelemetry integration in this demo.

## Version history

Every create, generate, save, accept, and reject writes a row to `case_versions` with action name, status, draft text, and timestamp. History is read-only via the API.

## Run locally

```bash
cd apps/api
python -m pip install -r requirements.txt
python -m uvicorn app.main:app --reload --port 8000
```

## Tests

```bash
cd apps/api
pytest
```

Covers health, pagination, generation, history, accept lock, and optional API-key gate.

## Docker

Built from `apps/api/Dockerfile`. Used by root `compose.yaml` with a persistent volume at `/data`.
