from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.models.project import Project
from app.models.anomaly import Anomaly
from app.models.case import Case
from app.services.analysis import calculate_risk

router=APIRouter(prefix="/api/dashboard",tags=["Dashboard"])

def scoped(db,state=None,district=None,constituency=None):
    q=db.query(Project)
    if state:q=q.filter(Project.state==state)
    if district:q=q.filter(Project.district==district)
    if constituency:q=q.filter(Project.constituency==constituency)
    return q.all()

def stats(rows):
    scores=[p.risk_score.score if p.risk_score else calculate_risk(p)[0] for p in rows]
    return {"total_projects":len(rows),"total_sanctioned_amount":sum(p.sanctioned_amount or 0 for p in rows),"total_expenditure":sum(p.expenditure or 0 for p in rows),"completed_works":sum(p.status.upper()=="COMPLETED" for p in rows),"ongoing_works":sum(p.status.upper() in ("IN_PROGRESS","ONGOING") for p in rows),"high_risk":sum(s>=61 for s in scores),"medium_risk":sum(31<=s<=60 for s in scores),"low_risk":sum(s<=30 for s in scores),"duplicate_count":sum(any(a.anomaly_type=="DUPLICATE" for a in p.anomalies) for p in rows),"cost_anomaly_count":sum(any(a.anomaly_type=="COST_ANOMALY" for a in p.anomalies) for p in rows),"delay_risk_count":sum(any(a.anomaly_type=="DELAY" for a in p.anomalies) for p in rows),"compliance_violation_count":sum(any(a.anomaly_type=="COMPLIANCE" for a in p.anomalies) for p in rows)}

@router.get("/stats")
def dashboard_stats(db:Session=Depends(get_db)): return stats(db.query(Project).all())

@router.get("/ministry")
def ministry(db:Session=Depends(get_db)): return stats(scoped(db))

@router.get("/state/{state}")
def state_dashboard(state:str,db:Session=Depends(get_db)): return stats(scoped(db,state=state))

@router.get("/district/{district}")
def district_dashboard(district:str,db:Session=Depends(get_db)): return stats(scoped(db,district=district))

@router.get("/constituency/{constituency}")
def constituency_dashboard(constituency:str,db:Session=Depends(get_db)): return stats(scoped(db,constituency=constituency))
