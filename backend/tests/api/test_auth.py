from fastapi.testclient import TestClient
import pytest
from sqlalchemy.orm import Session

from app.core.config import settings
from app.models.user import User
from app.crud.crud_user import crud_user


def test_login(client: TestClient, db: Session):
    # Create a test user
    user_in = {
        "email": "test@example.com",
        "password": "password123",
        "full_name": "Test User",
    }
    crud_user.create(db, obj_in=user_in)
    
    # Test login
    login_data = {
        "username": "test@example.com",
        "password": "password123",
    }
    response = client.post("/api/v1/auth/login", data=login_data)
    assert response.status_code == 200
    tokens = response.json()
    assert "access_token" in tokens
    assert tokens["token_type"] == "bearer"


def test_login_incorrect_password(client: TestClient, db: Session):
    # Create a test user
    user_in = {
        "email": "test2@example.com",
        "password": "password123",
        "full_name": "Test User 2",
    }
    crud_user.create(db, obj_in=user_in)
    
    # Test login with incorrect password
    login_data = {
        "username": "test2@example.com",
        "password": "wrong_password",
    }
    response = client.post("/api/v1/auth/login", data=login_data)
    assert response.status_code == 401


def test_register(client: TestClient, db: Session):
    # Test user registration
    user_data = {
        "email": "new_user@example.com",
        "password": "password123",
        "full_name": "New User",
    }
    response = client.post("/api/v1/auth/register", json=user_data)
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == user_data["email"]
    assert data["full_name"] == user_data["full_name"]
    assert "id" in data
    assert "password" not in data


def test_register_existing_email(client: TestClient, db: Session):
    # Create a test user
    user_in = {
        "email": "existing@example.com",
        "password": "password123",
        "full_name": "Existing User",
    }
    crud_user.create(db, obj_in=user_in)
    
    # Test registration with existing email
    user_data = {
        "email": "existing@example.com",
        "password": "password123",
        "full_name": "Another User",
    }
    response = client.post("/api/v1/auth/register", json=user_data)
    assert response.status_code == 400


def test_get_current_user(client: TestClient, db: Session, superuser_token_headers):
    response = client.get("/api/v1/auth/me", headers=superuser_token_headers)
    assert response.status_code == 200
    user = response.json()
    assert user["email"] == settings.FIRST_SUPERUSER
    assert user["is_active"] is True
    assert user["is_superuser"] is True