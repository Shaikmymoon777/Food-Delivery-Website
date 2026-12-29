# Low-level design

_Rendered from design r1, signed off by Mymoon Shaik. Do not edit by hand._

## Roles

| Role | Granted | First account |
|---|---|---|
| trainer | the first account registered, or provisioned by an existing trainer | yes |
| member | every account registered after the first | — |


First account: trainer; every other account registers as: member.

| Role | Granted by |
|---|---|
| trainer | first_account |
| member | registration |

## Who can call what

```mermaid
flowchart LR
  anyone(["Anyone"])
  signed_in(["Any signed-in user"])
  role_trainer -.->|is a| signed_in
  role_member -.->|is a| signed_in
  role_trainer(["Trainer"])
  role_member(["Member"])
  subgraph res_gym_classes["/gym_classes"]
    ep_POST__api_gym_classes["POST /api/gym_classes"]
    ep_GET__api_gym_classes["GET /api/gym_classes"]
    ep_GET__api_gym_classes_id["GET /api/gym_classes/{id}"]
    ep_PATCH__api_gym_classes_id["PATCH /api/gym_classes/{id}"]
    ep_POST__api_gym_classes_id_cancel["POST /api/gym_classes/{id}/cancel"]
    ep_POST__api_gym_classes_id_complete["POST /api/gym_classes/{id}/complete"]
    ep_GET__api_gym_classes_id_attendees["GET /api/gym_classes/{id}/attendees"]
  end
  subgraph res_in_app_notifications["/in_app_notifications"]
    ep_GET__api_in_app_notifications["GET /api/in_app_notifications"]
  end
  subgraph res_bookings["/bookings"]
    ep_POST__api_bookings["POST /api/bookings"]
    ep_GET__api_bookings["GET /api/bookings"]
    ep_POST__api_bookings_id_cancel["POST /api/bookings/{id}/cancel"]
  end
  subgraph res_accounts["/accounts"]
    ep_POST__api_accounts_register["POST /api/accounts/register"]
    ep_POST__api_accounts_trainer["POST /api/accounts/trainer"]
    ep_PATCH__api_accounts_id["PATCH /api/accounts/{id}"]
    ep_POST__api_accounts_password_reset["POST /api/accounts/password-reset"]
    ep_POST__api_accounts_id_change_password["POST /api/accounts/{id}/change-password"]
    ep_POST__api_accounts_id_deactivate["POST /api/accounts/{id}/deactivate"]
    ep_POST__api_accounts_reactivate["POST /api/accounts/reactivate"]
  end
  subgraph res_user_profiles["/user_profiles"]
    ep_POST__api_user_profiles["POST /api/user_profiles"]
    ep_GET__api_user_profiles_id["GET /api/user_profiles/{id}"]
    ep_PATCH__api_user_profiles_id["PATCH /api/user_profiles/{id}"]
  end
  subgraph res_sessions["/sessions"]
    ep_POST__api_sessions["POST /api/sessions"]
    ep_DELETE__api_sessions_id["DELETE /api/sessions/{id}"]
  end
  role_trainer --> ep_POST__api_gym_classes
  signed_in --> ep_GET__api_gym_classes
  signed_in --> ep_GET__api_gym_classes_id
  role_trainer --> ep_PATCH__api_gym_classes_id
  role_trainer --> ep_POST__api_gym_classes_id_cancel
  role_trainer --> ep_POST__api_gym_classes_id_complete
  signed_in --> ep_GET__api_in_app_notifications
  role_member --> ep_POST__api_bookings
  role_member --> ep_GET__api_bookings
  role_member --> ep_POST__api_bookings_id_cancel
  role_trainer --> ep_GET__api_gym_classes_id_attendees
  anyone --> ep_POST__api_accounts_register
  role_trainer --> ep_POST__api_accounts_trainer
  signed_in --> ep_PATCH__api_accounts_id
  anyone --> ep_POST__api_accounts_password_reset
  signed_in --> ep_POST__api_accounts_id_change_password
  signed_in --> ep_POST__api_user_profiles
  signed_in --> ep_GET__api_user_profiles_id
  signed_in --> ep_PATCH__api_user_profiles_id
  anyone --> ep_POST__api_sessions
  signed_in --> ep_DELETE__api_sessions_id
  signed_in --> ep_POST__api_accounts_id_deactivate
  anyone --> ep_POST__api_accounts_reactivate
```

## Story slices

The screens, endpoints and tables each story touches.

### S-6

```mermaid
flowchart LR
  subgraph screens["Screens"]
    screens_0["Create Class Screen"]
    screens_1["Class Schedule Screen"]
    screens_2["Class Details Screen"]
    screens_3["Edit Class Screen"]
  end
  subgraph endpoints["Endpoints"]
    endpoints_0["POST /api/gym_classes"]
    endpoints_1["GET /api/gym_classes"]
    endpoints_2["GET /api/gym_classes/{id}"]
    endpoints_3["PATCH /api/gym_classes/{id}"]
  end
  subgraph tables["Tables"]
    tables_0[("gym_classes")]
  end
  screens --> endpoints
  endpoints --> tables
```

### S-7

