# Product requirements

_Rendered from the charter and requirements r1, signed off by Mymoon Shaik. Do not edit by hand._

## Charter

- **Goal:** Gym class booking app
- **Problem today:** Trainers do not know who is attending, causing overcrowded or empty classes
- **Users and roles:** Members and trainers
- **Main workflows:** Book and cancel classes, view attendees
- **Platform:** Mobile app
- **Where the data lives:** On a server (API + database)
- **Business rules:** Class capacity limits and a cancellation deadline
- **Sign-in:** Email and password
- **Backend:** Python (FastAPI)
- **Out of scope:** No payments or membership billing
- **Success measure:** Fewer overcrowded or empty classes

## Scope

11 user stories, 12 requirements.

### S-1 Account Management

As a Member, I want to manage my account credentials, so that I can keep my account secure.

- The system shall maintain an account with an email address, password hash, role, active status, and creation date and time.
- The system shall enforce that every account is assigned a role of either Member or Trainer.
- If an account registration or update specifies an email address that is not unique across the system, then the system shall refuse.
- While provisioning trainer accounts, the system shall require gym management to pre-provision or invite trainer accounts.
- When an account owner submits a new password on the Change Password Screen, the system shall update the password.
- When an account owner requests to reset a forgotten password, the system shall send an automated password reset link to the registered email address.
- The system shall allow a Member and a Trainer to change password.
- If a Member tries to change password and the record is not their own, then the system shall refuse with 403.
- If a Trainer tries to change password and the record is not their own, then the system shall refuse with 403.

### S-2 User Profile Management

As a Member, I want to view and edit my profile details, so that my personal information is accurate.

- The system shall maintain a user profile associated with an account containing full name and phone number.
- When an account owner opens the Profile Screen, the system shall display current profile details including full name, email, phone number, and account role, with options to edit details or sign out.
- When an account owner submits updated personal information on the Edit Profile Screen, the system shall update the full name and phone number.
- The system shall ensure that Members and Trainers may only view and edit their own profile details.
- The system shall allow a Member and a Trainer to view profile.
- If a Member tries to view profile and the record is not their own, then the system shall refuse with 403.
- If a Trainer tries to view profile and the record is not their own, then the system shall refuse with 403.
- The system shall allow a Member and a Trainer to edit profile.
- If a Member tries to edit profile and the record is not their own, then the system shall refuse with 403.
- If a Trainer tries to edit profile and the record is not their own, then the system shall refuse with 403.

### S-3 Session and Authentication

As a Member, I want to sign in and sign out of the mobile app, so that I can access my account securely.

- When a user submits a valid email address and password on the Sign In Screen, the system shall establish an active session with an account reference, session token, creation date and time, and expiration date and time.
- The system shall require users to authenticate using a valid email address and password to sign into the system.
- If an account is deactivated, then the system shall refuse to establish an active session until reactivated.
- When an account owner requests to sign out, the system shall invalidate the active session.
- When a session token reaches its expiration date and time, the system shall expire and invalidate the session token.
- The system shall allow a Member and a Trainer to sign in.
- The system shall allow a Member and a Trainer to sign out.
- If a Member tries to sign out and the record is not their own, then the system shall refuse with 403.
- If a Trainer tries to sign out and the record is not their own, then the system shall refuse with 403.

### S-4 Account Deactivation and Reactivation

As a Member, I want to deactivate or reactivate my account, so that I can manage my membership status.

- When the account owner decides to deactivate or close their account, the system shall move the Account from Active to Deactivated.
- If the Account is not Active, then the system shall refuse with 409.
- When the account owner signs back in and chooses to reactivate the account, the system shall move the Account from Deactivated to Active.
- If the Account is not Deactivated, then the system shall refuse with 409.

### S-5 Account Notifications

As a Member, I want to receive email notifications for account events, so that I stay informed about changes to my account.

- When the password is changed successfully, the system shall send an email notification to the account owner.
- When an account is deactivated, the system shall send an email notification to the account owner.

### S-6 Gym Class Management

As a Trainer, I want to create and manage gym classes, so that members can browse schedules and view class details.

- When a trainer creates a gym class via the Create Class Screen, the system shall record its name, description, assigned trainer, start time, duration in minutes, capacity, and cancellation deadline in hours, setting its status to Scheduled.
- When a user views the Class Schedule Screen, the system shall display upcoming scheduled gym classes filtered by date and time.
- When a user selects a gym class on the Class Details Screen, the system shall show the gym class name, description, trainer name, start time, duration, attendee capacity, and cancellation deadline.
- When a trainer updates gym class details via the Edit Class Screen, the system shall save the changes.
- If a gym class does not specify a maximum capacity limit of at least 1 attendee, then the system shall refuse the request.
- If a gym class does not specify a cancellation deadline in hours prior to the class start time, then the system shall refuse the request.
- If a gym class start time is not scheduled in the future at the time of creation, then the system shall refuse the creation.
- If a gym class status is set to Cancelled or Completed, then the system shall refuse any edit or reopen request.
- The system shall allow a Trainer to create a class.
- If a Member tries to create a class, then the system shall refuse with 403.
- The system shall allow a Trainer and a Member to view class schedule.
- The system shall allow a Trainer and a Member to view class details.
- The system shall allow a Trainer to update class details.
- If a Member tries to update class details, then the system shall refuse with 403.
- If a Trainer tries to update class details and the record is not their own, then the system shall refuse with 403.

