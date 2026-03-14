from __future__ import annotations

from typing import Dict, List, Optional

from pydantic import BaseModel, Field

from app.schemas.core import (
    Feature,
    PRD,
    Project,
    ProjectCreate,
    Sprint,
    Task,
)


class IdeaToExecutionRequest(BaseModel):
    project: ProjectCreate
    idea: str = Field(..., description="High-level product idea or request.")
    constraints: Dict[str, object] | None = None


class IdeaToExecutionResponse(BaseModel):
    project: Project
    strategy: Dict[str, object]
    prd: PRD
    features: List[Feature]
    sprints: List[Sprint]
    tasks: List[Task]
    analytics_summary: Dict[str, object] | None = None
    risks: List[Dict[str, object]] | None = None

