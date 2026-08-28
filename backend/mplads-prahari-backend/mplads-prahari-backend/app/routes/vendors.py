from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.vendor import Vendor
from app.models.agency import Agency

router=APIRouter(tags=["Vendors and Agencies"])

@router.get("/api/vendors")
def vendors(db:Session=Depends(get_db)):
    return [{"id":v.id,"name":v.name,"state":v.state,"district":v.district,"agency_id":v.agency_id,"project_count":len(v.projects),"payment_total":sum(p.amount for p in v.payments)} for v in db.query(Vendor).all()]

@router.get("/api/agencies")
def agencies(db:Session=Depends(get_db)):
    return [{"id":a.id,"name":a.name,"state":a.state,"district":a.district,"project_count":len(a.projects),"vendor_count":len(a.vendors)} for a in db.query(Agency).all()]
