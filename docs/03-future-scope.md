# 03 — Future scope (after v0 works)

v0 is the loop: facts → draft → edit → accept/reject. Nothing below is in v0. We add a layer only when Maya’s loop is boringly reliable.

Think in **layers**, the way a company would: first make the gate real, then make it cheaper, then make it smarter, then make it a platform.

## Horizon 1 — Make the gate trustworthy (weeks after v0)

| Idea | Why it is better | Math / CS, not magic |
|---|---|---|
| **Edit distance as a quality signal** | If Maya always rewrites 80% of the draft, the model is not helping. If she never edits, she is rubber-stamping. | Levenshtein / token-level diff between model output and accepted text. Track mean edit rate. |
| **Fact checklist vs prose** | Catch invented dollars and dates even when the paragraph “sounds legal.” | Extract numbers/dates with simple patterns; compare to intake JSON. Count **hallucinated slots** = values in draft ∉ intake. |
| **Forced review when risky** | High-stakes fields should not auto-pass. | Rule: if `bills` or `incident_date` appear in draft but mismatch intake, block Accept. That is boolean logic, not an LLM. |
| **Reject taxonomy** | “Bad” is not one bucket. | Small set of labels: wrong facts, tone, missing theory of liability, too long. Enables counts and later training. |

This is the highest-value “math”: **measure the human**. Companies call it eval. EvenUp-class products live or die on “did the human have to fix this?”

## Horizon 2 — Efficiency (cost, time, compute)

The naive product calls a large model on every keystroke. That is slow and expensive. Efficiency is mostly **not calling the model**.

| Idea | Why | Math / systems |
|---|---|---|
| **Don’t regenerate the whole draft** | Changing “venue” should not rewrite the injury paragraph. | Patch generation: send a **diff of facts** (JSON Patch / field-level delta). Smaller prompt → fewer tokens → lower latency. Cost ≈ `c * tokens`. |
| **Cache by fact hash** | Same intake should not hit the model twice. | Same idea as your CVS **single-flight / payload hash**: `key = hash(canonical_json(facts) + prompt_version)`. |
| **Two-model pipeline** | A 70B model for every checkbox is waste. | **Router:** cheap classifier (or tiny model) decides “facts complete?” vs “write prose.” Big model only for generation. |
| **Batch + queue** | Ten paralegals clicking Generate at 9am. | Queue (Redis/Rabbit). Optional batching. Little’s law: `L = λW` — if arrivals `λ` spike, wait `W` grows unless you add workers. |
| **Streaming** | Perceived speed ≠ model speed. | Stream tokens to the UI so time-to-first-byte matters more than time-to-complete. |
| **Prompt budget** | Long intake notes explode cost. | Hard cap: tokenize, truncate lowest-priority fields. Count tokens; refuse if over budget. |

Interview line: *“We treated the LLM as a scarce resource. Hash cache, field diffs, and a small router cut tokens. We measured edit rate so we did not ‘optimize’ a model nobody trusted.”*

## Horizon 3 — Smarter drafts (still not “replace the lawyer”)

| Idea | Why | Math |
|---|---|---|
| **Similar past cases (RAG)** | “We saw a rear-end with similar bills” beats a generic prompt. | Embeddings + **cosine similarity**; retrieve top-k accepted drafts. Only after you have real accepted data. |
| **Damages as a range, not a speech** | Attorneys think in ranges. | Even a toy: `specials = sum(bills)`; `ask = specials * multiplier` with multiplier from a table by injury class — **arithmetic + policy**, not a model. LLM writes narrative around the number; it does not invent the number. |
| **Confidence / abstain** | Model should say “I don’t know” on missing facts. | Logprobs or a second “critic” pass that scores factuality. If score < τ, UI shows **Needs facts**, not a fake draft. Threshold τ is a product choice. |
| **Contrastive learning from edits** (later) | Maya’s edits are labels. | Supervised signal: `(prompt, model, accepted)`. Fine-tune or preference (DPO) **only** when you have volume. v0 must not pretend this exists. |

**Guardrail:** numbers that affect money (bills, dates, policy limits) are computed or copied from intake. The model is allowed to write **prose**, not **ledger**. That is the most important product-math split.

## Horizon 4 — Product surface (only if someone would pay)

- Document upload / OCR (real EvenUp territory — we do not fake it in a portfolio unless you have data rights).
- Multi-user: paralegal drafts, attorney accepts (two-person control).
- Export to Word with change-tracking (the actual artifact firms email).
- Integrations: case management as a **host app** — your MFE instinct: CaseDraft as a module other products embed.

## Horizon 5 — How it runs (your Kubernetes / Grafana gap)

These do not make the *legal* product better. They make it **operable**, which is what platform interviews test.

| Piece | Why |
|---|---|
| **Metrics** | Generate latency, token count, accept rate, edit rate, 5xx. |
| **Grafana (or similar)** | Same muscle as CVS: a dashboard that changes the product (e.g. “edit rate 70% → shrink prompt / fix stub”). |
| **Traces** | One `case_id` from click → API → model (OpenTelemetry — you already know this). |
| **Kubernetes** | Replicas of API when generate traffic spikes; GPU/CPU model as a separate Deployment so the web UI does not die with the model. |
| **Autoscaling** | Scale on queue depth, not on CPU of the React pod (React is cheap; the model is not). |

## What we will not do just to look smart

- Quantum, random GNN papers, or “optimize with linear algebra” with no user artifact.
- Fine-tuning on day two with 12 fake cases (overfit theater).
- Claiming medical-record understanding we do not have.

## Order of attack (after v0)

1. **Edit distance + hallucinated-slot count** (one weekend, real insight).  
2. **Fact-hash cache + no full regen on one field** (efficiency).  
3. **Computed damages line, model writes around it** (trust).  
4. **Observability dashboard** (Grafana).  
5. **K8s split: web / api / model**.  
6. **RAG / similar cases** only once there is a pile of *accepted* drafts.

The through-line: **measure the human, starve the model of wasted tokens, never let the model own the numbers.**
