from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.database import get_db
from app.models.project import Project
from app.services.analysis import calculate_risk

router=APIRouter(prefix="/api/projects",tags=["Projects"])

@router.get("")
def list_projects(state=None,district=None,mp=None,agency=None,vendor=None,status=None,risk=None,date_from=None,date_to=None,amount_min=None,amount_max=None,db:Session=Depends(get_db)):
    q=db.query(Project)
    if state: q=q.filter(Project.state==state)
    if district: q=q.filter(Project.district==district)
    if mp: q=q.filter(Project.mp==mp)
    if agency: q=q.filter(Project.agency_id==int(agency))
    if vendor: q=q.filter(Project.vendor_id==int(vendor))
    if status: q=q.filter(Project.status==status)
    if date_from: q=q.filter(Project.start_date>=date_from)
    if date_to: q=q.filter(Project.start_date<=date_to)
    if amount_min is not None: q=q.filter(Project.sanctioned_amount>=amount_min)
    if amount_max is not None: q=q.filter(Project.sanctioned_amount<=amount_max)
    rows=q.all()
    data=[]
    for p in rows:
        score=p.risk_score.score if p.risk_score else calculate_risk(p)[0]
        if risk and calculate_risk(p)[1]!=risk.upper(): continue
        data.append({"id":p.id,"project_code":p.project_code,"name":p.name,"state":p.state,"district":p.district,"status":p.status,"sanctioned_amount":p.sanctioned_amount,"expenditure":p.expenditure,"risk_score":score,"is_demo":p.is_demo})
    return {"count":len(data),"items":data}

@router.get("/{project_id}")
def project_detail(project_id:int,db:Session=Depends(get_db)):
    p=db.get(Project,project_id)
    if not p: raise HTTPException(404,"Project not found")
    score,level,factors=calculate_risk(p,[a.anomaly_type for a in p.anomalies])
    return {"work_passport":{"id":p.id,"project_code":p.project_code,"name":p.name,"description":p.description,"state":p.state,"district":p.district,"constituency":p.constituency,"mp":p.mp,"status":p.status,"sanctioned_amount":p.sanctioned_amount,"estimated_cost":p.estimated_cost,"expenditure":p.expenditure,"progress_percent":p.progress_percent,"approval_date":p.approval_date,"start_date":p.start_date,"expected_completion_date":p.expected_completion_date,"completion_date":p.completion_date,"is_demo":p.is_demo},"risk":{"score":score,"level":level,"factors":[{"name":n,"score":s,"reason":r} for n,s,r in factors]},"payments":[{"id":x.id,"amount":x.amount,"date":x.payment_date,"vendor_id":x.vendor_id,"reference":x.reference} for x in p.payments],"anomalies":[{"id":a.id,"type":a.anomaly_type,"score":a.score,"severity":a.severity,"reason":a.reason,"status":a.status} for a in p.anomalies],"evidence":[{"finding":e.finding,"evidence":e.evidence_text,"comparison":e.comparison,"severity":e.severity,"recommended_action":e.recommended_action} for e in p.evidence]}
