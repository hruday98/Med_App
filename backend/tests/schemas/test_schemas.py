import pytest
from pydantic import ValidationError
from datetime import datetime, date

from app.schemas.user import UserCreate, UserUpdate, UserResponse
from app.schemas.token import Token, TokenPayload
from app.schemas.profile import ProfileCreate, ProfileUpdate, ProfileResponse
from app.schemas.medication import MedicationCreate, MedicationUpdate, MedicationResponse
from app.schemas.schedule import ScheduleCreate, ScheduleUpdate, ScheduleResponse
from app.schemas.dose import DoseCreate, DoseUpdate, DoseResponse
from app.schemas.adherence_log import AdherenceLogCreate, AdherenceLogUpdate, AdherenceLogResponse


def test_user_create_schema():
    # Test valid data
    user_data = {
        "email": "test@example.com",
        "password": "password123",
        "full_name": "Test User",
        "is_active": True,
        "is_superuser": False
    }
    user = UserCreate(**user_data)
    assert user.email == user_data["email"]
    assert user.password == user_data["password"]
    assert user.full_name == user_data["full_name"]
    assert user.is_active == user_data["is_active"]
    assert user.is_superuser == user_data["is_superuser"]
    
    # Test required fields
    with pytest.raises(ValidationError):
        UserCreate(full_name="Test User")
    
    with pytest.raises(ValidationError):
        UserCreate(email="test@example.com", full_name="Test User")


def test_user_update_schema():
    # Test valid data
    user_data = {
        "password": "new_password",
        "full_name": "Updated User",
        "is_active": False
    }
    user = UserUpdate(**user_data)
    assert user.password == user_data["password"]
    assert user.full_name == user_data["full_name"]
    assert user.is_active == user_data["is_active"]
    
    # Test partial update
    user = UserUpdate(full_name="Only Name Update")
    assert user.full_name == "Only Name Update"
    assert user.password is None
    assert user.is_active is None


def test_token_schema():
    token_data = {
        "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9.eyJzdWIiOiIxMjM0NTY3ODkwIiwibmFtZSI6IkpvaG4gRG9lIiwiaWF0IjoxNTE2MjM5MDIyfQ.SflKxwRJSMeKKF2QT4fwpMeJf36POk6yJV_adQssw5c",
        "token_type": "bearer"
    }
    token = Token(**token_data)
    assert token.access_token == token_data["access_token"]
    assert token.token_type == token_data["token_type"]
    
    # Test required fields
    with pytest.raises(ValidationError):
        Token(token_type="bearer")


def test_token_payload_schema():
    payload_data = {
        "sub": "user123",
        "exp": 1643673600
    }
    payload = TokenPayload(**payload_data)
    assert payload.sub == payload_data["sub"]
    assert payload.exp == payload_data["exp"]
    
    # Test required fields
    with pytest.raises(ValidationError):
        TokenPayload()


def test_profile_create_schema():
    profile_data = {
        "name": "Test Profile",
        "date_of_birth": date(1990, 1, 1),
        "gender": "male",
        "weight": 70.5,
        "height": 175.0,
        "allergies": ["penicillin", "peanuts"],
        "conditions": ["hypertension"],
        "notes": "Test notes"
    }
    profile = ProfileCreate(**profile_data)
    assert profile.name == profile_data["name"]
    assert profile.date_of_birth == profile_data["date_of_birth"]
    assert profile.gender == profile_data["gender"]
    assert profile.weight == profile_data["weight"]
    assert profile.height == profile_data["height"]
    assert profile.allergies == profile_data["allergies"]
    assert profile.conditions == profile_data["conditions"]
    assert profile.notes == profile_data["notes"]
    
    # Test required fields
    with pytest.raises(ValidationError):
        ProfileCreate()


