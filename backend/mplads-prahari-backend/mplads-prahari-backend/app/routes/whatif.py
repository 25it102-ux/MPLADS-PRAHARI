from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.project import Project
from app.schemas.common import WhatIfInput
from app.services.analysis import calculate_risk
router=APIRouter(prefix="/api/what-if",tags=["What If"])
@router.post("")
def what_if(data:WhatIfInput,db:Session=Depends(get_db)):
    p=db.get(Project,data.project_id)
    if not p: raise HTTPException(404,"Project not found")
    original=calculate_risk(p,[a.anomaly_type for a in p.anomalies])[0]
    class X: pass
    x=X(); x.__dict__.update(p.__dict__)
    x.expenditure=(p.expenditure or 0)*(1+data.expenditure_increase_percent/100)
    x.sanctioned_amount=(p.sanctioned_amount or 0)*(1+data.cost_increase_percent/100)
    x.data_quality_score=p.data_quality_score
    new,_level,f=calculate_risk(x,[a.anomaly_type for a in p.anomalies])
    new=min(100,new+min(15,data.delay_days/10))
    return {"original_risk":original,"new_risk":new,"risk_change":round(new-original,2),"new_risk_factors":[{"name":n,"score":s,"reason":r} for n,s,r in f]}