```mermaid
flowchart LR
  subgraph screens["Screens"]
    screens_0["Class Details Screen"]
  end
  subgraph endpoints["Endpoints"]
    endpoints_0["POST /api/gym_classes/{id}/cancel"]
    endpoints_1["POST /api/gym_classes/{id}/complete"]
    endpoints_2["POST /api/accounts/{id}/deactivate"]
  end
  subgraph tables["Tables"]
    tables_0[("gym_classes")]
  end
  screens --> endpoints
  endpoints --> tables
```

### S-9

```mermaid
flowchart LR
  subgraph screens["Screens"]
    screens_0["Class Booking Screen"]
    screens_1["My Bookings Screen"]
  end
  subgraph endpoints["Endpoints"]
    endpoints_0["PATCH /api/gym_classes/{id}"]
    endpoints_1["POST /api/gym_classes/{id}/cancel"]
    endpoints_2["POST /api/bookings"]
    endpoints_3["GET /api/bookings"]
    endpoints_4["POST /api/bookings/{id}/cancel"]
  end
  subgraph tables["Tables"]
    tables_0[("bookings")]
  end
  screens --> endpoints
  endpoints --> tables
```

### S-10

```mermaid
flowchart LR
  subgraph screens["Screens"]
    screens_0["Class Attendee List Screen"]
  end
  subgraph endpoints["Endpoints"]
    endpoints_0["GET /api/gym_classes/{id}/attendees"]
  end
  subgraph tables["Tables"]
    tables_0[("bookings")]
  end
  screens --> endpoints
  endpoints --> tables
```

### S-3

```mermaid
flowchart LR
  subgraph screens["Screens"]
    screens_0["SignInScreen"]
    screens_1["ProfileScreen"]
  end
  subgraph endpoints["Endpoints"]
    endpoints_0["POST /api/sessions"]
    endpoints_1["DELETE /api/sessions/{id}"]
  end
  subgraph tables["Tables"]
    tables_0[("accounts")]
    tables_1[("sessions")]
  end
  screens --> endpoints
  endpoints --> tables
```

### S-1

```mermaid
flowchart LR
  subgraph screens["Screens"]
    screens_0["ChangePasswordScreen"]
  end
  subgraph endpoints["Endpoints"]
    endpoints_0["POST /api/accounts/register"]
    endpoints_1["POST /api/accounts/trainer"]
    endpoints_2["PATCH /api/accounts/{id}"]
    endpoints_3["POST /api/accounts/password-reset"]
    endpoints_4["POST /api/accounts/{id}/change-password"]
    endpoints_5["POST /api/sessions"]
    endpoints_6["DELETE /api/sessions/{id}"]
  end
  subgraph tables["Tables"]
    tables_0[("accounts")]
    tables_1[("sessions")]
  end
  screens --> endpoints
  endpoints --> tables
```

### S-5

```mermaid
flowchart LR
  subgraph screens["Screens"]
    screens_0["ChangePasswordScreen"]
  end
  subgraph endpoints["Endpoints"]
    endpoints_0["POST /api/accounts/{id}/change-password"]
    endpoints_1["POST /api/accounts/{id}/deactivate"]
  end
  subgraph tables["Tables"]
    tables_0[("accounts")]
  end
  screens --> endpoints
  endpoints --> tables
```

### S-2

```mermaid
flowchart LR
  subgraph screens["Screens"]
    screens_0["ProfileScreen"]
    screens_1["EditProfileScreen"]
  end
  subgraph endpoints["Endpoints"]
    endpoints_0["POST /api/user_profiles"]
    endpoints_1["GET /api/user_profiles/{id}"]
    endpoints_2["PATCH /api/user_profiles/{id}"]
  end
  subgraph tables["Tables"]
    tables_0[("user_profiles")]
  end
  screens --> endpoints
  endpoints --> tables
```

### S-8

```mermaid
flowchart LR
  subgraph endpoints["Endpoints"]
    endpoints_0["POST /api/gym_classes/{id}/cancel"]
    endpoints_1["GET /api/in_app_notifications"]
  end
  subgraph tables["Tables"]
    tables_0[("gym_classes")]
    tables_1[("in_app_notifications")]
  end
  endpoints --> tables
```

### S-11

```mermaid
flowchart LR
  subgraph endpoints["Endpoints"]
    endpoints_0["POST /api/gym_classes/{id}/cancel"]
    endpoints_1["GET /api/in_app_notifications"]
    endpoints_2["POST /api/bookings"]
    endpoints_3["POST /api/bookings/{id}/cancel"]
  end
  subgraph tables["Tables"]
    tables_0[("bookings")]
  end
  endpoints --> tables
```

### S-4

```mermaid
flowchart LR
  subgraph endpoints["Endpoints"]
    endpoints_0["POST /api/accounts/{id}/deactivate"]
    endpoints_1["POST /api/accounts/reactivate"]
  end
  subgraph tables["Tables"]
    tables_0[("accounts")]
  end
  endpoints --> tables
```

## Endpoints

### POST /api/gym_classes

When a trainer creates a gym class via the Create Class Screen, the system shall record its name, description, assigned trainer, start time, duration in minutes, capacity, and cancellation deadline in hours, setting its status to Scheduled. Refuses if caller is not a trainer, if capacity is less than 1, if cancellation deadline is less than 0 or missing, or if start time is not in the future.

