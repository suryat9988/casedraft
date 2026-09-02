from __future__ import annotations

import logging
import os
import time
from contextlib import asynccontextmanager

from fastapi import Depends, FastAPI, HTTPException, Query, Request
from fastapi.middleware.cors import CORSMiddleware
from httpx import HTTPError

from app.auth import require_local_api_key
from app.db import CaseDb
from app.llm import generate
from app.middleware import RequestContextMiddleware
from app.schemas import DraftBody, NewCase, PaginatedCases, RejectBody

logging.basicConfig(level=logging.INFO)
log = logging.getLogger("casedraft")

DATABASE_PATH = os.environ.get("DATABASE_PATH", "./data/casedraft.db")
LLM_PROVIDER = os.environ.get("LLM_PROVIDER", "stub")
OLLAMA_URL = os.environ.get("OLLAMA_URL", "http://127.0.0.1:11434")
OLLAMA_MODEL = os.environ.get("OLLAMA_MODEL", "llama3.2")
API_KEY_ENABLED = bool(os.environ.get("CASEDRAFT_API_KEY", ""))

db = CaseDb(DATABASE_PATH)
_request_count = 0


@asynccontextmanager
async def lifespan(_app: FastAPI):
    log.info(
        "provider=%s db=%s api_key_gate=%s",
        LLM_PROVIDER,
        DATABASE_PATH,
        API_KEY_ENABLED,
    )
    yield


app = FastAPI(title="CaseDraft API", lifespan=lifespan)
app.add_middleware(RequestContextMiddleware)
app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_methods=["*"],
    allow_headers=["*"],
    expose_headers=["x-request-id", "x-clientrefid"],
)


def _get(case_id: str):
    record = db.get(case_id)
    if not record:
        raise HTTPException(404, "Case not found")
    return record


def _correlation(request: Request) -> dict[str, str]:
    return {
        "requestId": getattr(request.state, "request_id", ""),
        "clientRef": getattr(request.state, "client_ref", ""),
    }


@app.middleware("http")
async def count_requests(request: Request, call_next):
    global _request_count
    _request_count += 1
    return await call_next(request)


@app.get("/api/health")
def health():
    return {
        "ok": True,
        "provider": LLM_PROVIDER,
        "apiKeyGateEnabled": API_KEY_ENABLED,
    }


@app.get("/api/diagnostics")
def diagnostics(request: Request):
    """Local/demo diagnostics — not production Grafana/OpenTelemetry."""
    case_count = db.list_cases(page=0, limit=1)[1]
    return {
        "provider": LLM_PROVIDER,
        "databasePath": DATABASE_PATH,
        "caseCount": case_count,
        "requestCount": _request_count,
        "apiKeyGateEnabled": API_KEY_ENABLED,
        "correlation": _correlation(request),
        "note": "Structured logs go to stdout; this endpoint is for local inspection only.",
    }


@app.get("/api/cases", response_model=PaginatedCases)
def list_cases(
    page: int = Query(0, ge=0),
    limit: int = Query(20, ge=1, le=100),
):
    items, total = db.list_cases(page=page, limit=limit)
    return PaginatedCases(
        items=items,
        total=total,
        page=page,
        limit=limit,
        hasMore=(page + 1) * limit < total,
    )


@app.post("/api/cases", status_code=201, dependencies=[Depends(require_local_api_key)])
def create_case(body: NewCase, request: Request):
    record = db.create(body.facts)
    log.info("create case_id=%s %s", record.id, _correlation(request))
    return record


@app.get("/api/cases/{case_id}")
def get_case(case_id: str):
    return _get(case_id)


@app.get("/api/cases/{case_id}/history")
def case_history(case_id: str):
    _get(case_id)
    return db.list_history(case_id)


@app.post("/api/cases/{case_id}/generate", dependencies=[Depends(require_local_api_key)])
def generate_case(case_id: str, request: Request):
    record = _get(case_id)
    if record.status == "accepted":
        raise HTTPException(409, "Accepted drafts are locked")
    started = time.perf_counter()
    try:
        text = generate(record.facts, LLM_PROVIDER, OLLAMA_URL, OLLAMA_MODEL)
    except (HTTPError, RuntimeError, OSError) as exc:
        log.exception("generate failed %s", _correlation(request))
        raise HTTPException(503, f"LLM provider failed: {exc}") from exc
    elapsed_ms = int((time.perf_counter() - started) * 1000)
    log.info(
        "generate case_id=%s provider=%s ms=%s %s",
        case_id,
        LLM_PROVIDER,
        elapsed_ms,
        _correlation(request),
    )
    user_draft = record.userDraft or text
    updated = db.save(
        record.model_copy(
            update={
                "modelDraft": text,
                "userDraft": user_draft,
                "status": "drafted",
            }
        ),
        action="generate",
    )
    return updated


@app.put("/api/cases/{case_id}/draft", dependencies=[Depends(require_local_api_key)])
def save_draft(case_id: str, body: DraftBody, request: Request):
    record = _get(case_id)
    if record.status == "accepted":
        raise HTTPException(409, "Accepted drafts are locked")
    updated = db.save(
        record.model_copy(update={"userDraft": body.userDraft}),
        action="save_draft",
    )
    log.info("save_draft case_id=%s %s", case_id, _correlation(request))
    return updated


@app.post("/api/cases/{case_id}/accept", dependencies=[Depends(require_local_api_key)])
def accept_case(case_id: str, request: Request):
    record = _get(case_id)
    if not record.userDraft.strip():
        raise HTTPException(400, "Cannot accept an empty draft")
    updated = db.save(
        record.model_copy(update={"status": "accepted", "rejectReason": ""}),
        action="accept",
    )
    log.info("accept case_id=%s %s", case_id, _correlation(request))
    return updated


@app.post("/api/cases/{case_id}/reject", dependencies=[Depends(require_local_api_key)])
def reject_case(case_id: str, body: RejectBody, request: Request):
    record = _get(case_id)
    if record.status == "accepted":
        raise HTTPException(409, "Accepted drafts are locked")
    if not record.userDraft.strip():
        raise HTTPException(400, "Cannot reject an empty draft")
    updated = db.save(
        record.model_copy(update={"status": "rejected", "rejectReason": body.reason}),
        action="reject",
    )
    log.info("reject case_id=%s %s", case_id, _correlation(request))
    return updated
