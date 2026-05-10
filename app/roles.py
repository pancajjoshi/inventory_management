"""Role-based permission mapping."""
from typing import Dict, List
from app.models.auth import Permission, UserRole

ROLE_PERMISSIONS: Dict[UserRole, List[Permission]] = {
    UserRole.INVENTORY_MANAGER: [Permission.VIEW_INVENTORY, Permission.MANAGE_INVENTORY, Permission.VIEW_REPORTS],
    UserRole.STORE_MANAGER: [Permission.VIEW_INVENTORY, Permission.VIEW_REPORTS, Permission.VIEW_ANALYTICS],
    UserRole.DATA_ANALYST: [Permission.VIEW_INVENTORY, Permission.VIEW_REPORTS, Permission.VIEW_ANALYTICS],
    UserRole.SYSTEM_ADMIN: list(Permission),
}


def has_permission(role: UserRole, permission: Permission) -> bool:
    return permission in ROLE_PERMISSIONS.get(role, [])
