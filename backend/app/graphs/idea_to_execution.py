from __future__ import annotations

from typing import Dict, List, TypedDict

from langgraph.graph import END, StateGraph

from app.agents.analytics import AnalyticsAgent
from app.agents.market_research import MarketResearchAgent
from app.agents.planning import EngineeringPlannerAgent
from app.agents.prd import PRDAgent
from app.agents.risk import RiskAgent
from app.agents.strategy import StrategyAgent
from app.schemas.core import Feature, PRD, Project, Sprint, Task


class IdeaToExecutionState(TypedDict, total=False):
    project: Project
    idea: str
    constraints: Dict[str, object]

    strategy: Dict[str, object]
    prd: PRD
    features: List[Feature]
    sprints: List[Sprint]
    tasks: List[Task]
    analytics_summary: Dict[str, object]
    risks: List[Dict[str, object]]


strategy_agent = StrategyAgent()
market_research_agent = MarketResearchAgent()
prd_agent = PRDAgent()
planner_agent = EngineeringPlannerAgent()
analytics_agent = AnalyticsAgent()
risk_agent = RiskAgent()


async def strategy_node(state: IdeaToExecutionState) -> IdeaToExecutionState:
    from app.agents.interfaces import StrategyAgentInput

    result = await strategy_agent.run(
        StrategyAgentInput(
            project=state["project"],
            idea=state["idea"],
            constraints=state.get("constraints"),
        )
    )
    state["strategy"] = result.strategy
    return state


async def market_research_node(state: IdeaToExecutionState) -> IdeaToExecutionState:
    from app.agents.interfaces import MarketResearchAgentInput

    result = await market_research_agent.run(
        MarketResearchAgentInput(
            project=state["project"],
            idea=state["idea"],
            strategy=state["strategy"],
        )
    )
    state["strategy"] = result.enriched_strategy
    return state


async def prd_node(state: IdeaToExecutionState) -> IdeaToExecutionState:
    from app.agents.interfaces import PRDAgentInput

    result = await prd_agent.run(
        PRDAgentInput(
            project=state["project"],
            strategy=state["strategy"],
        )
    )
    state["prd"] = result.prd
    state["features"] = result.features
    return state


async def planning_node(state: IdeaToExecutionState) -> IdeaToExecutionState:
    from app.agents.interfaces import EngineeringPlannerAgentInput

    result = await planner_agent.run(
        EngineeringPlannerAgentInput(
            project=state["project"],
            prd=state["prd"],
            features=state["features"],
            existing_sprints=[],
            team_skills=None,
        )
    )
    state["sprints"] = result.sprints
    state["tasks"] = result.tasks
    return state


async def analytics_and_risk_node(state: IdeaToExecutionState) -> IdeaToExecutionState:
    from app.agents.interfaces import AnalyticsAgentInput, RiskAgentInput

    analytics_result = await analytics_agent.run(
        AnalyticsAgentInput(
            project=state["project"],
            sprints=state["sprints"],
            tasks=state["tasks"],
            metrics=[],
        )
    )
    risk_result = await risk_agent.run(
        RiskAgentInput(
            project=state["project"],
            sprints=state["sprints"],
            tasks=state["tasks"],
            metrics=[],
        )
    )
    state["analytics_summary"] = {
        "summary": analytics_result.summary,
        "forecasts": analytics_result.forecasts,
    }
    state["risks"] = risk_result.risks
    return state


def build_idea_to_execution_graph() -> StateGraph:
    graph = StateGraph(IdeaToExecutionState)

    # Node names must not match state keys (e.g. "strategy", "prd")
    graph.add_node("strategy_agent", strategy_node)
    graph.add_node("market_research", market_research_node)
    graph.add_node("prd_agent", prd_node)
    graph.add_node("planning", planning_node)
    graph.add_node("analytics_and_risk", analytics_and_risk_node)

    graph.set_entry_point("strategy_agent")
    graph.add_edge("strategy_agent", "market_research")
    graph.add_edge("market_research", "prd_agent")
    graph.add_edge("prd_agent", "planning")
    graph.add_edge("planning", "analytics_and_risk")
    graph.add_edge("analytics_and_risk", END)

    return graph


IDEA_TO_EXECUTION_GRAPH = build_idea_to_execution_graph().compile()

