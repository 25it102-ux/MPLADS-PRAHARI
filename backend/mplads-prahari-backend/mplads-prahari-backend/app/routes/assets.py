from fastapi import APIRouter
router=APIRouter(prefix="/api/assets",tags=["Assets"])

ASSETS=[]
@router.get("")
def assets(): return ASSETS
@router.get("/{asset_id}")
def asset(asset_id:int):
    return next((a for a in ASSETS if a["asset_id"]==asset_id),{"detail":"Asset not found"})
@router.get("/anomalies")
def asset_anomalies():
    return {"count":0,"items":[],"note":"No photograph is treated as verified unless actual image evidence is supplied."}
