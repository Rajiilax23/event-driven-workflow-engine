from app.database.db import SessionLocal
from app.database.models import Notification
import random
import time

MAX_RETRIES = 3

def send_notification(notification_id: int):
    db = SessionLocal()
    try:
        notif = db.query(Notification).filter(Notification.id == notification_id).first()
        if not notif:
            return

        time.sleep(2)  # simulate sending

        # Simulate success or failure
        if random.choice([True, False]):
            notif.status = "SENT"
            notif.last_error = None
        else:
            notif.retry_count += 1
            notif.last_error = "Simulated send failure"
            if notif.retry_count >= MAX_RETRIES:
                notif.status = "PERMANENT_FAILED"
            else:
                notif.status = "FAILED"
        db.commit()
    finally:
        db.close()