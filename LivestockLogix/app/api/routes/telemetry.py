from fastapi import APIRouter, Depends, HTTPException, Query
from sqlalchemy import select
from sqlalchemy.orm import Session
from app.db.database import get_db
from app.db.models import TelemetryRecord
from app.schemas.telemetry import TelemetryCreate, TelemetryRead
from app.services.telemetry import to_model

router = APIRouter(prefix="/telemetry", tags=["Telemetry"])

@router.post("/", response_model=TelemetryRead, status_code=201)
def create(payload: TelemetryCreate, db: Session = Depends(get_db)):
    row = to_model(payload) 
    db.add(row) 
    db.commit() 
    db.refresh(row) 
    return row

@router.get("/", response_model=list[TelemetryRead])
def listing(asset_id: str | None = None, anomalies_only: bool = False,
            limit: int = Query(100, ge=1, le=1000), db: Session = Depends(get_db)):
    q = select(TelemetryRecord).order_by(TelemetryRecord.recorded_at.desc()).limit(limit)
    
    if asset_id: 
        q = q.where(TelemetryRecord.asset_id == asset_id)
        
    if anomalies_only: 
        q = q.where(TelemetryRecord.is_anomaly.is_(True))
    return list(db.scalars(q).all())

@router.get("/{record_id}", response_model=TelemetryRead)
def get_one(record_id: int, db: Session = Depends(get_db)):
    row = db.get(TelemetryRecord, record_id)
    
    if row is None: 
        raise HTTPException(404, "Telemetry record not found")
    return row
