# MediPulse API Documentation

This document provides details about the MediPulse API endpoints, request/response formats, and authentication.

## Base URL

```
http://localhost:8000/api/v1
```

## Authentication

The API uses JWT (JSON Web Token) for authentication.

### Login

```
POST /auth/login
```

**Request Body:**

```json
{
  "username": "user@example.com",
  "password": "password123"
}
```

**Response:**

```json
{
  "access_token": "eyJhbGciOiJIUzI1NiIsInR5cCI6IkpXVCJ9...",
  "token_type": "bearer"
}
```

### Register

```
POST /auth/register
```

**Request Body:**

```json
{
  "email": "user@example.com",
  "password": "password123",
  "full_name": "John Doe"
}
```

**Response:**

```json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "email": "user@example.com",
  "full_name": "John Doe",
  "is_active": true,
  "is_superuser": false
}
```

## User Endpoints

### Get Current User

```
GET /auth/me
```

**Headers:**

```
Authorization: Bearer {access_token}
```

**Response:**

```json
{
  "id": "123e4567-e89b-12d3-a456-426614174000",
  "email": "user@example.com",
  "full_name": "John Doe",
  "is_active": true,
  "is_superuser": false
}
```

## Medication Endpoints

### Get Medications

```
GET /medications?profile_id={profile_id}
```

**Headers:**

```
Authorization: Bearer {access_token}
```

**Response:**

```json
[
  {
    "id": "123e4567-e89b-12d3-a456-426614174000",
    "name": "Aspirin",
    "dosage": "100",
    "dosage_unit": "mg",
    "medication_type": "pill",
    "instructions": "Take with food",
    "notes": "For headache",
    "color": "#FF5733",
    "icon": "pill",
    "refill_reminder": true,
    "refill_reminder_days": 7,
    "current_quantity": 30,
    "refill_quantity": 60,
    "profile_id": "123e4567-e89b-12d3-a456-426614174001"
  }
]
```

### Create Medication

```
POST /medications
```

**Headers:**

```
Authorization: Bearer {access_token}
```

**Request Body:**

```json
{
  "name": "Aspirin",
  "dosage": "100",
  "dosage_unit": "mg",
  "medication_type": "pill",
  "instructions": "Take with food",
  "notes": "For headache",
  "color": "#FF5733",
  "icon": "pill",
  "refill_reminder": true,
  "refill_reminder_days": 7,
  "current_quantity": 30,
  "refill_quantity": 60,
  "profile_id": "123e4567-e89b-12d3-a456-426614174001"
}
```

**Response:**

The created medication object.

## Schedule Endpoints

### Get Schedules for Medication

```
GET /schedules?medication_id={medication_id}
```

**Headers:**

```
Authorization: Bearer {access_token}
```

**Response:**

```json
[
  {
    "id": "123e4567-e89b-12d3-a456-426614174002",
    "medication_id": "123e4567-e89b-12d3-a456-426614174000",
    "schedule_type": "daily",
    "days_of_week": null,
    "interval_days": null,
    "start_date": "2023-09-01",
    "end_date": null,
    "times": ["08:00:00", "20:00:00"],
    "dose_quantity": 1,
    "dose_unit": "pill",
    "active": true
  }
]
```

### Create Schedule

```
POST /schedules
```

**Headers:**

```
Authorization: Bearer {access_token}
```

**Request Body:**

```json
{
  "medication_id": "123e4567-e89b-12d3-a456-426614174000",
  "schedule_type": "daily",
  "days_of_week": null,
  "interval_days": null,
  "start_date": "2023-09-01",
  "end_date": null,
  "times": ["08:00:00", "20:00:00"],
  "dose_quantity": 1,
  "dose_unit": "pill",
  "active": true
}
```

**Response:**

The created schedule object.

## Adherence Log Endpoints

### Get Adherence Logs

```
GET /adherence-logs?profile_id={profile_id}&start_date={start_date}&end_date={end_date}
```

**Headers:**

```
Authorization: Bearer {access_token}
```

**Response:**

```json
[
  {
    "id": "123e4567-e89b-12d3-a456-426614174003",
    "dose_id": "123e4567-e89b-12d3-a456-426614174004",
    "medication_id": "123e4567-e89b-12d3-a456-426614174000",
    "profile_id": "123e4567-e89b-12d3-a456-426614174001",
    "status": "taken",
    "timestamp": "2023-09-01T08:05:00",
    "notes": null
  }
]
```

### Create Adherence Log

```
POST /adherence-logs
```

**Headers:**

```
Authorization: Bearer {access_token}
```

**Request Body:**

```json
{
  "dose_id": "123e4567-e89b-12d3-a456-426614174004",
  "medication_id": "123e4567-e89b-12d3-a456-426614174000",
  "profile_id": "123e4567-e89b-12d3-a456-426614174001",
  "status": "taken",
  "timestamp": "2023-09-01T08:05:00",
  "notes": null
}
```

**Response:**

The created adherence log object.

## Reports Endpoints

### Get Adherence Report

```
GET /reports/adherence?profile_id={profile_id}&start_date={start_date}&end_date={end_date}
```

**Headers:**

```
Authorization: Bearer {access_token}
```

**Response:**

```json
{
  "adherence_rate": 85.5,
  "total_doses": 60,
  "taken_doses": 51,
  "missed_doses": 6,
  "skipped_doses": 3,
  "daily_breakdown": [
    {
      "date": "2023-09-01",
      "adherence_rate": 100.0,
      "total_doses": 4,
      "taken_doses": 4,
      "missed_doses": 0,
      "skipped_doses": 0
    }
    // More days...
  ]
}
```

### Get Inventory Report

```
GET /reports/inventory?profile_id={profile_id}
```

**Headers:**

```
Authorization: Bearer {access_token}
```

**Response:**

```json
{
  "medications": [
    {
      "id": "123e4567-e89b-12d3-a456-426614174000",
      "name": "Aspirin",
      "current_quantity": 30,
      "refill_quantity": 60,
      "refill_reminder_days": 7,
      "estimated_days_remaining": 15,
      "status": "ok"
    }
    // More medications...
  ],
  "summary": {
    "total_medications": 5,
    "critical_count": 1,
    "low_count": 2,
    "ok_count": 2
  }
}
```

## Sync Endpoint

### Sync Data

```
POST /sync
```

**Headers:**

```
Authorization: Bearer {access_token}
```

**Request Body:**

```json
{
  "last_sync_timestamp": "2023-09-01T00:00:00",
  "medications": [],
  "schedules": [],
  "adherence_logs": []
}
```

**Response:**

```json
{
  "sync_timestamp": "2023-09-02T12:34:56",
  "medications": [],
  "schedules": [],
  "adherence_logs": []
}
```

## Error Responses

All endpoints return standard HTTP status codes:

- 200: Success
- 201: Created
- 400: Bad Request
- 401: Unauthorized
- 403: Forbidden
- 404: Not Found
- 500: Internal Server Error

Error responses include a JSON body with details:

```json
{
  "detail": "Error message here"
}
```