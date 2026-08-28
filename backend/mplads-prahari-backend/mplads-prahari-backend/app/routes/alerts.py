from fastapi import APIRouter,Depends
from sqlalchemy.orm import Session
from app.database import get_db
from app.models.alert import Alert
router=APIRouter(prefix="/api/alerts",tags=["Alerts"])
@router.get("")
def alerts(db:Session=Depends(get_db)):
    return [{"id":a.id,"project_id":a.project_id,"alert_type":a.alert_type,"severity":a.severity,"message":a.message,"status":a.status,"created_at":a.created_at} for a in db.query(Alert).order_by(Alert.created_at.desc()).all()]
