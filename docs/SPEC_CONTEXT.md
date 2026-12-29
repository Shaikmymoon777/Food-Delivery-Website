# Spec context — A Gym Class Booking App

_Everything the spec engine used and produced for this project, rendered from what was signed off, the decision log and the build's progress. Written again with every confirmed story. Do not edit by hand: change the spec, and this file follows._

## At a glance

| Phase | Revision | Signed off by | On |
|---|---|---|---|
| Planning | r1 | Mymoon Shaik | 2026-12-29 |
| Modules | r1 | Mymoon Shaik | 2026-12-29 |
| Requirements | r1 | Mymoon Shaik | 2026-12-29 |
| Design | r1 | Mymoon Shaik | 2026-12-29 |

**Modules:** 3 · **Stories:** 11 · **Built:** 10 of 11 · **Decisions:** 34

## What it is

A gym class booking app. Members book and cancel classes, and trainers see who is coming.

**Approach:** Single Gym Booking App

### Charter

| Item | Decided |
|---|---|
| Goal | Gym class booking app |
| Problem today | Trainers do not know who is attending, causing overcrowded or empty classes |
| Users and roles | Members and trainers |
| Main workflows | Book and cancel classes, view attendees |
| Platform | Mobile app |
| Where the data lives | On a server (API + database) |
| Business rules | Class capacity limits and a cancellation deadline |
| Sign-in | Email and password |
| Backend | Python (FastAPI) |
| Out of scope | No payments or membership billing |
| Success measure | Fewer overcrowded or empty classes |

### Modules, in build order

| # | Module | Priority | Reviewed by | Uses | Stories |
|---|---|---|---|---|---|
| 1 | Accounts | must | Member | — | 5 |
| 2 | Gym Classes | must | Trainer | accounts | 3 |
| 3 | Bookings | must | Trainer | accounts, gym_classes | 3 |

## 1. Accounts

**Entities**

- **Account** — Stores authentication credentials, role, and sign-in status for members and trainers. _(template)_
- **User Profile** — Stores personal and contact information associated with a member or trainer account. _(template)_
- **Session** — Stores active authentication tokens and validity periods for logged-in users. _(template)_

| Entity | Field | Type | Required | Validation / choices |
|---|---|---|---|---|
| Account | email | email | yes | Valid email address format |
| Account | password_hash | text | yes | — |
| Account | role | choice | yes | member\|trainer |
| Account | is_active | yes/no | yes | — |
| Account | created_at | date and time | yes | — |
| User Profile | account | reference → Account | yes | — |
| User Profile | full_name | text | yes | — |
| User Profile | phone_number | phone | no | — |
| Session | account | reference → Account | yes | — |
| Session | token | text | yes | — |
| Session | expires_at | date and time | yes | — |
| Session | created_at | date and time | yes | — |

**Who may do what**

| Action | Member | Trainer |
|---|---|---|
| Sign in | yes | yes |
| Sign out | own | own |
| View profile | own | own |
| Edit profile | own | own |
| Change password | own | own |

**Lifecycle of Account:** Active → Deactivated

- Active → Deactivated by Member or Trainer when The account owner decides to deactivate or close their account
- Deactivated → Active by Member or Trainer when The account owner signs back in and chooses to reactivate the account

**Rules**

- Users must authenticate using a valid email address and password to sign into the system. _(description: "Sign-in: Email and password")_
- Every account must be assigned a role of either Member or Trainer. _(description: "Members and trainers")_
- Each account must have a unique email address across the system. _(template)_
- Members and Trainers may only view and edit their own profile details. _(template)_
- A session token expires and becomes invalid once its expiration date and time is reached. _(template)_
- Deactivated accounts cannot establish an active session until reactivated. _(template)_
- How are trainer accounts created and authorized in the system: Gym management pre-provisions or invites trainer accounts _(answer: "Gym management pre-provisions or invites trainer accounts")_
- How should users reset their password if they forget it: Automated password reset link sent to the registered email address _(answer: "Automated password reset link sent to the registered email address")_

**Screens, reports and notifications**

- Screen **Sign In Screen**: Allows members and trainers to authenticate into the mobile app using their email address and password.
- Screen **Profile Screen**: Displays current member or trainer profile details including full name, email, phone number, and account role, with options to edit details or sign out.
- Screen **Edit Profile Screen**: Allows members and trainers to update their personal information such as full name and phone number.
- Screen **Change Password Screen**: Enables members and trainers to update their current password by submitting a new password.
- Notification: Password changed successfully → Account owner (Member or Trainer) (Email)
- Notification: Account deactivated → Account owner (Member or Trainer) (Email)

**Decisions about this module**

- How are trainer accounts created and authorized in the system? → **Gym management pre-provisions or invites trainer accounts** _(by a person, manual mode)_
- How should users reset their password if they forget it? → **Automated password reset link sent to the registered email address** _(by a person, manual mode)_

**Stories of Accounts**

#### S-1 — Account Management

As a Member, I want to manage my account credentials, so that I can keep my account secure. _(priority must, release 1, built in `c425b5cd0a`; covers FR-001)_

