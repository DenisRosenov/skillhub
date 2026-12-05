
# SkillHub – Online Learning Platform

SkillHub is a Django-based online learning platform where users can discover courses, enroll in learning programs, participate in discussions, and share reviews.

The project was developed as part of the SoftUni Django Advanced course project.

## Features

### User Accounts
- Custom Django User model.
- User registration, login, and logout.
- User profile with profile picture and biography.
- Profile editing.
- Role-based access through Django groups.

### Courses
- Browse published courses.
- View detailed course information.
- Create, update, and delete courses.
- Course categories and tags.
- Course enrollment.
- Instructor ownership permissions.

### Lessons
- Create lessons for courses.
- Edit and delete lessons.
- Organize lessons by order.
- Publish lessons.

### Discussions
- Create course discussions.
- View discussion details.
- Add comments.
- Edit and delete discussions.
- Close discussions to prevent new comments.

### Reviews
- Submit course reviews.
- Rate courses from 1 to 5 stars.
- Prevent duplicate reviews by the same user for the same course.

### REST API
- Course listing API endpoint.
- Django REST Framework serializers.
- Model-based API permissions.
- Read-only access for anonymous users.

### Additional Features
- Asynchronous course statistics endpoint using Django async views and asyncio.
- Custom error pages (400, 403, 404, 500).
- Responsive Bootstrap interface.
- Automated tests.

## Technologies Used

- Python
- Django
- Django REST Framework
- SQLite (development database)
- HTML5
- CSS3
- Bootstrap 5
- Git and GitHub
- asyncio

## Project Structure

```text
skillhub/
│
├── accounts/
├── courses/
├── lessons/
├── discussions/
├── reviews/
├── config/
├── templates/
├── manage.py
├── README.md
└── .gitignore
```

## Installation and Setup

### 1. Clone the repository

```bash
git clone https://github.com/DenisRosenov/skillhub.git
cd skillhub
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

### 3. Activate the virtual environment

On macOS and Linux:

```bash
source .venv/bin/activate
```

On Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Apply database migrations

```bash
python manage.py migrate
```

### 6. Create an administrator account

```bash
python manage.py createsuperuser
```

### 7. Start the development server

```bash
python manage.py runserver
```

Open the application:

http://127.0.0.1:8000/

## API Endpoints

| Endpoint | Description |
|---|---|
| `/courses/api/` | List and create courses |
| `/courses/statistics/` | Asynchronous course statistics |

## Testing

Run all automated tests:

```bash
python manage.py test
```

The project currently contains 28 automated tests covering user accounts, courses, enrollments, and asynchronous statistics.

## Django Admin

Access the Django administration panel:

http://127.0.0.1:8000/admin/

Use the superuser credentials created during setup.

## User Groups

The project uses two main Django groups:

- **Instructors** – permissions for managing courses and lessons.
- **Students** – permissions for accessing learning content and participating in discussions and reviews.

## Error Handling

Custom error templates are provided for:

- HTTP 400 – Bad Request
- HTTP 403 – Permission Denied
- HTTP 404 – Page Not Found
- HTTP 500 – Internal Server Error

## Future Improvements

- PostgreSQL database integration.
- Celery background task processing.
- Cloud deployment.
- Additional API endpoints.
- More automated tests.

## Author

**Denis Rosenov**

GitHub: https://github.com/DenisRosenov

## License

This project was developed for educational purposes.
