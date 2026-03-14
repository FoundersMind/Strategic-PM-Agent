from __future__ import annotations

from typing import Any, Dict, List, Optional

from pydantic import BaseModel, Field

from app.schemas.core import (
    Feature,
    MetricSnapshot,
    PRD,
    Project,
    Scenario,
    Sprint,
    Task,
)


class StrategyAgentInput(BaseModel):
    project: Project
    idea: str = Field(..., description="Raw product idea or request")
    constraints: Dict[str, Any] | None = None


class StrategyAgentOutput(BaseModel):
    strategy: Dict[str, Any]


class MarketResearchAgentInput(BaseModel):
    project: Project
    idea: str
    strategy: Dict[str, Any]


class MarketResearchAgentOutput(BaseModel):
    enriched_strategy: Dict[str, Any]
    market_insights: Dict[str, Any]


class PRDAgentInput(BaseModel):
    project: Project
    strategy: Dict[str, Any]


class PRDAgentOutput(BaseModel):
    prd: PRD
    features: List[Feature]


class ArchitectureAgentInput(BaseModel):
    project: Project
    prd: PRD
    features: List[Feature]


class ArchitectureAgentOutput(BaseModel):
    architecture_overview: Dict[str, Any]


class EngineeringPlannerAgentInput(BaseModel):
    project: Project
    prd: PRD
    features: List[Feature]
    existing_sprints: List[Sprint] = Field(default_factory=list)
    team_skills: Dict[str, Any] | None = None


class EngineeringPlannerAgentOutput(BaseModel):
    sprints: List[Sprint]
    tasks: List[Task]


class AnalyticsAgentInput(BaseModel):
    project: Project
    sprints: List[Sprint]
    tasks: List[Task]
    metrics: List[MetricSnapshot] = Field(default_factory=list)


class AnalyticsAgentOutput(BaseModel):
    summary: Dict[str, Any]
    forecasts: Dict[str, Any]


class RiskAgentInput(BaseModel):
    project: Project
    sprints: List[Sprint]
    tasks: List[Task]
    metrics: List[MetricSnapshot] = Field(default_factory=list)


class RiskAgentOutput(BaseModel):
    risks: List[Dict[str, Any]]
    recommendations: List[str]


class MemoryAgentInput(BaseModel):
    project: Project
    payload: Dict[str, Any]
    kind: str


class MemoryAgentOutput(BaseModel):
    stored: bool
    reference_id: Optional[str] = None


class SimulationAgentInput(BaseModel):
    project: Project
    baseline_metrics: AnalyticsAgentOutput
    scenario: Scenario


class SimulationAgentOutput(BaseModel):
    scenario: Scenario
    deltas: Dict[str, Any]
    narrative: str


class AgentInterface(BaseModel):
    """Simple registry metadata for agents used when composing LangGraph nodes."""

    name: str
    input_model: type[BaseModel]
    output_model: type[BaseModel]

