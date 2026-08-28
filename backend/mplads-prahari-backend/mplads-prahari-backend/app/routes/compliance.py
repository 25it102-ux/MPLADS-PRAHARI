from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.project import Project

router=APIRouter(prefix="/api/compliance",tags=["Compliance"])

def check(p):
    x=[]
    if p.expenditure>p.sanctioned_amount: x.append(("EXCESS_EXPENDITURE","HIGH","Expenditure exceeds sanctioned amount."))
    for c in ("state","district","constituency","mp"):
        if not getattr(p,c): x.append(("MISSING_INFORMATION","MEDIUM",f"Missing {c}."))
    if p.expected_completion_date and p.completion_date and p.completion_date>p.expected_completion_date: x.append(("DELAY","MEDIUM","Completion occurred after expected completion date."))
    return x

@router.get("")
def compliance(db:Session=Depends(get_db)):
    out=[]
    for p in db.query(Project).all():
        for rule,severity,reason in check(p): out.append({"rule":rule,"project_id":p.id,"severity":severity,"reason":reason,"evidence":{"expenditure":p.expenditure,"sanctioned_amount":p.sanctioned_amount}})
    return {"count":len(out),"items":out}
