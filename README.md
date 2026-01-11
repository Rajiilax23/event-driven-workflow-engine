# Event-Driven Workflow Automation & Notification Engine

A production-grade backend platform built with **Python and FastAPI** that processes system events, executes rule-based workflows, and sends notifications asynchronously with retry, failure tracking, and monitoring APIs.

## What This System Does

When something happens in the system (an **event**), this backend:

1. Stores the event  
2. Finds matching **workflows**  
3. Creates **notification jobs**  
4. Executes them asynchronously  
5. Retries on failure  
6. Tracks status and errors  
7. Exposes monitoring APIs  

## Example Use Case

When a user signs up:

Client / Event Source
        ↓
FastAPI (REST APIs)
        ↓
Event Store (PostgreSQL)
        ↓
Workflow Engine
        ↓
Notification Queue
        ↓
Background Workers
        ↓
Retry + Monitoring APIs

🛠 Tech Stack

Python 3.9+
FastAPI
PostgreSQL
SQLAlchemy
Background Tasks
Pydantic
Logging

## How to Run

1. Create database

2. Install dependencies
pip install -r requirements.txt

3. Update DB password
app/core/config.py

4. Run
uvicorn app.main:app --reload
