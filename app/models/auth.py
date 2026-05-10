"""Auth-domain SQLAlchemy models."""
from enum import Enum
from sqlalchemy import Column, String
from sqlalchemy import Enum as SQLEnum
from app.db import Base


class UserRole(str, Enum):
    INVENTORY_MANAGER = "inventory_manager"
    STORE_MANAGER = "store_manager"
    DATA_ANALYST = "data_analyst"
    SYSTEM_ADMIN = "system_admin"


class Permission(str, Enum):
    VIEW_INVENTORY = "view_inventory"
    MANAGE_INVENTORY = "manage_inventory"
    VIEW_REPORTS = "view_reports"
    MANAGE_USERS = "manage_users"
    VIEW_ANALYTICS = "view_analytics"
    MANAGE_SYSTEM = "manage_system"


class User(Base):
    __tablename__ = "users"
    id = Column(String, primary_key=True, index=True)
    email = Column(String, unique=True, index=True, nullable=False)
    name = Column(String, nullable=False)
    role = Column(SQLEnum(UserRole), nullable=False, default=UserRole.STORE_MANAGER)
