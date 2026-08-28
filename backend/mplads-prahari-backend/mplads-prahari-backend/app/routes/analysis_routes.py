from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.project import Project
from app.models.anomaly import Anomaly
from app.services.analysis import calculate_risk,cost_anomaly,duplicate_pairs,delay_info

router=APIRouter(tags=["Risk and Anomalies"])

@router.get("/api/risk/projects/{project_id}")
def project_risk(project_id:int,db:Session=Depends(get_db)):
    p=db.get(Project,project_id); score,level,f=calculate_risk(p,[a.anomaly_type for a in p.anomalies])
    return {"risk_score":score,"risk_level":level,"factors":[{"name":n,"score":s,"reason":r} for n,s,r in f]}

@router.get("/api/risk/summary")
def risk_summary(db:Session=Depends(get_db)):
    rows=db.query(Project).all()
    return [{"project_id":p.id, "risk_score":calculate_risk(p,[a.anomaly_type for a in p.anomalies])[0],"risk_level":calculate_risk(p,[a.anomaly_type for a in p.anomalies])[1]} for p in rows]

@router.get("/api/anomalies")
def anomalies(db:Session=Depends(get_db)):
    return [{"id":a.id,"project_id":a.project_id,"type":a.anomaly_type,"score":a.score,"severity":a.severity,"reason":a.reason} for a in db.query(Anomaly).all()]

@router.get("/api/anomalies/duplicates")
def duplicates(db:Session=Depends(get_db)):
    pairs=duplicate_pairs(db.query(Project).all())
    return {"count":len(pairs),"items":[{"project_id":a.id,"similar_project_id":b.id,"similarity_score":s,"finding":"Potential Duplicate","recommended_action":"Requires Investigation"} for a,b,s in pairs]}

@router.get("/api/anomalies/cost")
def costs(db:Session=Depends(get_db)):
    d=cost_anomaly(db.query(Project).all())
    return {"count":len(d),"items":[{"project_id":k,**v,"finding":"Cost anomaly indicator"} for k,v in d.items()]}

@router.get("/api/anomalies/delays")
def delays(db:Session=Depends(get_db)):
    out=[]
    for p in db.query(Project).all():
        days,prob,age=delay_info(p)
        if days>0 or prob>=.45: out.append({"project_id":p.id,"delay_days":days,"delay_probability":prob,"project_age_days":age,"risk_level":"HIGH" if prob>=.7 else "MEDIUM","explanation":"Expected completion timing and progress indicate elevated delay risk."})
    return {"count":len(out),"items":out}
