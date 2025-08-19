from fastapi.testclient import TestClient
import pytest
from sqlalchemy.orm import Session
import uuid

from app.models.user import User
from app.models.profile import Profile


@pytest.fixture
def test_user(db: Session):
    # Create a test user
    user = User(
        email="profile_test@example.com",
        hashed_password="hashed_password",
        full_name="Profile Test User",
        is_active=True,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    return user


def test_create_profile(client: TestClient, db: Session, test_user, superuser_token_headers):
    profile_data = {
        "name": "Test Profile",
        "date_of_birth": "1990-01-01",
        "gender": "male",
        "is_primary": True,
        "user_id": str(test_user.id),
    }
    
    response = client.post("/api/v1/profiles", json=profile_data, headers=superuser_token_headers)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == profile_data["name"]
    assert data["user_id"] == profile_data["user_id"]
    assert "id" in data


def test_get_profiles(client: TestClient, db: Session, test_user, superuser_token_headers):
    # Create test profiles
    profile1 = Profile(
        name="Profile 1",
        date_of_birth="1990-01-01",
        gender="male",
        is_primary=True,
        user_id=test_user.id,
    )
    profile2 = Profile(
        name="Profile 2",
        date_of_birth="1995-05-05",
        gender="female",
        is_primary=False,
        user_id=test_user.id,
    )
    db.add(profile1)
    db.add(profile2)
    db.commit()
    
    # Test get profiles
    response = client.get(
        f"/api/v1/profiles?user_id={test_user.id}", 
        headers=superuser_token_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["name"] in ["Profile 1", "Profile 2"]
    assert data[1]["name"] in ["Profile 1", "Profile 2"]


def test_get_profile(client: TestClient, db: Session, test_user, superuser_token_headers):
    # Create test profile
    profile = Profile(
        name="Single Profile",
        date_of_birth="1990-01-01",
        gender="male",
        is_primary=True,
        user_id=test_user.id,
    )
    db.add(profile)
    db.commit()
    db.refresh(profile)
    
    # Test get single profile
    response = client.get(
        f"/api/v1/profiles/{profile.id}", 
        headers=superuser_token_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Single Profile"
    assert data["gender"] == "male"


def test_update_profile(client: TestClient, db: Session, test_user, superuser_token_headers):
    # Create test profile
    profile = Profile(
        name="Update Profile",
        date_of_birth="1990-01-01",
        gender="male",
        is_primary=True,
        user_id=test_user.id,
    )
    db.add(profile)
    db.commit()
    db.refresh(profile)
    
    # Test update profile
    update_data = {
        "name": "Updated Profile",
        "gender": "female",
    }
    response = client.patch(
        f"/api/v1/profiles/{profile.id}", 
        json=update_data,
        headers=superuser_token_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Updated Profile"
    assert data["gender"] == "female"


def test_delete_profile(client: TestClient, db: Session, test_user, superuser_token_headers):
    # Create test profile
    profile = Profile(
        name="Delete Profile",
        date_of_birth="1990-01-01",
        gender="male",
        is_primary=False,  # Not primary so it can be deleted
        user_id=test_user.id,
    )
    db.add(profile)
    db.commit()
    db.refresh(profile)
    
    # Test delete profile
    response = client.delete(
        f"/api/v1/profiles/{profile.id}", 
        headers=superuser_token_headers
    )
    assert response.status_code == 204
    
    # Verify profile is deleted
    response = client.get(
        f"/api/v1/profiles/{profile.id}", 
        headers=superuser_token_headers
    )
    assert response.status_code == 404