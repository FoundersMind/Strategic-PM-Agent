# Strategic Project Planner Agent (SPPA)

**AI-powered planning system that turns product ideas into strategy, PRDs, execution plans, and scenario simulations—using a multi-agent architecture.**

SPPA acts as an AI Chief Product Officer, Program Manager, and Sprint Planner in one: you describe an initiative, and specialized agents produce strategy (ICP, SWOT, positioning), a PRD, feature breakdown, sprint plan with story points, velocity analytics, risk signals, and “what-if” scenario projections—all in a single dashboard.

---

## Table of Contents

- [Features](#features)
- [AI & Multi-Agent Architecture](#ai--multi-agent-architecture)
- [Tech Stack](#tech-stack)
- [Quick Start](#quick-start)
- [Example Usage](#example-usage)
- [Using SPPA in Your Organization](#using-sppa-in-your-organization)
- [Project Structure](#project-structure)
- [API Overview](#api-overview)

---

## Features

| Capability | Description |
|------------|-------------|
| **Idea → Strategy** | Refines raw ideas into problem statements, ICP (Ideal Customer Profile), positioning, monetization, and key risks. |
| **Strategy → Execution** | Generates PRDs, feature lists, MVP scope, roadmap-style breakdown, and sprint plans with story points. |
| **Sprint & Tickets** | Assigns tasks by role/skill, suggests acceptance criteria, and exports Jira-ready tickets (JSON/CSV or bulk payload). |
| **Execution Analytics** | Tracks velocity, remaining points, and simple forecasts from the planned backlog. |
| **Scenario Simulation** | Answers “what if” questions (e.g. “Reduce budget by 20%”, “Add 10% headcount”) with velocity and delivery impact. |
| **Org-Level Insights** | Surfaces portfolio load, risk count, and executive-style recommendations. |

---

## AI & Multi-Agent Architecture

SPPA uses **LangGraph** to orchestrate multiple specialized agents in a single workflow. Each agent has a clear role and typed inputs/outputs (Pydantic).

```
User Idea → Strategy Agent → Market Research Agent → PRD Agent → Engineering Planner → Analytics & Risk → Response
```

| Agent | Role |
|-------|------|
| **Strategy Agent** | Idea → problem statement, ICP, positioning, monetization, risks. |
| **Market Research Agent** | Enriches strategy with market/competitor context (stub for web or API search). |
| **PRD Agent** | Strategy → structured PRD and feature list. |
| **Architecture Agent** | High-level technical architecture from PRD/features. |
| **Engineering Planner Agent** | Features → epics/stories, estimates, sprint allocation, optional skill-based assignment. |
| **Analytics Agent** | Velocity, throughput, remaining points, simple forecasts. |
| **Risk Agent** | Schedule/capacity risks (e.g. overloaded assignees), recommendations. |
| **Memory Agent** | Placeholder for persisting decisions and artifacts (DB/vector store). |
| **Simulation Agent** | “What-if” scenarios (budget/headcount changes) using baseline analytics; returns deltas and narrative. |

Orchestration is implemented as a **state graph**: each node is an agent step, and state (project, strategy, PRD, features, sprints, tasks, analytics, risks) flows along the edges. This makes it easy to add or reorder agents without rewriting the whole pipeline.

---

## Tech Stack

| Layer | Technologies |
|-------|--------------|
| **Backend** | Python, FastAPI, Uvicorn |
| **AI / Agents** | LangGraph, LangChain (langchain-core, langchain-openai) |
| **Models & API** | Pydantic, Pydantic Settings |
| **Data** | SQLAlchemy (ORM and schema for projects, PRDs, sprints, tasks, scenarios) |
| **Frontend** | HTML, CSS, JavaScript (static dashboard) |
| **Integrations** | Jira adapter (builds bulk-issue payloads from ticket export) |

---

## Quick Start

### Prerequisites

- **Python 3.10+** (3.11 or 3.12 recommended; 3.13 supported with updated dependencies)
- pip (or Poetry)

### 1. Backend

```bash
cd backend
python -m venv venv
venv\Scripts\activate          # Windows
# source venv/bin/activate     # macOS/Linux

pip install -r requirements.txt
uvicorn app.main:app --reload
```

API base: **http://localhost:8000**  
Health check: http://localhost:8000/health

### 2. Frontend

Open the dashboard in a browser:

- **Option A:** Double-click `frontend/index.html`, or open it via your file manager.  
- **Option B:** Serve the folder so the browser can call the API without CORS issues:

  ```bash
  cd frontend
  python -m http.server 8080
  ```

  Then open **http://localhost:8080**.

Keep the backend running while using the dashboard.

---

## Example Usage

### In the dashboard

1. **Project name:** e.g. `New Mobile App`
2. **Idea / problem statement:** e.g.  
   *“We want an app for busy parents to plan weekly meals and generate shopping lists. Target: families with kids 5–12. Must work offline and sync when online.”*
3. Click **Generate strategy & PRD**.  
   You get:
   - **Strategy:** ICP, problem statement, positioning, monetization, risks.
   - **PRD:** Title, goals, features (with MVP badge where relevant).
   - **Execution analytics:** Total points, completed points, velocity, remaining points.
   - **Org insights:** Portfolio load, risk count, executive note.

4. **Scenario simulation:** Enter a what-if question (e.g. “What if we reduce budget by 20%?”), optionally set **Budget change %** or **Headcount change %**, then **Run scenario**.  
   You get base vs new velocity and a short narrative.

### Via API (curl)

**Generate strategy + PRD + execution plan:**

```bash
curl -X POST http://localhost:8000/api/v1/planning/idea-to-execution \
  -H "Content-Type: application/json" \
  -d "{\"project\": {\"name\": \"New Mobile App\"}, \"idea\": \"App for busy parents to plan weekly meals and shopping lists. Target: families with kids 5-12. Offline-first, sync when online.\"}"
```

**Run a scenario:**

```bash
curl -X POST http://localhost:8000/api/v1/simulation/run \
  -H "Content-Type: application/json" \
  -d "{\"project\": {\"name\": \"New Mobile App\"}, \"idea\": \"Meal planning app for families.\", \"scenario\": {\"question\": \"What if we reduce budget by 20%?\", \"budget_change_percent\": -20, \"headcount_change_percent\": 0}}"
```

**Export tickets (Jira-style payload):**

```bash
curl -X POST http://localhost:8000/api/v1/planning/idea-to-execution/tickets \
  -H "Content-Type: application/json" \
  -d "{\"project\": {\"name\": \"New Mobile App\"}, \"idea\": \"Meal planning app for families.\"}"
```

Returns JSON with `tickets` (summary, description, assignee, story points) and a `csv` string. The **Jira preview** endpoint returns a bulk-create payload: `POST /api/v1/integrations/jira/preview` with the same body (and optional `X-API-Key` header when auth is enabled).

---

## Using SPPA in Your Organization

### Who it’s for

- **Product & program leaders** – Quickly go from idea to a first-pass strategy and PRD.  
- **Engineering managers / PMs** – Get a sprint-level plan and ticket export for backlogs or Jira.  
- **Executives** – Run what-if scenarios (budget, headcount) and see org-level load and risk signals.

### How you can use it

1. **Discovery and alignment**  
   Use the **Command Console** to paste a raw idea or problem statement. Share the generated strategy (ICP, positioning, risks) with stakeholders to align on scope and positioning before writing a full PRD.

2. **PRD and roadmap drafting**  
   Use the same flow to get a structured PRD and feature list. Treat it as a draft: edit in your own docs, then refine with the team. Re-run with a tighter idea to get a more focused PRD.

3. **Sprint planning and Jira**  
   Run the flow to get sprints and tasks. Use **Export tickets** (JSON/CSV) or **Jira preview** to push work into your tooling. Optionally add team/skill data in the API so the Engineering Planner can suggest assignees.

4. **Scenario planning**  
   Use **Scenario simulation** to answer questions like “What if we delay feature A?” or “What if we reduce budget by 20%?” Use the velocity deltas and narrative in planning or board discussions.

5. **Portfolio and risk view**  
   Use the **Org / leadership insights** (portfolio load, risk count, executive note) in status updates or leadership reviews. Today this is per-run; you can extend it to aggregate across multiple projects when you add persistence.

### Deployment options

- **Local / single user:** Run backend + frontend on your machine; use the dashboard and API from the same machine or LAN.  
- **Internal tool:** Deploy the FastAPI app behind your VPN or intranet; serve the frontend from the same host or a static server. Add auth (e.g. API key or SSO) and restrict CORS for production.  
- **Integration:** Call the REST API from your own UI, wiki, or automation (e.g. Slack, scripts) and embed strategy, PRDs, or ticket export into existing workflows.

---

## Project Structure

```
Strategic PM Agent/
├── README.md                 # This file
├── backend/
│   ├── app/
│   │   ├── main.py           # FastAPI app, CORS, routers
│   │   ├── api/              # REST routes (planning, simulation, integrations)
│   │   ├── agents/           # Strategy, PRD, Planning, Analytics, Risk, Simulation, etc.
│   │   ├── graphs/           # LangGraph workflow (idea → strategy → PRD → execution)
│   │   ├── models/           # SQLAlchemy ORM models
│   │   ├── schemas/          # Pydantic request/response and agent I/O
│   │   ├── core/             # Config, logging, security placeholder
│   │   ├── db/               # DB base and mixins
│   │   └── integrations/    # Jira adapter
│   ├── requirements.txt
│   └── README.md
└── frontend/
    ├── index.html            # Dashboard (command console, strategy, PRD, analytics, simulation)
    ├── styles.css
    └── app.js                # API calls and DOM updates
```

---

## API Overview

| Endpoint | Method | Purpose |
|----------|--------|---------|
| `/health` | GET | Service health and version |
| `/api/v1/planning/idea-to-execution` | POST | Idea → strategy, PRD, features, sprints, tasks, analytics, risks |
| `/api/v1/planning/idea-to-execution/tickets` | POST | Same input → ticket list + CSV export |
| `/api/v1/simulation/run` | POST | Run a what-if scenario (question, budget/headcount %) |
| `/api/v1/integrations/jira/preview` | POST | Same as idea-to-execution input → Jira bulk-create JSON (optional `X-API-Key`) |

Request/response shapes use Pydantic; see `backend/app/schemas/` for exact models. OpenAPI docs when the server is running: **http://localhost:8000/docs**.

---

## License and Contributing

This project is provided as-is. You can adapt it for your organization’s workflows, add persistence (e.g. Postgres, vector store), wire real LLMs into the agents, or extend the Jira/GitHub integrations. For detailed backend layout, see `backend/README.md`.
