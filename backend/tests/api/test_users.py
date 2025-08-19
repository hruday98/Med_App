from fastapi.testclient import TestClient
import pytest
from sqlalchemy.orm import Session
import uuid

from app.models.user import User
from app.crud.crud_user import crud_user


def test_create_user(client: TestClient, db: Session, superuser_token_headers):
    user_data = {
        "email": "new_test_user@example.com",
        "password": "password123",
        "full_name": "New Test User",
    }
    
    response = client.post("/api/v1/users", json=user_data, headers=superuser_token_headers)
    assert response.status_code == 201
    data = response.json()
    assert data["email"] == user_data["email"]
    assert data["full_name"] == user_data["full_name"]
    assert "id" in data
    assert "password" not in data


def test_get_users(client: TestClient, db: Session, superuser_token_headers):
    # Create test users
    user1 = {
        "email": "test_user1@example.com",
        "password": "password123",
        "full_name": "Test User 1",
    }
    user2 = {
        "email": "test_user2@example.com",
        "password": "password123",
        "full_name": "Test User 2",
    }
    crud_user.create(db, obj_in=user1)
    crud_user.create(db, obj_in=user2)
    
    # Test get users
    response = client.get("/api/v1/users", headers=superuser_token_headers)
    assert response.status_code == 200
    data = response.json()
    assert len(data) >= 2  # At least the two users we created plus the superuser
    
    # Check if our test users are in the response
    emails = [user["email"] for user in data]
    assert user1["email"] in emails
    assert user2["email"] in emails


def test_get_user(client: TestClient, db: Session, superuser_token_headers):
    # Create a test user
    user_in = {
        "email": "get_test_user@example.com",
        "password": "password123",
        "full_name": "Get Test User",
    }
    user = crud_user.create(db, obj_in=user_in)
    
    # Test get user
    response = client.get(f"/api/v1/users/{user.id}", headers=superuser_token_headers)
    assert response.status_code == 200
    data = response.json()
    assert data["email"] == user_in["email"]
    assert data["full_name"] == user_in["full_name"]


def test_update_user(client: TestClient, db: Session, superuser_token_headers):
    # Create a test user
    user_in = {
        "email": "update_test_user@example.com",
        "password": "password123",
        "full_name": "Update Test User",
    }
    user = crud_user.create(db, obj_in=user_in)
    
    # Test update user
    update_data = {
        "full_name": "Updated Test User",
    }
    response = client.patch(
        f"/api/v1/users/{user.id}", 
        json=update_data,
        headers=superuser_token_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["full_name"] == update_data["full_name"]
    assert data["email"] == user_in["email"]  # Email should not change


def test_update_user_password(client: TestClient, db: Session, superuser_token_headers):
    # Create a test user
    user_in = {
        "email": "password_test_user@example.com",
        "password": "password123",
        "full_name": "Password Test User",
    }
    user = crud_user.create(db, obj_in=user_in)
    
    # Test update user password
    update_data = {
        "password": "new_password123",
    }
    response = client.patch(
        f"/api/v1/users/{user.id}", 
        json=update_data,
        headers=superuser_token_headers
    )
    assert response.status_code == 200
    
    # Test login with new password
    login_data = {
        "username": user_in["email"],
        "password": "new_password123",
    }
    response = client.post("/api/v1/auth/login", data=login_data)
    assert response.status_code == 200
    tokens = response.json()
    assert "access_token" in tokens


def test_delete_user(client: TestClient, db: Session, superuser_token_headers):
    # Create a test user
    user_in = {
        "email": "delete_test_user@example.com",
        "password": "password123",
        "full_name": "Delete Test User",
    }
    user = crud_user.create(db, obj_in=user_in)
    
    # Test delete user
    response = client.delete(
        f"/api/v1/users/{user.id}", 
        headers=superuser_token_headers
    )
    assert response.status_code == 204
    
    # Verify user is deleted or deactivated
    response = client.get(
        f"/api/v1/users/{user.id}", 
        headers=superuser_token_headers
    )
    assert response.status_code in [404, 200]
    if response.status_code == 200:
        data = response.json()
        assert data["is_active"] is False