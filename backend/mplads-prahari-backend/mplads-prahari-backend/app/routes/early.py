from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.project import Project
from app.services.analysis import calculate_risk,delay_info

router=APIRouter(prefix="/api/early-warnings",tags=["Early Warnings"])

@router.get("")
def early(db:Session=Depends(get_db)):
    out=[]
    for p in db.query(Project).all():
        score,level,f=calculate_risk(p,[a.anomaly_type for a in p.anomalies])
        days,prob,_=delay_info(p)
        if level!="LOW":
            out.append({"warning_type":"PROJECT_RISK","project_id":p.id,"severity":level,"probability":round(score/100,2),"reason":"; ".join(x[2] for x in f),"recommended_action":"District-level verification recommended." if level=="HIGH" else "Review project records and supporting evidence."})
        if prob>=.7: out.append({"warning_type":"DELAY","project_id":p.id,"severity":"HIGH","probability":prob,"reason":f"Estimated delay is {days} days.","recommended_action":"Review implementation schedule and obtain progress evidence."})
    return out
