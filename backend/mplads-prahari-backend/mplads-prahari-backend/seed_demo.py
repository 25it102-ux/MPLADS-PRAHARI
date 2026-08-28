import random
from datetime import date,timedelta
from app.database import SessionLocal,init_db
from app.models import Project,Agency,Vendor,Payment,RiskScore,Anomaly,Alert
from app.services.analysis import calculate_risk
random.seed(42)

STATES=["Tamil Nadu","Kerala","Karnataka","Andhra Pradesh","Telangana","Maharashtra","Odisha","West Bengal"]
DISTRICTS=["Chennai","Coimbatore","Madurai","Salem","Tiruchirappalli","Ernakulam","Mysuru","Guntur","Pune","Cuttack"]
ASSET_TYPES=["Road","School","Community Hall","Drainage","Drinking Water","Street Lighting","Health Centre"]
STATUSES=["PLANNED","SANCTIONED","IN_PROGRESS","COMPLETED"]

def seed(n=520):
    init_db(); db=SessionLocal()
    if db.query(Project).count()>=n:
        print("Demo data already exists."); return
    agencies=[]; vendors=[]
    for i in range(15):
        a=Agency(name=f"Demo Agency {i+1}",state=STATES[i%len(STATES)],district=DISTRICTS[i%len(DISTRICTS)]);db.add(a);agencies.append(a)
    db.flush()
    for i in range(35):
        v=Vendor(name=f"Demo Vendor {i+1}",state=STATES[i%len(STATES)],district=DISTRICTS[i%len(DISTRICTS)],agency_id=agencies[i%len(agencies)].id);db.add(v);vendors.append(v)
    db.flush()
    for i in range(n):
        st=STATES[i%len(STATES)]; dist=DISTRICTS[i%len(DISTRICTS)]
        start=date(2024,1,1)+timedelta(days=random.randint(0,850))
        expected=start+timedelta(days=random.randint(120,500))
        sanctioned=random.randint(5,80)*100000
        estimate=sanctioned*random.uniform(.8,1.05)
        expenditure=sanctioned*random.uniform(.05,1.05)
        status=random.choice(STATUSES)
        progress=100 if status=="COMPLETED" else random.randint(10,95)
        p=Project(project_code=f"MPLADS-DEMO-{i+1:04d}",name=f"{random.choice(ASSET_TYPES)} improvement work {i+1}",description=f"Synthetic demonstration MPLADS work for {dist}, {st}.",state=st,district=dist,constituency=f"Constituency {i%25+1}",mp=f"Demo MP {i%50+1}",agency_id=agencies[i%15].id,vendor_id=vendors[i%35].id,status=status,sanctioned_amount=round(sanctioned,2),estimated_cost=round(estimate,2),expenditure=round(expenditure,2),approval_date=start-timedelta(days=random.randint(5,90)),start_date=start,expected_completion_date=expected,completion_date=(expected+timedelta(days=random.randint(1,120)) if status=="COMPLETED" and i%7==0 else (expected if status=="COMPLETED" else None)),progress_percent=progress,is_demo=True,data_quality_score=random.choice([100,100,95,90]))
        db.add(p)
    db.commit()
    rows=db.query(Project).all()
    # Intentional synthetic suspicious cases
    for i in range(5):
        a,b=rows[i*2],rows[i*2+1]
        b.name=a.name; b.description=a.description; b.sanctioned_amount=a.sanctioned_amount
    for p in rows:
        if p.expenditure>p.sanctioned_amount:
            db.add(Anomaly(project_id=p.id,anomaly_type="COST_ANOMALY",score=90,severity="HIGH",reason="Synthetic demo case: expenditure exceeds sanctioned amount."))
            db.add(Alert(project_id=p.id,alert_type="Cost anomaly",severity="HIGH",message="Potential irregularity: expenditure exceeds sanctioned amount."))
        days,_prob,_=__import__("app.services.analysis",fromlist=["delay_info"]).delay_info(p)
        if days>0:
            db.add(Anomaly(project_id=p.id,anomaly_type="DELAY",score=min(100,days/3),severity="MEDIUM",reason="Synthetic demo case: recorded completion timing indicates delay."))
    db.commit()
    for p in db.query(Project).all():
        score,level,f=calculate_risk(p,[a.anomaly_type for a in p.anomalies])
        import json
        db.add(RiskScore(project_id=p.id,score=score,level=level,factors_json=json.dumps([{"name":n,"score":s,"reason":r} for n,s,r in f])))
        pay=Payment(project_id=p.id,vendor_id=p.vendor_id,amount=round(max(1000,p.expenditure*.8),2),payment_date=p.start_date,reference=f"DEMO-PAY-{p.id}")
        db.add(pay)
    db.commit();db.close()
    print(f"Seeded {n} synthetic MPLADS demo projects.")

if __name__=="__main__": seed()
