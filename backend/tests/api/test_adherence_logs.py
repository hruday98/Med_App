from fastapi.testclient import TestClient
import pytest
from sqlalchemy.orm import Session
import uuid
from datetime import datetime

from app.models.user import User
from app.models.profile import Profile
from app.models.medication import Medication
from app.models.schedule import Schedule
from app.models.dose import Dose
from app.models.adherence_log import AdherenceLog


@pytest.fixture
def test_dose(db: Session):
    # Create a test user
    user = User(
        email="adherence_test@example.com",
        hashed_password="hashed_password",
        full_name="Adherence Test User",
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
    
    # Create a test medication
    medication = Medication(
        name="Test Medication",
        dosage="100",
        dosage_unit="mg",
        medication_type="pill",
        profile_id=profile.id,
        user_id=user.id,
    )
    db.add(medication)
    db.commit()
    db.refresh(medication)
    
    # Create a test schedule
    schedule = Schedule(
        medication_id=medication.id,
        schedule_type="daily",
        start_date="2023-09-01",
        times=["08:00:00"],
        dose_quantity=1,
        dose_unit="pill",
        active=True,
    )
    db.add(schedule)
    db.commit()
    db.refresh(schedule)
    
    # Create a test dose
    dose = Dose(
        schedule_id=schedule.id,
        scheduled_time=datetime.fromisoformat("2023-09-01T08:00:00"),
    )
    db.add(dose)
    db.commit()
    db.refresh(dose)
    
    return {
        "dose": dose,
        "medication": medication,
        "profile": profile,
        "user": user,
    }


def test_create_adherence_log(client: TestClient, db: Session, test_dose, superuser_token_headers):
    adherence_data = {
        "dose_id": str(test_dose["dose"].id),
        "medication_id": str(test_dose["medication"].id),
        "profile_id": str(test_dose["profile"].id),
        "status": "taken",
        "timestamp": "2023-09-01T08:05:00",
        "notes": "Test notes",
    }
    
    response = client.post("/api/v1/adherence-logs", json=adherence_data, headers=superuser_token_headers)
    assert response.status_code == 201
    data = response.json()
    assert data["dose_id"] == adherence_data["dose_id"]
    assert data["status"] == adherence_data["status"]
    assert "id" in data


def test_get_adherence_logs(client: TestClient, db: Session, test_dose, superuser_token_headers):
    # Create test adherence logs
    log1 = AdherenceLog(
        dose_id=test_dose["dose"].id,
        medication_id=test_dose["medication"].id,
        profile_id=test_dose["profile"].id,
        status="taken",
        timestamp=datetime.fromisoformat("2023-09-01T08:05:00"),
    )
    log2 = AdherenceLog(
        dose_id=test_dose["dose"].id,
        medication_id=test_dose["medication"].id,
        profile_id=test_dose["profile"].id,
        status="skipped",
        timestamp=datetime.fromisoformat("2023-09-02T08:05:00"),
        notes="Feeling better",
    )
    db.add(log1)
    db.add(log2)
    db.commit()
    
    # Test get adherence logs
    response = client.get(
        f"/api/v1/adherence-logs?profile_id={test_dose['profile'].id}", 
        headers=superuser_token_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["status"] in ["taken", "skipped"]
    assert data[1]["status"] in ["taken", "skipped"]


def test_get_adherence_log(client: TestClient, db: Session, test_dose, superuser_token_headers):
    # Create test adherence log
    log = AdherenceLog(
        dose_id=test_dose["dose"].id,
        medication_id=test_dose["medication"].id,
        profile_id=test_dose["profile"].id,
        status="taken",
        timestamp=datetime.fromisoformat("2023-09-01T08:05:00"),
    )
    db.add(log)
    db.commit()
    db.refresh(log)
    
    # Test get single adherence log
    response = client.get(
        f"/api/v1/adherence-logs/{log.id}", 
        headers=superuser_token_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == "taken"
    assert data["dose_id"] == str(test_dose["dose"].id)


def test_update_adherence_log(client: TestClient, db: Session, test_dose, superuser_token_headers):
    # Create test adherence log
    log = AdherenceLog(
        dose_id=test_dose["dose"].id,
        medication_id=test_dose["medication"].id,
        profile_id=test_dose["profile"].id,
        status="taken",
        timestamp=datetime.fromisoformat("2023-09-01T08:05:00"),
    )
    db.add(log)
    db.commit()
    db.refresh(log)
    
    # Test update adherence log
    update_data = {
        "status": "skipped",
        "notes": "Updated notes",
    }
    response = client.patch(
        f"/api/v1/adherence-logs/{log.id}", 
        json=update_data,
        headers=superuser_token_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["status"] == update_data["status"]
    assert data["notes"] == update_data["notes"]


def test_delete_adherence_log(client: TestClient, db: Session, test_dose, superuser_token_headers):
    # Create test adherence log
    log = AdherenceLog(
        dose_id=test_dose["dose"].id,
        medication_id=test_dose["medication"].id,
        profile_id=test_dose["profile"].id,
        status="taken",
        timestamp=datetime.fromisoformat("2023-09-01T08:05:00"),
    )
    db.add(log)
    db.commit()
    db.refresh(log)
    
    # Test delete adherence log
    response = client.delete(
        f"/api/v1/adherence-logs/{log.id}", 
        headers=superuser_token_headers
    )
    assert response.status_code == 204
    
    # Verify adherence log is deleted
    response = client.get(
        f"/api/v1/adherence-logs/{log.id}", 
        headers=superuser_token_headers
    )
    assert response.status_code == 404