- The system shall maintain an account with an email address, password hash, role, active status, and creation date and time. — tests TC-1.1
- The system shall enforce that every account is assigned a role of either Member or Trainer. — tests TC-1.2
- If an account registration or update specifies an email address that is not unique across the system, then the system shall refuse. — tests TC-1.3
- While provisioning trainer accounts, the system shall require gym management to pre-provision or invite trainer accounts. — tests TC-1.4
- When an account owner submits a new password on the Change Password Screen, the system shall update the password. — tests TC-1.5
- When an account owner requests to reset a forgotten password, the system shall send an automated password reset link to the registered email address. — tests TC-1.6
- The system shall allow a Member and a Trainer to change password. — tests TC-1.7
- If a Member tries to change password and the record is not their own, then the system shall refuse with 403. — tests TC-1.8
- If a Trainer tries to change password and the record is not their own, then the system shall refuse with 403. — tests TC-1.9
- _Comes from: accounts:entity:account (Account); accounts:action:change-password (Change password: Member (own), Trainer (own)); accounts:rule:every-account-must-be-assigned-a-role-of-either (Every account must be assigned a role of either Member or Trainer.); accounts:rule:each-account-must-have-a-unique-email-address-ac (Each account must have a unique email address across the system.); accounts:rule:how-are-trainer-accounts-created-and-authorized (How are trainer accounts created and authorized in the system: Gym management pre-provisions or invites trainer accounts); accounts:rule:how-should-users-reset-their-password-if-they-fo (How should users reset their password if they forget it: Automated password reset link sent to the registered email add…); accounts:screen:change-password-screen (Change Password Screen: Enables members and trainers to update their current password by submitting a new password.)_

#### S-2 — User Profile Management

As a Member, I want to view and edit my profile details, so that my personal information is accurate. _(priority must, release 1, built in `bec6b5679e`; covers FR-002)_

- The system shall maintain a user profile associated with an account containing full name and phone number. — tests TC-2.1
- When an account owner opens the Profile Screen, the system shall display current profile details including full name, email, phone number, and account role, with options to edit details or sign out. — tests TC-2.2
- When an account owner submits updated personal information on the Edit Profile Screen, the system shall update the full name and phone number. — tests TC-2.3
- The system shall ensure that Members and Trainers may only view and edit their own profile details. — tests TC-2.4
- The system shall allow a Member and a Trainer to view profile. — tests TC-2.5
- If a Member tries to view profile and the record is not their own, then the system shall refuse with 403. — tests TC-2.6
- If a Trainer tries to view profile and the record is not their own, then the system shall refuse with 403. — tests TC-2.7
- The system shall allow a Member and a Trainer to edit profile. — tests TC-2.8
- If a Member tries to edit profile and the record is not their own, then the system shall refuse with 403. — tests TC-2.9
- If a Trainer tries to edit profile and the record is not their own, then the system shall refuse with 403. — tests TC-2.10
- _Comes from: accounts:entity:user-profile (User Profile); accounts:action:view-profile (View profile: Member (own), Trainer (own)); accounts:action:edit-profile (Edit profile: Member (own), Trainer (own)); accounts:rule:members-and-trainers-may-only-view-and-edit-thei (Members and Trainers may only view and edit their own profile details.); accounts:screen:profile-screen (Profile Screen: Displays current member or trainer profile details including full name, email, phone number, and accoun…); accounts:screen:edit-profile-screen (Edit Profile Screen: Allows members and trainers to update their personal information such as full name and phone numbe…)_

#### S-3 — Session and Authentication

As a Member, I want to sign in and sign out of the mobile app, so that I can access my account securely. _(priority must, release 1, built in `26a06552c9`; covers FR-003)_

- When a user submits a valid email address and password on the Sign In Screen, the system shall establish an active session with an account reference, session token, creation date and time, and expiration date and time. — tests TC-3.1
- The system shall require users to authenticate using a valid email address and password to sign into the system. — tests TC-3.2
- If an account is deactivated, then the system shall refuse to establish an active session until reactivated. — tests TC-3.3
- When an account owner requests to sign out, the system shall invalidate the active session. — tests TC-3.4
- When a session token reaches its expiration date and time, the system shall expire and invalidate the session token. — tests TC-3.5
- The system shall allow a Member and a Trainer to sign in. — tests TC-3.6
- The system shall allow a Member and a Trainer to sign out. — tests TC-3.7
- If a Member tries to sign out and the record is not their own, then the system shall refuse with 403. — tests TC-3.8
- If a Trainer tries to sign out and the record is not their own, then the system shall refuse with 403. — tests TC-3.9
- _Comes from: accounts:entity:session (Session); accounts:action:sign-in (Sign in: Member (yes), Trainer (yes)); accounts:action:sign-out (Sign out: Member (own), Trainer (own)); accounts:rule:users-must-authenticate-using-a-valid-email-addr (Users must authenticate using a valid email address and password to sign into the system.); accounts:rule:a-session-token-expires-and-becomes-invalid-once (A session token expires and becomes invalid once its expiration date and time is reached.); accounts:rule:deactivated-accounts-cannot-establish-an-active (Deactivated accounts cannot establish an active session until reactivated.); accounts:screen:sign-in-screen (Sign In Screen: Allows members and trainers to authenticate into the mobile app using their email address and password.)_

#### S-4 — Account Deactivation and Reactivation

As a Member, I want to deactivate or reactivate my account, so that I can manage my membership status. _(priority should, release 2, built in `199b75496e`; covers FR-004)_

