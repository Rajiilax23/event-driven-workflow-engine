from pydantic import BaseModel
from typing import Dict, Any

class EventCreate(BaseModel):
    event_type: str
    payload: Dict[str, Any]

class EventResponse(EventCreate):
    id: int
    status: str

    class Config:
        orm_mode = True