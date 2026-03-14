from __future__ import annotations

from typing import List, Optional

from pydantic import BaseModel

from app.schemas.core import Task


class TicketExportItem(BaseModel):
  summary: str
  description: Optional[str] = None
  assignee: Optional[str] = None
  story_points: Optional[float] = None
  feature_id: Optional[int] = None


class TicketExportResponse(BaseModel):
  tickets: List[TicketExportItem]
  csv: str


def tasks_to_tickets(tasks: list[Task]) -> TicketExportResponse:
  items: list[TicketExportItem] = []
  for task in tasks:
    items.append(
      TicketExportItem(
        summary=task.title,
        description=task.description,
        assignee=task.assignee,
        story_points=task.estimate_points,
        feature_id=task.feature_id,
      )
    )

  header = "Summary,Description,Assignee,Story Points,Feature ID"
  rows: list[str] = [header]
  for t in items:
    row = [
      (t.summary or "").replace('"', '""'),
      (t.description or "").replace('"', '""'),
      (t.assignee or "").replace('"', '""'),
      "" if t.story_points is None else str(t.story_points),
      "" if t.feature_id is None else str(t.feature_id),
    ]
    rows.append(",".join(f'"{value}"' for value in row))

  csv_content = "\n".join(rows)
  return TicketExportResponse(tickets=items, csv=csv_content)

