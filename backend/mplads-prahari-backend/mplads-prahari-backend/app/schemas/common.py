from pydantic import BaseModel, Field
from typing import Any, Optional

class Factor(BaseModel):
    name: str
    score: float
    reason: str

class RiskResponse(BaseModel):
    risk_score: float
    risk_level: str
    factors: list[Factor]

class WhatIfInput(BaseModel):
    project_id: int
    cost_increase_percent: float = 0
    delay_days: int = 0
    expenditure_increase_percent: float = 0

class CaseCreate(BaseModel):
    project_id: int
    status: str = "NEW"
    notes: str = ""

class CaseUpdate(BaseModel):
    status: Optional[str] = None
    notes: Optional[str] = None

class AssistantQuery(BaseModel):
    question: str

class RedTeamRequest(BaseModel):
    scenario: str
