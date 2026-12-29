# Software requirements specification

_Rendered from requirements r1, signed off by Mymoon Shaik. Do not edit by hand._

## Functional requirements

| Key | Requirement |
|---|---|
| FR-001 | The system shall manage user accounts including role assignment, uniqueness checks, and credential updates. |
| FR-002 | The system shall allow users to view and update their personal profile details. |
| FR-003 | The system shall authenticate users with valid credentials, establish active sessions, and terminate sessions upon sign out or expiration. |
| FR-004 | The system shall allow account owners to transition their account between active and deactivated states. |
| FR-005 | The system shall send email notifications to the account owner when security and lifecycle events take place. |
| FR-006 | The system shall allow creating, viewing, and updating gym classes with schedule, capacity, and cancellation rules. |
| FR-007 | The system shall allow trainers to cancel scheduled gym classes before start time or mark completed classes, and automatically cancel classes when a trainer is deactivated. |
| FR-008 | The system shall notify trainers when a gym class is cancelled and deliver push reminders before upcoming classes. |
| FR-009 | The system shall manage gym class bookings and cancellations for members. |
| FR-010 | The system shall compile and display attendee lists and remaining capacity for scheduled gym classes. |
| FR-011 | The system shall send in-app notifications to members for class booking confirmations and cancellations. |

## Non-functional requirements

| Key | Requirement |
|---|---|
| NFR-001 | The system shall ensure that concurrent booking requests do not cause total confirmed bookings to exceed the class capacity limit (derived from FR-006, FR-009; project brief: Business rules, Problem today). |
