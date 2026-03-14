from __future__ import annotations

from typing import Any, Dict

from app.agents.interfaces import ArchitectureAgentInput, ArchitectureAgentOutput


class ArchitectureAgent:
    """Suggests a coarse-grained technical architecture for the PRD."""

    name = "architecture_agent"

    async def run(self, data: ArchitectureAgentInput) -> ArchitectureAgentOutput:
        overview: Dict[str, Any] = {
            "proposal": "High-level service and data-flow diagram placeholder.",
            "notes": "Replace with LLM-generated architecture aligned to org standards.",
        }
        return ArchitectureAgentOutput(architecture_overview=overview)

