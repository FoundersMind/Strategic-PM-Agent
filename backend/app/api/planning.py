from fastapi import APIRouter

from app.graphs.idea_to_execution import IDEA_TO_EXECUTION_GRAPH
from app.schemas.core import Project
from app.schemas.planning import IdeaToExecutionRequest, IdeaToExecutionResponse
from app.schemas.tickets import TicketExportResponse, tasks_to_tickets


router = APIRouter(prefix="/api/v1/planning", tags=["planning"])


@router.post("/idea-to-execution", response_model=IdeaToExecutionResponse)
async def idea_to_execution(payload: IdeaToExecutionRequest) -> IdeaToExecutionResponse:
    project = Project(
        id=0,
        name=payload.project.name,
        description=payload.project.description,
        goal=payload.project.goal,
        time_horizon_start=payload.project.time_horizon_start,
        time_horizon_end=payload.project.time_horizon_end,
        budget=payload.project.budget,
        owner=payload.project.owner,
        status="draft",
    )

    initial_state = {
        "project": project,
        "idea": payload.idea,
        "constraints": payload.constraints or {},
    }

    final_state = await IDEA_TO_EXECUTION_GRAPH.ainvoke(initial_state)

    return IdeaToExecutionResponse(
        project=final_state["project"],
        strategy=final_state["strategy"],
        prd=final_state["prd"],
        features=final_state["features"],
        sprints=final_state["sprints"],
        tasks=final_state["tasks"],
        analytics_summary=final_state.get("analytics_summary"),
        risks=final_state.get("risks"),
    )


@router.post("/idea-to-execution/tickets", response_model=TicketExportResponse)
async def idea_to_execution_tickets(payload: IdeaToExecutionRequest) -> TicketExportResponse:
    result = await idea_to_execution(payload)
    return tasks_to_tickets(result.tasks)

