from fastapi.testclient import TestClient
import pytest
from sqlalchemy.orm import Session
import uuid

from app.models.user import User
from app.models.profile import Profile
from app.models.medication import Medication


@pytest.fixture
def test_profile(db: Session):
    # Create a test user
    user = User(
        email="med_test@example.com",
        hashed_password="hashed_password",
        full_name="Med Test User",
        is_active=True,
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    
    # Create a test profile
    profile = Profile(
        name="Test Profile",
        date_of_birth="1990-01-01",
        gender="male",
        is_primary=True,
        user_id=user.id,
    )
    db.add(profile)
    db.commit()
    db.refresh(profile)
    
    return profile


def test_create_medication(client: TestClient, db: Session, test_profile, superuser_token_headers):
    medication_data = {
        "name": "Test Medication",
        "dosage": "100",
        "dosage_unit": "mg",
        "medication_type": "pill",
        "instructions": "Take with food",
        "notes": "For testing",
        "color": "#FF5733",
        "icon": "pill",
        "refill_reminder": True,
        "refill_reminder_days": 7,
        "current_quantity": 30,
        "refill_quantity": 60,
        "profile_id": str(test_profile.id),
    }
    
    response = client.post("/api/v1/medications", json=medication_data, headers=superuser_token_headers)
    assert response.status_code == 201
    data = response.json()
    assert data["name"] == medication_data["name"]
    assert data["profile_id"] == medication_data["profile_id"]
    assert "id" in data


def test_get_medications(client: TestClient, db: Session, test_profile, superuser_token_headers):
    # Create test medications
    medication1 = Medication(
        name="Medication 1",
        dosage="100",
        dosage_unit="mg",
        medication_type="pill",
        profile_id=test_profile.id,
        user_id=test_profile.user_id,
    )
    medication2 = Medication(
        name="Medication 2",
        dosage="200",
        dosage_unit="mg",
        medication_type="liquid",
        profile_id=test_profile.id,
        user_id=test_profile.user_id,
    )
    db.add(medication1)
    db.add(medication2)
    db.commit()
    
    # Test get medications
    response = client.get(
        f"/api/v1/medications?profile_id={test_profile.id}", 
        headers=superuser_token_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["name"] in ["Medication 1", "Medication 2"]
    assert data[1]["name"] in ["Medication 1", "Medication 2"]


def test_get_medication(client: TestClient, db: Session, test_profile, superuser_token_headers):
    # Create test medication
    medication = Medication(
        name="Single Medication",
        dosage="150",
        dosage_unit="mg",
        medication_type="pill",
        profile_id=test_profile.id,
        user_id=test_profile.user_id,
    )
    db.add(medication)
    db.commit()
    db.refresh(medication)
    
    # Test get single medication
    response = client.get(
        f"/api/v1/medications/{medication.id}", 
        headers=superuser_token_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Single Medication"
    assert data["dosage"] == "150"


def test_update_medication(client: TestClient, db: Session, test_profile, superuser_token_headers):
    # Create test medication
    medication = Medication(
        name="Update Medication",
        dosage="100",
        dosage_unit="mg",
        medication_type="pill",
        profile_id=test_profile.id,
        user_id=test_profile.user_id,
    )
    db.add(medication)
    db.commit()
    db.refresh(medication)
    
    # Test update medication
    update_data = {
        "name": "Updated Medication",
        "dosage": "200",
        "notes": "Updated notes",
    }
    response = client.patch(
        f"/api/v1/medications/{medication.id}", 
        json=update_data,
        headers=superuser_token_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["name"] == "Updated Medication"
    assert data["dosage"] == "200"
    assert data["notes"] == "Updated notes"


def test_delete_medication(client: TestClient, db: Session, test_profile, superuser_token_headers):
    # Create test medication
    medication = Medication(
        name="Delete Medication",
        dosage="100",
        dosage_unit="mg",
        medication_type="pill",
        profile_id=test_profile.id,
        user_id=test_profile.user_id,
    )
    db.add(medication)
    db.commit()
    db.refresh(medication)
    
    # Test delete medication
    response = client.delete(
        f"/api/v1/medications/{medication.id}", 
        headers=superuser_token_headers
    )
    assert response.status_code == 204
    
    # Verify medication is deleted
    response = client.get(
        f"/api/v1/medications/{medication.id}", 
        headers=superuser_token_headers
    )
    assert response.status_code == 404