- Access: trainer
- Success: 201
- Built by: S-6
- Request: `{"name": "string", "description": "string|null", "startTime": "datetime", "durationMinutes": "integer", "capacity": "integer", "cancellationDeadlineHours": "number"}`
- Response: `{"id": "integer", "name": "string", "description": "string|null", "trainerId": "integer", "startTime": "datetime", "durationMinutes": "integer", "capacity": "integer", "cancellationDeadlineHours": "number", "status": "Scheduled"}`
- Request fields: `name` string (required), `description` string|null (optional), `startTime` datetime (required), `durationMinutes` integer (required), `capacity` integer (required), `cancellationDeadlineHours` number (required)
- Response fields: `id` integer (required), `name` string (required), `description` string|null (optional), `trainerId` integer (required), `startTime` datetime (required), `durationMinutes` integer (required), `capacity` integer (required), `cancellationDeadlineHours` number (required), `status` string (required)
- Error rules (in check order):
  - not_signed_in: 401 when caller is not signed in
  - role: 403 when caller role != trainer
  - invalid_input: 400 when capacity < 1
  - invalid_input: 400 when cancellationDeadlineHours < 0 or cancellationDeadlineHours is null
  - invalid_input: 400 when startTime <= current_time
- Check order: not_signed_in -> role -> invalid_input
- Owner field: `trainer_id`
- State change: `gym_classes` Scheduled -> Scheduled
- Error: 401: caller is not signed in
- Error: 403: caller role != trainer
- Error: 400: capacity < 1
- Error: 400: cancellationDeadlineHours < 0 or cancellationDeadlineHours is null
- Error: 400: startTime <= current_time

### GET /api/gym_classes

When a user views the Class Schedule Screen, the system shall display upcoming scheduled gym classes filtered by date and time. Allowed for Trainer and Member roles.

- Access: signed-in
- Success: 200
- Built by: S-6
- Request: `{"startDate": "datetime|null", "endDate": "datetime|null"}`
- Response: `[{"id": "integer", "name": "string", "description": "string|null", "trainerId": "integer", "trainerName": "string", "startTime": "datetime", "durationMinutes": "integer", "capacity": "integer", "cancellationDeadlineHours": "number", "status": "Scheduled|Cancelled|Completed"}]`
- Request fields: `startDate` datetime|null (optional), `endDate` datetime|null (optional)
- Response fields: `items[].id` integer (required), `items[].name` string (required), `items[].description` string|null (optional), `items[].trainerId` integer (required), `items[].trainerName` string (required), `items[].startTime` datetime (required), `items[].durationMinutes` integer (required), `items[].capacity` integer (required), `items[].cancellationDeadlineHours` number (required), `items[].status` string (required)
- Error rules (in check order):
  - not_signed_in: 401 when caller is not signed in
- Check order: not_signed_in
- Owner field: `trainer_id`
- Error: 401: caller is not signed in

### GET /api/gym_classes/{id}

When a user selects a gym class on the Class Details Screen, the system shall show the gym class name, description, trainer name, start time, duration, attendee capacity, and cancellation deadline. Allowed for Trainer and Member roles.

- Access: signed-in
- Success: 200
- Built by: S-6
- Request: `{}`
- Response: `{"id": "integer", "name": "string", "description": "string|null", "trainerId": "integer", "trainerName": "string", "startTime": "datetime", "durationMinutes": "integer", "capacity": "integer", "cancellationDeadlineHours": "number", "status": "Scheduled|Cancelled|Completed"}`
- Response fields: `id` integer (required), `name` string (required), `description` string|null (optional), `trainerId` integer (required), `trainerName` string (required), `startTime` datetime (required), `durationMinutes` integer (required), `capacity` integer (required), `cancellationDeadlineHours` number (required), `status` string (required)
- Error rules (in check order):
  - not_signed_in: 401 when caller is not signed in
  - not_found: 404 when gym_class not found
- Check order: not_signed_in -> not_found
- Owner field: `trainer_id`
- Error: 401: caller is not signed in
- Error: 404: gym_class not found

### PATCH /api/gym_classes/{id}

When a trainer updates gym class details via the Edit Class Screen, the system shall save the changes. Refuses if caller is not a trainer, if gym class does not exist, if the class does not belong to the trainer, if status is Cancelled or Completed, or if capacity is reduced below 1. If a trainer edits a class to set capacity below the number of existing confirmed bookings, then the system shall disallow reducing capacity below the number of existing confirmed bookings.

- Access: trainer
- Success: 200
- Built by: S-6
- Request: `{"name": "string|null", "description": "string|null", "startTime": "datetime|null", "durationMinutes": "integer|null", "capacity": "integer|null", "cancellationDeadlineHours": "number|null"}`
- Response: `{"id": "integer", "name": "string", "description": "string|null", "trainerId": "integer", "startTime": "datetime", "durationMinutes": "integer", "capacity": "integer", "cancellationDeadlineHours": "number", "status": "Scheduled"}`
- Request fields: `name` string|null (optional), `description` string|null (optional), `startTime` datetime|null (optional), `durationMinutes` integer|null (optional), `capacity` integer|null (optional), `cancellationDeadlineHours` number|null (optional)
- Response fields: `id` integer (required), `name` string (required), `description` string|null (optional), `trainerId` integer (required), `startTime` datetime (required), `durationMinutes` integer (required), `capacity` integer (required), `cancellationDeadlineHours` number (required), `status` string (required)
- Error rules (in check order):
  - not_signed_in: 401 when caller is not signed in
  - role: 403 when caller role != trainer
  - not_found: 404 when gym_class not found
  - not_owner: 403 when gym_class.trainer_id != caller profile id
  - state: 409 when gym_class.status == Cancelled or gym_class.status == Completed
  - state: 409 when capacity is not null and capacity < number of existing confirmed bookings
  - invalid_input: 400 when capacity is not null and capacity < 1
  - invalid_input: 400 when cancellationDeadlineHours is not null and cancellationDeadlineHours < 0
