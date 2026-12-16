from app.core.config import settings
from app.db.models import TelemetryRecord
from app.schemas.telemetry import TelemetryCreate

def classify(payload):
    reasons = []
    if payload.temperature_c < settings.telemetry_temperature_min_c:
        reasons.append(f"temperature below configured minimum ({settings.telemetry_temperature_min_c} C)")
    if payload.temperature_c > settings.telemetry_temperature_max_c:
        reasons.append(f"temperature above configured maximum ({settings.telemetry_temperature_max_c} C)")
    return bool(reasons), "; ".join(reasons) or None

def to_model(payload):
    anomaly, reason = classify(payload)
    return TelemetryRecord(asset_id=payload.asset_id, 
                           asset_type=payload.asset_type,
                           temperature_c=payload.temperature_c,
                           humidity_pct=payload.humidity_pct, 
                           location=payload.location,
                           recorded_at=payload.recorded_at, 
                           is_anomaly=anomaly,
                           anomaly_reason=reason)

