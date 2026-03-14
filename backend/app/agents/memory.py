from __future__ import annotations

from app.agents.interfaces import MemoryAgentInput, MemoryAgentOutput


class MemoryAgent:
    """Placeholder memory agent.

    For now this does not persist to a real store; it simply acknowledges the write.
    """

    name = "memory_agent"

    async def run(self, data: MemoryAgentInput) -> MemoryAgentOutput:
        # Wire to a real DB/vector store later.
        return MemoryAgentOutput(stored=True, reference_id=None)

