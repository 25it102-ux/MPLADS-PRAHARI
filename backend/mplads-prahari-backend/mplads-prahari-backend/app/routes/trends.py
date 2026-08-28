from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from collections import defaultdict
from app.database import get_db
from app.models.project import Project

router=APIRouter(prefix="/api/trends",tags=["Trends"])

def build(rows):
    d=defaultdict(lambda:{"projects":0,"expenditure":0,"sanctioned":0,"average_progress":0,"delayed":0})
    for p in rows:
        key=(p.start_date or p.approval_date).strftime("%Y-%m") if (p.start_date or p.approval_date) else "unknown"
        x=d[key];x["projects"]+=1;x["expenditure"]+=p.expenditure or 0;x["sanctioned"]+=p.sanctioned_amount or 0;x["average_progress"]+=p.progress_percent or 0
        if p.expected_completion_date and p.completion_date and p.completion_date>p.expected_completion_date:x["delayed"]+=1
    out=[]
    for k,x in sorted(d.items()):
        x["average_progress"]=round(x["average_progress"]/x["projects"],2) if x["projects"] else 0
        out.append({"period":k,**x})
    return out

@router.get("/expenditure")
def expenditure(db:Session=Depends(get_db)): return build(db.query(Project).all())
@router.get("/projects")
def projects(db:Session=Depends(get_db)): return build(db.query(Project).all())
@router.get("/delays")
def delays(db:Session=Depends(get_db)): return [{"period":x["period"],"delayed":x["delayed"],"projects":x["projects"]} for x in build(db.query(Project).all())]
@router.get("/costs")
def costs(db:Session=Depends(get_db)): return [{"period":x["period"],"sanctioned":x["sanctioned"],"expenditure":x["expenditure"]} for x in build(db.query(Project).all())]
@router.get("/compliance")
def compliance(db:Session=Depends(get_db)): return [{"period":x["period"],"projects":x["projects"],"delayed":x["delayed"]} for x in build(db.query(Project).all())]
