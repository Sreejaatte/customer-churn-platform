from fastapi import APIRouter
from app.schemas.user import UserLogin
from app.utils.jwt_handler import create_access_token

router = APIRouter()

@router.post("/login")
async def login(user: UserLogin):
    token = create_access_token({"sub": user.email})
    return {"access_token": token}
