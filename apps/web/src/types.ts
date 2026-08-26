export type CaseFacts = {
  incidentDate: string;
  venue: string;
  incidentType: string;
  injuries: string;
  medicalBillsUsd: number;
  faultStory: string;
};

export type CaseStatus = "intake" | "drafted" | "accepted" | "rejected";

export type CaseRecord = {
  id: string;
  title: string;
  facts: CaseFacts;
  modelDraft: string;
  userDraft: string;
  status: CaseStatus;
  rejectReason: string;
  updatedAt: string;
};

export const emptyFacts: CaseFacts = {
  incidentDate: "",
  venue: "",
  incidentType: "",
  injuries: "",
  medicalBillsUsd: 0,
  faultStory: "",
};
