from pydantic import BaseModel
from typing import List, Dict, Any

class WorkflowActionCreate(BaseModel):
    action_type: str
    config: Dict[str, Any]

class WorkflowCreate(BaseModel):
    event_type: str
    name: str
    actions: List[WorkflowActionCreate]

class WorkflowResponse(BaseModel):
    id: int
    event_type: str
    name: str
    is_active: int
    class Config:
        orm_mode = True