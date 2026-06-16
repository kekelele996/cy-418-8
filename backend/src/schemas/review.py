from pydantic import BaseModel
from src.constants.risk import RiskLevel
from src.constants.contract import ClauseType

class ReviewCreate(BaseModel):
    document_id: int

class RiskItemOut(BaseModel):
    id: int
    clause_type: ClauseType
    risk_level: RiskLevel
    description: str
    suggestion: str
    risk_fingerprint: str = ""

class ReviewOut(BaseModel):
    id: int
    document_id: int
    risk_level: RiskLevel
    summary: str
    parent_review_id: int | None = None

class ComparisonSummary(BaseModel):
    old_risk_level: RiskLevel | None = None
    new_risk_level: RiskLevel
    resolved_count: int
    new_count: int
    unchanged_count: int

class ReviewComparisonOut(BaseModel):
    new_review: ReviewOut
    old_review: ReviewOut | None = None
    resolved: list[RiskItemOut]
    new: list[RiskItemOut]
    unchanged: list[RiskItemOut]
    summary: ComparisonSummary


