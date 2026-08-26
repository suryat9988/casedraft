import type { CaseFacts, CaseRecord } from "./types";

/** Demo cases Maya can open without typing. Not real people. */
export const fixtures: CaseRecord[] = [
  {
    id: "rear-end",
    title: "Rear-end on I-24",
    facts: {
      incidentDate: "2026-03-12",
      venue: "Nashville, TN",
      incidentType: "Rear-end collision",
      injuries: "Cervical strain, right-shoulder contusion",
      medicalBillsUsd: 18420,
      faultStory:
        "Client was stopped in traffic on I-24. The at-fault driver failed to stop and struck the rear bumper. Police report notes the other driver was cited.",
    },
    modelDraft: "",
    userDraft: "",
    status: "intake",
    rejectReason: "",
    updatedAt: "2026-03-13T10:00:00.000Z",
  },
  {
    id: "slip-fall",
    title: "Slip and fall — grocery",
    facts: {
      incidentDate: "2026-01-08",
      venue: "Murfreesboro, TN",
      incidentType: "Slip and fall",
      injuries: "Left wrist fracture",
      medicalBillsUsd: 22100,
      faultStory:
        "Client slipped on an unmarked wet floor near produce. No wet-floor sign was present. Store video is requested.",
    },
    modelDraft: "",
    userDraft: "",
    status: "intake",
    rejectReason: "",
    updatedAt: "2026-01-09T15:30:00.000Z",
  },
];

export const incidentTypes = [
  "Rear-end collision",
  "Slip and fall",
  "Intersection collision",
  "Pedestrian strike",
];

export function titleFromFacts(facts: CaseFacts): string {
  if (!facts.incidentType || !facts.venue) return "Untitled case";
  return `${facts.incidentType} — ${facts.venue}`;
}
