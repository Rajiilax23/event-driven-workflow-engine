import os


DATABASE_URL = os.getenv(
"DATABASE_URL",
"postgresql://postgres:Ramya2311@localhost:5432/workflow_db"
)