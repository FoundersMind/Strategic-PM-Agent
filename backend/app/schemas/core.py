from __future__ import annotations

from datetime import date, datetime
from typing import Any, List, Optional

from pydantic import BaseModel, ConfigDict, Field

from app.models.core import (
    FeatureStatus,
    ProjectStatus,
    ScenarioStatus,
    SprintStatus,
    TaskStatus,
)


class ORMModel(BaseModel):
    model_config = ConfigDict(from_attributes=True)


class Project(ORMModel):
    id: int
    name: str
    description: Optional[str] = None
    goal: Optional[str] = None
    time_horizon_start: Optional[date] = None
    time_horizon_end: Optional[date] = None
    budget: Optional[float] = None
    owner: Optional[str] = None
    status: ProjectStatus


class ProjectCreate(BaseModel):
    name: str = Field(..., max_length=255)
    description: Optional[str] = None
    goal: Optional[str] = None
    time_horizon_start: Optional[date] = None
    time_horizon_end: Optional[date] = None
    budget: Optional[float] = None
    owner: Optional[str] = None


class StrategyDoc(ORMModel):
    id: int
    project_id: int
    idea_id: Optional[int] = None
    icp: Optional[str] = None
    problem_statement: Optional[str] = None
    swot: Optional[dict] = None
    positioning: Optional[str] = None
    monetization_model: Optional[str] = None
    key_risks: Optional[str] = None


class StrategyDocCreate(BaseModel):
    project_id: int
    idea_id: Optional[int] = None
    icp: Optional[str] = None
    problem_statement: Optional[str] = None
    swot: Optional[dict] = None
    positioning: Optional[str] = None
    monetization_model: Optional[str] = None
    key_risks: Optional[str] = None


class PRD(ORMModel):
    id: int
    project_id: int
    strategy_id: Optional[int] = None
    title: str
    goals: Optional[str] = None
    non_goals: Optional[str] = None
    user_stories: Optional[list] = None
    acceptance_criteria: Optional[list] = None
    metrics: Optional[list] = None
    constraints: Optional[str] = None


class PRDCreate(BaseModel):
    project_id: int
    strategy_id: Optional[int] = None
    title: str
    goals: Optional[str] = None
    non_goals: Optional[str] = None
    user_stories: Optional[list] = None
    acceptance_criteria: Optional[list] = None
    metrics: Optional[list] = None
    constraints: Optional[str] = None


class Feature(ORMModel):
    id: int
    project_id: int
    prd_id: Optional[int] = None
    name: str
    description: Optional[str] = None
    is_mvp: bool
    priority: Optional[int] = None
    status: FeatureStatus


class FeatureCreate(BaseModel):
    project_id: int
    prd_id: Optional[int] = None
    name: str
    description: Optional[str] = None
    is_mvp: bool = False
    priority: Optional[int] = None


class RoadmapItem(ORMModel):
    id: int
    project_id: int
    feature_id: int
    label: str
    target_quarter: Optional[str] = None
    milestone: Optional[str] = None
    priority: Optional[int] = None
    dependencies: Optional[list] = None


class RoadmapItemCreate(BaseModel):
    project_id: int
    feature_id: int
    label: str
    target_quarter: Optional[str] = None
    milestone: Optional[str] = None
    priority: Optional[int] = None
    dependencies: Optional[list] = None


class Sprint(ORMModel):
    id: int
    project_id: int
    name: str
    goal: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    capacity_points: Optional[float] = None
    status: SprintStatus


class SprintCreate(BaseModel):
    project_id: int
    name: str
    goal: Optional[str] = None
    start_date: Optional[date] = None
    end_date: Optional[date] = None
    capacity_points: Optional[float] = None


class Task(ORMModel):
    id: int
    sprint_id: int
    feature_id: Optional[int] = None
    title: str
    description: Optional[str] = None
    assignee: Optional[str] = None
    estimate_points: Optional[float] = None
    status: TaskStatus
    acceptance_criteria: Optional[list] = None
    test_notes: Optional[str] = None


class TaskCreate(BaseModel):
    sprint_id: int
    feature_id: Optional[int] = None
    title: str
    description: Optional[str] = None
    assignee: Optional[str] = None
    estimate_points: Optional[float] = None
    status: TaskStatus = TaskStatus.TODO
    acceptance_criteria: Optional[list] = None
    test_notes: Optional[str] = None


class MetricSnapshot(ORMModel):
    id: int
    project_id: int
    sprint_id: Optional[int] = None
    as_of: datetime
    velocity: Optional[float] = None
    throughput: Optional[float] = None
    defect_rate: Optional[float] = None
    cycle_time_days: Optional[float] = None
    wip_count: Optional[int] = None
    extra: Optional[dict] = None


class MetricSnapshotCreate(BaseModel):
    project_id: int
    sprint_id: Optional[int] = None
    as_of: datetime
    velocity: Optional[float] = None
    throughput: Optional[float] = None
    defect_rate: Optional[float] = None
    cycle_time_days: Optional[float] = None
    wip_count: Optional[int] = None
    extra: Optional[dict] = None


class Scenario(ORMModel):
    id: int
    project_id: int
    name: str
    description: Optional[str] = None
    status: ScenarioStatus
    is_active: bool
    baseline_scenario_id: Optional[int] = None
    input_parameters: Optional[dict] = None
    results: Optional[dict] = None


class ScenarioCreate(BaseModel):
    project_id: int
    name: str
    description: Optional[str] = None
    status: ScenarioStatus = ScenarioStatus.EXPERIMENT
    is_active: bool = True
    baseline_scenario_id: Optional[int] = None
    input_parameters: Optional[dict] = None

