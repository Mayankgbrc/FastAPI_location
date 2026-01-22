from pydantic import BaseModel, Field
from datetime import datetime
from typing import Optional

class LocationUpdate(BaseModel):
    latitude: Optional[float] = Field(None, ge=-90, le=90)
    longitude: Optional[float] = Field(None, ge=-180, le=180)


class LocationCreate(BaseModel):
    latitude: float = Field(..., ge=-90, le=90)
    longitude: float = Field(..., ge=-180, le=180)

class LocationResponse(LocationCreate):
    id: int
    added_at: datetime

    class Config:
        from_attributes = True   # SQLAlchemy → Pydantic

class LocationListResponse(BaseModel):
    id: int
    latitude: float
    longitude: float
    added_at: datetime

    class Config:
        from_attributes = True   # SQLAlchemy → Pydantic