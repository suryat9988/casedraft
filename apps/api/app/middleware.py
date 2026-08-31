from __future__ import annotations

import logging
import time
from uuid import uuid4

from starlette.middleware.base import BaseHTTPMiddleware
from starlette.requests import Request
from starlette.responses import Response

log = logging.getLogger("casedraft.http")

REQUEST_HEADER = "x-request-id"
CLIENT_REF_HEADER = "x-clientrefid"


class RequestContextMiddleware(BaseHTTPMiddleware):
    """Attach correlation IDs and structured request logging (local/demo observability)."""

    async def dispatch(self, request: Request, call_next) -> Response:
        request_id = request.headers.get(REQUEST_HEADER) or str(uuid4())
        client_ref = request.headers.get(CLIENT_REF_HEADER) or ""
        request.state.request_id = request_id
        request.state.client_ref = client_ref

        started = time.perf_counter()
        response = await call_next(request)
        elapsed_ms = int((time.perf_counter() - started) * 1000)

        response.headers[REQUEST_HEADER] = request_id
        if client_ref:
            response.headers[CLIENT_REF_HEADER] = client_ref

        log.info(
            "method=%s path=%s status=%s ms=%s request_id=%s client_ref=%s",
            request.method,
            request.url.path,
            response.status_code,
            elapsed_ms,
            request_id,
            client_ref or "-",
        )
        return response
