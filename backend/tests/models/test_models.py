import pytest
from sqlalchemy.orm import Session
from datetime import datetime, timedelta

from app.models.user import User
from app.models.profile import Profile
from app.models.medication import Medication
from app.models.schedule import Schedule
from app.models.dose import Dose
from app.models.adherence_log import AdherenceLog


def test_user_model(db: Session):
    user = User(
        email="test_user@example.com",
        hashed_password="hashed_password",
        full_name="Test User",
        is_active=True,
        is_superuser=False
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    
    assert user.id is not None
    assert user.email == "test_user@example.com"
    assert user.full_name == "Test User"
    assert user.is_active is True
    assert user.is_superuser is False


def test_profile_model(db: Session):
    # Create a user first
    user = User(
        email="profile_test@example.com",
        hashed_password="hashed_password",
        full_name="Profile Test User"
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    
    # Create a profile for the user
    profile = Profile(
        user_id=user.id,
        name="Test Profile",
        date_of_birth=datetime(1990, 1, 1),
        gender="male",
        weight=70.5,
        height=175.0,
        allergies=["penicillin", "peanuts"],
        conditions=["hypertension"],
        notes="Test notes"
    )
    db.add(profile)
    db.commit()
    db.refresh(profile)
    
    assert profile.id is not None
    assert profile.user_id == user.id
    assert profile.name == "Test Profile"
    assert profile.date_of_birth == datetime(1990, 1, 1)
    assert profile.gender == "male"
    assert profile.weight == 70.5
    assert profile.height == 175.0
    assert "penicillin" in profile.allergies
    assert "hypertension" in profile.conditions
    assert profile.notes == "Test notes"
    assert profile.user == user


def test_medication_model(db: Session):
    # Create a user and profile first
    user = User(
        email="med_test@example.com",
        hashed_password="hashed_password",
        full_name="Med Test User"
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    
    profile = Profile(
        user_id=user.id,
        name="Med Test Profile"
    )
    db.add(profile)
    db.commit()
    db.refresh(profile)
    
    # Create a medication
    medication = Medication(
        profile_id=profile.id,
        name="Aspirin",
        dosage="100mg",
        dosage_form="tablet",
        frequency="daily",
        start_date=datetime.now().date(),
        end_date=(datetime.now() + timedelta(days=30)).date(),
        instructions="Take with food",
        inventory_count=30,
        refill_reminder=True,
        refill_reminder_days=5,
        notes="For headache"
    )
    db.add(medication)
    db.commit()
    db.refresh(medication)
    
    assert medication.id is not None
    assert medication.profile_id == profile.id
    assert medication.name == "Aspirin"
    assert medication.dosage == "100mg"
    assert medication.dosage_form == "tablet"
    assert medication.frequency == "daily"
    assert medication.instructions == "Take with food"
    assert medication.inventory_count == 30
    assert medication.refill_reminder is True
    assert medication.refill_reminder_days == 5
    assert medication.notes == "For headache"
    assert medication.profile == profile


def test_schedule_model(db: Session):
    # Create a user, profile, and medication first
    user = User(
        email="schedule_test@example.com",
        hashed_password="hashed_password",
        full_name="Schedule Test User"
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    
    profile = Profile(
        user_id=user.id,
        name="Schedule Test Profile"
    )
    db.add(profile)
    db.commit()
    db.refresh(profile)
    
    medication = Medication(
        profile_id=profile.id,
        name="Lisinopril",
        dosage="10mg",
        dosage_form="tablet"
    )
    db.add(medication)
    db.commit()
    db.refresh(medication)
    
    # Create a schedule
    schedule = Schedule(
        medication_id=medication.id,
        days_of_week=["Monday", "Wednesday", "Friday"],
        times_of_day=["08:00", "20:00"],
        start_date=datetime.now().date(),
        end_date=(datetime.now() + timedelta(days=30)).date(),
        repeat_interval=1,
        repeat_unit="day",
        active=True
    )
    db.add(schedule)
    db.commit()
    db.refresh(schedule)
    
    assert schedule.id is not None
    assert schedule.medication_id == medication.id
    assert "Monday" in schedule.days_of_week
    assert "08:00" in schedule.times_of_day
    assert schedule.repeat_interval == 1
    assert schedule.repeat_unit == "day"
    assert schedule.active is True
    assert schedule.medication == medication


def test_dose_model(db: Session):
    # Create a user, profile, medication, and schedule first
    user = User(
        email="dose_test@example.com",
        hashed_password="hashed_password",
        full_name="Dose Test User"
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    
    profile = Profile(
        user_id=user.id,
        name="Dose Test Profile"
    )
    db.add(profile)
    db.commit()
    db.refresh(profile)
    
    medication = Medication(
        profile_id=profile.id,
        name="Metformin",
        dosage="500mg",
        dosage_form="tablet"
    )
    db.add(medication)
    db.commit()
    db.refresh(medication)
    
    schedule = Schedule(
        medication_id=medication.id,
        times_of_day=["08:00"],
        repeat_interval=1,
        repeat_unit="day"
    )
    db.add(schedule)
    db.commit()
    db.refresh(schedule)
    
    # Create a dose
    scheduled_time = datetime.now()
    dose = Dose(
        schedule_id=schedule.id,
        scheduled_time=scheduled_time,
        taken=False,
        skipped=False,
        snoozed=True,
        snoozed_time=scheduled_time,
        snoozed_until=scheduled_time + timedelta(minutes=30)
    )
    db.add(dose)
    db.commit()
    db.refresh(dose)
    
    assert dose.id is not None
    assert dose.schedule_id == schedule.id
    assert dose.scheduled_time == scheduled_time
    assert dose.taken is False
    assert dose.skipped is False
    assert dose.snoozed is True
    assert dose.snoozed_time == scheduled_time
    assert dose.snoozed_until == scheduled_time + timedelta(minutes=30)
    assert dose.schedule == schedule


def test_adherence_log_model(db: Session):
    # Create a user, profile, medication, schedule, and dose first
    user = User(
        email="adherence_test@example.com",
        hashed_password="hashed_password",
        full_name="Adherence Test User"
    )
    db.add(user)
    db.commit()
    db.refresh(user)
    
    profile = Profile(
        user_id=user.id,
        name="Adherence Test Profile"
    )
    db.add(profile)
    db.commit()
    db.refresh(profile)
    
    medication = Medication(
        profile_id=profile.id,
        name="Atorvastatin",
        dosage="20mg",
        dosage_form="tablet"
    )
    db.add(medication)
    db.commit()
    db.refresh(medication)
    
    schedule = Schedule(
        medication_id=medication.id,
        times_of_day=["20:00"],
        repeat_interval=1,
        repeat_unit="day"
    )
    db.add(schedule)
    db.commit()
    db.refresh(schedule)
    
    dose = Dose(
        schedule_id=schedule.id,
        scheduled_time=datetime.now()
    )
    db.add(dose)
    db.commit()
    db.refresh(dose)
    
    # Create an adherence log
    timestamp = datetime.now()
    adherence_log = AdherenceLog(
        dose_id=dose.id,
        medication_id=medication.id,
        profile_id=profile.id,
        status="taken",
        timestamp=timestamp,
        notes="Taken with dinner"
    )
    db.add(adherence_log)
    db.commit()
    db.refresh(adherence_log)
    
    assert adherence_log.id is not None
    assert adherence_log.dose_id == dose.id
    assert adherence_log.medication_id == medication.id
    assert adherence_log.profile_id == profile.id
    assert adherence_log.status == "taken"
    assert adherence_log.timestamp == timestamp
    assert adherence_log.notes == "Taken with dinner"
    assert adherence_log.dose == dose
    assert adherence_log.medication == medication
    assert adherence_log.profile == profile