- Check order: not_signed_in -> role -> not_found -> not_owner -> state -> invalid_input
- Owner field: `trainer_id`
- State change: `gym_classes` Scheduled -> Scheduled
- Error: 401: caller is not signed in
- Error: 403: caller role != trainer
- Error: 404: gym_class not found
- Error: 403: gym_class.trainer_id != caller profile id
- Error: 409: gym_class.status == Cancelled or gym_class.status == Completed
- Error: 409: capacity is not null and capacity < number of existing confirmed bookings
- Error: 400: capacity is not null and capacity < 1
- Error: 400: cancellationDeadlineHours is not null and cancellationDeadlineHours < 0

### POST /api/gym_classes/{id}/cancel

When a trainer calls off a scheduled class before its scheduled start time, the system shall move the gym class from Scheduled to Cancelled and record an in-app notification to the trainer. Refuses if caller is not a trainer, if the class does not exist, if not owned by the trainer, or if status is not Scheduled. When a trainer cancels an entire gym class, the system shall automatically transition all confirmed bookings for that class to Cancelled.

- Access: trainer
- Success: 200
- Built by: S-7
- Request: `{}`
- Response: `{"id": "integer", "status": "Cancelled", "message": "string"}`
- Response fields: `id` integer (required), `status` string (required), `message` string (required)
- Error rules (in check order):
  - not_signed_in: 401 when caller is not signed in
  - role: 403 when caller role != trainer
  - not_found: 404 when gym_class not found
  - not_owner: 403 when gym_class.trainer_id != caller profile id
  - state: 409 when gym_class.status != Scheduled
- Check order: not_signed_in -> role -> not_found -> not_owner -> state
- Owner field: `trainer_id`
- State change: `gym_classes` Scheduled -> Cancelled
- Sends: in_app `notify_trainer_class_cancelled` to trainer_id (on success, read at GET /api/in_app_notifications)
- Sends: in_app `class_booking_cancelled_due_to_class_cancellation` to member (on success, read at GET /api/in_app_notifications)
- Error: 401: caller is not signed in
- Error: 403: caller role != trainer
- Error: 404: gym_class not found
- Error: 403: gym_class.trainer_id != caller profile id
- Error: 409: gym_class.status != Scheduled

### POST /api/gym_classes/{id}/complete

When a class session has taken place and ended, the system shall move the gym class from Scheduled to Completed. Refuses if caller is not a trainer, if the class does not exist, if not owned by the trainer, or if status is not Scheduled.

- Access: trainer
- Success: 200
- Built by: S-7
- Request: `{}`
- Response: `{"id": "integer", "status": "Completed", "message": "string"}`
- Response fields: `id` integer (required), `status` string (required), `message` string (required)
- Error rules (in check order):
  - not_signed_in: 401 when caller is not signed in
  - role: 403 when caller role != trainer
  - not_found: 404 when gym_class not found
  - not_owner: 403 when gym_class.trainer_id != caller profile id
  - state: 409 when gym_class.status != Scheduled
- Check order: not_signed_in -> role -> not_found -> not_owner -> state
- Owner field: `trainer_id`
- State change: `gym_classes` Scheduled -> Completed
- Error: 401: caller is not signed in
- Error: 403: caller role != trainer
- Error: 404: gym_class not found
- Error: 403: gym_class.trainer_id != caller profile id
- Error: 409: gym_class.status != Scheduled

### GET /api/in_app_notifications

Retrieves the list of in-app notifications for the signed-in user, including class cancellation notices.

- Access: signed-in
- Success: 200
- Built by: S-8
- Request: `{}`
- Response: `[{"id": "integer", "title": "string", "content": "string", "createdAt": "datetime"}]`
- Response fields: `items[].id` integer (required), `items[].title` string (required), `items[].content` string (required), `items[].createdAt` datetime (required)
- Error rules (in check order):
  - not_signed_in: 401 when caller is not signed in
- Check order: not_signed_in
- Owner field: `user_id`
- Error: 401: caller is not signed in

### POST /api/bookings

When an active member books a spot in a scheduled gym class, the system records a Booking with status Confirmed, gym_class, member, and booked_at. Refuses if the caller is not signed in, is not a member (403), if the gym class does not exist (404), if the member account is not active (409), if the gym class has already started, is completed, or is cancelled (409), if the member already has an active confirmed booking for the same gym class (409), or if active confirmed bookings have reached class capacity (409). Sends an in-app notification confirming the booking.

