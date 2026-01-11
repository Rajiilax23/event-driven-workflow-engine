from fastapi import APIRouter, Depends, BackgroundTasks
from sqlalchemy.orm import Session
import logging

from app.database.db import SessionLocal
from app.database.models import Event, Workflow, WorkflowAction, Notification
from app.schemas.event_schema import EventCreate, EventResponse
from app.workers.dispatcher import send_notification

router = APIRouter()
logger = logging.getLogger(__name__)


# Dependency to get DB session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/", response_model=EventResponse)
def create_event(
    event: EventCreate,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    # 1. Store the event
    db_event = Event(
        event_type=event.event_type,
        payload=event.payload
    )
    db.add(db_event)
    db.commit()
    db.refresh(db_event)

    logger.info(f"Event received: {db_event.event_type} (ID={db_event.id})")

    # 2. Find matching workflows
    workflows = db.query(Workflow).filter(
        Workflow.event_type == db_event.event_type,
        Workflow.is_active == 1
    ).all()

    logger.info(f"Found {len(workflows)} workflows for event {db_event.event_type}")

    # 3. For each workflow, create notifications
    for wf in workflows:
        actions = db.query(WorkflowAction).filter(
            WorkflowAction.workflow_id == wf.id
        ).all()

        logger.info(f"Workflow '{wf.name}' has {len(actions)} actions")

        for action in actions:
            notif = Notification(
                event_id=db_event.id,
                workflow_id=wf.id,
                action_type=action.action_type,
                status="PENDING",
                retry_count=0
            )

            db.add(notif)
            db.commit()
            db.refresh(notif)

            logger.info(
                f"Created notification {notif.id} for action {action.action_type}"
            )

            # 4. Schedule async background job
            background_tasks.add_task(send_notification, notif.id)

    return db_event
