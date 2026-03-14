Strategic Project Planner Agent - Backend
=========================================

Python FastAPI backend with LangGraph-based multi-agent orchestration
for the Strategic Project Planner Agent (SPPA).

## Running locally

1. Create and activate a virtual environment (optional but recommended).
2. Install dependencies (using Poetry or pip):

   - With Poetry:
     - `poetry install`
     - `poetry run uvicorn app.main:app --reload`

   - With pip:
     - `pip install -r requirements.txt`
     - `uvicorn app.main:app --reload`

3. The API will be available at `http://localhost:8000`.

## High-level structure

- `app/main.py` - FastAPI app, routes, and startup hooks.
- `app/core` - Configuration, settings, and shared utilities.
- `app/models` - Pydantic and ORM models (projects, strategies, PRDs, etc.).
- `app/agents` - LangGraph agents (strategy, research, PRD, planning, analytics, risk, memory, simulation).
- `app/graphs` - Composed LangGraph workflows (Idea → Strategy → PRD, etc.).
- `app/schemas` - API-facing request/response models.
- `app/services` - Application services (e.g., persistence, analytics).

