# MediPulse Setup Guide

This guide will help you set up and run the MediPulse application locally for development.

## Prerequisites

- [Docker](https://www.docker.com/get-started) and Docker Compose
- [Flutter](https://flutter.dev/docs/get-started/install) (version 3.0.0 or higher)
- [Git](https://git-scm.com/downloads)

## Backend Setup

1. Navigate to the infrastructure directory:

```bash
cd infrastructure
```

2. Create a `.env` file by copying the example:

```bash
cp .env.example .env
```

3. Modify the `.env` file with your preferred settings (the defaults should work fine for local development).

4. Start the backend services using Docker Compose:

```bash
docker-compose up -d
```

This will start the PostgreSQL database, FastAPI backend, and PGAdmin for database management.

5. The backend API will be available at: http://localhost:8000
6. PGAdmin will be available at: http://localhost:5050 (login with the credentials in your .env file)

## Mobile App Setup

1. Navigate to the mobile directory:

```bash
cd mobile
```

2. Create a `.env` file in the mobile directory with the following content:

```
API_BASE_URL=http://localhost:8000
API_KEY=
ENVIRONMENT=development
```

3. Install Flutter dependencies:

```bash
flutter pub get
```

4. Run the app:

```bash
flutter run
```

## Development Workflow

### Backend Development

- The backend code is in the `backend` directory
- Changes to the code will automatically reload thanks to the `--reload` flag in uvicorn
- API documentation is available at http://localhost:8000/docs

### Mobile Development

- The mobile code is in the `mobile` directory
- Use Flutter's hot reload feature for quick development

## Testing

### Backend Tests

```bash
cd backend
pytest
```

### Mobile Tests

```bash
cd mobile
flutter test
```

## Troubleshooting

### Backend Issues

- Check Docker container logs: `docker-compose logs -f backend`
- Verify database connection: `docker-compose logs -f postgres`

### Mobile Issues

- Run Flutter doctor: `flutter doctor`
- Check for dependency issues: `flutter pub outdated`