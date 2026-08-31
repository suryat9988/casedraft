import type { CaseFacts, CaseRecord, CaseVersion, PaginatedCases } from "./types";

const CLIENT_REF_KEY = "casedraft-clientrefid";

function clientRefId(): string {
  let id = sessionStorage.getItem(CLIENT_REF_KEY);
  if (!id) {
    id = crypto.randomUUID();
    sessionStorage.setItem(CLIENT_REF_KEY, id);
  }
  return id;
}

function apiHeaders(extra?: Record<string, string>): Record<string, string> {
  const headers: Record<string, string> = {
    "X-ClientRefId": clientRefId(),
    ...extra,
  };
  const apiKey = import.meta.env.VITE_CASEDRAFT_API_KEY;
  if (apiKey) {
    headers["X-CaseDraft-Key"] = apiKey;
  }
  return headers;
}

async function asJson<T>(res: Promise<Response>): Promise<T> {
  const resolved = await res;
  if (!resolved.ok) {
    let detail = resolved.statusText;
    try {
      const body = await resolved.json();
      detail = body.detail ?? JSON.stringify(body);
    } catch {
      /* ignore */
    }
    throw new Error(typeof detail === "string" ? detail : JSON.stringify(detail));
  }
  return resolved.json() as Promise<T>;
}

export function listCases(page = 0, limit = 20) {
  const params = new URLSearchParams({ page: String(page), limit: String(limit) });
  return asJson<PaginatedCases>(
    fetch(`/api/cases?${params}`, { headers: apiHeaders() }),
  );
}

export function getCase(id: string) {
  return asJson<CaseRecord>(fetch(`/api/cases/${id}`, { headers: apiHeaders() }));
}

export function getCaseHistory(id: string) {
  return asJson<CaseVersion[]>(
    fetch(`/api/cases/${id}/history`, { headers: apiHeaders() }),
  );
}

export function createCase(facts: CaseFacts) {
  return asJson<CaseRecord>(
    fetch("/api/cases", {
      method: "POST",
      headers: apiHeaders({ "Content-Type": "application/json" }),
      body: JSON.stringify({ facts }),
    }),
  );
}

export function generateCase(id: string) {
  return asJson<CaseRecord>(
    fetch(`/api/cases/${id}/generate`, {
      method: "POST",
      headers: apiHeaders(),
    }),
  );
}

export function saveDraft(id: string, userDraft: string) {
  return asJson<CaseRecord>(
    fetch(`/api/cases/${id}/draft`, {
      method: "PUT",
      headers: apiHeaders({ "Content-Type": "application/json" }),
      body: JSON.stringify({ userDraft }),
    }),
  );
}

export function acceptCase(id: string) {
  return asJson<CaseRecord>(
    fetch(`/api/cases/${id}/accept`, {
      method: "POST",
      headers: apiHeaders(),
    }),
  );
}

export function rejectCase(id: string, reason: string) {
  return asJson<CaseRecord>(
    fetch(`/api/cases/${id}/reject`, {
      method: "POST",
      headers: apiHeaders({ "Content-Type": "application/json" }),
      body: JSON.stringify({ reason }),
    }),
  );
}
