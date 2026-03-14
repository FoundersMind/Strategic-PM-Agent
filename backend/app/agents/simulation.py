from __future__ import annotations

from typing import Dict

from app.agents.interfaces import SimulationAgentInput, SimulationAgentOutput


class SimulationAgent:
    """Runs a basic what-if simulation based on analytics output and scenario inputs."""

    name = "simulation_agent"

    async def run(self, data: SimulationAgentInput) -> SimulationAgentOutput:
        base_velocity = data.baseline_metrics.summary.get("velocity_points", 0.0)
        params = data.scenario.input_parameters or {}
        budget_change = float(params.get("budget_change_percent", 0.0))
        headcount_change = float(params.get("headcount_change_percent", 0.0))

        velocity_multiplier = 1.0 + headcount_change / 100.0
        new_velocity = base_velocity * velocity_multiplier

        deltas: Dict[str, float] = {
            "base_velocity": float(base_velocity),
            "new_velocity": float(new_velocity),
            "velocity_delta": float(new_velocity - base_velocity),
            "budget_change_percent": budget_change,
            "headcount_change_percent": headcount_change,
        }

        narrative = (
            "This is a simplified scenario projection. Changes in headcount adjust "
            "effective velocity linearly; budget changes are recorded but not yet "
            "propagated into delivery forecasts."
        )

        return SimulationAgentOutput(scenario=data.scenario, deltas=deltas, narrative=narrative)

