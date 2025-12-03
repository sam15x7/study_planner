# Smart Study Planner - High-Level Design

## Architecture Overview

The Smart Study Planner will be a full-stack web application with a Python FastAPI backend and a React TypeScript frontend. The architecture follows a clean, modular design with proper separation of concerns.

## Repository Structure

```
smart-study-planner/
├── backend/
│   ├── app/
│   │   ├── main.py
│   │   ├── core/
│   │   │   ├── config.py
│   │   │   ├── security.py
│   │   │   └── settings.py
│   │   ├── models/
│   │   │   ├── user.py
│   │   │   ├── subject.py
│   │   │   ├── topic.py
│   │   │   ├── exam.py
│   │   │   ├── availability.py
│   │   │   ├── study_session.py
│   │   │   └── __init__.py
│   │   ├── schemas/
│   │   │   ├── user.py
│   │   │   ├── subject.py
│   │   │   ├── topic.py
│   │   │   ├── exam.py
│   │   │   ├── availability.py
│   │   │   ├── study_session.py
│   │   │   └── auth.py
│   │   ├── routers/
│   │   │   ├── auth.py
│   │   │   ├── users.py
│   │   │   ├── subjects.py
│   │   │   ├── topics.py
│   │   │   ├── exams.py
│   │   │   ├── availability.py
│   │   │   ├── schedule.py
│   │   │   └── analytics.py
│   │   ├── services/
│   │   │   ├── auth_service.py
│   │   │   ├── schedule_service.py
│   │   │   └── analytics_service.py
│   │   ├── db/
│   │   │   ├── database.py
│   │   │   └── session.py
│   │   └── tests/
│   ├── requirements.txt
│   └── alembic/
├── frontend/
│   ├── src/
│   │   ├── App.tsx
│   │   ├── main.tsx
│   │   ├── components/
│   │   │   ├── Auth/
│   │   │   ├── Dashboard/
│   │   │   ├── Subjects/
│   │   │   ├── Schedule/
│   │   │   ├── Analytics/
│   │   │   └── Common/
│   │   ├── pages/
│   │   │   ├── LoginPage.tsx
│   │   │   ├── RegisterPage.tsx
│   │   │   ├── DashboardPage.tsx
│   │   │   ├── SubjectsPage.tsx
│   │   │   ├── SchedulePage.tsx
│   │   │   ├── AnalyticsPage.tsx
│   │   │   └── NotFoundPage.tsx
│   │   ├── features/
│   │   │   ├── auth/
│   │   │   ├── subjects/
│   │   │   ├── schedule/
│   │   │   └── analytics/
│   │   ├── hooks/
│   │   ├── api/
│   │   ├── styles/
│   │   └── utils/
│   ├── package.json
│   ├── vite.config.ts
│   └── tsconfig.json
├── README.md
├── LICENSE
└── .gitignore
```

## Database Entities

### 1. User Entity
- `id` (UUID/Integer): Primary key
- `email` (String): Unique email address
- `username` (String): Unique username
- `hashed_password` (String): Securely hashed password
- `full_name` (String): User's full name
- `created_at` (DateTime): Account creation timestamp
- `updated_at` (DateTime): Last update timestamp
- `is_active` (Boolean): Account status

### 2. Subject Entity
- `id` (UUID/Integer): Primary key
- `user_id` (UUID/Integer): Foreign key to User
- `name` (String): Subject name (e.g., "Physics")
- `target_hours` (Float): Target hours to study this subject
- `color` (String): Color code for UI representation
- `created_at` (DateTime): Creation timestamp
- `updated_at` (DateTime): Last update timestamp

### 3. Topic Entity
- `id` (UUID/Integer): Primary key
- `subject_id` (UUID/Integer): Foreign key to Subject
- `name` (String): Topic name (e.g., "Newton's Laws")
- `estimated_hours` (Float): Estimated time to master this topic
- `difficulty_level` (Integer): Difficulty level (1-5)
- `created_at` (DateTime): Creation timestamp
- `updated_at` (DateTime): Last update timestamp

### 4. Exam Entity
- `id` (UUID/Integer): Primary key
- `user_id` (UUID/Integer): Foreign key to User
- `name` (String): Exam name (e.g., "Midterm Exam")
- `exam_date` (Date): Date of the exam
- `notes` (Text): Additional notes about the exam
- `created_at` (DateTime): Creation timestamp
- `updated_at` (DateTime): Last update timestamp

### 5. Subject-Exam Relationship Entity
- `id` (UUID/Integer): Primary key
- `exam_id` (UUID/Integer): Foreign key to Exam
- `subject_id` (UUID/Integer): Foreign key to Subject
- `priority_weight` (Float): Priority weight (0.0-1.0) for scheduling

### 6. Availability Entity
- `id` (UUID/Integer): Primary key
- `user_id` (UUID/Integer): Foreign key to User
- `day_of_week` (Integer): Day of week (0=Monday, 6=Sunday)
- `start_time` (Time): Start time of available slot
- `end_time` (Time): End time of available slot
- `created_at` (DateTime): Creation timestamp
- `updated_at` (DateTime): Last update timestamp

