# High-level design

_Rendered from design r1, signed off by Mymoon Shaik. Do not edit by hand._

## Overview

The accounts module delivers authentication, role assignment, profile management, session tracking, and account lifecycle transitions for the gym class booking platform. It exposes RESTful APIs consumed by the mobile application and backed by a relational database.

## Architecture

```mermaid
flowchart TB
  visitor(["Visitor"])
  visitor --> web
  role_trainer(["Trainer"])
  role_trainer --> web
  role_member(["Member"])
  role_member --> web
  web["Web app<br/><small>11 screens</small><br/>Create Class Screen<br/>Class Schedule Screen<br/>Class Details Screen<br/>Edit Class Screen<br/>Class Booking Screen<br/>My Bookings Screen<br/>Class Attendee List Screen<br/>SignInScreen<br/>+3 more"]
  api["Account Management API<br/><small>23 endpoints</small><br/>/gym_classes (7)<br/>/in_app_notifications (1)<br/>/bookings (3)<br/>/accounts (7)<br/>/user_profiles (3)<br/>/sessions (2)"]
  db[("Database<br/><small>6 tables</small><br/>gym_classes<br/>in_app_notifications<br/>bookings<br/>accounts<br/>user_profiles<br/>sessions")]
  web -->|"HTTPS / JSON"| api
  api -->|"SQL"| db
  job_send_upcoming_class_reminders[["send_upcoming_class_reminders<br/><small>every 15 minutes</small>"]]
  job_send_upcoming_class_reminders -->|"SQL"| db
  job_clean_expired_sessions[["clean_expired_sessions<br/><small>every 15 minutes</small>"]]
  job_clean_expired_sessions -->|"SQL"| db
```

## Components

| Component | Responsibility |
|---|---|
| Account Management API | Handles member and trainer registration, trainer pre-provisioning, password reset link requests, and credential updates. |
| Profile API | Provides endpoints to view and update personal contact details including full name and phone number. |
| Session and Authentication API | Authenticates user credentials, generates active sessions, verifies validity, and revokes sessions upon sign-out. |
| Lifecycle and Notification Service | Enforces state transitions between Active and Deactivated and emits lifecycle and security email notifications. |
| Gym Class API | Handles class creation, schedule browsing, details retrieval, class modifications, cancellations, and status completions. |
| Notification Service | Records in-app notifications for class cancellations and handles push notifications for upcoming class reminders. |
| Class Reminder Job | Periodically evaluates scheduled gym classes nearing start time and triggers push reminders to assigned trainers. |
| BookingRouter | Exposes HTTP endpoints for members to reserve class spots, view upcoming and past bookings, and cancel existing bookings. |
| AttendanceRouter | Exposes HTTP endpoints for trainers to view attendee rosters and remaining capacity for classes they instruct. |
| BookingService | Enforces booking rules such as capacity checks, duplicate booking prevention, cancellation deadline enforcement, and cascading cancellations when classes are cancelled. |

## Data flow

Mobile clients send HTTP requests to the FastAPI backend. Requests are authenticated against active session tokens stored in the database. Successful credential changes, provisioning, and deactivations trigger outbound email notifications via the notification service.

## Technology

- Python
- FastAPI
- SQLAlchemy
- PostgreSQL
- React
- TypeScript

## Non-functional checks

| Requirement | Check | Target |
|---|---|---|
| NFR-001 | Simulate multiple simultaneous booking requests exceeding a gym class capacity limit and verify that the final number of confirmed bookings does not exceed the capacity. | POST /api/bookings |
