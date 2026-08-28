# MPLADS PRAHARI — Backend

A FastAPI backend prototype for the SIH problem statement: **AI-powered detection of anomalies, fraud-risk indicators and inefficiencies in MPLADS implementation**.

> **Important:** all seeded records are synthetic demonstration data and are explicitly marked `is_demo=true`. Risk indicators do not establish fraud. The system uses terms such as *potential irregularity*, *risk indicator*, and *requires investigation*.

## Stack
Python 3.11+, FastAPI, Uvicorn, SQLAlchemy, SQLite, Pandas, NumPy, Scikit-learn, Sentence Transformers (optional runtime use), NetworkX, Pydantic, python-multipart.

## Windows installation
```powershell
python -m venv venv
venv\Scriptsctivate
pip install -r requirements.txt
copy .env.example .env
python seed_demo.py
uvicorn app.main:app --reload
```

Backend: http://localhost:8000  
Swagger: http://localhost:8000/docs

## Database
SQLite is created automatically at `mplads_prahari.db`. SQLAlchemy models include Project, Agency, Vendor, Payment, RiskScore, Anomaly, Evidence, Alert and Case.

## Demo data
`python seed_demo.py` creates 520 synthetic MPLADS-style project records and synthetic suspicious patterns including duplicate-like works, cost anomalies, delays, vendor concentration and excess expenditure. These are not government records.

## API groups
- `/api/dashboard/*` — ministry/state/district/constituency scoped dashboard
- `/api/projects/*` — project filters and Work Passport
- `/api/funds/*` — available/sanctioned/utilized/remaining funds, trends and anomalies
- `/api/payments/*` — payment data and unusual payment patterns
- `/api/assets/*` — asset records/anomalies
- `/api/risk/*` — transparent 0–100 risk scoring
- `/api/anomalies/*` — duplicate, cost and delay indicators
- `/api/trends/*` — expenditure, projects, delays, costs and compliance time series
- `/api/compliance/*` — configurable checks
- `/api/early-warnings/*` — risk-based early warnings
- `/api/vendors/*`, `/api/agencies/*` — network entities
- `/api/alerts/*` — generated alerts
- `/api/cases/*` — investigation case management
- `/api/assistant/*` — database-backed rule assistant
- `/api/red-team/*` — synthetic detection simulations
- `/api/what-if/*` — risk scenario simulation
- `/api/data-quality/*` — data quality metrics
- `/api/data/*` — CSV/XLSX ingestion

## Role-aware dashboard
Prototype scope follows:
`MINISTRY → STATE → DISTRICT → CONSTITUENCY → WORK`

Demo endpoints:
- `GET /api/dashboard/ministry`
- `GET /api/dashboard/state/{state}`
- `GET /api/dashboard/district/{district}`
- `GET /api/dashboard/constituency/{constituency}`

Authentication is intentionally simplified for the prototype; the API structure supports adding proper authorization later.

## ML / analytics
- Cost anomaly analysis uses peer statistics and Isolation Forest where enough variation exists.
- Duplicate detection uses textual similarity and locality/amount checks. The backend is structured so Sentence Transformers can be integrated for stronger semantic matching.
- Delay risk is an explainable indicator based on expected completion, progress and project age.
- Risk score is transparent and capped at 100 with LOW 0–30, MEDIUM 31–60, HIGH 61–100.
- Network-style vendor/agency relationships are represented by relational data and are ready for NetworkX graph analysis.

## Evidence integrity
Evidence records support a SHA-256 hash chain using `previous_hash`, `current_hash`, and `timestamp`. This is intentionally a simple tamper-evident mechanism, not a blockchain.

## Environment variables
- `DATABASE_URL`
- `CORS_ORIGINS`
- `LLM_API_URL`
- `LLM_API_KEY`
- `LLM_MODEL`

The external LLM settings are optional. The database-backed assistant works without an external LLM.

## Frontend connection
The separately developed React/Vite frontend can call this REST API from `http://localhost:5173`. CORS is configured from `CORS_ORIGINS`.

Example:
```javascript
fetch("http://localhost:8000/api/dashboard/stats")
```

## Testing
```powershell
pytest -q
```

The project intentionally contains no React, Vite or Tailwind code.
