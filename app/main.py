from fastapi import FastAPI
from app.database.db import Base, engine
from app.routers import events
from app.core.logging import setup_logging
from app.routers import workflows
from app.routers import notifications


setup_logging()
Base.metadata.create_all(bind=engine)


app = FastAPI(title="Event-Driven Workflow Engine")
app.include_router(events.router, prefix="/events", tags=["Events"])
app.include_router(workflows.router, prefix="/workflows", tags=["Workflows"])
app.include_router(notifications.router, prefix="/notifications", tags=["Notifications"])

