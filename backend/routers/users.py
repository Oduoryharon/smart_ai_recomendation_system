from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session
from pydantic import BaseModel, Field
from passlib.context import CryptContext

from backend.database import get_db
from backend.models import User

router = APIRouter(prefix="/users", tags=["users"])

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


# ------------------------
# Pydantic Schema
# ------------------------
class UserCreate(BaseModel):
    username: str
    email: str
    password: str = Field(..., min_length=6)  # bcrypt max length


# ------------------------
# Create User Endpoint
# ------------------------
@router.post("/")
def create_user(payload: UserCreate, db: Session = Depends(get_db)):
    # Convert password to bytes to check actual byte length
    password_bytes = payload.password.encode("utf-8")

    if len(password_bytes) > 72:
        password_bytes = password_bytes[:72]
        password_to_hash = password_bytes.decode("utf-8", errors="ignore")
    else:
        password_to_hash = payload.password
       

    # Hash password
    hashed_password = pwd_context.hash(password_to_hash)

    # Create user object
    db_user = User(
        username=payload.username,
        email=payload.email,
        hashed_password=hashed_password
    )

    # Save to DB
    db.add(db_user)
    db.commit()
    db.refresh(db_user)

    return {
        "id": db_user.id,
        "username": db_user.username
    }


# ------------------------
# Debug message when running directly
# ------------------------
if __name__ == "__main__":
    print("Users router ready")
