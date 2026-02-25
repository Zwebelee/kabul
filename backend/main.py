from contextlib import asynccontextmanager
import os
from fastapi import FastAPI
from sqlalchemy import create_engine, Column, Integer, String
from sqlalchemy.orm import declarative_base, sessionmaker

# Database TODO: fix URL dynamically via env vars
DATABASE_URL = os.getenv("DATABASE_URL", "postgresql://postgres:password@db:5432/kabul_db")
print(f"--- Using database URL: {DATABASE_URL} ---")
engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# User model
class User(Base):
    __tablename__ = "users"
    id = Column(Integer, primary_key=True, index=True)
    username = Column(String, unique=True, index=True)
    password = Column(String)  # In a real app, use password hashing!

# Lifespan handler replaces deprecated on_event startup
@asynccontextmanager
async def lifespan(app: FastAPI):
    # Create tables
    Base.metadata.create_all(bind=engine)

    # Seed root user from env
    root_user = os.getenv("DB_ROOT_USERNAME")
    root_pass = os.getenv("DB_ROOT_PASSWORD")

    if root_user and root_pass:
        db = SessionLocal()
        try:
            exists = db.query(User).filter(User.username == root_user).first()
            if not exists:
                new_user = User(username=root_user, password=root_pass)
                db.add(new_user)
                db.commit()
                print(f"--- Seeded root user: {root_user} ---")
        finally:
            db.close()

    yield
    # optional shutdown logic here

app = FastAPI(lifespan=lifespan)

@app.get("/")
def read_root():
    return {"status": "Backend is running and seeded"}
