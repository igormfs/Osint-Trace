from datetime import datetime, timezone

from pydantic import BaseModel, Field

from .evidence import Evidence
from .models import Finding, Target


class Investigation(BaseModel):
    case_id: str
    target: Target

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    status: str = "OPEN"

    findings: list[Finding] = Field(
        default_factory=list
    )

    evidence: list[Evidence] = Field(
        default_factory=list
    )

    def add_evidence(
        self,
        evidence: Evidence,
    ) -> None:
        self.evidence.append(evidence)

    def add_evidence_batch(
        self,
        evidence: list[Evidence],
    ) -> None:
        self.evidence.extend(evidence)

    def add_finding(
        self,
        finding: Finding,
    ) -> None:
        self.findings.append(finding)

    def close(self) -> None:
        self.status = "COMPLETED"