- Access: member
- Success: 201
- Built by: S-9
- Request: `{"gymClassId": "integer"}`
- Response: `{"id": "integer", "gymClassId": "integer", "memberId": "integer", "status": "Confirmed", "bookedAt": "datetime", "cancelledAt": "datetime|null"}`
- Request fields: `gymClassId` integer (required)
- Response fields: `id` integer (required), `gymClassId` integer (required), `memberId` integer (required), `status` string (required), `bookedAt` datetime (required), `cancelledAt` datetime|null (optional)
- Error rules (in check order):
  - not_signed_in: 401 when caller is not signed in
  - role: 403 when caller is not a member
  - not_found: 404 when gym class does not exist
  - state: 409 when member account is not active
  - state: 409 when gym class has already started, is completed, or is cancelled
  - state: 409 when member already has an active confirmed booking for the same gym class
  - state: 409 when active confirmed bookings have reached class capacity
  - invalid_input: 400 when gymClassId is not a valid positive integer
- Check order: not_signed_in -> role -> not_found -> state -> invalid_input
- Owner field: `member_id`
- Sends: in_app `class_booking_confirmed` to member (on success, read at GET /api/in_app_notifications)
- Error: 401: caller is not signed in
- Error: 403: caller is not a member
- Error: 404: gym class does not exist
- Error: 409: member account is not active
- Error: 409: gym class has already started, is completed, or is cancelled
- Error: 409: member already has an active confirmed booking for the same gym class
- Error: 409: active confirmed bookings have reached class capacity
- Error: 400: gymClassId is not a valid positive integer

### GET /api/bookings

When a member views own bookings, the system displays upcoming and past class bookings with their current status, class details, and cancellation deadlines on the My Bookings Screen. Refuses if caller is not signed in (401), caller is a Trainer (403), or if a Member tries to view bookings that are not their own (403).

- Access: member
- Success: 200
- Built by: S-9
- Request: `{"memberId": "integer|null"}`
- Response: `[{"id": "integer", "gymClassId": "integer", "gymClassName": "string", "startTime": "datetime", "cancellationDeadlineHours": "number", "memberId": "integer", "status": "Confirmed|Cancelled", "bookedAt": "datetime", "cancelledAt": "datetime|null"}]`
- Request fields: `memberId` integer|null (optional)
- Response fields: `[].id` integer (required), `[].gymClassId` integer (required), `[].gymClassName` string (required), `[].startTime` datetime (required), `[].cancellationDeadlineHours` number (required), `[].memberId` integer (required), `[].status` string (required), `[].bookedAt` datetime (required), `[].cancelledAt` datetime|null (optional)
- Error rules (in check order):
  - not_signed_in: 401 when caller is not signed in
  - role: 403 when caller is not a member
  - not_owner: 403 when member tries to view bookings that are not their own
  - invalid_input: 400 when memberId query parameter is invalid
- Check order: not_signed_in -> role -> not_owner -> invalid_input
- Owner field: `member_id`
- Error: 401: caller is not signed in
- Error: 403: caller is not a member
- Error: 403: member tries to view bookings that are not their own
- Error: 400: memberId query parameter is invalid

### POST /api/bookings/{id}/cancel

When a member chooses to cancel their booking before the cancellation deadline, the system transitions the Booking status from Confirmed to Cancelled and records cancelled_at. Refuses if caller is not signed in (401), caller is a Trainer (403), the booking does not exist (404), the booking does not belong to the member (403), the member account is not active (409), the booking status is not Confirmed (409), or remaining time before gym class start time is less than class cancellation deadline hours (409). Sends an in-app notification confirming booking cancellation.

- Access: member
- Success: 200
- Built by: S-9
- Request: `{}`
- Response: `{"id": "integer", "gymClassId": "integer", "memberId": "integer", "status": "Cancelled", "bookedAt": "datetime", "cancelledAt": "datetime"}`
- Response fields: `id` integer (required), `gymClassId` integer (required), `memberId` integer (required), `status` string (required), `bookedAt` datetime (required), `cancelledAt` datetime (required)
- Error rules (in check order):
  - not_signed_in: 401 when caller is not signed in
  - role: 403 when caller is not a member
  - not_found: 404 when booking does not exist
  - not_owner: 403 when member tries to cancel a booking that is not their own
  - state: 409 when member account is not active
  - state: 409 when booking status is not Confirmed
  - state: 409 when remaining time before class start time is less than cancellation deadline hours
- Check order: not_signed_in -> role -> not_found -> not_owner -> state
- Owner field: `member_id`
- State change: `bookings` Confirmed -> Cancelled
- Sends: in_app `class_booking_cancelled` to member (on success, read at GET /api/in_app_notifications)
- Error: 401: caller is not signed in
- Error: 403: caller is not a member
- Error: 404: booking does not exist
- Error: 403: member tries to cancel a booking that is not their own
- Error: 409: member account is not active
- Error: 409: booking status is not Confirmed
- Error: 409: remaining time before class start time is less than cancellation deadline hours

### GET /api/gym_classes/{id}/attendees

When a trainer requests the attendance roster for a scheduled gym class, the system compiles and displays a complete list of confirmed attendees and remaining capacity on the Class Attendee List Screen. Refuses if caller is not signed in (401), caller is a Member (403), the gym class does not exist (404), or trainer is not assigned to this gym class (403).

