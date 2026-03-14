from __future__ import annotations

from typing import Any, Dict

from app.agents.interfaces import (
    MarketResearchAgentInput,
    MarketResearchAgentOutput,
)


class MarketResearchAgent:
    """Enriches strategy with basic market and competitor insights.

    Placeholder implementation; later this can call web-search or internal data sources.
    """

    name = "market_research_agent"

    async def run(self, data: MarketResearchAgentInput) -> MarketResearchAgentOutput:
        market_insights: Dict[str, Any] = {
            "competitors": [],
            "opportunities": [],
            "threats": [],
            "notes": "Market research placeholder; integrate external research later.",
        }
        enriched_strategy = dict(data.strategy)
        enriched_strategy["market_insights"] = market_insights
        return MarketResearchAgentOutput(
            enriched_strategy=enriched_strategy,
            market_insights=market_insights,
        )

