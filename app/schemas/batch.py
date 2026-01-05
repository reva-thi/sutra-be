from pydantic import BaseModel
from datetime import time
from typing import Optional


class BatchBase(BaseModel):
    name: str
    id: int
    


class BatchCreate(BatchBase):
    pass


class BatchUpdate(BaseModel):
    name: Optional[str] = None
    id: Optional[int] = None
    


class BatchResponse(BatchBase):
    id: int

    class Config:
        from_attributes = True
