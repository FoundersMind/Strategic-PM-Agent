from __future__ import annotations

import enum
from datetime import date, datetime
from typing import List, Optional

from sqlalchemy import (
    Boolean,
    Date,
    DateTime,
    Enum,
    Float,
    ForeignKey,
    Integer,
    JSON,
    String,
    Text,
)
from sqlalchemy.orm import Mapped, mapped_column, relationship

from app.db.base import Base, IDMixin, TimestampMixin


class ProjectStatus(str, enum.Enum):
    DRAFT = "draft"
    ACTIVE = "active"
    ON_HOLD = "on_hold"
    COMPLETED = "completed"
    CANCELLED = "cancelled"


class SprintStatus(str, enum.Enum):
    PLANNED = "planned"
    IN_PROGRESS = "in_progress"
    COMPLETE = "complete"
    CANCELLED = "cancelled"


class TaskStatus(str, enum.Enum):
    TODO = "todo"
    IN_PROGRESS = "in_progress"
    BLOCKED = "blocked"
    DONE = "done"


class FeatureStatus(str, enum.Enum):
    PLANNED = "planned"
    IN_PROGRESS = "in_progress"
    SHIPPED = "shipped"
    DEPRECATED = "deprecated"


class ScenarioStatus(str, enum.Enum):
    BASELINE = "baseline"
    EXPERIMENT = "experiment"


class Project(Base, IDMixin, TimestampMixin):
    __tablename__ = "projects"

    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text())
    goal: Mapped[Optional[str]] = mapped_column(Text())
    time_horizon_start: Mapped[Optional[date]] = mapped_column(Date())
    time_horizon_end: Mapped[Optional[date]] = mapped_column(Date())
    budget: Mapped[Optional[float]] = mapped_column(Float())
    owner: Mapped[Optional[str]] = mapped_column(String(255))
    status: Mapped[ProjectStatus] = mapped_column(
        Enum(ProjectStatus, name="project_status"),
        default=ProjectStatus.DRAFT,
        nullable=False,
    )

    ideas: Mapped[List["Idea"]] = relationship(back_populates="project", cascade="all, delete-orphan")
    strategies: Mapped[List["StrategyDoc"]] = relationship(back_populates="project", cascade="all, delete-orphan")
    prds: Mapped[List["PRD"]] = relationship(back_populates="project", cascade="all, delete-orphan")
    features: Mapped[List["Feature"]] = relationship(back_populates="project", cascade="all, delete-orphan")
    roadmaps: Mapped[List["RoadmapItem"]] = relationship(back_populates="project", cascade="all, delete-orphan")
    sprints: Mapped[List["Sprint"]] = relationship(back_populates="project", cascade="all, delete-orphan")
    metric_snapshots: Mapped[List["MetricSnapshot"]] = relationship(
        back_populates="project",
        cascade="all, delete-orphan",
    )
    scenarios: Mapped[List["Scenario"]] = relationship(back_populates="project", cascade="all, delete-orphan")


class Idea(Base, IDMixin, TimestampMixin):
    __tablename__ = "ideas"

    project_id: Mapped[int] = mapped_column(ForeignKey("projects.id"), nullable=False)
    title: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text())
    submitted_by: Mapped[Optional[str]] = mapped_column(String(255))

    project: Mapped["Project"] = relationship(back_populates="ideas")


class StrategyDoc(Base, IDMixin, TimestampMixin):
    __tablename__ = "strategy_docs"

    project_id: Mapped[int] = mapped_column(ForeignKey("projects.id"), nullable=False)
    idea_id: Mapped[Optional[int]] = mapped_column(ForeignKey("ideas.id"))

    icp: Mapped[Optional[str]] = mapped_column(Text())
    problem_statement: Mapped[Optional[str]] = mapped_column(Text())
    swot: Mapped[Optional[dict]] = mapped_column(JSON())
    positioning: Mapped[Optional[str]] = mapped_column(Text())
    monetization_model: Mapped[Optional[str]] = mapped_column(Text())
    key_risks: Mapped[Optional[str]] = mapped_column(Text())

    project: Mapped["Project"] = relationship(back_populates="strategies")
    idea: Mapped[Optional["Idea"]] = relationship()
    prds: Mapped[List["PRD"]] = relationship(back_populates="strategy", cascade="all, delete-orphan")


class PRD(Base, IDMixin, TimestampMixin):
    __tablename__ = "prds"

    project_id: Mapped[int] = mapped_column(ForeignKey("projects.id"), nullable=False)
    strategy_id: Mapped[Optional[int]] = mapped_column(ForeignKey("strategy_docs.id"))

    title: Mapped[str] = mapped_column(String(255), nullable=False)
    goals: Mapped[Optional[str]] = mapped_column(Text())
    non_goals: Mapped[Optional[str]] = mapped_column(Text())
    user_stories: Mapped[Optional[list]] = mapped_column(JSON())
    acceptance_criteria: Mapped[Optional[list]] = mapped_column(JSON())
    metrics: Mapped[Optional[list]] = mapped_column(JSON())
    constraints: Mapped[Optional[str]] = mapped_column(Text())

    project: Mapped["Project"] = relationship(back_populates="prds")
    strategy: Mapped[Optional["StrategyDoc"]] = relationship(back_populates="prds")
    features: Mapped[List["Feature"]] = relationship(back_populates="prd", cascade="all, delete-orphan")