- Access: trainer
- Success: 200
- Built by: S-10
- Request: `{}`
- Response: `{"gymClassId": "integer", "remainingCapacity": "integer", "attendees": [{"bookingId": "integer", "memberId": "integer", "memberName": "string", "bookedAt": "datetime"}]}`
- Response fields: `gymClassId` integer (required), `remainingCapacity` integer (required), `attendees[].bookingId` integer (required), `attendees[].memberId` integer (required), `attendees[].memberName` string (required), `attendees[].bookedAt` datetime (required)
- Error rules (in check order):
  - not_signed_in: 401 when caller is not signed in
  - role: 403 when caller is not a trainer
  - not_found: 404 when gym class does not exist
  - not_owner: 403 when trainer is not assigned as the trainer for this gym class
- Check order: not_signed_in -> role -> not_found -> not_owner
- Owner field: `trainer_id`
- Error: 401: caller is not signed in
- Error: 403: caller is not a trainer
- Error: 404: gym class does not exist
- Error: 403: trainer is not assigned as the trainer for this gym class

### POST /api/accounts/register

Registers a new account with email and password. The system maintains an account with email address, password hash, role, active status, and creation date and time. The first account registered receives the trainer role and every subsequent registration receives the member role. If registration specifies an email that is not unique across the system, then the system shall refuse with 409.

- Access: public
- Success: 201
- Built by: S-1
- Request: `{"email": "string", "password": "string"}`
- Response: `{"id": "integer", "email": "string", "role": "member|trainer", "status": "Active", "createdAt": "datetime"}`
- Request fields: `email` string (required), `password` string (required)
- Response fields: `id` integer (required), `email` string (required), `role` string (required), `status` string (required), `createdAt` datetime (required)
- Error rules (in check order):
  - state: 409 when account.email == request.email
  - invalid_input: 400 when request.email is empty or request.password is empty
- Check order: state -> invalid_input
- Owner field: `id`
- State change: `accounts` Active -> Active
- Error: 409: account.email == request.email
- Error: 400: request.email is empty or request.password is empty

### POST /api/accounts/trainer

While provisioning trainer accounts, gym management pre-provisions or invites trainer accounts. Refuses if caller is not signed in or not a trainer, or if email address is not unique across the system.

- Access: trainer
- Success: 201
- Built by: S-1
- Request: `{"email": "string", "password": "string"}`
- Response: `{"id": "integer", "email": "string", "role": "trainer", "status": "Active", "createdAt": "datetime"}`
- Request fields: `email` string (required), `password` string (required)
- Response fields: `id` integer (required), `email` string (required), `role` string (required), `status` string (required), `createdAt` datetime (required)
- Error rules (in check order):
  - not_signed_in: 401 when caller is not authenticated
  - role: 403 when caller.role != trainer
  - state: 409 when account.email == request.email
  - invalid_input: 400 when request.email is empty or request.password is empty
- Check order: not_signed_in -> role -> state -> invalid_input
- Owner field: `id`
- State change: `accounts` Active -> Active
- Sends: email `trainer_invitation_notification` to email (on success)
- Error: 401: caller is not authenticated
- Error: 403: caller.role != trainer
- Error: 409: account.email == request.email
- Error: 400: request.email is empty or request.password is empty

### PATCH /api/accounts/{id}

When an account owner updates account credentials such as email address, the system shall update the account. If an account update specifies an email address that is not unique across the system, then the system shall refuse with 409. If a Member or Trainer tries to update an account and the record is not their own, then the system shall refuse with 403.

- Access: signed-in
- Success: 200
- Built by: S-1
- Request: `{"email": "string|null"}`
- Response: `{"id": "integer", "email": "string", "role": "member|trainer", "status": "Active|Deactivated", "createdAt": "datetime"}`
- Request fields: `email` string|null (optional)
- Response fields: `id` integer (required), `email` string (required), `role` string (required), `status` string (required), `createdAt` datetime (required)
- Error rules (in check order):
  - not_signed_in: 401 when caller is not authenticated
  - not_found: 404 when account.id != path.id
  - not_owner: 403 when account.id != caller.id
  - state: 409 when account.email == request.email
  - invalid_input: 400 when request.email is empty string
- Check order: not_signed_in -> not_found -> not_owner -> state -> invalid_input
- Owner field: `id`
- State change: `accounts` Active -> Active
- Error: 401: caller is not authenticated
- Error: 404: account.id != path.id
- Error: 403: account.id != caller.id
- Error: 409: account.email == request.email
- Error: 400: request.email is empty string

### POST /api/accounts/password-reset

When an account owner requests to reset a forgotten password, the system shall send an automated password reset link to the registered email address.

- Access: public
- Success: 200
- Built by: S-1
- Request: `{"email": "string"}`
- Response: `{"message": "string"}`
- Request fields: `email` string (required)
- Response fields: `message` string (required)
- Error rules (in check order):
  - not_found: 404 when account not found for given email
  - invalid_input: 400 when request.email is empty
- Check order: not_found -> invalid_input
- Owner field: `id`
- State change: `accounts` Active -> Active
- Sends: email `password_reset_link` to email (on success)
- Error: 404: account not found for given email
- Error: 400: request.email is empty

### POST /api/accounts/{id}/change-password

When an account owner submits a new password on the Change Password Screen, the system shall update the password. The system shall allow a Member and a Trainer to change password. If a Member or Trainer tries to change password and the record is not their own, refuse with 403. When the password is changed successfully, the system shall send an email notification to the account owner.

