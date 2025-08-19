from fastapi.testclient import TestClient
import pytest
from sqlalchemy.orm import Session
import uuid
from datetime import datetime, timedelta

from app.models.user import User
from app.models.profile import Profile
from app.models.medication import Medication
from app.models.schedule import Schedule
from app.models.dose import Dose
from app.models.adherence_log import AdherenceLog


@pytest.fixture
def test_user_data(db: Session):
    # Create a test user
    user = User(
        email="sync_test@example.com",
        hashed_password="hashed_password",
        full_name="Sync Test User",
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
    
    return {
        "user": user,
        "profile": profile,
    }


def test_sync_data(client: TestClient, db: Session, test_user_data, superuser_token_headers):
    # Prepare sync data
    now = datetime.now()
    yesterday = now - timedelta(days=1)
    
    # Create data to sync
    sync_data = {
        "last_sync_timestamp": yesterday.isoformat(),
        "medications": [
            {
                "id": str(uuid.uuid4()),
                "name": "Synced Medication",
                "dosage": "100",
                "dosage_unit": "mg",
                "medication_type": "pill",
                "instructions": "Take with food",
                "notes": "For testing sync",
                "color": "#FF5733",
                "icon": "pill",
                "refill_reminder": True,
                "refill_reminder_days": 7,
                "current_quantity": 30,
                "refill_quantity": 60,
                "profile_id": str(test_user_data["profile"].id),
                "user_id": str(test_user_data["user"].id),
                "created_at": now.isoformat(),
                "updated_at": now.isoformat(),
            }
        ],
        "schedules": [
            {
                "id": str(uuid.uuid4()),
                "medication_id": "",  # Will be filled after response
                "schedule_type": "daily",
                "days_of_week": None,
                "interval_days": None,
                "start_date": "2023-09-01",
                "end_date": None,
                "times": ["08:00:00", "20:00:00"],
                "dose_quantity": 1,
                "dose_unit": "pill",
                "active": True,
                "created_at": now.isoformat(),
                "updated_at": now.isoformat(),
            }
        ],
        "adherence_logs": [
            {
                "id": str(uuid.uuid4()),
                "dose_id": "",  # Will be filled after response
                "medication_id": "",  # Will be filled after response
                "profile_id": str(test_user_data["profile"].id),
                "status": "taken",
                "timestamp": now.isoformat(),
                "notes": "Synced log",
                "created_at": now.isoformat(),
                "updated_at": now.isoformat(),
            }
        ]
    }
    
    # Send sync request
    response = client.post(
        "/api/v1/sync",
        json=sync_data,
        headers=superuser_token_headers
    )
    assert response.status_code == 200
    data = response.json()
    
    # Check response structure
    assert "sync_timestamp" in data
    assert "medications" in data
    assert "schedules" in data
    assert "adherence_logs" in data
    
    # Check that our medication was synced
    assert len(data["medications"]) >= 1
    
    # Get the medication ID for the next test
    medication_id = None
    for med in data["medications"]:
        if med["name"] == "Synced Medication":
            medication_id = med["id"]
            break
    
    assert medication_id is not None
    
    # Update the schedule with the medication ID
    sync_data["schedules"][0]["medication_id"] = medication_id
    
    # Send another sync request with updated data
    response = client.post(
        "/api/v1/sync",
        json=sync_data,
        headers=superuser_token_headers
    )
    assert response.status_code == 200
    data = response.json()
    
    # Check that our schedule was synced
    assert len(data["schedules"]) >= 1
    
    # Get the schedule ID for the next test
    schedule_id = None
    for sched in data["schedules"]:
        if sched["medication_id"] == medication_id:
            schedule_id = sched["id"]
            break
    
    assert schedule_id is not None
    
    # Create a dose for the schedule
    dose = Dose(
        schedule_id=uuid.UUID(schedule_id),
        scheduled_time=datetime.now(),
    )
    db.add(dose)
    db.commit()
    db.refresh(dose)
    
    # Update the adherence log with the dose and medication IDs
    sync_data["adherence_logs"][0]["dose_id"] = str(dose.id)
    sync_data["adherence_logs"][0]["medication_id"] = medication_id
    
    # Send a final sync request with the adherence log
    response = client.post(
        "/api/v1/sync",
        json=sync_data,
        headers=superuser_token_headers
    )
    assert response.status_code == 200
    data = response.json()
    
    # Check that our adherence log was synced
    assert len(data["adherence_logs"]) >= 1