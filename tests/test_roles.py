import pytest
from app.models.auth import UserRole, Permission
from app.roles import get_role_permissions, has_permission

class TestRolePermissions:
    def test_inventory_manager_permissions(self):
        """Test Inventory Manager has correct permissions"""
        role_perms = get_role_permissions(UserRole.INVENTORY_MANAGER)
        assert role_perms.role == UserRole.INVENTORY_MANAGER
        assert Permission.VIEW_INVENTORY in role_perms.permissions
        assert Permission.MANAGE_INVENTORY in role_perms.permissions
        assert Permission.VIEW_REPORTS in role_perms.permissions
        assert Permission.MANAGE_USERS not in role_perms.permissions
    
    def test_store_manager_permissions(self):
        """Test Store Manager has correct permissions"""
        role_perms = get_role_permissions(UserRole.STORE_MANAGER)
        assert role_perms.role == UserRole.STORE_MANAGER
        assert Permission.VIEW_INVENTORY in role_perms.permissions
        assert Permission.VIEW_REPORTS in role_perms.permissions
        assert Permission.VIEW_ANALYTICS in role_perms.permissions
        assert Permission.MANAGE_INVENTORY not in role_perms.permissions
    
    def test_data_analyst_permissions(self):
        """Test Data Analyst has correct permissions"""
        role_perms = get_role_permissions(UserRole.DATA_ANALYST)
        assert role_perms.role == UserRole.DATA_ANALYST
        assert Permission.VIEW_INVENTORY in role_perms.permissions
        assert Permission.VIEW_REPORTS in role_perms.permissions
        assert Permission.VIEW_ANALYTICS in role_perms.permissions
        assert Permission.MANAGE_SYSTEM not in role_perms.permissions
    
    def test_system_admin_permissions(self):
        """Test System Admin has all permissions"""
        role_perms = get_role_permissions(UserRole.SYSTEM_ADMIN)
        assert role_perms.role == UserRole.SYSTEM_ADMIN
        assert Permission.VIEW_INVENTORY in role_perms.permissions
        assert Permission.MANAGE_INVENTORY in role_perms.permissions
        assert Permission.VIEW_REPORTS in role_perms.permissions
        assert Permission.MANAGE_USERS in role_perms.permissions
        assert Permission.VIEW_ANALYTICS in role_perms.permissions
        assert Permission.MANAGE_SYSTEM in role_perms.permissions
    
    def test_has_permission_function(self):
        """Test has_permission function"""
        assert has_permission(UserRole.INVENTORY_MANAGER, Permission.VIEW_INVENTORY) == True
        assert has_permission(UserRole.INVENTORY_MANAGER, Permission.MANAGE_SYSTEM) == False
        assert has_permission(UserRole.SYSTEM_ADMIN, Permission.MANAGE_SYSTEM) == True
    
    def test_invalid_role_permissions(self):
        """Test permissions for invalid role"""
        # Create an invalid role for testing
        class InvalidRole(str, Enum):
            INVALID = "invalid"
        
        role_perms = get_role_permissions("invalid_role")  # type: ignore
        assert role_perms.permissions == []
