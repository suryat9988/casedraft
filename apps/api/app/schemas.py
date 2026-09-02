from pydantic import BaseModel, ConfigDict, Field


class CaseFacts(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    incidentDate: str
    venue: str
    incidentType: str
    injuries: str
    medicalBillsUsd: float
    faultStory: str


class CaseRecord(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: str
    title: str
    facts: CaseFacts
    modelDraft: str
    userDraft: str
    status: str
    rejectReason: str
    updatedAt: str


class CaseVersion(BaseModel):
    model_config = ConfigDict(populate_by_name=True)

    id: str
    caseId: str
    action: str
    status: str
    userDraft: str
    modelDraft: str
    rejectReason: str
    createdAt: str


class NewCase(BaseModel):
    facts: CaseFacts


class DraftBody(BaseModel):
    userDraft: str = Field(min_length=1)


class RejectBody(BaseModel):
    reason: str = Field(min_length=1)


class PaginatedCases(BaseModel):
    items: list[CaseRecord]
    total: int
    page: int
    limit: int
    hasMore: bool
