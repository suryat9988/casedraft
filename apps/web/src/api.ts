import type { CaseFacts, CaseRecord } from "./types";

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

export function listCases() {
  return asJson<CaseRecord[]>(fetch("/api/cases"));
}

export function getCase(id: string) {
  return asJson<CaseRecord>(fetch(`/api/cases/${id}`));
}

export function createCase(facts: CaseFacts) {
  return asJson<CaseRecord>(
    fetch("/api/cases", {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ facts }),
    }),
  );
}

export function generateCase(id: string) {
  return asJson<CaseRecord>(fetch(`/api/cases/${id}/generate`, { method: "POST" }));
}

export function saveDraft(id: string, userDraft: string) {
  return asJson<CaseRecord>(
    fetch(`/api/cases/${id}/draft`, {
      method: "PUT",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ userDraft }),
    }),
  );
}

export function acceptCase(id: string) {
  return asJson<CaseRecord>(fetch(`/api/cases/${id}/accept`, { method: "POST" }));
}

export function rejectCase(id: string, reason: string) {
  return asJson<CaseRecord>(
    fetch(`/api/cases/${id}/reject`, {
      method: "POST",
      headers: { "Content-Type": "application/json" },
      body: JSON.stringify({ reason }),
    }),
  );
}
