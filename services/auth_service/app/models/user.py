
from sqlalchemy import Column, Integer, String

from services.auth_service.app.database import Base


class User(Base):

    __tablename__ = "users"

    # Primary Key
    id = Column(
        Integer,
        primary_key=True,
        index=True
    )

    # User Information
    username = Column(
        String,
        unique=True,
        nullable=False,
        index=True
    )

    email = Column(
        String,
        unique=True,
        nullable=False,
        index=True
    )

    # Securely Hashed Password
    password_hash = Column(
        String,
        nullable=False
    )

    # User Role
    role = Column(
        String,
        default="RIDER",
        nullable=False
    )
