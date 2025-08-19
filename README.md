# MediPulse - Medication Reminder & Adherence App

A comprehensive medication reminder and adherence tracking application built with Flutter (frontend) and FastAPI (backend). MediPulse helps users track, manage, and adhere to their medication schedules with a user-friendly interface and powerful backend.

## Project Structure

- `/mobile` - Flutter mobile application with Clean Architecture
- `/backend` - FastAPI backend with PostgreSQL database
- `/infrastructure` - Docker Compose, DB migrations, and seeders
- `/docs` - Documentation, setup guides, API specs, and more

## Features

- Medication management (add, edit, delete medications)
- Scheduling with flexible patterns (daily, specific days, intervals)
- Reminders and notifications with snooze functionality
- Dose tracking (taken, skipped, snoozed)
- Adherence analytics and reporting
- Multi-profile support (patient/caregiver)
- Accessibility features
- Secure data synchronization
- PDF/CSV export for adherence reports

## Getting Started

### Fixing Project Issues

If you encounter any issues with the project setup, run the fix script:

```bash
# On Windows
scripts\fix_project.bat

# On Unix/Linux/Mac
chmod +x scripts/fix_project.sh
./scripts/fix_project.sh
```

### Checking Your Environment

After fixing any issues, check if your environment has all the necessary dependencies:

```bash
# On Windows
scripts\check_environment.bat

# On Unix/Linux/Mac
chmod +x scripts/check_environment.sh
./scripts/check_environment.sh
```

### Using Development Scripts

The project includes development scripts to simplify setup and running:

```bash
# On Windows
scripts\dev.bat setup all

# On Unix/Linux/Mac
chmod +x scripts/dev.sh
./scripts/dev.sh setup all
```

For more detailed instructions, see the [Setup Guide](docs/setup_guide.md).

## Development Tools

### Running the Application

```bash
# On Windows
scripts\dev.bat start backend  # Start backend server
scripts\dev.bat start mobile   # Start Flutter app

# On Unix/Linux/Mac
./scripts/dev.sh start backend  # Start backend server
./scripts/dev.sh start mobile   # Start Flutter app
```

### Testing

```bash
# Backend tests
scripts\dev.bat test backend

# Mobile tests
scripts\dev.bat test mobile
```

### Packaging

To create a distributable package of the project:

```bash
# On Windows
scripts\package.bat

# On Unix/Linux/Mac
chmod +x scripts/package.sh
./scripts/package.sh
```

## CI/CD

The project includes GitHub Actions workflows for continuous integration, testing, and deployment. See `.github/workflows/ci.yml` for details.

## API Documentation

For details on the backend API, see the [API Documentation](docs/api_documentation.md).

## License

This project is licensed under the MIT License - see the LICENSE file for details.