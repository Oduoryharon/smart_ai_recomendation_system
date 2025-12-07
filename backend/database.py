from sqlalchemy import create_engine
from sqlalchemy.ext.declarative import declarative_base
from sqlalchemy.orm import sessionmaker
from backend.config import DATABASE_URL

# Create engine
engine = create_engine(DATABASE_URL,
pool_pre_ping=True, pool_recycle=3600,
 echo=True)

# Session maker
SessionLocal = sessionmaker(autocommit=False,
 autoflush=False, bind=engine)

# Base model
Base = declarative_base()

# Dependency for FastAPI routes
def get_db():
    """
    Provides a database session for each request.
    Ensures the session is closed after use.
    """
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()

# Test connection
if __name__ == "__main__":
    try:
        with engine.connect() as conn:
            print("Database engine and session configured successfully")
    except Exception as e:
        print("Database connection error:", e)
