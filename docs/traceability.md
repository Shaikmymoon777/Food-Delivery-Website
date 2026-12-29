# Traceability

_Rendered from requirements and design r1, signed off by Mymoon Shaik. Do not edit by hand._

| Requirement | Stories | Design | Test cases |
|---|---|---|---|
| FR-001 | S-1 | POST /api/accounts/register, POST /api/accounts/trainer, PATCH /api/accounts/{id}, POST /api/accounts/password-reset, POST /api/accounts/{id}/change-password, POST /api/sessions, DELETE /api/sessions/{id}, screen ChangePasswordScreen, accounts, sessions | TC-1.1, TC-1.2, TC-1.3, TC-1.4, TC-1.5, TC-1.6, TC-1.7, TC-1.8, TC-1.9 |
| FR-002 | S-2 | POST /api/user_profiles, GET /api/user_profiles/{id}, PATCH /api/user_profiles/{id}, screen ProfileScreen, screen EditProfileScreen, user_profiles | TC-2.1, TC-2.2, TC-2.3, TC-2.4, TC-2.5, TC-2.6, TC-2.7, TC-2.8, TC-2.9, TC-2.10 |
| FR-003 | S-3 | POST /api/sessions, DELETE /api/sessions/{id}, job clean_expired_sessions, screen SignInScreen, screen ProfileScreen, accounts, sessions | TC-3.1, TC-3.2, TC-3.3, TC-3.4, TC-3.5, TC-3.6, TC-3.7, TC-3.8, TC-3.9 |
| FR-004 | S-4 | POST /api/accounts/{id}/deactivate, POST /api/accounts/reactivate, accounts | TC-4.1, TC-4.2, TC-4.3, TC-4.4 |
| FR-005 | S-5 | POST /api/accounts/{id}/change-password, POST /api/accounts/{id}/deactivate, screen ChangePasswordScreen, accounts | TC-5.1, TC-5.2 |
| FR-006 | S-6 | POST /api/gym_classes, GET /api/gym_classes, GET /api/gym_classes/{id}, PATCH /api/gym_classes/{id}, screen Create Class Screen, screen Class Schedule Screen, screen Class Details Screen, screen Edit Class Screen, gym_classes | TC-6.1, TC-6.2, TC-6.3, TC-6.4, TC-6.5, TC-6.6, TC-6.7, TC-6.8, TC-6.9, TC-6.10, TC-6.11, TC-6.12, TC-6.13, TC-6.14, TC-6.15 |
| FR-007 | S-7 | POST /api/gym_classes/{id}/cancel, POST /api/gym_classes/{id}/complete, POST /api/accounts/{id}/deactivate, screen Class Details Screen, gym_classes | TC-7.1, TC-7.2, TC-7.3, TC-7.4, TC-7.5, TC-7.6, TC-7.7, TC-7.8 |
| FR-008 | S-8 | POST /api/gym_classes/{id}/cancel, GET /api/in_app_notifications, job send_upcoming_class_reminders, gym_classes, in_app_notifications | TC-8.1, TC-8.2 |
| FR-009 | S-9 | PATCH /api/gym_classes/{id}, POST /api/gym_classes/{id}/cancel, POST /api/bookings, GET /api/bookings, POST /api/bookings/{id}/cancel, screen Class Booking Screen, screen My Bookings Screen, bookings | TC-9.1, TC-9.2, TC-9.3, TC-9.4, TC-9.5, TC-9.6, TC-9.7, TC-9.8, TC-9.9, TC-9.10, TC-9.11, TC-9.12, TC-9.13, TC-9.14, TC-9.15, TC-9.16, TC-9.17, TC-9.18, TC-9.19, TC-9.20 |
| FR-010 | S-10 | GET /api/gym_classes/{id}/attendees, screen Class Attendee List Screen, bookings | TC-10.1, TC-10.2, TC-10.3, TC-10.4, TC-10.5 |
| FR-011 | S-11 | POST /api/gym_classes/{id}/cancel, GET /api/in_app_notifications, POST /api/bookings, POST /api/bookings/{id}/cancel, bookings | TC-11.1, TC-11.2, TC-11.3 |
| NFR-001 | — | — | — |

**Not covered by any test case:** NFR-001
