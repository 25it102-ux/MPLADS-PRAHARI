from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.project import Project
from app.services.analysis import calculate_risk

router=APIRouter(prefix="/api/red-team",tags=["Red Team"])

@router.post("/simulate")
def simulate(data:dict,db:Session=Depends(get_db)):
    scenario=data.get("scenario","duplicate project")
    rows=db.query(Project).all()
    detected=False; risk=0
    if scenario in ("duplicate project","project splitting"):
        detected=len(rows)>1
        risk=65 if detected else 0
    elif scenario=="cost manipulation":
        detected=any(p.expenditure>p.sanctioned_amount for p in rows)
        risk=75 if detected else 0
    elif scenario=="vendor concentration":
        detected=len(rows)>0
        risk=60 if detected else 0
    return {"scenario":scenario,"expected_detection":True,"actual_detection":detected,"detected":detected,"risk_score":risk,"note":"Simulation is synthetic and does not establish fraud."}
