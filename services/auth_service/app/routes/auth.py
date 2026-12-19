
from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

# Database
from services.auth_service.app.database import get_db

# Models
from services.auth_service.app.models.user import User

# Schemas
from services.auth_service.app.schemas.user import UserCreate, UserLogin

# Security utilities
from services.auth_service.app.utils.security import (
    hash_password,
    verify_password
)

# JWT utilities
from services.auth_service.app.utils.jwt import create_access_token

# Authentication dependency
from services.auth_service.app.utils.auth import get_current_user


auth_router = APIRouter(
    prefix="/auth",
    tags=["Authentication"]
)


# ==========================================
# 1. USER REGISTRATION
# ==========================================

@auth_router.post("/register")
def register_user(
    user: UserCreate,
    db: Session = Depends(get_db)
):

    # Check existing username
    existing_username = db.query(User).filter(
        User.username == user.username
    ).first()

    if existing_username:
        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )

    # Check existing email
    existing_email = db.query(User).filter(
        User.email == user.email
    ).first()

    if existing_email:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    # Hash password
    hashed_password = hash_password(user.password)

    # Create new user
    new_user = User(
        username=user.username,
        email=user.email,
        password_hash=hashed_password,
        role=user.role
    )

    try:
        db.add(new_user)
        db.commit()
        db.refresh(new_user)

    except IntegrityError:
        db.rollback()

        raise HTTPException(
            status_code=400,
            detail="Username or email already exists"
        )

    return {
        "id": new_user.id,
        "username": new_user.username,
        "email": new_user.email,
        "role": new_user.role
    }


# ==========================================
# 2. USER LOGIN
# ==========================================

@auth_router.post("/login")
def login_user(
    user: UserLogin,
    db: Session = Depends(get_db)
):

    # Find user by username
    existing_user = db.query(User).filter(
        User.username == user.username
    ).first()

    # Validate username
    if not existing_user:
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    # Validate password
    if not verify_password(
        user.password,
        existing_user.password_hash
    ):
        raise HTTPException(
            status_code=401,
            detail="Invalid username or password"
        )

    # Generate JWT access token
    access_token = create_access_token(
        data={
            "sub": existing_user.username
        }
    )

    return {
        "message": "Login successful",
        "access_token": access_token,
        "token_type": "bearer",
        "id": existing_user.id,
        "username": existing_user.username,
        "email": existing_user.email,
        "role": existing_user.role
    }


# ==========================================
# 3. GET CURRENT USER
# ==========================================

@auth_router.get("/me")
def get_me(
    current_user: str = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    user = db.query(User).filter(
        User.username == current_user
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    return {
        "id": user.id,
        "username": user.username,
        "email": user.email,
        "role": user.role
    }


# ==========================================
# 4. GET ALL USERS
# ==========================================

@auth_router.get("/users")
def get_all_users(
    current_user: str = Depends(get_current_user),
    db: Session = Depends(get_db)
):

    users = db.query(User).all()

    return [
        {
            "id": user.id,
            "username": user.username,
            "email": user.email,
            "role": user.role
        }
        for user in users
    ]
