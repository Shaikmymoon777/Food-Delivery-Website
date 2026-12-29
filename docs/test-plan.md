# Test plan

_Rendered from design r1, signed off by Mymoon Shaik. Do not edit by hand._

87 acceptance test cases, one per EARS criterion. Every case must be proved by a passing test tagged with its key before its story is confirmed; planted bugs check that the tests would fail if the behaviour broke.

| Case | Story | Given | When | Then | Covers |
|---|---|---|---|---|---|
| TC-1.1 | S-1 | — | — | the system shall maintain an account with an email address, password hash, role, active status, and creation date and time | FR-001 |
| TC-1.2 | S-1 | — | — | the system shall enforce that every account is assigned a role of either Member or Trainer | FR-001 |
| TC-1.3 | S-1 | — | an account registration or update specifies an email address that is not unique across the system | the system shall refuse | FR-001 |
| TC-1.4 | S-1 | provisioning trainer accounts | — | the system shall require gym management to pre-provision or invite trainer accounts | FR-001 |
| TC-1.5 | S-1 | — | an account owner submits a new password on the Change Password Screen | the system shall update the password | FR-001 |
| TC-1.6 | S-1 | — | an account owner requests to reset a forgotten password | the system shall send an automated password reset link to the registered email address | FR-001 |
| TC-1.7 | S-1 | — | — | the system shall allow a Member and a Trainer to change password | FR-001 |
| TC-1.8 | S-1 | — | a Member tries to change password and the record is not their own | the system shall refuse with 403 | FR-001 |
| TC-1.9 | S-1 | — | a Trainer tries to change password and the record is not their own | the system shall refuse with 403 | FR-001 |
| TC-2.1 | S-2 | — | — | the system shall maintain a user profile associated with an account containing full name and phone number | FR-002 |
| TC-2.2 | S-2 | — | an account owner opens the Profile Screen | the system shall display current profile details including full name, email, phone number, and account role, with options to edit details or sign out | FR-002 |
| TC-2.3 | S-2 | — | an account owner submits updated personal information on the Edit Profile Screen | the system shall update the full name and phone number | FR-002 |
| TC-2.4 | S-2 | — | — | the system shall ensure that Members and Trainers may only view and edit their own profile details | FR-002 |
| TC-2.5 | S-2 | — | — | the system shall allow a Member and a Trainer to view profile | FR-002 |
| TC-2.6 | S-2 | — | a Member tries to view profile and the record is not their own | the system shall refuse with 403 | FR-002 |
| TC-2.7 | S-2 | — | a Trainer tries to view profile and the record is not their own | the system shall refuse with 403 | FR-002 |
| TC-2.8 | S-2 | — | — | the system shall allow a Member and a Trainer to edit profile | FR-002 |
| TC-2.9 | S-2 | — | a Member tries to edit profile and the record is not their own | the system shall refuse with 403 | FR-002 |
| TC-2.10 | S-2 | — | a Trainer tries to edit profile and the record is not their own | the system shall refuse with 403 | FR-002 |
| TC-3.1 | S-3 | — | a user submits a valid email address and password on the Sign In Screen | the system shall establish an active session with an account reference, session token, creation date and time, and expiration date and time | FR-003 |
| TC-3.2 | S-3 | — | — | the system shall require users to authenticate using a valid email address and password to sign into the system | FR-003 |
| TC-3.3 | S-3 | — | an account is deactivated | the system shall refuse to establish an active session until reactivated | FR-003 |
| TC-3.4 | S-3 | — | an account owner requests to sign out | the system shall invalidate the active session | FR-003 |
| TC-3.5 | S-3 | — | a session token reaches its expiration date and time | the system shall expire and invalidate the session token | FR-003 |
| TC-3.6 | S-3 | — | — | the system shall allow a Member and a Trainer to sign in | FR-003 |
| TC-3.7 | S-3 | — | — | the system shall allow a Member and a Trainer to sign out | FR-003 |
| TC-3.8 | S-3 | — | a Member tries to sign out and the record is not their own | the system shall refuse with 403 | FR-003 |
| TC-3.9 | S-3 | — | a Trainer tries to sign out and the record is not their own | the system shall refuse with 403 | FR-003 |
| TC-4.1 | S-4 | — | the account owner decides to deactivate or close their account | the system shall move the Account from Active to Deactivated | FR-004 |
| TC-4.2 | S-4 | — | the Account is not Active | the system shall refuse with 409 | FR-004 |
| TC-4.3 | S-4 | — | the account owner signs back in and chooses to reactivate the account | the system shall move the Account from Deactivated to Active | FR-004 |
| TC-4.4 | S-4 | — | the Account is not Deactivated | the system shall refuse with 409 | FR-004 |
| TC-5.1 | S-5 | — | the password is changed successfully | the system shall send an email notification to the account owner | FR-005 |
| TC-5.2 | S-5 | — | an account is deactivated | the system shall send an email notification to the account owner | FR-005 |
| TC-6.1 | S-6 | — | a trainer creates a gym class via the Create Class Screen | the system shall record its name, description, assigned trainer, start time, duration in minutes, capacity, and cancellation deadline in hours, setting its status to Scheduled | FR-006 |
| TC-6.2 | S-6 | — | a user views the Class Schedule Screen | the system shall display upcoming scheduled gym classes filtered by date and time | FR-006 |
| TC-6.3 | S-6 | — | a user selects a gym class on the Class Details Screen | the system shall show the gym class name, description, trainer name, start time, duration, attendee capacity, and cancellation deadline | FR-006 |
| TC-6.4 | S-6 | — | a trainer updates gym class details via the Edit Class Screen | the system shall save the changes | FR-006 |
| TC-6.5 | S-6 | — | a gym class does not specify a maximum capacity limit of at least 1 attendee | the system shall refuse the request | FR-006 |
| TC-6.6 | S-6 | — | a gym class does not specify a cancellation deadline in hours prior to the class start time | the system shall refuse the request | FR-006 |
| TC-6.7 | S-6 | — | a gym class start time is not scheduled in the future at the time of creation | the system shall refuse the creation | FR-006 |
| TC-6.8 | S-6 | — | a gym class status is set to Cancelled or Completed | the system shall refuse any edit or reopen request | FR-006 |
| TC-6.9 | S-6 | — | — | the system shall allow a Trainer to create a class | FR-006 |
| TC-6.10 | S-6 | — | a Member tries to create a class | the system shall refuse with 403 | FR-006 |
| TC-6.11 | S-6 | — | — | the system shall allow a Trainer and a Member to view class schedule | FR-006 |
| TC-6.12 | S-6 | — | — | the system shall allow a Trainer and a Member to view class details | FR-006 |
| TC-6.13 | S-6 | — | — | the system shall allow a Trainer to update class details | FR-006 |
| TC-6.14 | S-6 | — | a Member tries to update class details | the system shall refuse with 403 | FR-006 |
| TC-6.15 | S-6 | — | a Trainer tries to update class details and the record is not their own | the system shall refuse with 403 | FR-006 |
| TC-7.1 | S-7 | — | a trainer calls off a scheduled class before its scheduled start time | the system shall move the gym class from Scheduled to Cancelled | FR-007 |
| TC-7.2 | S-7 | — | the gym class is not Scheduled | the system shall refuse with 409 | FR-007 |
| TC-7.3 | S-7 | — | a class session has taken place and ended | the system shall move the gym class from Scheduled to Completed | FR-007 |
| TC-7.4 | S-7 | — | the gym class is not Scheduled | the system shall refuse with 409 | FR-007 |
| TC-7.5 | S-7 | — | an assigned trainer's account is deactivated | the system shall automatically cancel all upcoming classes assigned to the trainer | FR-007 |
| TC-7.6 | S-7 | — | — | the system shall allow a Trainer to cancel a class | FR-007 |
| TC-7.7 | S-7 | — | a Member tries to cancel a class | the system shall refuse with 403 | FR-007 |
| TC-7.8 | S-7 | — | a Trainer tries to cancel a class and the record is not their own | the system shall refuse with 403 | FR-007 |
| TC-8.1 | S-8 | — | a gym class is cancelled | the system shall send an in-app notification to the trainer | FR-008 |
| TC-8.2 | S-8 | — | the scheduled reminder time before a class session is reached | the system shall send an upcoming class reminder push notification to the trainer | FR-008 |
| TC-9.1 | S-9 | — | a member books a spot in a scheduled gym class | the system shall create a Booking with status Confirmed, recording gym_class, member, and booked_at | FR-009 |
| TC-9.2 | S-9 | — | — | the system shall present the Class Booking Screen displaying class details and available spots, allowing a member to confirm a booking for an open spot in a scheduled class | FR-009 |
| TC-9.3 | S-9 | — | a member views own bookings | the system shall present the My Bookings Screen displaying upcoming and past class bookings with their current status and providing the option to cancel an upcoming spot before the cancellation deadline | FR-009 |
| TC-9.4 | S-9 | — | a member account is not active | the system shall refuse to create or cancel a class booking | FR-009 |
| TC-9.5 | S-9 | — | the number of active confirmed bookings has reached the class capacity | the system shall refuse the booking | FR-009 |
| TC-9.6 | S-9 | — | the member already has an active confirmed booking for the same gym class | the system shall refuse creating an additional booking | FR-009 |
| TC-9.7 | S-9 | — | a gym class has already started, is completed, or is cancelled | the system shall refuse booking a spot in that gym class | FR-009 |
| TC-9.8 | S-9 | — | the Booking is not Confirmed | the system shall refuse with 409 | FR-009 |
| TC-9.9 | S-9 | — | the remaining time before the gym class start time is less than the class cancellation deadline hours | the system shall block the cancellation completely in the app and refuse the cancellation | FR-009 |
| TC-9.10 | S-9 | — | a member chooses to cancel their booking before the cancellation deadline | the system shall transition the Booking status from Confirmed to Cancelled and record cancelled_at | FR-009 |
| TC-9.11 | S-9 | — | a trainer cancels an entire gym class | the system shall automatically transition all confirmed bookings for that class to Cancelled | FR-009 |
| TC-9.12 | S-9 | — | — | the system shall allow a Member to book a class spot | FR-009 |
| TC-9.13 | S-9 | — | a Trainer tries to book a class spot | the system shall refuse with 403 | FR-009 |
| TC-9.14 | S-9 | — | — | the system shall allow a Member to cancel a booking | FR-009 |
| TC-9.15 | S-9 | — | a Trainer tries to cancel a booking | the system shall refuse with 403 | FR-009 |
| TC-9.16 | S-9 | — | a Member tries to cancel a booking and the record is not their own | the system shall refuse with 403 | FR-009 |
| TC-9.17 | S-9 | — | — | the system shall allow a Member to view own bookings | FR-009 |
| TC-9.18 | S-9 | — | a Trainer tries to view own bookings | the system shall refuse with 403 | FR-009 |
| TC-9.19 | S-9 | — | a Member tries to view own bookings and the record is not their own | the system shall refuse with 403 | FR-009 |
| TC-9.20 | S-9 | — | a trainer edits a class to set capacity below the number of existing confirmed bookings | the system shall disallow reducing capacity below the number of existing confirmed bookings | FR-009 |
| TC-10.1 | S-10 | — | a trainer requests the attendance roster for a scheduled gym class | the system shall compile and display a complete list of confirmed attendees and remaining capacity | FR-010 |
| TC-10.2 | S-10 | — | — | the system shall present the Class Attendee List Screen showing the assigned trainer the list of members confirmed to attend the specific scheduled gym class | FR-010 |
| TC-10.3 | S-10 | — | a trainer attempts to view attendee lists for a gym class where they are not assigned as the trainer | the system shall refuse the request | FR-010 |
| TC-10.4 | S-10 | — | — | the system shall allow a Trainer to view class attendee list | FR-010 |
| TC-10.5 | S-10 | — | a Member tries to view class attendee list | the system shall refuse with 403 | FR-010 |
| TC-11.1 | S-11 | — | a class booking is confirmed | the system shall send an in-app notification "Class booking confirmed" to the member | FR-011 |
| TC-11.2 | S-11 | — | a member cancels their booking before the cancellation deadline | the system shall send an in-app notification "Class booking cancelled" to the member | FR-011 |
| TC-11.3 | S-11 | — | existing confirmed bookings are automatically transitioned to Cancelled due to a trainer cancelling an entire gym class | the system shall send an in-app notification "Class booking cancelled due to class cancellation" to the member | FR-011 |
