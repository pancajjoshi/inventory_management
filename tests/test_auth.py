import pytest
from datetime import datetime, timedelta
from app.auth import (
    create_access_token,
    create_refresh_token,
    decode_jwt,
    validate_token,
    refresh_access_token
)
from app.models.auth import TokenData

def test_create_access_token():
    data = {"sub": "testuser", "role": "user"}
    token = create_access_token(data)
    assert isinstance(token, str)
    assert len(token) > 0

def test_create_access_token_with_custom_expiration():
    data = {"sub": "testuser", "role": "user"}
    expires = timedelta(minutes=30)
    token = create_access_token(data, expires)
    payload = decode_jwt(token)
    assert "exp" in payload
    # Check that expiration is approximately 30 minutes from now
    expected_exp = datetime.utcnow() + expires
    actual_exp = datetime.utcfromtimestamp(payload["exp"])
    # Allow 1 second difference
    assert abs((actual_exp - expected_exp).total_seconds()) < 1

def test_create_refresh_token():
    data = {"sub": "testuser", "role": "user", "type": "refresh"}
    token = create_refresh_token(data)
    assert isinstance(token, str)
    assert len(token) > 0

def test_create_refresh_token_with_custom_expiration():
    data = {"sub": "testuser", "role": "user", "type": "refresh"}
    expires = timedelta(days=14)
    token = create_refresh_token(data, expires)
    payload = decode_jwt(token)
    assert "exp" in payload
    # Check that expiration is approximately 14 days from now
    expected_exp = datetime.utcnow() + expires
    actual_exp = datetime.utcfromtimestamp(payload["exp"])
    # Allow 1 second difference
    assert abs((actual_exp - expected_exp).total_seconds()) < 1

def test_decode_valid_token():
    data = {"sub": "testuser", "role": "user"}
    token = create_access_token(data)
    payload = decode_jwt(token)
    assert payload["sub"] == "testuser"
    assert payload["role"] == "user"

def test_decode_expired_token():
    data = {"sub": "testuser", "role": "user"}
    # Create a token that expired 1 minute ago
    expires = timedelta(minutes=-1)
    token = create_access_token(data, expires)
    with pytest.raises(ValueError, match="Token has expired"):
        decode_jwt(token)

def test_validate_token():
    data = {"sub": "testuser", "role": "admin", "type": "access"}
    token = create_access_token(data)
    token_data = validate_token(token)
    assert isinstance(token_data, TokenData)
    assert token_data.user_id == "testuser"
    assert token_data.role == "admin"

def test_refresh_access_token():
    refresh_data = {"sub": "testuser", "role": "user", "type": "refresh"}
    refresh_token = create_refresh_token(refresh_data)
    new_access_token = refresh_access_token(refresh_token)
    assert isinstance(new_access_token, str)
    assert len(new_access_token) > 0
    
    # Verify the new access token
    access_payload = decode_jwt(new_access_token)
    assert access_payload["sub"] == "testuser"
    assert access_payload["role"] == "user"
    assert access_payload["type"] == "access"

def test_refresh_access_token_with_invalid_token():
    # Try to use an access token as a refresh token
    access_data = {"sub": "testuser", "role": "user", "type": "access"}
    access_token = create_access_token(access_data)
    
    with pytest.raises(ValueError, match="Invalid refresh token"):
        refresh_access_token(access_token)
