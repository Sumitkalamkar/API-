from typing import Optional
from pydantic import BaseModel, EmailStr, Field
from enum import Enum


# -------------------- ROLE ENUM (SAFER) --------------------
class Role(str, Enum):
    user = "user"
    admin = "admin"


# -------------------- MOVIE MODEL --------------------
class Movie(BaseModel):
    movie_id: int
    title: str
    genre: str
    duration: int
    rating: float
    language: str
    is_active: bool = True


# -------------------- USER SIGNUP MODEL --------------------
class UserCreate(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8, max_length=64)
    role: Role = Role.user   # default role


# -------------------- LOGIN MODEL --------------------
class LoginRequest(BaseModel):
    email: EmailStr
    password: str = Field(min_length=8)


# -------------------- TOKEN RESPONSE MODEL --------------------
class Token(BaseModel):
    access_token: str
    token_type: str = "bearer"
