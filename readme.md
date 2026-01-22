# Location Service API (FastAPI + SQLite)

A lightweight REST API built with **FastAPI**, **SQLAlchemy ORM**, and **SQLite** to manage geographic locations.  

---

## Features

- Add locations with latitude and longitude
- Fetch neary locations by latitude and longitude passed with radius in km.
- Update latitude and/or longitude by ID
- ORM-based database access (SQLAlchemy)

---

## Steps to Run

### Activate the Create the virtual environment
```
python -m venv venv
source venv/bin/activate      # macOS / Linux
venv\Scripts\activate         # Windows
```

### Install the required packages
```
pip install -r requirements.txt
```

### Run and access the API Docs
```
python -m uvicorn main:app --reload
http://127.0.0.1:8000/docs
```