- Access: signed-in
- Success: 200
- Built by: S-1
- Request: `{"currentPassword": "string", "newPassword": "string"}`
- Response: `{"id": "integer", "message": "string"}`
- Request fields: `currentPassword` string (required), `newPassword` string (required)
- Response fields: `id` integer (required), `message` string (required)
- Error rules (in check order):
  - not_signed_in: 401 when caller is not authenticated
  - not_found: 404 when account.id != path.id
  - not_owner: 403 when account.id != caller.id
  - invalid_input: 400 when currentPassword does not match or newPassword is invalid
- Check order: not_signed_in -> not_found -> not_owner -> invalid_input
- Owner field: `id`
- State change: `accounts` Active -> Active
- Sends: email `password_changed_notification` to email (on success)
- Error: 401: caller is not authenticated
- Error: 404: account.id != path.id
- Error: 403: account.id != caller.id
- Error: 400: currentPassword does not match or newPassword is invalid

### POST /api/user_profiles

Creates a user profile associated with an account containing full name and optional phone number. Refuses if not signed in or profile already exists.

- Access: signed-in
- Success: 201
- Built by: S-2
- Request: `{"fullName": "string", "phoneNumber": "string|null"}`
- Response: `{"id": "integer", "accountId": "integer", "fullName": "string", "phoneNumber": "string|null"}`
- Request fields: `fullName` string (required), `phoneNumber` string|null (optional)
- Response fields: `id` integer (required), `accountId` integer (required), `fullName` string (required), `phoneNumber` string|null (optional)
- Error rules (in check order):
  - not_signed_in: 401 when caller is not authenticated
  - state: 409 when user_profile.account_id == caller.id
  - invalid_input: 400 when request.fullName is empty
- Check order: not_signed_in -> state -> invalid_input
- Owner field: `account_id`
- State change: `accounts` Active -> Active
- Error: 401: caller is not authenticated
- Error: 409: user_profile.account_id == caller.id
- Error: 400: request.fullName is empty

### GET /api/user_profiles/{id}

When an account owner opens the Profile Screen, the system shall display current profile details including full name, email, phone number, and account role. Members and Trainers may only view their own profile details; if a Member or Trainer tries to view profile and the record is not their own, then the system shall refuse with 403.

- Access: signed-in
- Success: 200
- Built by: S-2
- Request: `{}`
- Response: `{"id": "integer", "accountId": "integer", "fullName": "string", "email": "string", "phoneNumber": "string|null", "role": "member|trainer"}`
- Response fields: `id` integer (required), `accountId` integer (required), `fullName` string (required), `email` string (required), `phoneNumber` string|null (optional), `role` string (required)
- Error rules (in check order):
  - not_signed_in: 401 when caller is not authenticated
  - not_found: 404 when user_profile.id != path.id
  - not_owner: 403 when user_profile.account_id != caller.id
- Check order: not_signed_in -> not_found -> not_owner
- Owner field: `account_id`
- Error: 401: caller is not authenticated
- Error: 404: user_profile.id != path.id
- Error: 403: user_profile.account_id != caller.id

### PATCH /api/user_profiles/{id}

When an account owner submits updated personal information on the Edit Profile Screen, the system shall update the full name and phone number. Members and Trainers may only edit their own profile details; if a Member or Trainer tries to edit profile and the record is not their own, then the system shall refuse with 403.

- Access: signed-in
- Success: 200
- Built by: S-2
- Request: `{"fullName": "string|null", "phoneNumber": "string|null"}`
- Response: `{"id": "integer", "accountId": "integer", "fullName": "string", "email": "string", "phoneNumber": "string|null", "role": "member|trainer"}`
- Request fields: `fullName` string|null (optional), `phoneNumber` string|null (optional)
- Response fields: `id` integer (required), `accountId` integer (required), `fullName` string (required), `email` string (required), `phoneNumber` string|null (optional), `role` string (required)
- Error rules (in check order):
  - not_signed_in: 401 when caller is not authenticated
  - not_found: 404 when user_profile.id != path.id
  - not_owner: 403 when user_profile.account_id != caller.id
  - invalid_input: 400 when request.fullName is empty string
- Check order: not_signed_in -> not_found -> not_owner -> invalid_input
- Owner field: `account_id`
- State change: `accounts` Active -> Active
- Error: 401: caller is not authenticated
- Error: 404: user_profile.id != path.id
- Error: 403: user_profile.account_id != caller.id
- Error: 400: request.fullName is empty string

### POST /api/sessions

When a user submits a valid email address and password on the Sign In Screen, the system shall establish an active session with an account reference, session token, creation date and time, and expiration date and time. Allows a Member and a Trainer to sign in. If an account is deactivated, then the system shall refuse to establish an active session until reactivated with 409.

- Access: public
- Success: 200
- Built by: S-1
- Request: `{"email": "string", "password": "string"}`
- Response: `{"id": "integer", "accountId": "integer", "token": "string", "role": "member|trainer", "createdAt": "datetime", "expiresAt": "datetime"}`
- Request fields: `email` string (required), `password` string (required)
- Response fields: `id` integer (required), `accountId` integer (required), `token` string (required), `role` string (required), `createdAt` datetime (required), `expiresAt` datetime (required)
- Error rules (in check order):
  - not_signed_in: 401 when credentials do not match any account
  - state: 409 when account.status == Deactivated
  - invalid_input: 400 when request.email is empty or request.password is empty
