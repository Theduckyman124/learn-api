from fastapi import APIRouter, HTTPException
from app.schemas.user_schema import UserCreate, Token
from app.services.auth_service import AuthService

router = APIRouter(prefix="/auth", tags=["Auth"])
auth_service = AuthService()

@router.post("/signup")
def signup(user: UserCreate):
    user_dict = auth_service.signup(user)
    if not user_dict:
        raise HTTPException(status_code=400, detail="User creation failed")
    return {"msg": "User created"}

@router.post("/login", response_model=Token)
def login(user: UserCreate):
    token = auth_service.login(user.username, user.password)
    if not token:
        raise HTTPException(status_code=401, detail="Invalid credentials")
    return token

@router.post("/refresh", response_model=Token)
def refresh_token(refresh_token: str):
    token = auth_service.refresh(refresh_token)
    if not token:
        raise HTTPException(status_code=401, detail="Invalid refresh token")
    return token