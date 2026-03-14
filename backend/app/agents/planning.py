from __future__ import annotations

from datetime import date, timedelta
from typing import Dict, List, Optional

from app.agents.interfaces import (
    EngineeringPlannerAgentInput,
    EngineeringPlannerAgentOutput,
)
from app.schemas.core import Sprint, Task


class EngineeringPlannerAgent:
    """Creates a basic sprint plan and task list from features.

    This is a deterministic placeholder; real logic will leverage LLMs and team data.
    """

    name = "engineering_planner_agent"

    async def run(self, data: EngineeringPlannerAgentInput) -> EngineeringPlannerAgentOutput:
        start_date = data.existing_sprints[-1].end_date if data.existing_sprints else date.today()
        if start_date is None:
            start_date = date.today()
        end_date = start_date + timedelta(days=14)

        sprint = Sprint(
            id=0,
            project_id=data.project.id,
            name="Sprint 1",
            goal="Initial MVP implementation sprint.",
            start_date=start_date,
            end_date=end_date,
            capacity_points=40.0,
            status="planned",
        )

        tasks: List[Task] = []

        team_skills: Dict[str, Dict[str, float]] = {}
        if data.team_skills:
            for member_name, info in data.team_skills.items():
                skills = info.get("skills") if isinstance(info, dict) else None
                if isinstance(skills, dict):
                    team_skills[member_name] = {
                        str(skill): float(weight) for skill, weight in skills.items()
                    }

        def choose_assignee(feature_name: str) -> Optional[str]:
            if not team_skills:
                return None
            best_member = None
            best_score = -1.0
            for member, skills in team_skills.items():
                score = 0.0
                for skill, weight in skills.items():
                    if skill.lower() in feature_name.lower():
                        score += weight
                if score > best_score:
                    best_score = score
                    best_member = member
            return best_member

        for idx, feature in enumerate(data.features, start=1):
            assignee = choose_assignee(feature.name)
            tasks.append(
                Task(
                    id=0,
                    sprint_id=sprint.id,
                    feature_id=feature.id,
                    title=f"Implement {feature.name}",
                    description=feature.description,
                    assignee=assignee,
                    estimate_points=5.0,
                    status="todo",
                    acceptance_criteria=[],
                    test_notes=None,
                )
            )

        return EngineeringPlannerAgentOutput(sprints=[sprint], tasks=tasks)

