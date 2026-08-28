import json, math, hashlib
from datetime import date, datetime
from collections import Counter
import numpy as np
from sklearn.ensemble import IsolationForest

def risk_level(score):
    return "LOW" if score <= 30 else "MEDIUM" if score <= 60 else "HIGH"

def cost_anomaly(projects):
    vals = np.array([max(0, p.expenditure or 0) for p in projects], dtype=float)
    if len(vals) < 5 or np.all(vals == vals[0]):
        return {}
    x = vals.reshape(-1,1)
    model = IsolationForest(random_state=42, contamination="auto").fit(x)
    pred = model.predict(x)
    result = {}
    positive = vals[vals > 0]
    peer = float(np.median(positive)) if len(positive) else 0
    for p, flag in zip(projects, pred):
        expected = peer or (p.estimated_cost or p.sanctioned_amount or 1)
        diff = ((p.expenditure - expected) / expected * 100) if expected else 0
        if flag == -1 or abs(diff) >= 30:
            result[p.id] = {"expected_cost": expected, "difference_percent": diff,
                            "anomaly_score": min(100, abs(diff))}
    return result

def duplicate_pairs(projects):
    out=[]
    for i,a in enumerate(projects):
        for b in projects[i+1:]:
            if a.state != b.state or a.district != b.district:
                continue
            name_a=(a.name or "").lower()
            name_b=(b.name or "").lower()
            wa=set(name_a.split()) | set((a.description or "").lower().split())
            wb=set(name_b.split()) | set((b.description or "").lower().split())
            sim=len(wa & wb)/max(1,len(wa | wb))
            amount_close = abs((a.sanctioned_amount or 0)-(b.sanctioned_amount or 0))/max(1,(a.sanctioned_amount or 1)) < .15
            if sim >= .55 and amount_close:
                out.append((a,b,round(sim*100,1)))
    return out

def delay_info(p, today=None):
    today = today or date.today()
    expected = p.expected_completion_date
    actual = p.completion_date
    if actual and expected:
        days=max(0,(actual-expected).days)
    elif expected:
        days=max(0,(today-expected).days) if today>expected and p.status!="COMPLETED" else 0
    else:
        days=0
    age=(today-p.start_date).days if p.start_date and today>=p.start_date else 0
    probability=min(0.99, max(0, days/365 + max(0, 50-(p.progress_percent or 0))/200))
    return days, round(probability,3), age

def calculate_risk(p, anomaly_types=None, vendor_concentration=0):
    factors=[]
    if anomaly_types is None: anomaly_types=[]
    if "DUPLICATE" in anomaly_types: factors.append(("Duplicate Suspicion",25,"Potentially similar work detected in the same locality."))
    if "COST_ANOMALY" in anomaly_types: factors.append(("Cost Anomaly",20,"Expenditure differs materially from peer expectations."))
    if "COMPLIANCE" in anomaly_types: factors.append(("Compliance",15,"One or more configurable compliance checks were triggered."))
    days, prob, _ = delay_info(p)
    if days > 0 or prob >= .45: factors.append(("Delay",15,"Completion timing indicates elevated delay risk."))
    if vendor_concentration >= .6: factors.append(("Vendor Concentration",12,"A large share of comparable project payments is linked to the vendor."))
    if "SPLITTING" in anomaly_types: factors.append(("Project Splitting",15,"Cluster pattern suggests possible splitting and requires investigation."))
    dq=max(0, 100-(p.data_quality_score or 100))
    if dq >= 20: factors.append(("Data Quality",min(10,dq/10),"Missing, invalid, or inconsistent source data reduces confidence."))
    score=min(100,sum(x[1] for x in factors))
    return score, risk_level(score), factors

def chain_hash(previous_hash, payload):
    raw=f"{previous_hash}|{payload}"
    return hashlib.sha256(raw.encode()).hexdigest()
