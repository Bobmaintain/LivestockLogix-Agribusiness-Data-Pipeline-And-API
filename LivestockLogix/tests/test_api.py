import os
from fastapi.testclient import TestClient
from app.main import app

os.environ["DATABASE_URL"] = "sqlite:///./test_livestocklogix.db"
client = TestClient(app)

def test_health():
    r = client.get("/health") 
    assert r.status_code==200 and r.json()["status"]=="healthy"
    
def test_ingestion_and_anomaly():
    r = client.post("/api/v1/telemetry/", 
                  json = {"asset_id":"TEST-1", "temperature_c":14, "humidity_pct":50})
    assert r.status_code==201 and r.json()["is_anomaly"] is True
    assert client.get("/api/v1/telemetry/" + str(r.json()["id"])).status_code==200
    
def test_invalid_humidity():
    r = client.post("/api/v1/telemetry/",
                  json = {"asset_id":"TEST-2", "temperature_c":2, "humidity_pct":150})
    assert r.status_code==422
    
def test_summary():
    r = client.get("/api/v1/analytics/summary") 
    assert r.status_code==200 and "total_records" in r.json()
