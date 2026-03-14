from __future__ import annotations

from typing import Any, Dict

from app.agents.interfaces import (
    StrategyAgentInput,
    StrategyAgentOutput,
)


class StrategyAgent:
    """Turns a raw idea into a structured high-level strategy.

    This is a lightweight, non-LLM placeholder implementation that can later be
    replaced with an LLM-backed agent.
    """

    name = "strategy_agent"

    async def run(self, data: StrategyAgentInput) -> StrategyAgentOutput:
        # Simple heuristic scaffold; real implementation will call an LLM.
        strategy: Dict[str, Any] = {
            "icp": f"Initial ICP hypothesis for project '{data.project.name}' based on idea: {data.idea}",
            "problem_statement": f"Refined problem statement derived from idea: {data.idea}",
            "positioning": "Initial positioning stub.",
            "monetization_model": "Monetization model to be refined.",
            "key_risks": "Key risks to be elaborated.",
            "constraints": data.constraints or {},
        }
        return StrategyAgentOutput(strategy=strategy)

