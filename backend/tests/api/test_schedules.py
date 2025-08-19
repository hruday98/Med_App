from fastapi.testclient import TestClient
import pytest
from sqlalchemy.orm import Session
import uuid

from app.models.user import User
from app.models.profile import Profile
from app.models.medication import Medication
from app.models.schedule import Schedule


@pytest.fixture
def test_medication(db: Session):
    # Create a test user
    user = User(
        email="schedule_test@example.com",
        hashed_password="hashed_password",
        full_name="Schedule Test User",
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
    
    return medication


def test_create_schedule(client: TestClient, db: Session, test_medication, superuser_token_headers):
    schedule_data = {
        "medication_id": str(test_medication.id),
        "schedule_type": "daily",
        "days_of_week": None,
        "interval_days": None,
        "start_date": "2023-09-01",
        "end_date": None,
        "times": ["08:00:00", "20:00:00"],
        "dose_quantity": 1,
        "dose_unit": "pill",
        "active": True,
    }
    
    response = client.post("/api/v1/schedules", json=schedule_data, headers=superuser_token_headers)
    assert response.status_code == 201
    data = response.json()
    assert data["medication_id"] == schedule_data["medication_id"]
    assert data["schedule_type"] == schedule_data["schedule_type"]
    assert "id" in data


def test_get_schedules(client: TestClient, db: Session, test_medication, superuser_token_headers):
    # Create test schedules
    schedule1 = Schedule(
        medication_id=test_medication.id,
        schedule_type="daily",
        start_date="2023-09-01",
        times=["08:00:00"],
        dose_quantity=1,
        dose_unit="pill",
        active=True,
    )
    schedule2 = Schedule(
        medication_id=test_medication.id,
        schedule_type="weekly",
        days_of_week=[1, 3, 5],  # Monday, Wednesday, Friday
        start_date="2023-09-01",
        times=["12:00:00"],
        dose_quantity=2,
        dose_unit="pill",
        active=True,
    )
    db.add(schedule1)
    db.add(schedule2)
    db.commit()
    
    # Test get schedules
    response = client.get(
        f"/api/v1/schedules?medication_id={test_medication.id}", 
        headers=superuser_token_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert len(data) == 2
    assert data[0]["schedule_type"] in ["daily", "weekly"]
    assert data[1]["schedule_type"] in ["daily", "weekly"]


def test_get_schedule(client: TestClient, db: Session, test_medication, superuser_token_headers):
    # Create test schedule
    schedule = Schedule(
        medication_id=test_medication.id,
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
    
    # Test get single schedule
    response = client.get(
        f"/api/v1/schedules/{schedule.id}", 
        headers=superuser_token_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["schedule_type"] == "daily"
    assert data["dose_quantity"] == 1


def test_update_schedule(client: TestClient, db: Session, test_medication, superuser_token_headers):
    # Create test schedule
    schedule = Schedule(
        medication_id=test_medication.id,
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
    
    # Test update schedule
    update_data = {
        "times": ["09:00:00", "21:00:00"],
        "dose_quantity": 2,
    }
    response = client.patch(
        f"/api/v1/schedules/{schedule.id}", 
        json=update_data,
        headers=superuser_token_headers
    )
    assert response.status_code == 200
    data = response.json()
    assert data["times"] == update_data["times"]
    assert data["dose_quantity"] == update_data["dose_quantity"]


def test_delete_schedule(client: TestClient, db: Session, test_medication, superuser_token_headers):
    # Create test schedule
    schedule = Schedule(
        medication_id=test_medication.id,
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
    
    # Test delete schedule
    response = client.delete(
        f"/api/v1/schedules/{schedule.id}", 
        headers=superuser_token_headers
    )
    assert response.status_code == 204
    
    # Verify schedule is deleted
    response = client.get(
        f"/api/v1/schedules/{schedule.id}", 
        headers=superuser_token_headers
    )
    assert response.status_code == 404