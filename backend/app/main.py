from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware

from app.api import planning as planning_api
from app.api import simulation as simulation_api
from app.api import integrations as integrations_api
from app.core.config import settings
from app.core.logging_config import configure_logging


def create_app() -> FastAPI:
    configure_logging()

    app = FastAPI(
        title="Strategic Project Planner Agent - Backend",
        version="0.1.0",
        description="FastAPI backend for the Strategic Project Planner Agent (SPPA).",
    )

    # CORS (allow all origins by default for local development; tighten in prod)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=["*"],
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
    )

    # Routers
    app.include_router(planning_api.router)
    app.include_router(simulation_api.router)
    app.include_router(integrations_api.router)

    @app.get("/health", tags=["system"])
    async def health_check() -> dict:
        return {
            "status": "ok",
            "environment": settings.environment,
            "version": "0.1.0",
        }

    return app


app = create_app()

