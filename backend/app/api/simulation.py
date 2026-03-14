from fastapi import APIRouter

from app.agents.analytics import AnalyticsAgent
from app.agents.simulation import SimulationAgent
from app.agents.interfaces import AnalyticsAgentOutput, SimulationAgentInput
from app.graphs.idea_to_execution import IDEA_TO_EXECUTION_GRAPH
from app.schemas.core import Project, Scenario, ScenarioCreate
from app.schemas.planning import IdeaToExecutionRequest
from app.schemas.simulation import SimulationRequest, SimulationResponse


router = APIRouter(prefix="/api/v1/simulation", tags=["simulation"])

analytics_agent = AnalyticsAgent()
simulation_agent = SimulationAgent()


@router.post("/run", response_model=SimulationResponse)
async def run_simulation(payload: SimulationRequest) -> SimulationResponse:
    planning_request = IdeaToExecutionRequest(
        project=payload.project,
        idea=payload.idea,
        constraints=payload.constraints,
    )

    project = Project(
        id=0,
        name=planning_request.project.name,
        description=planning_request.project.description,
        goal=planning_request.project.goal,
        time_horizon_start=planning_request.project.time_horizon_start,
        time_horizon_end=planning_request.project.time_horizon_end,
        budget=planning_request.project.budget,
        owner=planning_request.project.owner,
        status="draft",
    )

    initial_state = {
        "project": project,
        "idea": planning_request.idea,
        "constraints": planning_request.constraints or {},
    }

    final_state = await IDEA_TO_EXECUTION_GRAPH.ainvoke(initial_state)

    analytics_summary = final_state.get("analytics_summary") or {}
    baseline_metrics = AnalyticsAgentOutput(
        summary=analytics_summary.get("summary") or {},
        forecasts=analytics_summary.get("forecasts") or {},
    )

    input_parameters = {
        "question": payload.scenario.question,
    }
    if payload.scenario.budget_change_percent is not None:
        input_parameters["budget_change_percent"] = payload.scenario.budget_change_percent
    if payload.scenario.headcount_change_percent is not None:
        input_parameters["headcount_change_percent"] = payload.scenario.headcount_change_percent

    scenario = Scenario(
        id=0,
        project_id=project.id,
        name=payload.scenario.question,
        description=None,
        status="experiment",
        is_active=True,
        baseline_scenario_id=None,
        input_parameters=input_parameters,
        results=None,
    )

    sim_result = await simulation_agent.run(
        SimulationAgentInput(
            project=project,
            baseline_metrics=baseline_metrics,
            scenario=scenario,
        )
    )

    return SimulationResponse(
        project=project,
        scenario=sim_result.scenario,
        deltas=sim_result.deltas,
        narrative=sim_result.narrative,
        analytics_summary=analytics_summary,
    )

