from __future__ import annotations

import os

from fastapi import HTTPException, Request

"""
Local development auth boundary — NOT production IAM/OIDC.

When CASEDRAFT_API_KEY is set, mutating routes require header:
  X-CaseDraft-Key: <value>

Read routes remain open so the demo is easy to inspect. This demonstrates
an API key gate without claiming enterprise identity management.
"""

API_KEY = os.environ.get("CASEDRAFT_API_KEY", "")


def require_local_api_key(request: Request) -> None:
    if not API_KEY:
        return
    provided = request.headers.get("x-casedraft-key", "")
    if provided != API_KEY:
        raise HTTPException(
            401,
            "Missing or invalid X-CaseDraft-Key (local demo auth only; not production IAM)",
        )
