from fastapi import APIRouter, Depends
from sqlalchemy import select, func, case
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.db.models import TelemetryRecord

router = APIRouter(prefix="/analytics", tags=["Analytics"])

@router.get("/summary")
def summary(db: Session = Depends(get_db)):
    total = db.scalar(select(func.count(TelemetryRecord.id))) or 0
    bad = db.scalar(select(func.count(TelemetryRecord.id)).where(TelemetryRecord.is_anomaly.is_(True))) or 0
    avg = db.scalar(select(func.avg(TelemetryRecord.temperature_c)))
    assets = db.scalars(select(TelemetryRecord.asset_id).distinct()).all()
    return {"total_records": total, "anomaly_records": bad,
        "anomaly_rate_pct": round(bad * 100 / total, 2) if total else 0,
        "average_temperature_c": round(float(avg), 2) if avg is not None else None,
        "unique_assets": len(assets)}
    
    
@router.get("/assets")
def assets(db: Session = Depends(get_db)):
    rows = db.execute(select(TelemetryRecord.asset_id,
        func.count(TelemetryRecord.id).label("records"),
        func.avg(TelemetryRecord.temperature_c).label("avg_temp"),
        func.sum(case((TelemetryRecord.is_anomaly.is_(True), 1), else_=0)).label("anomalies")
        ).group_by(TelemetryRecord.asset_id)).all()
    return [{"asset_id": r.asset_id, 
             "record_count": r.records, 
             "average_temperature_c": round(float(r.avg_temp), 2) if r.avg_temp is not None else None,
             "anomaly_count": int(r.anomalies or 0)} for r in rows]
