from __future__ import annotations

from typing import Dict, List

from app.agents.interfaces import RiskAgentInput, RiskAgentOutput


class RiskAgent:
    """Identifies basic schedule and load risks from sprint and task data."""

    name = "risk_agent"

    async def run(self, data: RiskAgentInput) -> RiskAgentOutput:
        risks: List[Dict[str, str]] = []
        assignee_load: Dict[str, float] = {}

        for task in data.tasks:
            if task.assignee:
                assignee_load[task.assignee] = assignee_load.get(task.assignee, 0.0) + (
                    task.estimate_points or 0.0
                )

        overloaded = [a for a, pts in assignee_load.items() if pts > 20.0]
        if overloaded:
            risks.append(
                {
                    "type": "capacity",
                    "message": f"Overloaded team members detected: {', '.join(overloaded)}",
                }
            )

        recommendations: List[str] = []
        if overloaded:
            recommendations.append("Rebalance work away from overloaded team members.")

        return RiskAgentOutput(risks=risks, recommendations=recommendations)

