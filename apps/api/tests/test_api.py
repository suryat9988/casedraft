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
    for name in list(sys.modules):
        if name == "app" or name.startswith("app."):
            del sys.modules[name]
    from app.main import app

    return TestClient(app)


def test_health(client: TestClient):
    res = client.get("/api/health")
    assert res.status_code == 200
    assert res.json()["provider"] == "stub"


def test_list_seeds_fixtures(client: TestClient):
    res = client.get("/api/cases")
    assert res.status_code == 200
    ids = {c["id"] for c in res.json()}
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