### S-7 Gym Class Cancellation and Completion

As a Trainer, I want to cancel or complete gym classes, so that class records accurately reflect session status.

- When a trainer calls off a scheduled class before its scheduled start time, the system shall move the gym class from Scheduled to Cancelled.
- If the gym class is not Scheduled, then the system shall refuse with 409.
- When a class session has taken place and ended, the system shall move the gym class from Scheduled to Completed.
- If the gym class is not Scheduled, then the system shall refuse with 409.
- When an assigned trainer's account is deactivated, the system shall automatically cancel all upcoming classes assigned to the trainer.
- The system shall allow a Trainer to cancel a class.
- If a Member tries to cancel a class, then the system shall refuse with 403.
- If a Trainer tries to cancel a class and the record is not their own, then the system shall refuse with 403.

### S-8 Gym Class Notifications

As a Trainer, I want to receive notifications for class cancellations and upcoming sessions, so that I stay up to date with my schedule.

- When a gym class is cancelled, the system shall send an in-app notification to the trainer.
- When the scheduled reminder time before a class session is reached, the system shall send an upcoming class reminder push notification to the trainer.

### S-9 Booking Management

As a Member, I want to book and cancel spots in gym classes, so that I can attend classes according to my schedule.

- When a member books a spot in a scheduled gym class, the system shall create a Booking with status Confirmed, recording gym_class, member, and booked_at.
- The system shall present the Class Booking Screen displaying class details and available spots, allowing a member to confirm a booking for an open spot in a scheduled class.
- When a member views own bookings, the system shall present the My Bookings Screen displaying upcoming and past class bookings with their current status and providing the option to cancel an upcoming spot before the cancellation deadline.
- If a member account is not active, then the system shall refuse to create or cancel a class booking.
- If the number of active confirmed bookings has reached the class capacity, then the system shall refuse the booking.
- If the member already has an active confirmed booking for the same gym class, then the system shall refuse creating an additional booking.
- If a gym class has already started, is completed, or is cancelled, then the system shall refuse booking a spot in that gym class.
- If the Booking is not Confirmed, then the system shall refuse with 409.
- If the remaining time before the gym class start time is less than the class cancellation deadline hours, then the system shall block the cancellation completely in the app and refuse the cancellation.
- When a member chooses to cancel their booking before the cancellation deadline, the system shall transition the Booking status from Confirmed to Cancelled and record cancelled_at.
- When a trainer cancels an entire gym class, the system shall automatically transition all confirmed bookings for that class to Cancelled.
- The system shall allow a Member to book a class spot.
- If a Trainer tries to book a class spot, then the system shall refuse with 403.
- The system shall allow a Member to cancel a booking.
- If a Trainer tries to cancel a booking, then the system shall refuse with 403.
- If a Member tries to cancel a booking and the record is not their own, then the system shall refuse with 403.
- The system shall allow a Member to view own bookings.
- If a Trainer tries to view own bookings, then the system shall refuse with 403.
- If a Member tries to view own bookings and the record is not their own, then the system shall refuse with 403.
- If a trainer edits a class to set capacity below the number of existing confirmed bookings, then the system shall disallow reducing capacity below the number of existing confirmed bookings.

### S-10 Class Attendance Roster

As a Trainer, I want to view the attendance roster for my scheduled gym class, so that I know who is attending and how many spots remain.

- When a trainer requests the attendance roster for a scheduled gym class, the system shall compile and display a complete list of confirmed attendees and remaining capacity.
- The system shall present the Class Attendee List Screen showing the assigned trainer the list of members confirmed to attend the specific scheduled gym class.
- If a trainer attempts to view attendee lists for a gym class where they are not assigned as the trainer, then the system shall refuse the request.
- The system shall allow a Trainer to view class attendee list.
- If a Member tries to view class attendee list, then the system shall refuse with 403.

### S-11 Booking Notifications

As a Member, I want to receive in-app notifications for my booking actions and class cancellations, so that I stay informed about my class spots.

- When a class booking is confirmed, the system shall send an in-app notification "Class booking confirmed" to the member.
- When a member cancels their booking before the cancellation deadline, the system shall send an in-app notification "Class booking cancelled" to the member.
- When existing confirmed bookings are automatically transitioned to Cancelled due to a trainer cancelling an entire gym class, the system shall send an in-app notification "Class booking cancelled due to class cancellation" to the member.
