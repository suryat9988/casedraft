# 04 — React slice

The UI calls **FastAPI** (`/api/...`). Vite proxies to `:8000` in dev.

Drafts are generated in `apps/api/app/llm.py` so the browser never owns the model.

## Journey

1. List / create case (structured facts) — paginated list with Load more
2. Split pane: intake is source of truth, draft is editable
3. Generate → edit → Accept or Reject (reason required)
4. Version history shows action snapshots (create, generate, save, accept, reject)

## Client architecture

| File | Job |
|---|---|
| `types.ts` | Shared TypeScript types matching Pydantic models |
| `fixtures.ts` | Demo intake prefills |
| `api.ts` | Fetch wrapper, correlation headers, optional API key |
| `store.tsx` | Context over API: pagination, debounced save, errors |
| `HomePage.tsx` | Intake + paginated case list |
| `CasePage.tsx` | Gate + history panel |
| `practice/` | Frontend drills (dropdown, async pagination) |

## How to run

```bash
# terminal 1
cd apps/api && python -m uvicorn app.main:app --reload --port 8000

# terminal 2
cd apps/web && npm run dev
```

## Implemented beyond the original slice

- FastAPI + SQLite + Docker Compose + kind Kubernetes manifests
- Version snapshots in SQLite
- Paginated `/api/cases`
- Request correlation + `/api/diagnostics`
- Optional local API-key gate
- GitHub Actions CI (pytest + web build)

## Still out of scope

- Production OIDC/IAM, Grafana dashboards, OCR, multi-user hosting
- Full field-level diff history
