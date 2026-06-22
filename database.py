import os
from sqlalchemy import create_engine
from sqlalchemy.orm import declarative_base, sessionmaker

# Get DATABASE_URL from environment variables, fallback to local SQLite for local development
DATABASE_URL = os.getenv("DATABASE_URL")

if not DATABASE_URL:
    # Use SQLite for local development if no database URL is provided
    DATABASE_URL = "sqlite:///./local.db"
else:
    # Render database URLs sometimes start with 'postgres://' which SQLAlchemy 1.4+ does not support.
    # We automatically rewrite it to 'postgresql://' to prevent runtime connection errors.
    if DATABASE_URL.startswith("postgres://"):
        DATABASE_URL = DATABASE_URL.replace("postgres://", "postgresql://", 1)

# Engine connection arguments
engine_kwargs = {}
if DATABASE_URL.startswith("sqlite"):
    # SQLite requires check_same_thread=False for multithreading in FastAPI
    engine_kwargs["connect_args"] = {"check_same_thread": False}
elif DATABASE_URL.startswith("mysql"):
    # MySQL connections can drop if idle. Recycle them every hour (3600 seconds)
    engine_kwargs["pool_recycle"] = 3600

engine = create_engine(DATABASE_URL, **engine_kwargs)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
Base = declarative_base()

# Dependency to yield database sessions in FastAPI routes
def get_db():
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()
