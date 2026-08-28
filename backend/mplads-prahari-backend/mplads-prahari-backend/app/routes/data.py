from fastapi import APIRouter,Depends,UploadFile,File,HTTPException
from sqlalchemy.orm import Session
from pathlib import Path
import tempfile,os
from app.database import get_db
from app.services.ingestion import ingest_file
router=APIRouter(prefix="/api/data",tags=["Data"])
@router.post("/upload")
async def upload(file:UploadFile=File(...),db:Session=Depends(get_db)):
    if not file.filename.lower().endswith((".csv",".xlsx",".xls")): raise HTTPException(400,"Only CSV/XLSX files are supported")
    data=await file.read()
    suffix=Path(file.filename).suffix
    with tempfile.NamedTemporaryFile(delete=False,suffix=suffix) as f:
        f.write(data); path=f.name
    try:return ingest_file(path,db)
    except ValueError as e: raise HTTPException(400,str(e))
    finally:
        os.unlink(path)
