# Database design

_Rendered from design r1, signed off by Mymoon Shaik. Do not edit by hand._

## Entity relationships

```mermaid
erDiagram
  gym_classes {
    integer id PK
    string name
    string description
    integer trainer_id FK
    datetime start_time
    integer duration_minutes
    integer capacity
    number cancellation_deadline_hours
    string status
    datetime created_at
  }
  in_app_notifications {
    integer id PK
    integer user_id FK
    string title
    string content
    string status
    datetime created_at
  }
  bookings {
    integer id PK
    integer gym_class_id FK
    integer member_id FK
    string status
    datetime booked_at
    datetime cancelled_at
  }
  accounts {
    integer id PK
    string email UK
    string password_hash
    string role
    boolean is_active
    string status
    datetime created_at
  }
  user_profiles {
    integer id PK
    integer account_id FK,UK
    string full_name
    string phone_number
  }
  sessions {
    integer id PK
    integer account_id FK
    string token UK
    datetime expires_at
    datetime created_at
  }
  user_profiles ||--o{ gym_classes : "trainer_id"
  accounts ||--o{ in_app_notifications : "user_id"
  gym_classes ||--o{ bookings : "gym_class_id"
  accounts ||--o{ bookings : "member_id"
  accounts ||--o{ user_profiles : "account_id"
  accounts ||--o{ sessions : "account_id"
```

## gym_classes

Stores scheduled workout sessions led by trainers with start time, duration, capacity, and cancellation deadline rules.

States of `status`: Scheduled, Cancelled, Completed

Allowed transitions:

- Scheduled -> Cancelled
- Scheduled -> Completed

| Column | Type | Constraints | References |
|---|---|---|---|
| id | integer | primary key, unique, not null | — |
| name | string | not null | — |
| description | string | — | — |
| trainer_id | integer | not null | user_profiles.id |
| start_time | datetime | not null | — |
| duration_minutes | integer | not null | — |
| capacity | integer | not null | — |
| cancellation_deadline_hours | number | not null | — |
| status | string | not null | — |
| created_at | datetime | not null | — |

## in_app_notifications

Stores in-app notifications delivered to users, including class cancellation notifications for trainers.

States of `status`: unread, read

Allowed transitions:

- unread -> read

| Column | Type | Constraints | References |
|---|---|---|---|
| id | integer | primary key, unique, not null | — |
| user_id | integer | not null | accounts.id |
| title | string | not null | — |
| content | string | not null | — |
| status | string | not null | — |
| created_at | datetime | not null | — |

## bookings

Stores reservations made by gym members to secure spots in scheduled gym classes.

States of `status`: Confirmed, Cancelled

Allowed transitions:

- Confirmed -> Cancelled

| Column | Type | Constraints | References |
|---|---|---|---|
| id | integer | primary key, not null | — |
| gym_class_id | integer | not null | gym_classes.id |
| member_id | integer | not null | accounts.id |
| status | string | not null | — |
| booked_at | datetime | not null | — |
| cancelled_at | datetime | — | — |

## accounts

Stores authentication credentials, role, active flag, lifecycle state, and creation timestamp for members and trainers.

States of `status`: Active, Deactivated

Allowed transitions:

- Active -> Deactivated
- Deactivated -> Active

| Column | Type | Constraints | References |
|---|---|---|---|
| id | integer | primary key, unique, not null | — |
| email | string | unique, not null | — |
| password_hash | string | not null | — |
| role | string | not null | — |
| is_active | boolean | not null | — |
| status | string | not null | — |
| created_at | datetime | not null | — |

## user_profiles

Stores personal and contact information associated with a member or trainer account.

| Column | Type | Constraints | References |
|---|---|---|---|
| id | integer | primary key, unique, not null | — |
| account_id | integer | unique, not null | accounts.id |
| full_name | string | not null | — |
| phone_number | string | — | — |

## sessions

Stores active authentication tokens and validity periods for logged-in users.

| Column | Type | Constraints | References |
|---|---|---|---|
| id | integer | primary key, unique, not null | — |
| account_id | integer | not null | accounts.id |
| token | string | unique, not null | — |
| expires_at | datetime | not null | — |
| created_at | datetime | not null | — |
