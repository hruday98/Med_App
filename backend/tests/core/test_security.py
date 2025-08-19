import pytest
from datetime import datetime, timedelta
from jose import jwt

from app.core.security import (
    create_access_token,
    verify_password,
    get_password_hash,
    decode_access_token
)
from app.core.config import settings


def test_password_hashing():
    password = "test_password"
    hashed_password = get_password_hash(password)
    
    # Verify the hash is different from the original password
    assert hashed_password != password
    
    # Verify the password against the hash
    assert verify_password(password, hashed_password) is True
    
    # Verify wrong password fails
    assert verify_password("wrong_password", hashed_password) is False


def test_create_access_token():
    data = {"sub": "test@example.com"}
    expires_delta = timedelta(minutes=15)
    
    token = create_access_token(data, expires_delta)
    
    # Verify token is a string
    assert isinstance(token, str)
    
    # Decode the token and verify the payload
    payload = jwt.decode(
        token, 
        settings.SECRET_KEY, 
        algorithms=[settings.ALGORITHM]
    )
    assert payload["sub"] == data["sub"]
    assert "exp" in payload
    
    # Verify token with default expiration
    token = create_access_token(data)
    payload = jwt.decode(
        token, 
        settings.SECRET_KEY, 
        algorithms=[settings.ALGORITHM]
    )
    assert payload["sub"] == data["sub"]
    assert "exp" in payload


def test_decode_access_token():
    # Create a valid token
    data = {"sub": "test@example.com"}
    token = create_access_token(data)
    
    # Decode the token
    payload = decode_access_token(token)
    assert payload.sub == data["sub"]
    
    # Test with invalid token
    with pytest.raises(Exception):
        decode_access_token("invalid_token")
    
    # Test with expired token
    expired_token = jwt.encode(
        {
            "sub": "test@example.com", 
            "exp": datetime.utcnow() - timedelta(minutes=5)
        },
        settings.SECRET_KEY,
        algorithm=settings.ALGORITHM
    )
    with pytest.raises(Exception):
        decode_access_token(expired_token)