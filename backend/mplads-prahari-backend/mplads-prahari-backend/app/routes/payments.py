from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from sqlalchemy import func
from app.database import get_db
from app.models.payment import Payment
from app.models.project import Project

router=APIRouter(prefix="/api/payments",tags=["Payments"])

@router.get("")
def payments(db:Session=Depends(get_db)):
    return [{"id":p.id,"project_id":p.project_id,"vendor_id":p.vendor_id,"amount":p.amount,"payment_date":p.payment_date,"reference":p.reference} for p in db.query(Payment).all()]

@router.get("/anomalies")
def payment_anomalies(db:Session=Depends(get_db)):
    out=[]
    rows=db.query(Payment).all()
    totals={}
    for p in rows: totals[p.vendor_id]=totals.get(p.vendor_id,0)+p.amount
    total=sum(totals.values()) or 1
    for vid,amt in totals.items():
        share=amt/total
        if share>=.35: out.append({"vendor_id":vid,"type":"VENDOR_CONCENTRATION","share":round(share,3),"severity":"MEDIUM","reason":"Vendor accounts for a high share of recorded payments."})
    for p in db.query(Project).all():
        if p.expenditure>p.sanctioned_amount: out.append({"project_id":p.id,"type":"EXPENDITURE_EXCEEDS_SANCTION","severity":"HIGH","reason":"Recorded expenditure exceeds sanctioned amount."})
    return {"count":len(out),"items":out}
