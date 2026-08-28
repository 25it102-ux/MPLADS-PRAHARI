import pandas as pd
from datetime import datetime
from sqlalchemy.orm import Session
from app.models.project import Project

ALIASES={
 "project_id":"project_code","id":"project_code","project_name":"name",
 "sanctioned":"sanctioned_amount","sanctioned_amount":"sanctioned_amount",
 "expenditure":"expenditure","estimated_cost":"estimated_cost"
}

def normalize_columns(df):
    df=df.copy()
    df.columns=[str(c).strip().lower().replace(" ","_") for c in df.columns]
    return df.rename(columns={k:v for k,v in ALIASES.items() if k in df.columns})

def clean_amount(v):
    try:
        return float(str(v).replace(",","").replace("₹","").strip())
    except: return 0.0

def clean_date(v):
    if pd.isna(v) or v in ("",None): return None
    try: return pd.to_datetime(v, errors="coerce").date()
    except: return None

def ingest_file(path, db: Session):
    df=normalize_columns(pd.read_excel(path) if str(path).lower().endswith((".xlsx",".xls")) else pd.read_csv(path))
    required=["project_code","name"]
    for c in required:
        if c not in df.columns: raise ValueError(f"Missing required column: {c}")
    created=0; skipped=0
    for _,r in df.iterrows():
        code=str(r.get("project_code","")).strip()
        if not code or db.query(Project).filter(Project.project_code==code).first():
            skipped+=1; continue
        p=Project(
          project_code=code,name=str(r.get("name","Unnamed Project")),
          description=str(r.get("description","")),state=str(r.get("state","Unknown")),
          district=str(r.get("district","Unknown")),constituency=str(r.get("constituency","Unknown")),
          mp=str(r.get("mp","Unknown")),status=str(r.get("status","PLANNED")),
          sanctioned_amount=clean_amount(r.get("sanctioned_amount",0)),
          estimated_cost=clean_amount(r.get("estimated_cost",0)),
          expenditure=clean_amount(r.get("expenditure",0)),
          approval_date=clean_date(r.get("approval_date")),
          start_date=clean_date(r.get("start_date")),
          completion_date=clean_date(r.get("completion_date")),
          expected_completion_date=clean_date(r.get("expected_completion_date")),
          progress_percent=float(r.get("progress_percent",0) or 0),is_demo=False)
        p.data_quality_score=100
        for c in ["state","district","constituency","mp"]:
            if getattr(p,c)=="Unknown": p.data_quality_score-=10
        db.add(p); created+=1
    db.commit()
    return {"created":created,"skipped":skipped,"rows":len(df)}
