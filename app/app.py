from contextlib import asynccontextmanager

from fastapi import FastAPI

from app.config import APP_NAME, APP_VERSION
from app.database import create_tables
from app.exceptions import register_exception_handlers
from app.logging_config import setup_logging

from app.routes.dashboard_routes import router as dashboard_router
from app.routes.employee_routes import router as employee_router
from app.routes.issue_routes import router as issue_router
from app.routes.meeting_routes import router as meeting_router
from app.routes.message_routes import router as message_router
from app.routes.project_routes import router as project_router
from app.routes.search_routes import router as search_router


logger = setup_logging()


@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create any missing tables so a fresh database works out of the box
    create_tables()
    logger.info("%s %s started", APP_NAME, APP_VERSION)
    yield
    logger.info("%s stopped", APP_NAME)


app = FastAPI(
    title=APP_NAME,
    description=(
        "Backend foundation for a multi-agent workflow intelligence platform: "
        "employees, projects, issues, meetings and messages, with search and "
        "dashboard analytics."
    ),
    version=APP_VERSION,
    lifespan=lifespan,
)

register_exception_handlers(app)


@app.get("/", tags=["System"])
def home():
    return {
        "message": f"Welcome to {APP_NAME}",
        "platform": "Multi-agent workflow intelligence platform",
        "status": "running",
        "docs": "/docs",
    }


@app.get("/health", tags=["System"])
def health_check():
    return {
        "status": "healthy",
        "application": APP_NAME,
    }


app.include_router(employee_router)
app.include_router(project_router)
app.include_router(issue_router)
app.include_router(meeting_router)
app.include_router(message_router)
app.include_router(dashboard_router)
app.include_router(search_router)
