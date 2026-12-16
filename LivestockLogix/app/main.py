from fastapi import FastAPI
from app.core.config import settings
from app.db.database import Base, engine
from app.db import models
from app.api.routes import telemetry, analytics

Base.metadata.create_all(bind=engine)

app = FastAPI(title=settings.app_name, 
              version=settings.app_version,
              description="Agribusiness telemetry ingestion and analytics. Simulator data is synthetic.")

app.include_router(telemetry.router, prefix="/api/v1")
app.include_router(analytics.router, prefix="/api/v1")

@app.get("/")
def root(): 
    return {"service": settings.app_name, 
            "version": settings.app_version, 
            "status": "operational"}

@app.get("/health")
def health(): 
    return {"status": "healthy"}