### 7. Study Session Entity
- `id` (UUID/Integer): Primary key
- `user_id` (UUID/Integer): Foreign key to User
- `topic_id` (UUID/Integer): Foreign key to Topic
- `scheduled_date` (Date): Date the session is scheduled
- `scheduled_start_time` (Time): Scheduled start time
- `scheduled_duration` (Integer): Scheduled duration in minutes
- `status` (String): Status ("scheduled", "completed", "skipped", "in_progress")
- `actual_start_time` (Time): Actual start time (nullable)
- `actual_end_time` (Time): Actual end time (nullable)
- `actual_duration` (Integer): Actual duration in minutes (nullable)
- `notes` (Text): Additional notes about the session
- `created_at` (DateTime): Creation timestamp
- `updated_at` (DateTime): Last update timestamp

## API Route Design

### Authentication Routes (`/auth`)
- `POST /auth/register` - Register a new user
- `POST /auth/login` - Login and get JWT tokens
- `POST /auth/refresh` - Refresh access token
- `POST /auth/logout` - Logout (optional - for refresh token invalidation)

### User Routes (`/users`)
- `GET /users/me` - Get current user profile
- `PUT /users/me` - Update current user profile

### Subjects Routes (`/subjects`)
- `GET /subjects` - Get all subjects for current user
- `POST /subjects` - Create a new subject
- `GET /subjects/{subject_id}` - Get a specific subject
- `PUT /subjects/{subject_id}` - Update a specific subject
- `DELETE /subjects/{subject_id}` - Delete a specific subject

### Topics Routes (`/topics`)
- `GET /topics?subject_id={subject_id}` - Get all topics for a subject
- `POST /topics` - Create a new topic
- `GET /topics/{topic_id}` - Get a specific topic
- `PUT /topics/{topic_id}` - Update a specific topic
- `DELETE /topics/{topic_id}` - Delete a specific topic

### Exams Routes (`/exams`)
- `GET /exams` - Get all exams for current user
- `POST /exams` - Create a new exam
- `GET /exams/{exam_id}` - Get a specific exam
- `PUT /exams/{exam_id}` - Update a specific exam
- `DELETE /exams/{exam_id}` - Delete a specific exam

### Exam-Subject Relations Routes (`/exams/{exam_id}/subjects`)
- `POST /exams/{exam_id}/subjects` - Add subject to exam with priority
- `PUT /exams/{exam_id}/subjects/{subject_id}` - Update subject priority for exam
- `DELETE /exams/{exam_id}/subjects/{subject_id}` - Remove subject from exam

### Availability Routes (`/availability`)
- `GET /availability` - Get all availability slots for current user
- `POST /availability` - Create a new availability slot
- `PUT /availability/{slot_id}` - Update a specific availability slot
- `DELETE /availability/{slot_id}` - Delete a specific availability slot

### Schedule Routes (`/schedule`)
- `GET /schedule` - Get study schedule for a date range
- `POST /schedule/generate` - Generate new study schedule
- `PUT /schedule/{session_id}/status` - Update study session status

### Analytics Routes (`/analytics`)
- `GET /analytics/progress` - Get progress analytics
- `GET /analytics/completion` - Get completion analytics
- `GET /analytics/hours` - Get hours studied analytics

## Frontend Pages & Components

### Pages
1. **Login Page** - User authentication
2. **Register Page** - User registration
3. **Dashboard Page** - Overview with upcoming sessions
4. **Subjects Page** - Manage subjects and topics
5. **Schedule Page** - View and interact with study schedule
6. **Analytics Page** - View study progress and analytics

### Key Components
1. **Auth Components** - Forms and utilities for authentication
2. **Dashboard Components** - Cards for upcoming sessions, progress
3. **Subject Management Components** - Forms and lists for subjects/topics
4. **Schedule Components** - Calendar views, session cards
5. **Analytics Components** - Charts and data visualization
6. **Common Components** - Navigation, modals, loading indicators, etc.

## Technology Stack

### Backend
- **Language**: Python 3.11+
- **Framework**: FastAPI
- **Database**: SQLite with SQLAlchemy
- **Authentication**: JWT (access & refresh tokens)
- **Validation**: Pydantic
- **Testing**: pytest + httpx

### Frontend
- **Framework**: React 18
- **Language**: TypeScript
- **Build Tool**: Vite
- **Styling**: Tailwind CSS
- **State Management**: React Query + React Context
- **Routing**: React Router v6
- **Charts**: Recharts or Chart.js

### Development
- **Version Control**: Git
- **Environment**: Virtual environments (backend) + npm/pnpm (frontend)
- **Code Quality**: Black, isort (Python); ESLint, Prettier (JavaScript/TypeScript)

## Core Algorithm Requirements

The smart study plan generation algorithm should:
1. Consider exam dates and prioritize closer exams
2. Distribute study time based on subject priorities and weights
3. Respect user availability constraints
4. Account for topic difficulty levels
5. Avoid overloading single days
6. Spread difficult topics over earlier dates
7. Balance between different subjects
8. Generate realistic daily study sessions