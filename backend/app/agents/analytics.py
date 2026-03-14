from __future__ import annotations

from typing import Dict

from app.agents.interfaces import AnalyticsAgentInput, AnalyticsAgentOutput


class AnalyticsAgent:
    """Computes simple velocity and forecast summaries from sprint/task data."""

    name = "analytics_agent"

    async def run(self, data: AnalyticsAgentInput) -> AnalyticsAgentOutput:
        total_points = sum(t.estimate_points or 0 for t in data.tasks)
        completed_points = sum(
            t.estimate_points or 0 for t in data.tasks if t.status == "done"
        )
        velocity = completed_points

        summary: Dict[str, float] = {
            "total_points": float(total_points),
            "completed_points": float(completed_points),
            "velocity_points": float(velocity),
        }

        forecasts: Dict[str, float] = {
            "remaining_points": float(total_points - completed_points),
        }

        return AnalyticsAgentOutput(summary=summary, forecasts=forecasts)

