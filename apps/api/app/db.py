from __future__ import annotations

import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

from app.schemas import CaseFacts, CaseRecord

FIXTURES: list[dict] = [
    {
        "id": "rear-end",
        "title": "Rear-end on I-24",
        "facts": {
            "incidentDate": "2026-03-12",
            "venue": "Nashville, TN",
            "incidentType": "Rear-end collision",
            "injuries": "Cervical strain, right-shoulder contusion",
            "medicalBillsUsd": 18420,
            "faultStory": (
                "Client was stopped in traffic on I-24. The at-fault driver failed to stop "
                "and struck the rear bumper. Police report notes the other driver was cited."
            ),
        },
        "updatedAt": "2026-03-13T10:00:00.000Z",
    },
    {
        "id": "slip-fall",
        "title": "Slip and fall — grocery",
        "facts": {
            "incidentDate": "2026-01-08",
            "venue": "Murfreesboro, TN",
            "incidentType": "Slip and fall",
            "injuries": "Left wrist fracture",
            "medicalBillsUsd": 22100,
            "faultStory": (
                "Client slipped on an unmarked wet floor near produce. No wet-floor sign "
                "was present. Store video is requested."
            ),
        },
        "updatedAt": "2026-01-09T15:30:00.000Z",
    },
]


def _now() -> str:
    return datetime.now(timezone.utc).isoformat()


def title_from_facts(facts: CaseFacts) -> str:
    if not facts.incidentType or not facts.venue:
        return "Untitled case"
    return f"{facts.incidentType} — {facts.venue}"


class CaseDb:
    def __init__(self, path: str) -> None:
        Path(path).parent.mkdir(parents=True, exist_ok=True)
        self.path = path
        self._conn = sqlite3.connect(path, check_same_thread=False)
        self._conn.row_factory = sqlite3.Row
        self._init()

    def _init(self) -> None:
        self._conn.execute(
            """
            CREATE TABLE IF NOT EXISTS cases (
                id TEXT PRIMARY KEY,
                title TEXT NOT NULL,
                facts TEXT NOT NULL,
                model_draft TEXT NOT NULL DEFAULT '',
                user_draft TEXT NOT NULL DEFAULT '',
                status TEXT NOT NULL,
                reject_reason TEXT NOT NULL DEFAULT '',
                updated_at TEXT NOT NULL
            )
            """
        )
        self._conn.commit()
        count = self._conn.execute("SELECT COUNT(*) FROM cases").fetchone()[0]
        if count == 0:
            for row in FIXTURES:
                self._conn.execute(
                    """
                    INSERT INTO cases (id, title, facts, model_draft, user_draft, status, reject_reason, updated_at)
                    VALUES (?, ?, ?, '', '', 'intake', '', ?)
                    """,
                    (row["id"], row["title"], json.dumps(row["facts"]), row["updatedAt"]),
                )
            self._conn.commit()

    def _row(self, row: sqlite3.Row) -> CaseRecord:
        return CaseRecord(
            id=row["id"],
            title=row["title"],
            facts=CaseFacts.model_validate(json.loads(row["facts"])),
            modelDraft=row["model_draft"],
            userDraft=row["user_draft"],
            status=row["status"],
            rejectReason=row["reject_reason"],
            updatedAt=row["updated_at"],
        )

    def list_cases(self) -> list[CaseRecord]:
        rows = self._conn.execute(
            "SELECT * FROM cases ORDER BY updated_at DESC"
        ).fetchall()
        return [self._row(r) for r in rows]

    def get(self, case_id: str) -> CaseRecord | None:
        row = self._conn.execute(
            "SELECT * FROM cases WHERE id = ?", (case_id,)
        ).fetchone()
        return self._row(row) if row else None

    def create(self, facts: CaseFacts) -> CaseRecord:
        record = CaseRecord(
            id=str(uuid4()),
            title=title_from_facts(facts),
            facts=facts,
            modelDraft="",
            userDraft="",
            status="intake",
            rejectReason="",
            updatedAt=_now(),
        )
        self._conn.execute(
            """
            INSERT INTO cases (id, title, facts, model_draft, user_draft, status, reject_reason, updated_at)
            VALUES (?, ?, ?, '', '', 'intake', '', ?)
            """,
            (record.id, record.title, facts.model_dump_json(), record.updatedAt),
        )
        self._conn.commit()
        return record

    def save(self, record: CaseRecord) -> CaseRecord:
        updated = record.model_copy(update={"updatedAt": _now()})
        self._conn.execute(
            """
            UPDATE cases SET title=?, facts=?, model_draft=?, user_draft=?, status=?, reject_reason=?, updated_at=?
            WHERE id=?
            """,
            (
                updated.title,
                updated.facts.model_dump_json(),
                updated.modelDraft,
                updated.userDraft,
                updated.status,
                updated.rejectReason,
                updated.updatedAt,
                updated.id,
            ),
        )
        self._conn.commit()
        return updated
