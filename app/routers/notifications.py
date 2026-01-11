from fastapi import APIRouter, Depends, BackgroundTasks
from sqlalchemy.orm import Session
from typing import List

from app.database.db import SessionLocal
from app.database.models import Notification
from app.workers.dispatcher import send_notification

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.get("/", response_model=List[dict])
def list_notifications(db: Session = Depends(get_db)):
    notifications = db.query(Notification).all()
    return [
        {
            "id": n.id,
            "event_id": n.event_id,
            "workflow_id": n.workflow_id,
            "action_type": n.action_type,
            "status": n.status,
            "retry_count": n.retry_count,
            "last_error": n.last_error,
        }
        for n in notifications
    ]


@router.get("/failed", response_model=List[dict])
def list_failed_notifications(db: Session = Depends(get_db)):
    notifications = db.query(Notification).filter(Notification.status == "FAILED").all()
    return [
        {
            "id": n.id,
            "event_id": n.event_id,
            "workflow_id": n.workflow_id,
            "action_type": n.action_type,
            "status": n.status,
            "retry_count": n.retry_count,
            "last_error": n.last_error,
        }
        for n in notifications
    ]


@router.post("/{notification_id}/retry")
def retry_notification(
    notification_id: int,
    background_tasks: BackgroundTasks,
    db: Session = Depends(get_db)
):
    notif = db.query(Notification).filter(Notification.id == notification_id).first()

    if not notif:
        return {"error": "Notification not found"}

    notif.status = "PENDING"
    db.commit()

    background_tasks.add_task(send_notification, notif.id)

    return {"message": f"Notification {notification_id} retried"}
