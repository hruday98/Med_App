import pytest
from fastapi import HTTPException
from unittest.mock import MagicMock, patch

from app.api.deps import (
    get_db,
    get_current_user,
    get_current_active_user,
    get_current_active_superuser
)
from app.models.user import User


def test_get_db():
    # Test that get_db is a generator function
    db_generator = get_db()
    db = next(db_generator)
    assert db is not None
    
    # Test that the session is closed after use
    try:
        next(db_generator)
        assert False, "Generator should have raised StopIteration"
    except StopIteration:
        pass


@pytest.mark.asyncio
async def test_get_current_user_valid_token():
    # Mock the token and db session
    token = "valid_token"
    db = MagicMock()
    
    # Mock the user
    user = User(
        id=1,
        email="test@example.com",
        hashed_password="hashed_password",
        full_name="Test User",
        is_active=True,
        is_superuser=False
    )
    
    # Mock the decode_access_token function
    with patch("app.api.deps.decode_access_token") as mock_decode:
        mock_decode.return_value.sub = "test@example.com"
        
        # Mock the crud_user.get_by_email function
        with patch("app.api.deps.crud_user.get_by_email") as mock_get_user:
            mock_get_user.return_value = user
            
            # Call the function
            result = await get_current_user(token=token, db=db)
            
            # Verify the result
            assert result == user
            mock_decode.assert_called_once_with(token)
            mock_get_user.assert_called_once_with(db, email="test@example.com")


@pytest.mark.asyncio
async def test_get_current_user_invalid_token():
    # Mock the token and db session
    token = "invalid_token"
    db = MagicMock()
    
    # Mock the decode_access_token function to raise an exception
    with patch("app.api.deps.decode_access_token") as mock_decode:
        mock_decode.side_effect = Exception("Invalid token")
        
        # Call the function and expect an HTTPException
        with pytest.raises(HTTPException) as excinfo:
            await get_current_user(token=token, db=db)
        
        # Verify the exception
        assert excinfo.value.status_code == 401
        assert "Could not validate credentials" in str(excinfo.value.detail)


@pytest.mark.asyncio
async def test_get_current_user_user_not_found():
    # Mock the token and db session
    token = "valid_token"
    db = MagicMock()
    
    # Mock the decode_access_token function
    with patch("app.api.deps.decode_access_token") as mock_decode:
        mock_decode.return_value.sub = "test@example.com"
        
        # Mock the crud_user.get_by_email function to return None
        with patch("app.api.deps.crud_user.get_by_email") as mock_get_user:
            mock_get_user.return_value = None
            
            # Call the function and expect an HTTPException
            with pytest.raises(HTTPException) as excinfo:
                await get_current_user(token=token, db=db)
            
            # Verify the exception
            assert excinfo.value.status_code == 401
            assert "User not found" in str(excinfo.value.detail)


@pytest.mark.asyncio
async def test_get_current_active_user():
    # Mock an active user
    active_user = User(
        id=1,
        email="active@example.com",
        hashed_password="hashed_password",
        full_name="Active User",
        is_active=True,
        is_superuser=False
    )
    
    # Call the function
    result = await get_current_active_user(current_user=active_user)
    
    # Verify the result
    assert result == active_user
    
    # Mock an inactive user
    inactive_user = User(
        id=2,
        email="inactive@example.com",
        hashed_password="hashed_password",
        full_name="Inactive User",
        is_active=False,
        is_superuser=False
    )
    
    # Call the function and expect an HTTPException
    with pytest.raises(HTTPException) as excinfo:
        await get_current_active_user(current_user=inactive_user)
    
    # Verify the exception
    assert excinfo.value.status_code == 400
    assert "Inactive user" in str(excinfo.value.detail)


@pytest.mark.asyncio
async def test_get_current_active_superuser():
    # Mock a superuser
    superuser = User(
        id=1,
        email="superuser@example.com",
        hashed_password="hashed_password",
        full_name="Super User",
        is_active=True,
        is_superuser=True
    )
    
    # Call the function
    result = await get_current_active_superuser(current_user=superuser)
    
    # Verify the result
    assert result == superuser
    
    # Mock a regular user
    regular_user = User(
        id=2,
        email="regular@example.com",
        hashed_password="hashed_password",
        full_name="Regular User",
        is_active=True,
        is_superuser=False
    )
    
    # Call the function and expect an HTTPException
    with pytest.raises(HTTPException) as excinfo:
        await get_current_active_superuser(current_user=regular_user)
    
    # Verify the exception
    assert excinfo.value.status_code == 400
    assert "The user doesn't have enough privileges" in str(excinfo.value.detail)