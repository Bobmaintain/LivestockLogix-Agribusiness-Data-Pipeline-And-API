import argparse, random, requests
from datetime import datetime, timezone

def generate(count, api_url):
    assets = [("TRUCK-001", "truck"), ("TRUCK-002", "truck"), ("BARN-001", "barn"), ("FARM-001", "farm")]
    
    for _ in range(count):
        asset_id, kind = random.choice(assets)
        temp = round(random.gauss(3, 2), 2)
        
        if random.random() < 0.08: temp = random.choice([-8.0, 12.0]) + round(random.random(), 2)
        
        body = {"asset_id": asset_id, 
                "asset_type": kind, "temperature_c": temp,
                "humidity_pct": round(random.uniform(35,85),2), 
                "location":"SIMULATED",
                "recorded_at":datetime.now(timezone.utc).isoformat()}
        
        r = requests.post(api_url.rstrip("/") + "/api/v1/telemetry/", json=body, timeout=10)
        r.raise_for_status()
        
        print("Created telemetry record", r.json()["id"], "for", asset_id)
        
if __name__ == "__main__":
    p = argparse.ArgumentParser() 
    p.add_argument("--count", type=int, default=20)
    p.add_argument("--api-url", default="http://127.0.0.1:8000") 
    a = p.parse_args()
    generate(a.count, a.api_url)
