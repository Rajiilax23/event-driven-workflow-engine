from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session
from app.database.db import SessionLocal
from app.database.models import Workflow, WorkflowAction
from app.schemas.workflow_schema import WorkflowCreate, WorkflowResponse

router = APIRouter()

def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

@router.post("/", response_model=WorkflowResponse)
def create_workflow(workflow: WorkflowCreate, db: Session = Depends(get_db)):
    wf = Workflow(event_type=workflow.event_type, name=workflow.name)
    db.add(wf)
    db.commit()
    db.refresh(wf)

    for action in workflow.actions:
        act = WorkflowAction(
            workflow_id=wf.id,
            action_type=action.action_type,
            config=action.config,
        )
        db.add(act)
    db.commit()
    return wf