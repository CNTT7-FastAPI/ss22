from fastapi import APIRouter, Depends, status
from sqlalchemy.orm import Session
import app.services.user as service_user
from app.schemas.user import UserCreate, UserResponse
from app.db.database import get_db

router = APIRouter(
    prefix= "/api/users",
    tags=["Authentication"]
)

@router.post("/register", status_code=status.HTTP_201_CREATED, response_model=UserResponse)
def register_user(user: UserCreate, db: Session = Depends(get_db)):
    data = service_user.create_user(db, user)
    return {
        "status_code": 201,
        "message": "Tạo thành công",
        "data": data
    }