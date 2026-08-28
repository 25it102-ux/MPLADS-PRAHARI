from fastapi import APIRouter,Depends,HTTPException
from sqlalchemy.orm import Session
from datetime import datetime
from app.database import get_db
from app.models.case import Case
from app.schemas.common import CaseCreate,CaseUpdate
router=APIRouter(prefix="/api/cases",tags=["Cases"])
@router.get("")
def cases(db:Session=Depends(get_db)): return [{"id":c.id,"project_id":c.project_id,"status":c.status,"notes":c.notes} for c in db.query(Case).all()]
@router.post("")
def create(data:CaseCreate,db:Session=Depends(get_db)):
    c=Case(**data.model_dump());db.add(c);db.commit();db.refresh(c);return {"id":c.id,"project_id":c.project_id,"status":c.status,"notes":c.notes}
@router.put("/{id}")
def update(id:int,data:CaseUpdate,db:Session=Depends(get_db)):
    c=db.get(Case,id)
    if not c: raise HTTPException(404,"Case not found")
    for k,v in data.model_dump(exclude_unset=True).items(): setattr(c,k,v)
    c.updated_at=datetime.utcnow();db.commit();return {"id":c.id,"status":c.status,"notes":c.notes}