def test_medication_create_schema():
    medication_data = {
        "name": "Aspirin",
        "dosage": "100mg",
        "dosage_form": "tablet",
        "frequency": "daily",
        "start_date": date.today(),
        "end_date": date.today(),
        "instructions": "Take with food",
        "inventory_count": 30,
        "refill_reminder": True,
        "refill_reminder_days": 5,
        "notes": "For headache"
    }
    medication = MedicationCreate(**medication_data)
    assert medication.name == medication_data["name"]
    assert medication.dosage == medication_data["dosage"]
    assert medication.dosage_form == medication_data["dosage_form"]
    assert medication.frequency == medication_data["frequency"]
    assert medication.start_date == medication_data["start_date"]
    assert medication.end_date == medication_data["end_date"]
    assert medication.instructions == medication_data["instructions"]
    assert medication.inventory_count == medication_data["inventory_count"]
    assert medication.refill_reminder == medication_data["refill_reminder"]
    assert medication.refill_reminder_days == medication_data["refill_reminder_days"]
    assert medication.notes == medication_data["notes"]
    
    # Test required fields
    with pytest.raises(ValidationError):
        MedicationCreate()


def test_schedule_create_schema():
    schedule_data = {
        "medication_id": 1,
        "days_of_week": ["Monday", "Wednesday", "Friday"],
        "times_of_day": ["08:00", "20:00"],
        "start_date": date.today(),
        "end_date": date.today(),
        "repeat_interval": 1,
        "repeat_unit": "day",
        "active": True
    }
    schedule = ScheduleCreate(**schedule_data)
    assert schedule.medication_id == schedule_data["medication_id"]
    assert schedule.days_of_week == schedule_data["days_of_week"]
    assert schedule.times_of_day == schedule_data["times_of_day"]
    assert schedule.start_date == schedule_data["start_date"]
    assert schedule.end_date == schedule_data["end_date"]
    assert schedule.repeat_interval == schedule_data["repeat_interval"]
    assert schedule.repeat_unit == schedule_data["repeat_unit"]
    assert schedule.active == schedule_data["active"]
    
    # Test required fields
    with pytest.raises(ValidationError):
        ScheduleCreate()


def test_dose_create_schema():
    dose_data = {
        "schedule_id": 1,
        "scheduled_time": datetime.now(),
        "taken": False,
        "taken_time": None,
        "skipped": False,
        "skipped_time": None,
        "snoozed": False,
        "snoozed_time": None,
        "snoozed_until": None
    }
    dose = DoseCreate(**dose_data)
    assert dose.schedule_id == dose_data["schedule_id"]
    assert dose.scheduled_time == dose_data["scheduled_time"]
    assert dose.taken == dose_data["taken"]
    assert dose.taken_time == dose_data["taken_time"]
    assert dose.skipped == dose_data["skipped"]
    assert dose.skipped_time == dose_data["skipped_time"]
    assert dose.snoozed == dose_data["snoozed"]
    assert dose.snoozed_time == dose_data["snoozed_time"]
    assert dose.snoozed_until == dose_data["snoozed_until"]
    
    # Test required fields
    with pytest.raises(ValidationError):
        DoseCreate()


def test_adherence_log_create_schema():
    log_data = {
        "dose_id": 1,
        "medication_id": 1,
        "profile_id": 1,
        "status": "taken",
        "timestamp": datetime.now(),
        "notes": "Taken with dinner"
    }
    log = AdherenceLogCreate(**log_data)
    assert log.dose_id == log_data["dose_id"]
    assert log.medication_id == log_data["medication_id"]
    assert log.profile_id == log_data["profile_id"]
    assert log.status == log_data["status"]
    assert log.timestamp == log_data["timestamp"]
    assert log.notes == log_data["notes"]
    
    # Test required fields
    with pytest.raises(ValidationError):
        AdherenceLogCreate()
    
    # Test enum validation
    with pytest.raises(ValidationError):
        AdherenceLogCreate(
            dose_id=1,
            medication_id=1,
            profile_id=1,
            status="invalid_status",
            timestamp=datetime.now()
        )