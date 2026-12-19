
from typing import Literal

from pydantic import BaseModel, EmailStr, Field


# ==========================================
# USER REGISTRATION SCHEMA
# ==========================================

class UserCreate(BaseModel):

    username: str = Field(
        min_length=3,
        max_length=50
    )

    email: EmailStr

    password: str = Field(
        min_length=8
    )

    role: Literal["RIDER", "DRIVER"] = "RIDER"


# ==========================================
# USER LOGIN SCHEMA
# ==========================================

class UserLogin(BaseModel):

    username: str = Field(
        min_length=1
    )

    password: str = Field(
        min_length=1
    )
