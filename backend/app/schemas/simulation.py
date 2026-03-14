from __future__ import annotations

from typing import Any, Dict, Optional

from pydantic import BaseModel, Field

from app.schemas.core import Project, ProjectCreate, Scenario


class ScenarioSpec(BaseModel):
    question: str = Field(..., description="Natural language what-if question.")
    budget_change_percent: float | None = Field(
        default=None,
        description="Percentage change in budget (e.g., -20 for -20%).",
    )
    headcount_change_percent: float | None = Field(
        default=None,
        description="Percentage change in headcount (e.g., +10 for +10%).",
    )


class SimulationRequest(BaseModel):
    project: ProjectCreate
    idea: str
    constraints: Dict[str, Any] | None = None
    scenario: ScenarioSpec


class SimulationResponse(BaseModel):
    project: Project
    scenario: Scenario
    deltas: Dict[str, Any]
    narrative: str
    analytics_summary: Dict[str, Any]

