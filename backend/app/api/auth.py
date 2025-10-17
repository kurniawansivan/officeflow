from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from app.db.session import get_db_session
from app.db import models as m
from app.schemas.user import LoginIn, UserOut, TokenOut
from app.repositories.users import get_user_by_email
from app.security.hash import verify_password
from app.security.jwt import create_access_token, get_current_user_claims

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/login", response_model=TokenOut)
def login(payload: LoginIn, db: Session = Depends(get_db_session)):
    user = get_user_by_email(db, payload.email)
    if not user or not verify_password(payload.password, user.password_hash):
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="invalid email or password")
    token = create_access_token(
        {"user_id": user.user_id, "email": user.email, "role": user.role})
    return TokenOut(access_token=token)


@router.get("/me", response_model=UserOut)
def me(claims: dict = Depends(get_current_user_claims), db: Session = Depends(get_db_session)):
    user = db.get(m.User, claims.get("user_id"))
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED, detail="user not found")
    return UserOut(user_id=user.user_id, email=user.email, full_name=user.full_name, role=user.role)