- Check order: not_signed_in -> state -> invalid_input
- Owner field: `id`
- State change: `accounts` Active -> Active
- Error: 401: credentials do not match any account
- Error: 409: account.status == Deactivated
- Error: 400: request.email is empty or request.password is empty

### DELETE /api/sessions/{id}

When an account owner requests to sign out, the system shall invalidate the active session. Allows a Member and a Trainer to sign out. If a Member or Trainer tries to sign out and the record is not their own, then the system shall refuse with 403.

- Access: signed-in
- Success: 204
- Built by: S-1
- Request: `{}`
- Response: `{}`
- Error rules (in check order):
  - not_signed_in: 401 when caller is not authenticated
  - not_found: 404 when session.id != path.id
  - not_owner: 403 when session.account_id != caller.id
- Check order: not_signed_in -> not_found -> not_owner
- Owner field: `account_id`
- State change: `accounts` Active -> Active
- Error: 401: caller is not authenticated
- Error: 404: session.id != path.id
- Error: 403: session.account_id != caller.id

### POST /api/accounts/{id}/deactivate

When the account owner decides to deactivate or close their account, the system shall move the Account from Active to Deactivated. If the Account is not Active, then the system shall refuse with 409. If a Member or Trainer tries to deactivate an account that is not their own, refuse with 403. When an account is deactivated, the system shall send an email notification to the account owner. When an assigned trainer's account is deactivated, the system shall automatically cancel all upcoming classes assigned to the trainer.

- Access: signed-in
- Success: 200
- Built by: S-4
- Request: `{}`
- Response: `{"id": "integer", "status": "Deactivated", "message": "string"}`
- Response fields: `id` integer (required), `status` string (required), `message` string (required)
- Error rules (in check order):
  - not_signed_in: 401 when caller is not authenticated
  - not_found: 404 when account.id != path.id
  - not_owner: 403 when account.id != caller.id
  - state: 409 when account.status != Active
- Check order: not_signed_in -> not_found -> not_owner -> state
- Owner field: `id`
- State change: `accounts` Active -> Deactivated
- Sends: email `account_deactivated_notification` to email (on success)
- Error: 401: caller is not authenticated
- Error: 404: account.id != path.id
- Error: 403: account.id != caller.id
- Error: 409: account.status != Active

### POST /api/accounts/reactivate

When the account owner signs back in and chooses to reactivate the account, the system shall authenticate credentials and move the Account from Deactivated to Active. If the Account is not Deactivated, then the system shall refuse with 409.

- Access: public
- Success: 200
- Built by: S-4
- Request: `{"email": "string", "password": "string"}`
- Response: `{"id": "integer", "status": "Active", "message": "string"}`
- Request fields: `email` string (required), `password` string (required)
- Response fields: `id` integer (required), `status` string (required), `message` string (required)
- Error rules (in check order):
  - not_signed_in: 401 when credentials do not match
  - not_found: 404 when account not found for given email
  - state: 409 when account.status != Deactivated
  - invalid_input: 400 when request.email is empty or request.password is empty
- Check order: not_signed_in -> not_found -> state -> invalid_input
- Owner field: `id`
- State change: `accounts` Deactivated -> Active
- Error: 401: credentials do not match
- Error: 404: account not found for given email
- Error: 409: account.status != Deactivated
- Error: 400: request.email is empty or request.password is empty

## Jobs

| Job | Trigger | Purpose | Owner |
|---|---|---|---|
| send_upcoming_class_reminders | every 15 minutes | When the scheduled reminder time before a class session is reached, the system shall send an upcoming class reminder push notification to the trainer. | S-8 |
| clean_expired_sessions | every 15 minutes | When a session token reaches its expiration date and time, the system shall expire and invalidate the session token by removing expired records from sessions. | S-3 |

## Screens

| Screen | Purpose | Stories |
|---|---|---|
| Create Class Screen | Screen where a trainer enters gym class details including name, description, start time, duration, capacity, and cancellation deadline to create a class. | S-6 |
| Class Schedule Screen | Screen where users browse upcoming scheduled gym classes filtered by date and time. | S-6 |
| Class Details Screen | Screen where users view the gym class name, description, trainer name, start time, duration, attendee capacity, and cancellation deadline, and where trainers can initiate cancellation or completion. | S-6, S-7 |
| Edit Class Screen | Screen where a trainer updates class details for their own scheduled gym classes. | S-6 |
| Class Booking Screen | Displays class details and available spots, allowing a member to confirm a booking for an open spot in a scheduled gym class. | S-9 |
| My Bookings Screen | Displays upcoming and past class bookings with their current status and provides the option to cancel an upcoming spot before the cancellation deadline. | S-9 |
| Class Attendee List Screen | Shows the assigned trainer the list of members confirmed to attend the specific scheduled gym class along with remaining capacity. | S-10 |
| SignInScreen | When a user submits a valid email address and password on the Sign In Screen, the system shall establish an active session. | S-3 |
| ChangePasswordScreen | When an account owner submits a new password on the Change Password Screen, the system shall update the password. | S-1, S-5 |
| ProfileScreen | When an account owner opens the Profile Screen, the system shall display current profile details including full name, email, phone number, and account role, with options to edit details or sign out. | S-2, S-3 |
| EditProfileScreen | When an account owner submits updated personal information on the Edit Profile Screen, the system shall update the full name and phone number. | S-2 |