- When the account owner decides to deactivate or close their account, the system shall move the Account from Active to Deactivated. — tests TC-4.1
- If the Account is not Active, then the system shall refuse with 409. — tests TC-4.2
- When the account owner signs back in and chooses to reactivate the account, the system shall move the Account from Deactivated to Active. — tests TC-4.3
- If the Account is not Deactivated, then the system shall refuse with 409. — tests TC-4.4
- _Comes from: accounts:move:active-deactivated-member-or-trainer (Member or Trainer moves Account from Active to Deactivated when The account owner decides to deactivate or close their…); accounts:move:deactivated-active-member-or-trainer (Member or Trainer moves Account from Deactivated to Active when The account owner signs back in and chooses to reactiva…)_

#### S-5 — Account Notifications

As a Member, I want to receive email notifications for account events, so that I stay informed about changes to my account. _(priority should, release 2, built in `a81aed6981`; covers FR-005)_

- When the password is changed successfully, the system shall send an email notification to the account owner. — tests TC-5.1
- When an account is deactivated, the system shall send an email notification to the account owner. — tests TC-5.2
- _Comes from: accounts:notify:later (Password changed successfully → Account owner (Member or Trainer) (Email); Account deactivated → Account owner (Member…)_

## 2. Gym Classes

**Entities**

- **Gym Class** — A scheduled workout session led by a trainer with a defined start time, duration, and maximum attendee capacity limit. _(template)_

| Entity | Field | Type | Required | Validation / choices |
|---|---|---|---|---|
| Gym Class | name | text | yes | — |
| Gym Class | description | long text | no | — |
| Gym Class | trainer | reference → User Profile | yes | — |
| Gym Class | start_time | date and time | yes | — |
| Gym Class | duration_minutes | number | yes | > 0 |
| Gym Class | capacity | number | yes | > 0 |
| Gym Class | cancellation_deadline_hours | number | yes | >= 0 |
| Gym Class | status | choice | yes | Scheduled\|Cancelled\|Completed |

**Who may do what**

| Action | Member | Trainer |
|---|---|---|
| Create a class | no | yes |
| View class schedule | yes | yes |
| View class details | yes | yes |
| Update class details | no | own |
| Cancel a class | no | own |

**Lifecycle of Gym Class:** Scheduled → Cancelled → Completed

- Scheduled → Cancelled by Trainer when The scheduled class is called off before its scheduled start time
- Scheduled → Completed by Trainer when The class session has taken place and ended

**Rules**

- A gym class must specify a maximum capacity limit of at least 1 attendee. _(description: "Class capacity limits")_
- A gym class must specify a cancellation deadline in hours prior to the class start time. _(description: "cancellation deadline")_
- A gym class start time must be scheduled in the future at the time of creation. _(template)_
- Only users with the Trainer role can create a gym class. _(template)_
- A trainer can only edit details or cancel gym classes assigned to their own profile. _(template)_
- A gym class cannot be edited or reopened once its status is set to Cancelled or Completed. _(template)_
- What happens when a trainer edits a class to set capacity below the number of already booked attendees: Disallow reducing capacity below the number of existing confirmed bookings _(answer: "Disallow reducing capacity below the number of existing confirmed bookings")_
- What happens to upcoming scheduled gym classes when the assigned trainer's account is deactivated: Automatically cancel all upcoming classes assigned to the trainer _(answer: "Automatically cancel all upcoming classes assigned to the trainer")_

**Screens, reports and notifications**

- Screen **Class Schedule Screen**: Displays upcoming scheduled gym classes filtered by date and time for members and trainers to browse.
- Screen **Class Details Screen**: Shows full information for a selected gym class, including trainer name, start time, duration, attendee capacity, and cancellation deadline.
- Screen **Create Class Screen**: Enables trainers to set up a new gym class by entering class details, schedule, capacity limits, and cancellation deadlines.
- Screen **Edit Class Screen**: Allows trainers to update details or cancel their own upcoming scheduled gym classes.
- Notification: Gym class cancelled → Trainer (In-app notification)
- Notification: Upcoming class reminder → Trainer (Push notification)

**Decisions about this module**

- What happens to upcoming scheduled gym classes when the assigned trainer's account is deactivated? → **Automatically cancel all upcoming classes assigned to the trainer** _(by a person, auto mode)_
- What happens when a trainer edits a class to set capacity below the number of already booked attendees? → **Disallow reducing capacity below the number of existing confirmed bookings** _(by a person, auto mode)_

**Stories of Gym Classes**

#### S-6 — Gym Class Management

As a Trainer, I want to create and manage gym classes, so that members can browse schedules and view class details. _(priority must, release 1, built in `96224e0783`; covers FR-006)_

- When a trainer creates a gym class via the Create Class Screen, the system shall record its name, description, assigned trainer, start time, duration in minutes, capacity, and cancellation deadline in hours, setting its status to Scheduled. — tests TC-6.1
- When a user views the Class Schedule Screen, the system shall display upcoming scheduled gym classes filtered by date and time. — tests TC-6.2
- When a user selects a gym class on the Class Details Screen, the system shall show the gym class name, description, trainer name, start time, duration, attendee capacity, and cancellation deadline. — tests TC-6.3
- When a trainer updates gym class details via the Edit Class Screen, the system shall save the changes. — tests TC-6.4
- If a gym class does not specify a maximum capacity limit of at least 1 attendee, then the system shall refuse the request. — tests TC-6.5
- If a gym class does not specify a cancellation deadline in hours prior to the class start time, then the system shall refuse the request. — tests TC-6.6
- If a gym class start time is not scheduled in the future at the time of creation, then the system shall refuse the creation. — tests TC-6.7
- If a gym class status is set to Cancelled or Completed, then the system shall refuse any edit or reopen request. — tests TC-6.8
- The system shall allow a Trainer to create a class. — tests TC-6.9
- If a Member tries to create a class, then the system shall refuse with 403. — tests TC-6.10
- The system shall allow a Trainer and a Member to view class schedule. — tests TC-6.11
- The system shall allow a Trainer and a Member to view class details. — tests TC-6.12
- The system shall allow a Trainer to update class details. — tests TC-6.13
- If a Member tries to update class details, then the system shall refuse with 403. — tests TC-6.14
- If a Trainer tries to update class details and the record is not their own, then the system shall refuse with 403. — tests TC-6.15
- _Comes from: gym_classes:entity:gym-class (Gym Class); gym_classes:action:create-a-class (Create a class: Trainer (yes), Member (no)); gym_classes:action:view-class-schedule (View class schedule: Trainer (yes), Member (yes)); gym_classes:action:view-class-details (View class details: Trainer (yes), Member (yes)); gym_classes:action:update-class-details (Update class details: Trainer (own), Member (no)); gym_classes:rule:a-gym-class-must-specify-a-maximum-capacity-limi (A gym class must specify a maximum capacity limit of at least 1 attendee.); gym_classes:rule:a-gym-class-must-specify-a-cancellation-deadline (A gym class must specify a cancellation deadline in hours prior to the class start time.); gym_classes:rule:a-gym-class-start-time-must-be-scheduled-in-the (A gym class start time must be scheduled in the future at the time of creation.); gym_classes:rule:only-users-with-the-trainer-role-can-create-a-gy (Only users with the Trainer role can create a gym class.); gym_classes:rule:a-trainer-can-only-edit-details-or-cancel-gym-cl (A trainer can only edit details or cancel gym classes assigned to their own profile.); gym_classes:rule:a-gym-class-cannot-be-edited-or-reopened-once-it (A gym class cannot be edited or reopened once its status is set to Cancelled or Completed.); gym_classes:rule:what-happens-when-a-trainer-edits-a-class-to-set (What happens when a trainer edits a class to set capacity below the number of already booked attendees: Disallow reduci…); gym_classes:screen:class-schedule-screen (Class Schedule Screen: Displays upcoming scheduled gym classes filtered by date and time for members and trainers to br…); gym_classes:screen:class-details-screen (Class Details Screen: Shows full information for a selected gym class, including trainer name, start time, duration, at…); gym_classes:screen:create-class-screen (Create Class Screen: Enables trainers to set up a new gym class by entering class details, schedule, capacity limits, a…); gym_classes:screen:edit-class-screen (Edit Class Screen: Allows trainers to update details or cancel their own upcoming scheduled gym classes.)_

#### S-7 — Gym Class Cancellation and Completion

As a Trainer, I want to cancel or complete gym classes, so that class records accurately reflect session status. _(priority should, release 2, built in `61d8fe5374`; covers FR-007)_

- When a trainer calls off a scheduled class before its scheduled start time, the system shall move the gym class from Scheduled to Cancelled. — tests TC-7.1
- If the gym class is not Scheduled, then the system shall refuse with 409. — tests TC-7.2, TC-7.4
- When a class session has taken place and ended, the system shall move the gym class from Scheduled to Completed. — tests TC-7.3
- If the gym class is not Scheduled, then the system shall refuse with 409. — tests TC-7.2, TC-7.4
- When an assigned trainer's account is deactivated, the system shall automatically cancel all upcoming classes assigned to the trainer. — tests TC-7.5
- The system shall allow a Trainer to cancel a class. — tests TC-7.6
- If a Member tries to cancel a class, then the system shall refuse with 403. — tests TC-7.7
- If a Trainer tries to cancel a class and the record is not their own, then the system shall refuse with 403. — tests TC-7.8
- _Comes from: gym_classes:move:scheduled-cancelled-trainer (Trainer moves Gym Class from Scheduled to Cancelled when The scheduled class is called off before its scheduled start t…); gym_classes:move:scheduled-completed-trainer (Trainer moves Gym Class from Scheduled to Completed when The class session has taken place and ended); gym_classes:action:cancel-a-class (Cancel a class: Trainer (own), Member (no)); gym_classes:rule:a-trainer-can-only-edit-details-or-cancel-gym-cl (A trainer can only edit details or cancel gym classes assigned to their own profile.); gym_classes:rule:what-happens-to-upcoming-scheduled-gym-classes-w (What happens to upcoming scheduled gym classes when the assigned trainer's account is deactivated: Automatically cancel…)_

#### S-8 — Gym Class Notifications

As a Trainer, I want to receive notifications for class cancellations and upcoming sessions, so that I stay up to date with my schedule. _(priority should, release 2, built in `8777eaf4b1`; covers FR-008)_

- When a gym class is cancelled, the system shall send an in-app notification to the trainer. — tests TC-8.1
- When the scheduled reminder time before a class session is reached, the system shall send an upcoming class reminder push notification to the trainer. — tests TC-8.2
- _Comes from: gym_classes:notify:later (Gym class cancelled → Trainer (In-app notification); Upcoming class reminder → Trainer (Push notification))_

## 3. Bookings

**Entities**

- **Booking** — A reservation made by a gym member to secure an available spot in a scheduled gym class. _(description)_

| Entity | Field | Type | Required | Validation / choices |
|---|---|---|---|---|
| Booking | gym_class | reference → Gym Class | yes | — |
| Booking | member | reference → Account | yes | — |
| Booking | status | choice | yes | Confirmed\|Cancelled |
| Booking | booked_at | date and time | yes | — |
| Booking | cancelled_at | date and time | no | — |

**Who may do what**

| Action | Member | Trainer |
|---|---|---|
| Book a class spot | yes | no |
| Cancel a booking | own | no |
| View own bookings | own | no |
| View class attendee list | no | yes |

**Lifecycle of Booking:** Confirmed → Cancelled

- Confirmed → Cancelled by Member when The member chooses to cancel their booking before the cancellation deadline

**Rules**

- A member may only book a spot in a gym class if the number of active confirmed bookings has not reached the class capacity. _(approach: "Class capacity limits")_
- A member may not create multiple active confirmed bookings for the same gym class. _(template)_
- A member may only cancel a booking if the remaining time before the gym class start time is at least the class cancellation deadline hours. _(approach: "Class capacity limits and a cancellation deadline")_
- A member cannot book a spot in a gym class that has already started, is completed, or is cancelled. _(module:gym_classes)_
- Only active member accounts may create or cancel a class booking. _(module:accounts)_
- A trainer may only view attendee lists for gym classes where they are assigned as the trainer. _(approach: "Trainers view the attendee lists for their scheduled classes to see who is coming.")_
- What happens to existing confirmed bookings when a trainer cancels an entire gym class: Automatically transition all confirmed bookings for that class to Cancelled _(answer: "Automatically transition all confirmed bookings for that class to Cancelled")_
- What happens if a member attempts to cancel a booking after the cancellation deadline has passed: Block the cancellation completely in the app _(answer: "Block the cancellation completely in the app")_

**Screens, reports and notifications**

- Screen **My Bookings Screen**: Displays a member's upcoming and past class bookings with their current status and provides the option to cancel an upcoming spot before the cancellation deadline.
- Screen **Class Booking Screen**: Presents class details and available spots, allowing a member to confirm a booking for an open spot in a scheduled class.
- Screen **Class Attendee List Screen**: Shows the assigned trainer the list of members confirmed to attend a specific scheduled gym class.
- Report **Class Attendance Roster**: Compiles a complete list of confirmed attendees and remaining capacity for a scheduled gym class.
- Notification: Class booking confirmed → Member (In-app notification)
- Notification: Class booking cancelled → Member (In-app notification)
- Notification: Class booking cancelled due to class cancellation → Member (In-app notification)

**Decisions about this module**

- What happens to existing confirmed bookings when a trainer cancels an entire gym class? → **Automatically transition all confirmed bookings for that class to Cancelled** _(by a person, auto mode)_
- What happens if a member attempts to cancel a booking after the cancellation deadline has passed? → **Block the cancellation completely in the app** _(by a person, auto mode)_

**Stories of Bookings**

#### S-9 — Booking Management

As a Member, I want to book and cancel spots in gym classes, so that I can attend classes according to my schedule. _(priority must, release 1, built in `770d42be22`; covers FR-009)_

- When a member books a spot in a scheduled gym class, the system shall create a Booking with status Confirmed, recording gym_class, member, and booked_at. — tests TC-9.1
- The system shall present the Class Booking Screen displaying class details and available spots, allowing a member to confirm a booking for an open spot in a scheduled class. — tests TC-9.2
- When a member views own bookings, the system shall present the My Bookings Screen displaying upcoming and past class bookings with their current status and providing the option to cancel an upcoming spot before the cancellation deadline. — tests TC-9.3
- If a member account is not active, then the system shall refuse to create or cancel a class booking. — tests TC-9.4
- If the number of active confirmed bookings has reached the class capacity, then the system shall refuse the booking. — tests TC-9.5
- If the member already has an active confirmed booking for the same gym class, then the system shall refuse creating an additional booking. — tests TC-9.6
- If a gym class has already started, is completed, or is cancelled, then the system shall refuse booking a spot in that gym class. — tests TC-9.7
- If the Booking is not Confirmed, then the system shall refuse with 409. — tests TC-9.8
- If the remaining time before the gym class start time is less than the class cancellation deadline hours, then the system shall block the cancellation completely in the app and refuse the cancellation. — tests TC-9.9
- When a member chooses to cancel their booking before the cancellation deadline, the system shall transition the Booking status from Confirmed to Cancelled and record cancelled_at. — tests TC-9.10
- When a trainer cancels an entire gym class, the system shall automatically transition all confirmed bookings for that class to Cancelled. — tests TC-9.11
- The system shall allow a Member to book a class spot. — tests TC-9.12
- If a Trainer tries to book a class spot, then the system shall refuse with 403. — tests TC-9.13
- The system shall allow a Member to cancel a booking. — tests TC-9.14
- If a Trainer tries to cancel a booking, then the system shall refuse with 403. — tests TC-9.15
- If a Member tries to cancel a booking and the record is not their own, then the system shall refuse with 403. — tests TC-9.16
- The system shall allow a Member to view own bookings. — tests TC-9.17
- If a Trainer tries to view own bookings, then the system shall refuse with 403. — tests TC-9.18
- If a Member tries to view own bookings and the record is not their own, then the system shall refuse with 403. — tests TC-9.19
- If a trainer edits a class to set capacity below the number of existing confirmed bookings, then the system shall disallow reducing capacity below the number of existing confirmed bookings. — tests TC-9.20
- _Comes from: bookings:entity:booking (Booking); bookings:move:confirmed-cancelled-member (Member moves Booking from Confirmed to Cancelled when The member chooses to cancel their booking before the cancellatio…); bookings:action:book-a-class-spot (Book a class spot: Member (yes), Trainer (no)); bookings:action:cancel-a-booking (Cancel a booking: Member (own), Trainer (no)); bookings:action:view-own-bookings (View own bookings: Member (own), Trainer (no)); bookings:rule:a-member-may-only-book-a-spot-in-a-gym-class-if (A member may only book a spot in a gym class if the number of active confirmed bookings has not reached the class capac…); bookings:rule:a-member-may-not-create-multiple-active-confirme (A member may not create multiple active confirmed bookings for the same gym class.); bookings:rule:a-member-may-only-cancel-a-booking-if-the-remain (A member may only cancel a booking if the remaining time before the gym class start time is at least the class cancella…); bookings:rule:a-member-cannot-book-a-spot-in-a-gym-class-that (A member cannot book a spot in a gym class that has already started, is completed, or is cancelled.); bookings:rule:only-active-member-accounts-may-create-or-cancel (Only active member accounts may create or cancel a class booking.); bookings:rule:what-happens-to-existing-confirmed-bookings-when (What happens to existing confirmed bookings when a trainer cancels an entire gym class: Automatically transition all co…); bookings:rule:what-happens-if-a-member-attempts-to-cancel-a-bo (What happens if a member attempts to cancel a booking after the cancellation deadline has passed: Block the cancellatio…); bookings:screen:my-bookings-screen (My Bookings Screen: Displays a member's upcoming and past class bookings with their current status and provides the opt…); bookings:screen:class-booking-screen (Class Booking Screen: Presents class details and available spots, allowing a member to confirm a booking for an open sp…)_

#### S-10 — Class Attendance Roster

As a Trainer, I want to view the attendance roster for my scheduled gym class, so that I know who is attending and how many spots remain. _(priority should, release 2, built in `b34ee81440`; covers FR-010)_

- When a trainer requests the attendance roster for a scheduled gym class, the system shall compile and display a complete list of confirmed attendees and remaining capacity. — tests TC-10.1
- The system shall present the Class Attendee List Screen showing the assigned trainer the list of members confirmed to attend the specific scheduled gym class. — tests TC-10.2
- If a trainer attempts to view attendee lists for a gym class where they are not assigned as the trainer, then the system shall refuse the request. — tests TC-10.3
- The system shall allow a Trainer to view class attendee list. — tests TC-10.4
- If a Member tries to view class attendee list, then the system shall refuse with 403. — tests TC-10.5
- _Comes from: bookings:report:class-attendance-roster (Class Attendance Roster: Compiles a complete list of confirmed attendees and remaining capacity for a scheduled gym cla…); bookings:action:view-class-attendee-list (View class attendee list: Member (no), Trainer (yes)); bookings:rule:a-trainer-may-only-view-attendee-lists-for-gym-c (A trainer may only view attendee lists for gym classes where they are assigned as the trainer.); bookings:screen:class-attendee-list-screen (Class Attendee List Screen: Shows the assigned trainer the list of members confirmed to attend a specific scheduled gym…)_

#### S-11 — Booking Notifications

As a Member, I want to receive in-app notifications for my booking actions and class cancellations, so that I stay informed about my class spots. _(priority should, release 2, not built yet; covers FR-011)_

- When a class booking is confirmed, the system shall send an in-app notification "Class booking confirmed" to the member. — tests TC-11.1
- When a member cancels their booking before the cancellation deadline, the system shall send an in-app notification "Class booking cancelled" to the member. — tests TC-11.2
- When existing confirmed bookings are automatically transitioned to Cancelled due to a trainer cancelling an entire gym class, the system shall send an in-app notification "Class booking cancelled due to class cancellation" to the member. — tests TC-11.3
- _Comes from: bookings:notify:later (Class booking confirmed → Member (In-app notification); Class booking cancelled → Member (In-app notification); Class b…)_

## Requirements

| Key | Kind | Requirement |
|---|---|---|
| FR-001 | FR | The system shall manage user accounts including role assignment, uniqueness checks, and credential updates. |
| FR-002 | FR | The system shall allow users to view and update their personal profile details. |
| FR-003 | FR | The system shall authenticate users with valid credentials, establish active sessions, and terminate sessions upon sign out or expiration. |
| FR-004 | FR | The system shall allow account owners to transition their account between active and deactivated states. |
| FR-005 | FR | The system shall send email notifications to the account owner when security and lifecycle events take place. |
| FR-006 | FR | The system shall allow creating, viewing, and updating gym classes with schedule, capacity, and cancellation rules. |
| FR-007 | FR | The system shall allow trainers to cancel scheduled gym classes before start time or mark completed classes, and automatically cancel classes when a trainer is deactivated. |
| FR-008 | FR | The system shall notify trainers when a gym class is cancelled and deliver push reminders before upcoming classes. |
| FR-009 | FR | The system shall manage gym class bookings and cancellations for members. |
| FR-010 | FR | The system shall compile and display attendee lists and remaining capacity for scheduled gym classes. |
| FR-011 | FR | The system shall send in-app notifications to members for class booking confirmations and cancellations. |
| NFR-001 | NFR | The system shall ensure that concurrent booking requests do not cause total confirmed bookings to exceed the class capacity limit (derived from FR-006, FR-009; project brief: Business rules, Problem today). |

## The contract (design)

| Role | Granted |
|---|---|
| trainer | the first account registered, or provisioned by an existing trainer |
| member | every account registered after the first |

First account: `trainer` · every later account: `member`

### Endpoints

| Endpoint | Access | Built by | Module | Purpose |
|---|---|---|---|---|
| `POST /api/gym_classes` | trainer | S-6 | Gym Classes | When a trainer creates a gym class via the Create Class Screen, the system shall record its name, description, assigned trainer, start time, duration in minutes, capacity, and cancellation deadline i… |
| `GET /api/gym_classes` | signed-in | S-6 | Gym Classes | When a user views the Class Schedule Screen, the system shall display upcoming scheduled gym classes filtered by date and time. Allowed for Trainer and Member roles. |
| `GET /api/gym_classes/{id}` | signed-in | S-6 | Gym Classes | When a user selects a gym class on the Class Details Screen, the system shall show the gym class name, description, trainer name, start time, duration, attendee capacity, and cancellation deadline. A… |
| `PATCH /api/gym_classes/{id}` | trainer | S-6 | Gym Classes | When a trainer updates gym class details via the Edit Class Screen, the system shall save the changes. Refuses if caller is not a trainer, if gym class does not exist, if the class does not belong to… |
| `POST /api/gym_classes/{id}/cancel` | trainer | S-7 | Gym Classes | When a trainer calls off a scheduled class before its scheduled start time, the system shall move the gym class from Scheduled to Cancelled and record an in-app notification to the trainer. Refuses i… |
| `POST /api/gym_classes/{id}/complete` | trainer | S-7 | Gym Classes | When a class session has taken place and ended, the system shall move the gym class from Scheduled to Completed. Refuses if caller is not a trainer, if the class does not exist, if not owned by the t… |
| `GET /api/in_app_notifications` | signed-in | S-8 | Gym Classes | Retrieves the list of in-app notifications for the signed-in user, including class cancellation notices. |
| `POST /api/bookings` | member | S-9 | Bookings | When an active member books a spot in a scheduled gym class, the system records a Booking with status Confirmed, gym_class, member, and booked_at. Refuses if the caller is not signed in, is not a mem… |
| `GET /api/bookings` | member | S-9 | Bookings | When a member views own bookings, the system displays upcoming and past class bookings with their current status, class details, and cancellation deadlines on the My Bookings Screen. Refuses if calle… |
| `POST /api/bookings/{id}/cancel` | member | S-9 | Bookings | When a member chooses to cancel their booking before the cancellation deadline, the system transitions the Booking status from Confirmed to Cancelled and records cancelled_at. Refuses if caller is no… |
| `GET /api/gym_classes/{id}/attendees` | trainer | S-10 | Bookings | When a trainer requests the attendance roster for a scheduled gym class, the system compiles and displays a complete list of confirmed attendees and remaining capacity on the Class Attendee List Scre… |
| `POST /api/accounts/register` | public | S-1 | Accounts | Registers a new account with email and password. The system maintains an account with email address, password hash, role, active status, and creation date and time. The first account registered recei… |
| `POST /api/accounts/trainer` | trainer | S-1 | Accounts | While provisioning trainer accounts, gym management pre-provisions or invites trainer accounts. Refuses if caller is not signed in or not a trainer, or if email address is not unique across the syste… |
| `PATCH /api/accounts/{id}` | signed-in | S-1 | Accounts | When an account owner updates account credentials such as email address, the system shall update the account. If an account update specifies an email address that is not unique across the system, the… |
| `POST /api/accounts/password-reset` | public | S-1 | Accounts | When an account owner requests to reset a forgotten password, the system shall send an automated password reset link to the registered email address. |
| `POST /api/accounts/{id}/change-password` | signed-in | S-1 | Accounts | When an account owner submits a new password on the Change Password Screen, the system shall update the password. The system shall allow a Member and a Trainer to change password. If a Member or Trai… |
| `POST /api/user_profiles` | signed-in | S-2 | Accounts | Creates a user profile associated with an account containing full name and optional phone number. Refuses if not signed in or profile already exists. |
| `GET /api/user_profiles/{id}` | signed-in | S-2 | Accounts | When an account owner opens the Profile Screen, the system shall display current profile details including full name, email, phone number, and account role. Members and Trainers may only view their o… |
| `PATCH /api/user_profiles/{id}` | signed-in | S-2 | Accounts | When an account owner submits updated personal information on the Edit Profile Screen, the system shall update the full name and phone number. Members and Trainers may only edit their own profile det… |
| `POST /api/sessions` | public | S-1 | Accounts | When a user submits a valid email address and password on the Sign In Screen, the system shall establish an active session with an account reference, session token, creation date and time, and expira… |
| `DELETE /api/sessions/{id}` | signed-in | S-1 | Accounts | When an account owner requests to sign out, the system shall invalidate the active session. Allows a Member and a Trainer to sign out. If a Member or Trainer tries to sign out and the record is not t… |
| `POST /api/accounts/{id}/deactivate` | signed-in | S-4 | Accounts | When the account owner decides to deactivate or close their account, the system shall move the Account from Active to Deactivated. If the Account is not Active, then the system shall refuse with 409.… |
| `POST /api/accounts/reactivate` | public | S-4 | Accounts | When the account owner signs back in and chooses to reactivate the account, the system shall authenticate credentials and move the Account from Deactivated to Active. If the Account is not Deactivate… |

### Tables

- **gym_classes** (id integer, name string, description string, trainer_id integer → user_profiles.id, start_time datetime, duration_minutes integer, capacity integer, cancellation_deadline_hours number, status string, created_at datetime); status: Scheduled | Cancelled | Completed
- **in_app_notifications** (id integer, user_id integer → accounts.id, title string, content string, status string, created_at datetime); status: unread | read
- **bookings** (id integer, gym_class_id integer → gym_classes.id, member_id integer → accounts.id, status string, booked_at datetime, cancelled_at datetime); status: Confirmed | Cancelled
- **accounts** (id integer, email string, password_hash string, role string, is_active boolean, status string, created_at datetime); status: Active | Deactivated
- **user_profiles** (id integer, account_id integer → accounts.id, full_name string, phone_number string)
- **sessions** (id integer, account_id integer → accounts.id, token string, expires_at datetime, created_at datetime)

### Jobs

- **send_upcoming_class_reminders** (every 15 minutes): When the scheduled reminder time before a class session is reached, the system shall send an upcoming class reminder push notification to the trainer.
- **clean_expired_sessions** (every 15 minutes): When a session token reaches its expiration date and time, the system shall expire and invalidate the session token by removing expired records from sessions.

### Screens

- **SignIn** (phone, member): serves S-3, S-4; calls POST /api/sessions
- **Register** (phone, member): serves S-1, S-3; calls POST /api/accounts/register
- **ForgotPassword** (phone, member): serves S-1, S-5; calls POST /api/accounts/password-reset
- **ReactivateAccount** (phone, member): serves S-4; calls POST /api/accounts/reactivate
- **CreateProfile** (phone, member): serves S-2; calls POST /api/user_profiles
- **ProfileView** (phone, member): serves S-2, S-3; calls DELETE /api/sessions/{id}, GET /api/user_profiles/{id}
- **EditProfile** (phone, member): serves S-2; calls PATCH /api/user_profiles/{id}
- **ChangePassword** (phone, member): serves S-1, S-5; calls POST /api/accounts/{id}/change-password
- **AccountSecurity** (phone, member): serves S-1, S-4, S-5; calls POST /api/accounts/{id}/deactivate
- **InviteTrainer** (phone, trainer): serves S-1; calls POST /api/accounts/trainer
- **ClassSchedule** (phone, trainer): serves S-6; calls GET /api/gym_classes
- **CreateClass** (phone, trainer): serves S-6; calls POST /api/gym_classes
- **ClassDetails** (phone, trainer): serves S-6, S-7; calls GET /api/gym_classes/{id}, POST /api/gym_classes/{id}/cancel, POST /api/gym_classes/{id}/complete
- **EditClass** (phone, trainer): serves S-6; calls PATCH /api/gym_classes/{id}
- **Notifications** (phone, trainer): serves S-8; calls GET /api/in_app_notifications
- **MemberClassSchedule** (phone, member): serves S-6; calls GET /api/gym_classes
- **MemberClassDetails** (phone, member): serves S-6; calls GET /api/gym_classes/{id}
- **BookClass** (phone, member): serves S-9; calls POST /api/bookings
- **MyBookings** (phone, member): serves S-9; calls GET /api/bookings, POST /api/bookings/{id}/cancel
- **MemberNotifications** (phone, member): serves S-11; calls GET /api/in_app_notifications
- **ClassAttendanceRoster** (phone, trainer): serves S-10; calls GET /api/gym_classes/{id}/attendees, PATCH /api/gym_classes/{id}, POST /api/gym_classes/{id}/cancel

## Other decisions

- “Gym Class Management” needs Booking, which “Booking Management” builds later. It can't be finished when its turn comes: - If a trainer edits a class to set capacity below the number of existing confirmed bookings, then the system shall disallow reducing capacity below the number of existing confir… → **Move it to the later feature** _(by a person)_

## Working on this code

- Each story was built and tested in key order; a story relies only on what it or an earlier story built.
- Each endpoint and table belongs to the story listed as its builder; other stories only use it. Keep the paths, shapes, error statuses and access exactly as listed.
- A rule, permission or decision above is the confirmed behaviour; a change to it changes the stories that come from it (see each story's _Comes from_).
- Do not invent a field, role, rule or status that is not here; change the spec first.
- Roles are stored as: `trainer`, `member`.
