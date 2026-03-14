from fastapi import APIRouter, Depends

from app.api.planning import idea_to_execution
from app.core.security import get_api_key
from app.schemas.planning import IdeaToExecutionRequest
from app.schemas.tickets import TicketExportResponse, tasks_to_tickets
from app.integrations.jira import build_jira_bulk_payload


router = APIRouter(
    prefix="/api/v1/integrations",
    tags=["integrations"],
    dependencies=[Depends(get_api_key)],
)


@router.post("/jira/preview", response_model=dict)
async def preview_jira_payload(payload: IdeaToExecutionRequest) -> dict:
    """Return a Jira-style bulk create payload for the planned tasks.

    This does not contact Jira; it simply transforms the task data into a
    JSON body that could be sent to Jira by a separate client.
    """

    planning_result = await idea_to_execution(payload)
    tickets: TicketExportResponse = tasks_to_tickets(planning_result.tasks)
    return build_jira_bulk_payload(tickets)

