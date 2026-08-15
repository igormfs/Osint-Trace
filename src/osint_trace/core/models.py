from enum import Enum

from pydantic import BaseModel, Field


class TargetType(str, Enum):
    DOMAIN = "domain"
    IP = "ip"
    EMAIL = "email"
    USERNAME = "username"


class Target(BaseModel):
    type: TargetType
    value: str


class Finding(BaseModel):
    finding_id: str
    title: str
    description: str

    confidence: str = "MEDIUM"

    evidence_ids: list[str] = Field(
        default_factory=list
    )
