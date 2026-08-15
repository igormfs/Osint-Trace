import hashlib
from datetime import datetime, timezone

from pydantic import BaseModel, Field


class Evidence(BaseModel):
    evidence_id: str
    evidence_type: str
    source: str
    value: str

    collected_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc)
    )

    confidence: str = "MEDIUM"

    sha256: str | None = None

    def calculate_hash(self) -> str:
        """Calculate SHA-256 from the evidence value."""

        return hashlib.sha256(
            self.value.encode("utf-8")
        ).hexdigest()

    def seal(self) -> None:
        """Generate and store the evidence SHA-256."""

        self.sha256 = self.calculate_hash()

    def verify_integrity(self) -> bool:
        """Verify that the stored hash matches the current value."""

        if not self.sha256:
            return False

        return self.sha256 == self.calculate_hash()
