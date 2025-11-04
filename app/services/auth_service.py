from datetime import datetime, timedelta, timezone
from http.client import HTTPException
from typing import Dict, Optional
from fastapi.params import Depends
from fastapi.security import OAuth2PasswordBearer
from jose import jwt,JWTError
from passlib.context import CryptContext
from app.core.config import get_settings
from app.schemas.user_schema import UserCreate, Token

settings = get_settings()
SECRET_KEY = settings.SECRET_KEY
ALGORITHM = settings.ALGORITHM
ACCESS_TOKEN_EXPIRE_MINUTES = settings.ACCESS_TOKEN_EXPIRE_MINUTES
REFRESH_TOKEN_EXPIRE_DAYS = settings.REFRESH_TOKEN_EXPIRE_DAYS

pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")

class AuthService:
    def __init__(self):
        self._users: Dict[str, dict] = {}

    def create_token(self, data: dict, expires_delta: timedelta):
        to_encode = data.copy()
        expire = datetime.now(timezone.utc) + expires_delta
        to_encode.update({"exp": expire})
        return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

    def signup(self, user: UserCreate) -> dict:
        user_dict = user.model_dump()
        user_dict["password"] = pwd_context.hash(user_dict["password"])
        self._users[user.username] = user_dict
        return user_dict

    def login(self, username: str, password: str) -> Optional[Token]:
        user = self._users.get(username)
        if user and pwd_context.verify(password, user["password"]):
            access_token = self.create_token({"sub": username}, timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES))
            refresh_token = self.create_token({"sub": username}, timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS))
            return Token(
                access_token=access_token,
                refresh_token=refresh_token,
                token_type="bearer"
            )
        return None
    oauth2_scheme = OAuth2PasswordBearer(tokenUrl="auth/login")
    def refresh(self, refreshtoken: str) -> Optional["Token"]:
        try:

            # Giải mã refresh token
            payload = jwt.decode(refreshtoken, SECRET_KEY, algorithms=[ALGORITHM])
            username = payload.get("sub")
            if not username:
                return None

            user = self._users.get(username)
            if not user:
                return None

            # Tạo token mới
            access_token = self.create_token(
                {"sub": username},
                timedelta(minutes=ACCESS_TOKEN_EXPIRE_MINUTES)
            )
            new_refresh_token = self.create_token(
                {"sub": username},
                timedelta(days=REFRESH_TOKEN_EXPIRE_DAYS)
            )

            return Token(
                access_token=access_token,
                refresh_token=new_refresh_token,
                token_type="bearer"
            )

        except JWTError:
            return None