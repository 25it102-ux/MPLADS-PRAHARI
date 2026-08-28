from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.project import Project
from app.schemas.common import AssistantQuery
from app.services.analysis import calculate_risk
router=APIRouter(prefix="/api/assistant",tags=["Assistant"])

@router.post("/query")
def query(data:AssistantQuery,db:Session=Depends(get_db)):
    q=data.question.lower(); rows=db.query(Project).all()
    if "high-risk" in q or "high risk" in q:
        items=[{"id":p.id,"name":p.name,"risk_score":calculate_risk(p,[a.anomaly_type for a in p.anomalies])[0]} for p in rows if calculate_risk(p,[a.anomaly_type for a in p.anomalies])[0]>=61]
        return {"answer":f"Found {len(items)} high-risk projects.","data":items}
    if "delayed" in q:
        items=[{"id":p.id,"name":p.name,"status":p.status} for p in rows if p.expected_completion_date and p.completion_date and p.completion_date>p.expected_completion_date]
        return {"answer":f"Found {len(items)} projects with recorded completion after expected completion.","data":items}
    if "expenditure exceeds" in q or "expenditure exceed" in q:
        items=[{"id":p.id,"name":p.name,"expenditure":p.expenditure,"sanctioned":p.sanctioned_amount} for p in rows if p.expenditure>p.sanctioned_amount]
        return {"answer":f"Found {len(items)} projects where expenditure exceeds sanctioned amount.","data":items}
    return {"answer":"The database-backed assistant supports high-risk, delayed, and excess-expenditure queries. No unsupported project data was generated.","data":[]}
