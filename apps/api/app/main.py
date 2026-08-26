from __future__ import annotations

import logging
import os
import time
from contextlib import asynccontextmanager

from fastapi import FastAPI, HTTPException
from fastapi.middleware.cors import CORSMiddleware
from httpx import HTTPError

from app.db import CaseDb
from app.llm import generate
from app.schemas import DraftBody, NewCase, RejectBody

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("casedraft")

DATABASE_PATH = os.environ.get("DATABASE_PATH", "./data/casedraft.db")
LLM_PROVIDER = os.environ.get("LLM_PROVIDER", "stub")
OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://127.0.0.1:11434")
OLLAMA_MODEL = os.environ.get("OLLAMA_MODEL", "llama3.2")

db = CaseDb(DATABASE_PATH)


@asynccontextmanager
async def lifespan(_app: FastAPI):
    log.info("provider=%s db=%s", LLM_PROVIDER, DATABASE_PATH)
    yield


app = FastAPI(title="CaseDraft API", lifespan=lifespan)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
)


def _get(case_id: str):
    record = db.get(case_id)
    if not record:
        raise HTTPException(404, "Case not found")
    return record


@app.get("/api/health")
def health():
    return {"ok": True, "provider": LLM_PROVIDER}


@app.get("/api/cases")
def list_cases():
    return db.list_cases()


@app.post("/api/cases", status_code=201)
def create_case(body: NewCase):
    return db.create(body.facts)


@app.get("/api/cases/{case_id}")
def get_case(case_id: str):
    return _get(case_id)


@app.post("/api/cases/{case_id}/generate")
def generate_case(case_id: str):
    record = _get(case_id)
    if record.status == "accepted":
        raise HTTPException(409, "Accepted drafts are locked")
    started = time.perf_counter()
    try:
        text = generate(record.facts, LLM_PROVIDER, OLLAMA_URL, OLLAMA_MODEL)
    except (HTTPError, RuntimeError, OSError) as exc:
        log.exception("generate failed")
        raise HTTPException(503, f"LLM provider failed: {exc}") from exc
    elapsed_ms = int((time.perf_counter() - started) * 1000)
    log.info("generate case_id=%s provider=%s ms=%s", case_id, LLM_PROVIDER, elapsed_ms)
    user_draft = record.userDraft or text
    updated = db.save(
        record.model_copy(
            update={
                "modelDraft": text,
                "userDraft": user_draft,
                "status": "drafted",
            }
        )
    )
    return updated


@app.put("/api/cases/{case_id}/draft")
def save_draft(case_id: str, body: DraftBody):
    record = _get(case_id)
    if record.status == "accepted":
        raise HTTPException(409, "Accepted drafts are locked")
    return db.save(record.model_copy(update={"userDraft": body.userDraft}))


@app.post("/api/cases/{case_id}/accept")
def accept_case(case_id: str):
    record = _get(case_id)
    if not record.userDraft.strip():
        raise HTTPException(400, "Cannot accept an empty draft")
    return db.save(
        record.model_copy(update={"status": "accepted", "rejectReason": ""})
    )


@app.post("/api/cases/{case_id}/reject")
def reject_case(case_id: str, body: RejectBody):
    record = _get(case_id)
    if record.status == "accepted":
        raise HTTPException(409, "Accepted drafts are locked")
    if not record.userDraft.strip():
        raise HTTPException(400, "Cannot reject an empty draft")
    return db.save(
        record.model_copy(update={"status": "rejected", "rejectReason": body.reason})
    )
