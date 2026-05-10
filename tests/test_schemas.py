import pytest
from pydantic import ValidationError
from app.schemas.auth import UserLoginRequest, TokenRefreshRequest, AzureCallbackRequest

class TestUserLoginRequest:
    def test_valid_user_login_request(self):
        data = {
            "email": "user@example.com",
            "password": "Password123"
        }
        user = UserLoginRequest(**data)
        assert user.email == "user@example.com"
        assert user.password == "Password123"
    
    def test_invalid_email_format(self):
        with pytest.raises(ValidationError) as exc_info:
            UserLoginRequest(email="invalid-email", password="Password123")
        assert "Invalid email format" in str(exc_info.value)
    
    def test_password_too_short(self):
        with pytest.raises(ValidationError) as exc_info:
            UserLoginRequest(email="user@example.com", password="pass")
        assert "Password must be at least 8 characters long" in str(exc_info.value)
    
    def test_password_missing_uppercase(self):
        with pytest.raises(ValidationError) as exc_info:
            UserLoginRequest(email="user@example.com", password="password123")
        assert "Password must contain at least one uppercase letter" in str(exc_info.value)
    
    def test_password_missing_lowercase(self):
        with pytest.raises(ValidationError) as exc_info:
            UserLoginRequest(email="user@example.com", password="PASSWORD123")
        assert "Password must contain at least one lowercase letter" in str(exc_info.value)
    
    def test_password_missing_digit(self):
        with pytest.raises(ValidationError) as exc_info:
            UserLoginRequest(email="user@example.com", password="Password")
        assert "Password must contain at least one digit" in str(exc_info.value)

class TestTokenRefreshRequest:
    def test_valid_refresh_request(self):
        data = {"refresh_token": "refresh_token_example"}
        token_req = TokenRefreshRequest(**data)
        assert token_req.refresh_token == "refresh_token_example"
    
    def test_missing_refresh_token(self):
        with pytest.raises(ValidationError):
            TokenRefreshRequest()

class TestAzureCallbackRequest:
    def test_valid_callback_request(self):
        data = {"code": "auth_code_example"}
        callback_req = AzureCallbackRequest(**data)
        assert callback_req.code == "auth_code_example"
    
    def test_optional_fields(self):
        data = {
            "code": "auth_code_example",
            "state": "state_example",
            "session_state": "session_state_example"
        }
        callback_req = AzureCallbackRequest(**data)
        assert callback_req.code == "auth_code_example"
        assert callback_req.state == "state_example"
        assert callback_req.session_state == "session_state_example"
