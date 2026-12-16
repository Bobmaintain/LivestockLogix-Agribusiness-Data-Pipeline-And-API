from datetime import datetime, timezone
from pydantic import BaseModel, ConfigDict, Field, field_validator

class TelemetryCreate(BaseModel):
    asset_id: str = Field(min_length=1, max_length=80)
    asset_type: str = Field(default="truck", pattern="^(truck|farm|barn|animal|sensor)$")
    temperature_c: float = Field(ge=-80, le=100)
    humidity_pct: float | None = Field(default=None, ge=0, le=100)
    location: str | None = Field(default=None, max_length=160)
    recorded_at: datetime = Field(default_factory=lambda: datetime.now(timezone.utc))
    
    @field_validator("recorded_at")
    @classmethod
    def timezone_required(cls, value):
        return value.replace(tzinfo=timezone.utc) if value.tzinfo is None else value
    
class TelemetryRead(TelemetryCreate):
    model_config = ConfigDict(from_attributes=True)
    id: int
    is_anomaly: bool
    anomaly_reason: str | None = None
