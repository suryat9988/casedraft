# What we are building, who it is for, why it matters

## In one paragraph

**CaseDraft** is a small web app for personal-injury staff. You enter structured case facts (what happened, injuries, bills). An LLM writes a first-draft summary. A human **must** edit and **Accept** or **Reject** before anything is “ready.” It is not a chatbot, not a law firm, and not legal advice. It is a **human-in-the-loop draft gate**.

## Who can use it

| Who | How they use it | Who it is *not* for (v0) |
|---|---|---|
| **Paralegal / intake coordinator** (primary) | Turns messy notes into a draft faster, then fixes mistakes | Clients / injured people self-serving |
| **Associate attorney** | Skims an already-gated draft instead of a blank page | Big-firm case-management replacement |
| **Anyone shipping genAI at work** (you, in interviews) | Same pattern: model proposes, UI enforces review | People who want “ChatGPT with a PI skin” |

v0 is a **demo product** with fake cases. A real firm would need auth, document upload, and a lawyer in the loop. The *user* we design for is still Maya the paralegal — that keeps the UI honest.

## What problem we are solving

LLMs are fast at prose and sloppy at facts. In PI work, a wrong date, a made-up diagnosis, or an invented dollar amount is not a typo — it can tank a claim or create ethics problems.

Today the alternatives are:

1. **Write from scratch** — accurate, slow.
2. **Paste into ChatGPT** — fast, no structure, no record of what the model invented, easy to copy-paste garbage into a demand letter.
3. **Full EvenUp-class platform** — real medical records, RAG, firm workflows. We are not building that.

CaseDraft sits in the gap: **structured facts in → draft out → human decision logged.**

## Why this shape is the best (for the user *and* for you)

**For the user**

- **Structured intake beats a prompt box.** If we never asked for “medical bills,” the model should not invent $47,000. Fields are a product decision, not a model trick.
- **Edit-in-place beats chat.** The artifact is a document, not a conversation. Lawyers ship documents.
- **Accept / Reject is the product.** If you cannot refuse the model, you do not have a safety control — you have autocomplete.
- **Version history** is value: “what did the model say vs what did Maya ship?” That is how firms (and later, ML teams) learn.

**For you (career)**

EvenUp hires people who put **LLM services behind a frontend system** other people can trust. This is that pattern in miniature: React UI, API that owns the model, later Compose/Kubernetes how you *deploy* it. A generic chat UI would not teach the same thing and would look like every other GitHub tutorial.

## Where it brings value

| Place | Value |
|---|---|
| **Small PI firm intake** | First draft in minutes, attorney time spent on judgment not typing |
| **Quality / risk** | Human gate + reject reasons; fewer unsupervised hallucinations leaving the building |
| **Operations** | Same loop every case (your CVS instinct: a product other people integrate into a workflow) |
| **Later: model improvement** | Accepts, edits, and rejects are labeled data: “the model was wrong *here*” |
| **Your interviews** | You can walk a hiring manager through user → contract → deploy → observe, not through a weekend chatbot |

## What success looks like (even as a demo)

Maya opens two fixture cases (rear-end crash, slip-and-fall), generates, **changes something**, accepts. A skeptic can ask “what if the model lies?” and you show: she edited, or she rejected, and that is stored.

If she never needs to edit, the product is a rubber stamp — we treat that as a **failure**, not a win.

## Honest limits

- We do not replace EvenUp, a lawyer, or medical-record AI.
- We do not give legal advice.
- v0 runs on demo data. Value in production would require real intake, permissions, and audit — same as any firm tool.

When this story feels right, next we lock **tech stack** (what each tool is *for*), still before feature code.
