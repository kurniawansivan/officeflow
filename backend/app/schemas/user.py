from pydantic import BaseModel, EmailStr


class UserOut(BaseModel):
    user_id: int
    email: EmailStr
    full_name: str
    role: str


class LoginIn(BaseModel):
    email: EmailStr
    password: str


class TokenOut(BaseModel):
    access_token: str
    token_type: str = "bearer"
