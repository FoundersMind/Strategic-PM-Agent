from __future__ import annotations

from typing import Any, Dict, List

from app.schemas.tickets import TicketExportResponse


def build_jira_bulk_payload(export: TicketExportResponse) -> Dict[str, Any]:
    """Convert ticket export data into a Jira-style bulk create payload.

    This does not call Jira; it only prepares the JSON body that could be
    sent to Jira's REST API by an external caller.
    """

    issues: List[Dict[str, Any]] = []
    for item in export.tickets:
        fields: Dict[str, Any] = {
            "summary": item.summary,
            "description": item.description or "",
        }
        if item.story_points is not None:
            fields["customfield_story_points"] = item.story_points
        if item.assignee:
            fields["assignee"] = {"name": item.assignee}

        issues.append({"fields": fields})

    return {"issues": issues}

