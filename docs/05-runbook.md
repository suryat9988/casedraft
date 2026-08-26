# 05 — Runbook (what we finished and why)

## Why the browser no longer generates drafts

The TypeScript stub taught React. Production-shaped apps keep **keys, prompts, and audit** on a server. `apps/web/src/api.ts` is the only place the UI talks to a model — and it talks to **our** API, never Ollama/OpenAI.

## Why stub and Ollama share one function

`app/llm.py` → `generate(facts, provider, ...)`. React does not change when you set `LLM_PROVIDER=ollama`. That is the EvenUp lesson: **deploy an LLM service behind a stable frontend contract.**

## Why Compose before Kubernetes

Compose is two containers and a volume. Kubernetes runs **the same Dockerfiles** (`casedraft-api:local`, `casedraft-web:local`). If Compose is broken, K8s will not save you.

## Why Grafana is still not installed

The API logs `case_id`, `provider`, and generate `ms`. That is enough to see a slow call. Grafana is the next ops layer (see future scope), not a blocker for a demo.

## Local without Docker

1. API on `:8000`
2. `npm run dev` on `:5173` with Vite proxy

If the yellow/red banner says the API is down, the UI is fine — start uvicorn.

## Public host

I cannot log into your Render/Fly account from here. After `git push`, create two services from the Dockerfiles, put the web nginx `proxy_pass` at your API hostname (or keep them on one Compose host). Add the GitHub URL next to De-Pois on the resume.
