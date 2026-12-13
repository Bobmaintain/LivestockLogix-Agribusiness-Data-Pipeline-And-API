# LivestockLogix 2.0 — Agribusiness Data Pipeline & API

A modular portfolio demonstration of agribusiness telemetry ingestion, validation, anomaly classification, persistence and analytics.

**Data provenance:** the simulator generates synthetic telemetry. This repository does not connect to physical sensors, GPS devices, commercial fleets or live commodity feeds. Default temperature thresholds are configurable demonstration values, not universal food-safety advice.

## Capabilities
- FastAPI REST API with OpenAPI docs.
- Pydantic request validation.
- SQLAlchemy persistence (SQLite locally; PostgreSQL in Docker).
- Configurable temperature anomaly classification.
- Telemetry and per-asset analytics endpoints.
- Synthetic truck, farm and barn telemetry generator.
- Streamlit dashboard and pytest tests.

## Local setup (Python 3.11+)
```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install --upgrade pip
pip install -r requirements.txt
Copy-Item .env.example .env
uvicorn app.main:app --reload
```
API docs: http://127.0.0.1:8000/docs

In another terminal:
```powershell
python -m simulator.generate_telemetry --count 30
streamlit run dashboard/streamlit_app.py
```
Dashboard: http://localhost:8501

## Endpoints
| Method | Path | Purpose |
|---|---|---|
| GET | `/health` | Health check |
| POST | `/api/v1/telemetry/` | Ingest record |
| GET | `/api/v1/telemetry/` | List records; optional `asset_id`, `anomalies_only`, `limit` |
| GET | `/api/v1/telemetry/{record_id}` | Get record |
| GET | `/api/v1/analytics/summary` | Overall KPIs |
| GET | `/api/v1/analytics/assets` | Per-asset KPIs |

Example POST body:
```json
{"asset_id":"TRUCK-001","asset_type":"truck","temperature_c":3.4,"humidity_pct":62,"location":"SIMULATED"}
```

## Tests
```powershell
pytest -q
```

## Docker
```bash
docker compose up --build
```
API docs: http://localhost:8000/docs ; Dashboard: http://localhost:8501

Change the example PostgreSQL password before use beyond a local development environment.

## Configuration
Set `DATABASE_URL`, `TELEMETRY_TEMPERATURE_MIN_C`, and `TELEMETRY_TEMPERATURE_MAX_C` in `.env` or environment variables.

## Production hardening still required
This is a demo/portfolio foundation, not a production-certified monitoring platform. Before production use add authentication/authorization, TLS, secret management, Alembic migrations, structured logs, rate limiting, monitoring, backups, retention policies and domain-reviewed thresholds. Rules must be validated for each product, equipment type and applicable jurisdiction.

## Structure
- `app/` API, schemas, services, database and settings.
- `simulator/` synthetic telemetry generator.
- `dashboard/` Streamlit dashboard.
- `tests/` API tests.
- `original_project/` original uploaded repository retained for comparison.
