from __future__ import annotations

import sys
from pathlib import Path

import pytest
from fastapi.testclient import TestClient

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(ROOT))


@pytest.fixture()
def client(tmp_path, monkeypatch):
    monkeypatch.setenv("DATABASE_PATH", str(tmp_path / "test.db"))
    monkeypatch.setenv("LLM_PROVIDER", "stub")
    monkeypatch.delenv("CASEDRAFT_API_KEY", raising=False)
    for name in list(sys.modules):
        if name == "app" or name.startswith("app."):
            del sys.modules[name]
    from app.main import app

    return TestClient(app)


@pytest.fixture()
def authed_client(tmp_path, monkeypatch):
    monkeypatch.setenv("DATABASE_PATH", str(tmp_path / "test-auth.db"))
    monkeypatch.setenv("LLM_PROVIDER", "stub")
    monkeypatch.setenv("CASEDRAFT_API_KEY", "test-secret")
    for name in list(sys.modules):
        if name == "app" or name.startswith("app."):
            del sys.modules[name]
    from app.main import app

    c = TestClient(app)
    c.headers.update({"X-CaseDraft-Key": "test-secret"})
    return c


def test_health(client: TestClient):
    res = client.get("/api/health")
    assert res.status_code == 200
    body = res.json()
    assert body["provider"] == "stub"
    assert body["apiKeyGateEnabled"] is False


def test_diagnostics(client: TestClient):
    res = client.get("/api/diagnostics")
    assert res.status_code == 200
    body = res.json()
    assert body["caseCount"] >= 2
    assert "requestId" in body["correlation"]
    assert res.headers.get("x-request-id")


def test_list_paginated(client: TestClient):
    res = client.get("/api/cases?page=0&limit=1")
    assert res.status_code == 200
    body = res.json()
    assert body["total"] >= 2
    assert len(body["items"]) == 1
    assert body["hasMore"] is True


def test_list_seeds_fixtures(client: TestClient):
    res = client.get("/api/cases")
    assert res.status_code == 200
    ids = {c["id"] for c in res.json()["items"]}
    assert "rear-end" in ids
    assert "slip-fall" in ids


def test_generate_copies_intake_bills(client: TestClient):
    res = client.post("/api/cases/rear-end/generate")
    assert res.status_code == 200
    body = res.json()
    assert body["status"] == "drafted"
    assert "$18,420" in body["modelDraft"]
    assert "2026-03-12" in body["modelDraft"]
    assert "Nashville" in body["modelDraft"]


def test_history_after_generate(client: TestClient):
    client.post("/api/cases/rear-end/generate")
    res = client.get("/api/cases/rear-end/history")
    assert res.status_code == 200
    actions = [v["action"] for v in res.json()]
    assert "seed" in actions
    assert "generate" in actions


def test_reject_requires_reason(client: TestClient):
    client.post("/api/cases/rear-end/generate")
    res = client.post("/api/cases/rear-end/reject", json={"reason": ""})
    assert res.status_code == 422


def test_accept_locks_generate(client: TestClient):
    client.post("/api/cases/rear-end/generate")
    acc = client.post("/api/cases/rear-end/accept")
    assert acc.status_code == 200
    again = client.post("/api/cases/rear-end/generate")
    assert again.status_code == 409


def test_api_key_blocks_mutations(authed_client: TestClient):
    res = authed_client.post(
        "/api/cases",
        json={
            "facts": {
                "incidentDate": "2026-04-01",
                "venue": "Test",
                "incidentType": "Test",
                "injuries": "Test",
                "medicalBillsUsd": 100,
                "faultStory": "Test story",
            }
        },
    )
    assert res.status_code == 201


def test_api_key_required_when_enabled(tmp_path, monkeypatch):
    monkeypatch.setenv("DATABASE_PATH", str(tmp_path / "test-key.db"))
    monkeypatch.setenv("LLM_PROVIDER", "stub")
    monkeypatch.setenv("CASEDRAFT_API_KEY", "test-secret")
    for name in list(sys.modules):
        if name == "app" or name.startswith("app."):
            del sys.modules[name]
    from app.main import app

    c = TestClient(app)
    res = c.post(
        "/api/cases",
        json={
            "facts": {
                "incidentDate": "2026-04-01",
                "venue": "Test",
                "incidentType": "Test",
                "injuries": "Test",
                "medicalBillsUsd": 100,
                "faultStory": "Test story",
            }
        },
    )
    assert res.status_code == 401
