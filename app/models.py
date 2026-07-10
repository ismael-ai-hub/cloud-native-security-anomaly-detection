from datetime import datetime
from pydantic import BaseModel, Field


class SecurityEvent(BaseModel):
    user_id: str = Field(..., examples=["user123"])
    event_type: str = Field(..., examples=["login_failed"])
    source_ip: str = Field(..., examples=["192.168.1.10"])
    environment: str = Field(..., examples=["local", "docker", "kubernetes", "aws"])
    container_id: str | None = Field(default=None, examples=["container_001"])
    timestamp: datetime = Field(..., examples=["2026-07-08T12:00:00Z"])


class Anomaly(BaseModel):
    anomaly_type: str
    severity: str
    reason: str
    user_id: str | None = None
    source_ip: str | None = None
    container_id: str | None = None
    count: int | None = None
