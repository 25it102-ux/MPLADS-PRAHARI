from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.models.project import Project

router=APIRouter(prefix="/api/funds",tags=["Funds"])

@router.get("/summary")
def summary(db:Session=Depends(get_db)):
    rows=db.query(Project).all()
    available=sum(max(0,(p.sanctioned_amount or 0)-(p.expenditure or 0)) for p in rows)
    sanctioned=sum(p.sanctioned_amount or 0 for p in rows); utilized=sum(p.expenditure or 0 for p in rows)
    return {"funds_available":available,"funds_sanctioned":sanctioned,"funds_utilized":utilized,"remaining_funds":max(0,sanctioned-utilized),"utilization_percentage":round(utilized/sanctioned*100,2) if sanctioned else 0}

@router.get("/trends")
def trends(db:Session=Depends(get_db)):
    rows=db.query(Project).all(); buckets={}
    for p in rows:
        key=(p.start_date or p.approval_date).strftime("%Y-%m") if (p.start_date or p.approval_date) else "unknown"
        b=buckets.setdefault(key,{"sanctioned":0,"expenditure":0,"projects":0})
        b["sanctioned"]+=p.sanctioned_amount or 0;b["expenditure"]+=p.expenditure or 0;b["projects"]+=1
    return [{"period":k,**v} for k,v in sorted(buckets.items())]

@router.get("/anomalies")
def anomalies(db:Session=Depends(get_db)):
    rows=[]
    for p in db.query(Project).all():
        if p.expenditure>p.sanctioned_amount: rows.append({"project_id":p.id,"type":"EXCESS_EXPENDITURE","severity":"HIGH","reason":"Expenditure exceeds sanctioned amount."})
    return {"count":len(rows),"items":rows}
