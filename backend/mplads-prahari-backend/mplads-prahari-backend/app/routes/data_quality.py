from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.project import Project
router=APIRouter(prefix="/api/data-quality",tags=["Data Quality"])
@router.get("")
def quality(db:Session=Depends(get_db)):
    rows=db.query(Project).all()
    missing=sum(sum(getattr(p,c) in (None,"","Unknown") for c in ("state","district","constituency","mp")) for p in rows)
    invalid_dates=sum(1 for p in rows if p.start_date and p.expected_completion_date and p.expected_completion_date<p.start_date)
    invalid_amounts=sum(1 for p in rows if (p.sanctioned_amount or 0)<0 or (p.expenditure or 0)<0)
    codes=[p.project_code for p in rows]; dup=len(codes)-len(set(codes))
    return {"total_records":len(rows),"missing_fields":missing,"duplicate_records":dup,"invalid_dates":invalid_dates,"invalid_amounts":invalid_amounts,"inconsistent_locations":sum(1 for p in rows if p.state=="Unknown" or p.district=="Unknown")}
