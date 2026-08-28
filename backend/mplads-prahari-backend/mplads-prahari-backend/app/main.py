from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from app.config import CORS_ORIGINS
from app.database import init_db
from app.routes import dashboard,projects,funds,payments,assets,analysis_routes,compliance,vendors,trends,early,alerts,cases,data,data_quality,whatif,assistant,redteam

app=FastAPI(title="MPLADS PRAHARI Backend",version="1.0.0",description="AI-assisted MPLADS anomaly, risk, compliance and decision-support backend. Demo data is synthetic.")
app.add_middleware(CORSMiddleware,allow_origins=CORS_ORIGINS,allow_credentials=True,allow_methods=["*"],allow_headers=["*"])

for r in [dashboard.router,projects.router,funds.router,payments.router,assets.router,analysis_routes.router,compliance.router,vendors.router,trends.router,early.router,alerts.router,cases.router,data.router,data_quality.router,whatif.router,assistant.router,redteam.router]:
    app.include_router(r)

@app.on_event("startup")
def startup():
    init_db()

@app.get("/")
def root():
    return {"name":"MPLADS PRAHARI","status":"running","docs":"/docs","demo_data_warning":"Synthetic demo records only."}

@app.get("/health")
def health(): return {"status":"ok"}
