import pytest
from unittest.mock import MagicMock, patch

from app.db.init_db import init_db
from app.models.user import User


@pytest.mark.asyncio
async def test_init_db_creates_superuser():
    # Mock the database session
    db = MagicMock()
    
    # Mock the settings
    with patch("app.db.init_db.settings") as mock_settings:
        mock_settings.FIRST_SUPERUSER = "admin@example.com"
        mock_settings.FIRST_SUPERUSER_PASSWORD = "admin_password"
        mock_settings.FIRST_SUPERUSER_FULL_NAME = "Admin User"
        
        # Mock the crud_user.get_by_email function to return None (user doesn't exist)
        with patch("app.db.init_db.crud_user.get_by_email") as mock_get_user:
            mock_get_user.return_value = None
            
            # Mock the crud_user.create function
            with patch("app.db.init_db.crud_user.create") as mock_create_user:
                mock_create_user.return_value = User(
                    id=1,
                    email="admin@example.com",
                    hashed_password="hashed_password",
                    full_name="Admin User",
                    is_active=True,
                    is_superuser=True
                )
                
                # Call the function
                await init_db(db)
                
                # Verify that the user was created
                mock_get_user.assert_called_once_with(db, email="admin@example.com")
                mock_create_user.assert_called_once()
                create_args = mock_create_user.call_args[1]
                assert create_args["db"] == db
                assert create_args["obj_in"]["email"] == "admin@example.com"
                assert create_args["obj_in"]["password"] == "admin_password"
                assert create_args["obj_in"]["full_name"] == "Admin User"
                assert create_args["obj_in"]["is_superuser"] is True


@pytest.mark.asyncio
async def test_init_db_superuser_exists():
    # Mock the database session
    db = MagicMock()
    
    # Mock the settings
    with patch("app.db.init_db.settings") as mock_settings:
        mock_settings.FIRST_SUPERUSER = "admin@example.com"
        
        # Mock the crud_user.get_by_email function to return an existing user
        with patch("app.db.init_db.crud_user.get_by_email") as mock_get_user:
            mock_get_user.return_value = User(
                id=1,
                email="admin@example.com",
                hashed_password="hashed_password",
                full_name="Admin User",
                is_active=True,
                is_superuser=True
            )
            
            # Mock the crud_user.create function
            with patch("app.db.init_db.crud_user.create") as mock_create_user:
                # Call the function
                await init_db(db)
                
                # Verify that the user was not created
                mock_get_user.assert_called_once_with(db, email="admin@example.com")
                mock_create_user.assert_not_called()