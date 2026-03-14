from __future__ import annotations

from typing import List

from app.agents.interfaces import PRDAgentInput, PRDAgentOutput
from app.schemas.core import Feature, PRD


class PRDAgent:
    """Generates a rough PRD and feature list from a strategy."""

    name = "prd_agent"

    async def run(self, data: PRDAgentInput) -> PRDAgentOutput:
        strategy = data.strategy
        title = f"PRD for {data.project.name}"
        goals = f"High-level goals derived from strategy problem statement: {strategy.get('problem_statement', '')}"

        prd = PRD(
            id=0,
            project_id=data.project.id,
            strategy_id=None,
            title=title,
            goals=goals,
            non_goals=None,
            user_stories=[],
            acceptance_criteria=[],
            metrics=[],
            constraints=strategy.get("constraints"),
        )

        features: List[Feature] = [
            Feature(
                id=0,
                project_id=data.project.id,
                prd_id=0,
                name="MVP Feature 1",
                description="Placeholder MVP feature derived from strategy.",
                is_mvp=True,
                priority=1,
                status="planned",  # coerced into FeatureStatus by Pydantic
            )
        ]

        return PRDAgentOutput(prd=prd, features=features)

