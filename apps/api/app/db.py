from __future__ import annotations

import json
import sqlite3
from datetime import datetime, timezone
from pathlib import Path
from uuid import uuid4

from app.schemas import CaseFacts, CaseRecord, CaseVersion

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
        self._conn.execute(
            """
            CREATE TABLE IF NOT EXISTS case_versions (
                id TEXT PRIMARY KEY,
                case_id TEXT NOT NULL,
                action TEXT NOT NULL,
                status TEXT NOT NULL,
                user_draft TEXT NOT NULL DEFAULT '',
                model_draft TEXT NOT NULL DEFAULT '',
                reject_reason TEXT NOT NULL DEFAULT '',
                created_at TEXT NOT NULL,
                FOREIGN KEY (case_id) REFERENCES cases(id)
            )
            """
        )
        self._conn.execute(
            "CREATE INDEX IF NOT EXISTS idx_case_versions_case_id ON case_versions(case_id)"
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
                self._snapshot(row["id"], "seed", "intake", "", "", "")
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

    def _version_row(self, row: sqlite3.Row) -> CaseVersion:
        return CaseVersion(
            id=row["id"],
            caseId=row["case_id"],
            action=row["action"],
            status=row["status"],
            userDraft=row["user_draft"],
            modelDraft=row["model_draft"],
            rejectReason=row["reject_reason"],
            createdAt=row["created_at"],
        )

    def _snapshot(
        self,
        case_id: str,
        action: str,
        status: str,
        user_draft: str,
        model_draft: str,
        reject_reason: str,
    ) -> None:
        self._conn.execute(
            """
            INSERT INTO case_versions (id, case_id, action, status, user_draft, model_draft, reject_reason, created_at)
            VALUES (?, ?, ?, ?, ?, ?, ?, ?)
            """,
            (str(uuid4()), case_id, action, status, user_draft, model_draft, reject_reason, _now()),
        )

    def list_cases(self, page: int = 0, limit: int = 20) -> tuple[list[CaseRecord], int]:
        total = self._conn.execute("SELECT COUNT(*) FROM cases").fetchone()[0]
        offset = page * limit
        rows = self._conn.execute(
            "SELECT * FROM cases ORDER BY updated_at DESC LIMIT ? OFFSET ?",
            (limit, offset),
        ).fetchall()
        return [self._row(r) for r in rows], total

    def list_history(self, case_id: str) -> list[CaseVersion]:
        rows = self._conn.execute(
            """
            SELECT * FROM case_versions
            WHERE case_id = ?
            ORDER BY created_at DESC
            """,
            (case_id,),
        ).fetchall()
        return [self._version_row(r) for r in rows]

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
        self._snapshot(record.id, "create", "intake", "", "", "")
        self._conn.commit()
        return record

    def save(self, record: CaseRecord, action: str = "update") -> CaseRecord:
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
        self._snapshot(
            updated.id,
            action,
            updated.status,
            updated.userDraft,
            updated.modelDraft,
            updated.rejectReason,
        )
        self._conn.commit()
        return updated
