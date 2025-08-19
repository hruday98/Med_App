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
def test_data(db: Session):
    # Create a test user
    user = User(
        email="reports_test@example.com",
        hashed_password="hashed_password",
        full_name="Reports Test User",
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
    
    # Create test medications
    medication1 = Medication(
        name="Medication 1",
        dosage="100",
        dosage_unit="mg",
        medication_type="pill",
        profile_id=profile.id,
        user_id=user.id,
        current_quantity=30,
        refill_quantity=60,
        refill_reminder=True,
        refill_reminder_days=7,
    )
    medication2 = Medication(
        name="Medication 2",
        dosage="200",
        dosage_unit="mg",
        medication_type="liquid",
        profile_id=profile.id,
        user_id=user.id,
        current_quantity=15,
        refill_quantity=30,
        refill_reminder=True,
        refill_reminder_days=5,
    )
    db.add(medication1)
    db.add(medication2)
    db.commit()
    db.refresh(medication1)
    db.refresh(medication2)
    
    # Create test schedules
    schedule1 = Schedule(
        medication_id=medication1.id,
        schedule_type="daily",
        start_date="2023-09-01",
        times=["08:00:00", "20:00:00"],
        dose_quantity=1,
        dose_unit="pill",
        active=True,
    )
    schedule2 = Schedule(
        medication_id=medication2.id,
        schedule_type="daily",
        start_date="2023-09-01",
        times=["12:00:00"],
        dose_quantity=2,
        dose_unit="ml",
        active=True,
    )
    db.add(schedule1)
    db.add(schedule2)
    db.commit()
    db.refresh(schedule1)
    db.refresh(schedule2)
    
    # Create test doses and adherence logs for the past week
    today = datetime.now().date()
    start_date = today - timedelta(days=7)
    
    for i in range(8):  # 8 days including today
        current_date = start_date + timedelta(days=i)
        
        # Morning dose for medication 1
        dose1_morning = Dose(
            schedule_id=schedule1.id,
            scheduled_time=datetime.combine(current_date, datetime.strptime("08:00:00", "%H:%M:%S").time()),
        )
        db.add(dose1_morning)
        db.commit()
        db.refresh(dose1_morning)
        
        # Evening dose for medication 1
        dose1_evening = Dose(
            schedule_id=schedule1.id,
            scheduled_time=datetime.combine(current_date, datetime.strptime("20:00:00", "%H:%M:%S").time()),
        )
        db.add(dose1_evening)
        db.commit()
        db.refresh(dose1_evening)
        
        # Noon dose for medication 2
        dose2 = Dose(
            schedule_id=schedule2.id,
            scheduled_time=datetime.combine(current_date, datetime.strptime("12:00:00", "%H:%M:%S").time()),
        )
        db.add(dose2)
        db.commit()
        db.refresh(dose2)
        
        # Create adherence logs with different statuses
        # For medication 1 morning: taken on most days
        if i < 6:  # First 6 days
            log1_morning = AdherenceLog(
                dose_id=dose1_morning.id,
                medication_id=medication1.id,
                profile_id=profile.id,
                status="taken",
                timestamp=dose1_morning.scheduled_time + timedelta(minutes=5),
            )
            db.add(log1_morning)
        elif i == 6:  # Day 7
            log1_morning = AdherenceLog(
                dose_id=dose1_morning.id,
                medication_id=medication1.id,
                profile_id=profile.id,
                status="skipped",
                timestamp=dose1_morning.scheduled_time + timedelta(minutes=5),
                notes="Feeling better",
            )
            db.add(log1_morning)
        # Day 8 (today) - missed
        
        # For medication 1 evening: taken on some days, missed on others
        if i % 2 == 0 and i < 7:  # Even days and not today
            log1_evening = AdherenceLog(
                dose_id=dose1_evening.id,
                medication_id=medication1.id,
                profile_id=profile.id,
                status="taken",
                timestamp=dose1_evening.scheduled_time + timedelta(minutes=10),
            )
            db.add(log1_evening)
        elif i % 2 == 1 and i < 5:  # Odd days before day 6
            log1_evening = AdherenceLog(
                dose_id=dose1_evening.id,
                medication_id=medication1.id,
                profile_id=profile.id,
                status="skipped",
                timestamp=dose1_evening.scheduled_time + timedelta(minutes=5),
            )
            db.add(log1_evening)
        # Other days - missed
        
        # For medication 2: taken every day except one
        if i != 3 and i < 7:  # All days except day 4 and not today
            log2 = AdherenceLog(
                dose_id=dose2.id,
                medication_id=medication2.id,
                profile_id=profile.id,
                status="taken",
                timestamp=dose2.scheduled_time + timedelta(minutes=7),
            )
            db.add(log2)
        # Day 4 and today - missed
    
    db.commit()
    
    return {
        "user": user,
        "profile": profile,
        "medications": [medication1, medication2],
        "start_date": start_date.isoformat(),
        "end_date": today.isoformat(),
    }


def test_get_adherence_report(client: TestClient, db: Session, test_data, superuser_token_headers):
    response = client.get(
        f"/api/v1/reports/adherence?profile_id={test_data['profile'].id}&start_date={test_data['start_date']}&end_date={test_data['end_date']}", 
        headers=superuser_token_headers
    )
    assert response.status_code == 200
    data = response.json()
    
    # Check report structure
    assert "adherence_rate" in data
    assert "total_doses" in data
    assert "taken_doses" in data
    assert "missed_doses" in data
    assert "skipped_doses" in data
    assert "daily_breakdown" in data
    
    # Check some values
    assert data["total_doses"] == 24  # 3 doses per day for 8 days
    assert data["adherence_rate"] > 0
    assert len(data["daily_breakdown"]) == 8  # 8 days of data


def test_get_inventory_report(client: TestClient, db: Session, test_data, superuser_token_headers):
    response = client.get(
        f"/api/v1/reports/inventory?profile_id={test_data['profile'].id}", 
        headers=superuser_token_headers
    )
    assert response.status_code == 200
    data = response.json()
    
    # Check report structure
    assert "medications" in data
    assert "summary" in data
    assert "total_medications" in data["summary"]
    
    # Check some values
    assert data["summary"]["total_medications"] == 2
    assert len(data["medications"]) == 2
    for med in data["medications"]:
        assert "id" in med
        assert "name" in med
        assert "current_quantity" in med
        assert "estimated_days_remaining" in med


def test_export_adherence_report_pdf(client: TestClient, db: Session, test_data, superuser_token_headers):
    response = client.get(
        f"/api/v1/reports/adherence/export?profile_id={test_data['profile'].id}&start_date={test_data['start_date']}&end_date={test_data['end_date']}&format=pdf", 
        headers=superuser_token_headers
    )
    assert response.status_code == 200
    assert response.headers["content-type"] == "application/pdf"
    assert int(response.headers["content-length"]) > 0


def test_export_adherence_report_csv(client: TestClient, db: Session, test_data, superuser_token_headers):
    response = client.get(
        f"/api/v1/reports/adherence/export?profile_id={test_data['profile'].id}&start_date={test_data['start_date']}&end_date={test_data['end_date']}&format=csv", 
        headers=superuser_token_headers
    )
    assert response.status_code == 200
    assert response.headers["content-type"] == "text/csv"
    assert int(response.headers["content-length"]) > 0