class Feature(Base, IDMixin, TimestampMixin):
    __tablename__ = "features"

    project_id: Mapped[int] = mapped_column(ForeignKey("projects.id"), nullable=False)
    prd_id: Mapped[Optional[int]] = mapped_column(ForeignKey("prds.id"))

    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text())
    is_mvp: Mapped[bool] = mapped_column(Boolean(), default=False, nullable=False)
    priority: Mapped[Optional[int]] = mapped_column(Integer())
    status: Mapped[FeatureStatus] = mapped_column(
        Enum(FeatureStatus, name="feature_status"),
        default=FeatureStatus.PLANNED,
        nullable=False,
    )

    project: Mapped["Project"] = relationship(back_populates="features")
    prd: Mapped[Optional["PRD"]] = relationship(back_populates="features")
    roadmap_items: Mapped[List["RoadmapItem"]] = relationship(back_populates="feature", cascade="all, delete-orphan")
    tasks: Mapped[List["Task"]] = relationship(back_populates="feature")


class RoadmapItem(Base, IDMixin, TimestampMixin):
    __tablename__ = "roadmap_items"

    project_id: Mapped[int] = mapped_column(ForeignKey("projects.id"), nullable=False)
    feature_id: Mapped[int] = mapped_column(ForeignKey("features.id"), nullable=False)

    label: Mapped[str] = mapped_column(String(255), nullable=False)
    target_quarter: Mapped[Optional[str]] = mapped_column(String(16))
    milestone: Mapped[Optional[str]] = mapped_column(Text())
    priority: Mapped[Optional[int]] = mapped_column(Integer())
    dependencies: Mapped[Optional[list]] = mapped_column(JSON())

    project: Mapped["Project"] = relationship(back_populates="roadmaps")
    feature: Mapped["Feature"] = relationship(back_populates="roadmap_items")


class Sprint(Base, IDMixin, TimestampMixin):
    __tablename__ = "sprints"

    project_id: Mapped[int] = mapped_column(ForeignKey("projects.id"), nullable=False)

    name: Mapped[str] = mapped_column(String(255), nullable=False)
    goal: Mapped[Optional[str]] = mapped_column(Text())
    start_date: Mapped[Optional[date]] = mapped_column(Date())
    end_date: Mapped[Optional[date]] = mapped_column(Date())
    capacity_points: Mapped[Optional[float]] = mapped_column(Float())
    status: Mapped[SprintStatus] = mapped_column(
        Enum(SprintStatus, name="sprint_status"),
        default=SprintStatus.PLANNED,
        nullable=False,
    )

    project: Mapped["Project"] = relationship(back_populates="sprints")
    tasks: Mapped[List["Task"]] = relationship(back_populates="sprint", cascade="all, delete-orphan")
    metric_snapshots: Mapped[List["MetricSnapshot"]] = relationship(
        back_populates="sprint",
        cascade="all, delete-orphan",
    )


class Task(Base, IDMixin, TimestampMixin):
    __tablename__ = "tasks"

    sprint_id: Mapped[int] = mapped_column(ForeignKey("sprints.id"), nullable=False)
    feature_id: Mapped[Optional[int]] = mapped_column(ForeignKey("features.id"))

    title: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text())
    assignee: Mapped[Optional[str]] = mapped_column(String(255))
    estimate_points: Mapped[Optional[float]] = mapped_column(Float())
    status: Mapped[TaskStatus] = mapped_column(
        Enum(TaskStatus, name="task_status"),
        default=TaskStatus.TODO,
        nullable=False,
    )
    acceptance_criteria: Mapped[Optional[list]] = mapped_column(JSON())
    test_notes: Mapped[Optional[str]] = mapped_column(Text())

    sprint: Mapped["Sprint"] = relationship(back_populates="tasks")
    feature: Mapped[Optional["Feature"]] = relationship(back_populates="tasks")


class MetricSnapshot(Base, IDMixin, TimestampMixin):
    __tablename__ = "metric_snapshots"

    project_id: Mapped[int] = mapped_column(ForeignKey("projects.id"), nullable=False)
    sprint_id: Mapped[Optional[int]] = mapped_column(ForeignKey("sprints.id"))

    as_of: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    velocity: Mapped[Optional[float]] = mapped_column(Float())
    throughput: Mapped[Optional[float]] = mapped_column(Float())
    defect_rate: Mapped[Optional[float]] = mapped_column(Float())
    cycle_time_days: Mapped[Optional[float]] = mapped_column(Float())
    wip_count: Mapped[Optional[int]] = mapped_column(Integer())
    extra: Mapped[Optional[dict]] = mapped_column(JSON())

    project: Mapped["Project"] = relationship(back_populates="metric_snapshots")
    sprint: Mapped[Optional["Sprint"]] = relationship(back_populates="metric_snapshots")


class Scenario(Base, IDMixin, TimestampMixin):
    __tablename__ = "scenarios"

    project_id: Mapped[int] = mapped_column(ForeignKey("projects.id"), nullable=False)

    name: Mapped[str] = mapped_column(String(255), nullable=False)
    description: Mapped[Optional[str]] = mapped_column(Text())
    status: Mapped[ScenarioStatus] = mapped_column(
        Enum(ScenarioStatus, name="scenario_status"),
        default=ScenarioStatus.EXPERIMENT,
        nullable=False,
    )
    is_active: Mapped[bool] = mapped_column(Boolean(), default=True, nullable=False)
    baseline_scenario_id: Mapped[Optional[int]] = mapped_column(ForeignKey("scenarios.id"))

    input_parameters: Mapped[Optional[dict]] = mapped_column(JSON())
    results: Mapped[Optional[dict]] = mapped_column(JSON())

    project: Mapped["Project"] = relationship(back_populates="scenarios")
    baseline_scenario: Mapped[Optional["Scenario"]] = relationship(remote_side="Scenario.id")

