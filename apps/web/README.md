# CaseDraft Web

React + TypeScript + Vite client for the CaseDraft demo.

## Features

- Case list with **Load more** pagination (`/api/cases?page=&limit=`)
- Structured intake form and fixture prefills
- Split-pane case review: intake (source of truth) + editable draft
- Generate / Accept / Reject workflow with loading and error states
- **Version history** panel on each case page
- Debounced draft save with error feedback
- Per-tab `X-ClientRefId` correlation header on API calls
- Optional `VITE_CASEDRAFT_API_KEY` when the API key gate is enabled
- **Practice drills** (no API required): dropdown overflow, async load-more pagination

## Run locally

```bash
cd apps/web
npm install
npm run dev
```

Open http://localhost:5173. Vite proxies `/api` to `http://127.0.0.1:8000`.

Start the API first (see [apps/api/README.md](../api/README.md)).

## Build

```bash
npm run build
```

Production image uses nginx (`Dockerfile`) and serves the SPA on port 80.

## Environment (build-time)

| Variable | Purpose |
|---|---|
| `VITE_CASEDRAFT_API_KEY` | Sent as `X-CaseDraft-Key` when API key gate is on |

## Key files

| File | Role |
|---|---|
| `src/HomePage.tsx` | Case list + intake |
| `src/CasePage.tsx` | Draft review + history |
| `src/store.tsx` | Client state, pagination, debounced save |
| `src/api.ts` | Typed fetch wrapper + correlation headers |
| `src/practice/` | Ramp-style frontend drills |

## Tests

No frontend unit tests yet. CI runs `npm run build` as a type-check/compile gate.
