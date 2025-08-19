import pytest
from datetime import datetime, date, timedelta
from fastapi.encoders import jsonable_encoder

from app.utils.schedule import generate_doses
from app.utils.reports import generate_adherence_report, generate_inventory_report
from app.models.schedule import Schedule
from app.models.dose import Dose
from app.models.medication import Medication
from app.models.adherence_log import AdherenceLog


def test_jsonable_encoder():
    # Test with a simple object
    obj = {"name": "Test", "value": 123}
    encoded = jsonable_encoder(obj)
    assert encoded == obj
    
    # Test with a datetime object
    now = datetime.now()
    obj = {"timestamp": now}
    encoded = jsonable_encoder(obj)
    assert isinstance(encoded["timestamp"], str)
    
    # Test with a date object
    today = date.today()
    obj = {"date": today}
    encoded = jsonable_encoder(obj)
    assert isinstance(encoded["date"], str)
    
    # Test with a custom object
    class TestObj:
        def __init__(self, name):
            self.name = name
    
    test_obj = TestObj("Test")
    with pytest.raises(Exception):
        # This should fail because TestObj is not JSON serializable
        jsonable_encoder(test_obj)


def test_generate_doses():
    # Create a schedule
    schedule = Schedule(
        id=1,
        medication_id=1,
        days_of_week=["Monday", "Wednesday", "Friday"],
        times_of_day=["08:00", "20:00"],
        start_date=date.today(),
        end_date=date.today() + timedelta(days=7),
        repeat_interval=1,
        repeat_unit="day",
        active=True
    )
    
    # Generate doses for the schedule
    doses = generate_doses(schedule)
    
    # Verify the doses
    assert isinstance(doses, list)
    assert len(doses) > 0
    
    # Check that all doses have the correct schedule_id
    for dose in doses:
        assert dose.schedule_id == schedule.id
        assert isinstance(dose.scheduled_time, datetime)
        assert dose.taken is False
        assert dose.skipped is False
        assert dose.snoozed is False


def test_generate_adherence_report():
    # Create test data
    profile_id = 1
    start_date = date.today() - timedelta(days=30)
    end_date = date.today()
    
    # Create medications
    medications = [
        Medication(id=1, name="Med1", profile_id=profile_id),
        Medication(id=2, name="Med2", profile_id=profile_id)
    ]
    
    # Create doses
    doses = [
        # Taken doses for Med1
        Dose(id=1, schedule_id=1, scheduled_time=datetime.now() - timedelta(days=20), taken=True),
        Dose(id=2, schedule_id=1, scheduled_time=datetime.now() - timedelta(days=19), taken=True),
        # Missed doses for Med1
        Dose(id=3, schedule_id=1, scheduled_time=datetime.now() - timedelta(days=18), taken=False),
        # Skipped doses for Med1
        Dose(id=4, schedule_id=1, scheduled_time=datetime.now() - timedelta(days=17), skipped=True),
        # Taken doses for Med2
        Dose(id=5, schedule_id=2, scheduled_time=datetime.now() - timedelta(days=20), taken=True),
        # Missed doses for Med2
        Dose(id=6, schedule_id=2, scheduled_time=datetime.now() - timedelta(days=19), taken=False),
        Dose(id=7, schedule_id=2, scheduled_time=datetime.now() - timedelta(days=18), taken=False),
        # Skipped doses for Med2
        Dose(id=8, schedule_id=2, scheduled_time=datetime.now() - timedelta(days=17), skipped=True),
    ]
    
    # Create adherence logs
    adherence_logs = [
        AdherenceLog(id=1, dose_id=1, medication_id=1, profile_id=profile_id, status="taken"),
        AdherenceLog(id=2, dose_id=2, medication_id=1, profile_id=profile_id, status="taken"),
        AdherenceLog(id=3, dose_id=4, medication_id=1, profile_id=profile_id, status="skipped"),
        AdherenceLog(id=4, dose_id=5, medication_id=2, profile_id=profile_id, status="taken"),
        AdherenceLog(id=5, dose_id=8, medication_id=2, profile_id=profile_id, status="skipped"),
    ]
    
    # Generate the report
    report = generate_adherence_report(
        profile_id=profile_id,
        start_date=start_date,
        end_date=end_date,
        medications=medications,
        doses=doses,
        adherence_logs=adherence_logs
    )
    
    # Verify the report
    assert isinstance(report, dict)
    assert "overall_adherence" in report
    assert "medications" in report
    assert len(report["medications"]) == 2
    
    # Check Med1 adherence
    med1 = next(med for med in report["medications"] if med["id"] == 1)
    assert med1["name"] == "Med1"
    assert "adherence_rate" in med1
    assert "total_doses" in med1
    assert "taken_doses" in med1
    assert "missed_doses" in med1
    assert "skipped_doses" in med1
    
    # Check Med2 adherence
    med2 = next(med for med in report["medications"] if med["id"] == 2)
    assert med2["name"] == "Med2"
    assert "adherence_rate" in med2
    assert "total_doses" in med2
    assert "taken_doses" in med2
    assert "missed_doses" in med2
    assert "skipped_doses" in med2


def test_generate_inventory_report():
    # Create test data
    profile_id = 1
    
    # Create medications
    medications = [
        Medication(
            id=1, 
            name="Med1", 
            profile_id=profile_id, 
            inventory_count=30,
            dosage="10mg",
            frequency="daily"
        ),
        Medication(
            id=2, 
            name="Med2", 
            profile_id=profile_id, 
            inventory_count=5,
            dosage="20mg",
            frequency="twice daily"
        )
    ]
    
    # Generate the report
    report = generate_inventory_report(
        profile_id=profile_id,
        medications=medications
    )
    
    # Verify the report
    assert isinstance(report, dict)
    assert "medications" in report
    assert len(report["medications"]) == 2
    
    # Check Med1 inventory
    med1 = next(med for med in report["medications"] if med["id"] == 1)
    assert med1["name"] == "Med1"
    assert "inventory_count" in med1
    assert med1["inventory_count"] == 30
    assert "needs_refill" in med1
    assert "estimated_days_remaining" in med1
    
    # Check Med2 inventory
    med2 = next(med for med in report["medications"] if med["id"] == 2)
    assert med2["name"] == "Med2"
    assert "inventory_count" in med2
    assert med2["inventory_count"] == 5
    assert "needs_refill" in med2
    assert "estimated_days_remaining" in med2
    
    # Med2 should need a refill soon
    assert med2["needs_refill"] is True