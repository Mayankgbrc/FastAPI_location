
from pydantic import BaseModel, Field
from database import engine, Base
from sqlalchemy import create_engine, Column, Integer, String, Float, DateTime
from sqlalchemy.sql import func
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session

# Database model
class Locations(Base):
    __tablename__ = "location2"
    id = Column(Integer, primary_key=True, index=True)
    latitude = Column(Float,)
    longitude = Column(Float,)
    added_at = Column(DateTime(timezone=True), server_default=func.now())