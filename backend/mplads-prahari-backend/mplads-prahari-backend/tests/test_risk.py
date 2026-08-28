from types import SimpleNamespace
from app.services.analysis import calculate_risk
def test_low_risk():
    p=SimpleNamespace(expenditure=10,sanctioned_amount=100,data_quality_score=100,status="COMPLETED",start_date=None,expected_completion_date=None,completion_date=None)
    score,level,_=calculate_risk(p,[])
    assert score==0 and level=="LOW"
