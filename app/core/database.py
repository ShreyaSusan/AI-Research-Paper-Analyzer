import os
from sqlmodel import Session, SQLModel, create_engine
from app.models import *

DATABASE_URL = os.getenv(
    "DATABASE_URL",
    "postgresql://postgres:postgres@postgres:5432/research_gap_db"
)

engine = create_engine(DATABASE_URL,echo=False)

def create_db_and_tables():
    SQLModel.metadata.create_all(engine)

def get_session():
    with Session(engine) as session:
        yield session