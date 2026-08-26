# 04 — React slice (why this code exists)

You can click Maya’s loop. The UI now calls **FastAPI** (`/api/...`). Vite proxies to `:8000` in dev.

The in-memory TypeScript stub was a teaching step. Drafts are generated in `apps/api/app/llm.py` so the browser never owns the model.

## Why UI first

At work you would not wait for a backend contract to be perfect before checking that the journey makes sense. Here the journey is:

1. List / create case (structured facts)
2. Split pane: intake is source of truth, draft is editable
3. Generate → edit → Accept or Reject (reason required)

If this feels wrong as a *product*, we change screens now. Changing them after FastAPI + Compose is more expensive.

## Why the “LLM” is a TypeScript function

`generateDraft.ts` copies date and bills from JSON into a template. It is a **stub**.

- The UI still has to handle **loading** (fake 700ms) and a disabled form.
- We prove the rule: **numbers come from intake**, not from “the model.”
- Next step, the same button will `POST /cases/:id/generate`. React should not care who wrote the paragraph.

Putting Ollama in this step would mix “learning React” with “debugging a model.”

## Why in-memory Context, not Redux

There are a few dozen fields and one user. Context + `useState` is enough. Redux would be resume padding. When the API exists, Context becomes a thin client over `fetch`.

Reload clears cases. That is a feature of this slice, not a bug. SQLite comes with the API.

## Why these files

| File | Job |
|---|---|
| `types.ts` | The contract. Same shape will exist in Pydantic later. |
| `fixtures.ts` | Demo cases so you do not type a PI fact pattern every run |
| `generateDraft.ts` | Stub provider (moves to Python) |
| `store.tsx` | In-memory “backend” |
| `HomePage.tsx` | Intake |
| `CasePage.tsx` | Gate: generate / edit / accept / reject |
| `index.css` | Focus rings, real labels — a11y from day one |

## How to run

```bash
cd apps/web
npm run dev
```

Click **rear-end** or **slip and fall**, create, generate, change one sentence, accept. If you accept without editing, notice there is no “good job” — the hint only appears when the draft differs from the model.

## What we did *not* do yet

FastAPI, SQLite, Docker, Grafana, Kubernetes, a real LLM.

When this click-through feels right, next pause is **FastAPI + the same stub in Python**, and React will call it instead of `generateDraft.ts`.
