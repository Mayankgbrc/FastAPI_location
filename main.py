from fastapi import FastAPI, Depends, HTTPException, status
from sqlalchemy import create_engine, Column, Integer, String, Float, func
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker, Session
from models import Locations
from pydantic import BaseModel, Field
from database import engine, Base
from schemas import LocationCreate, LocationResponse, LocationListResponse, LocationUpdate
from database import SessionLocal
from typing import List

Base.metadata.create_all(bind=engine)
app = FastAPI()

# Dependency to get the database session
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Adding a location
@app.post("/locations/add", response_model=LocationResponse, status_code=status.HTTP_201_CREATED)
def create_location(location: LocationCreate, db: Session = Depends(get_db)):
    db_location = Locations(
        latitude=location.latitude,
        longitude=location.longitude
    )
    db.add(db_location)
    db.commit()
    db.refresh(db_location)
    return db_location

# Get the list of the location of a given radius in kilometers
@app.post("/locations/list", response_model=List[LocationListResponse], status_code=status.HTTP_200_OK)
def search_by_(latitude: float, longitude: float, radius_km: float, db: Session = Depends(get_db)):
    # distance expression using Haversine distance calculation
    radius_of_earth = 6371
    distance_expr = (
        radius_of_earth * func.acos(
            func.cos(func.radians(latitude)) *
            func.cos(func.radians(Locations.latitude)) *
            func.cos(func.radians(Locations.longitude) - func.radians(longitude)) +
            func.sin(func.radians(latitude)) *
            func.sin(func.radians(Locations.latitude))
        )
    )
    location = db.query(Locations).filter(distance_expr <= radius_km).all()
    return location

# Updated the location of a given id, providing the latitude and longitude
@app.patch("/locations/{location_id}", response_model=LocationResponse, status_code=200)
def update_location(location_id: int, payload: LocationUpdate, db: Session = Depends(get_db)):
    # Query to fetch the location details with the given id
    location = (
        db.query(Locations)
        .filter(Locations.id == location_id)
        .first()
    )
    # When no id found
    if location is None:
        raise HTTPException(
            status_code=404,
            detail=f"Location with id {location_id} not found"
        )

    # Updating the values of the location object by the passed payload.
    if payload.latitude is not None:
        location.latitude = payload.latitude

    if payload.longitude is not None:
        location.longitude = payload.longitude

    db.commit()
    db.refresh(location)

    return location
