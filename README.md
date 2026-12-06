# SkillHub – Online Learning Platform

SkillHub is a Django-based online learning platform where users can discover courses, enroll in learning programs, participate in discussions, and share reviews.

The project was developed as part of the SoftUni Django Advanced course project.

## Features

### User Accounts
- Custom Django User model.
- User registration, login, and logout.
- User profiles with profile pictures and biographies.
- Profile editing and validation.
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
- Course listing and creation API endpoint.
- Django REST Framework serializers.
- Model-based API permissions.
- Read-only access for anonymous users.

### Additional Features
- Asynchronous course statistics endpoint using Django async views and asyncio.
- Custom Django template filter for currency formatting.
- Reusable partial templates for messages.
- Custom error pages (400, 403, 404, 500).
- Responsive Bootstrap interface.
- Automated tests.

## Technologies Used

- Python
- Django
- Django REST Framework
- SQLite (local development)
- PostgreSQL (production)
- HTML5
- CSS3
- Bootstrap 5
- asyncio
- Gunicorn
- Uvicorn
- WhiteNoise
- Git and GitHub
- Render

## Project Structure

```text
skillhub/
├── accounts/
│   └── management/
├── courses/
│   └── templatetags/
├── lessons/
├── discussions/
├── reviews/
├── config/
├── templates/
│   ├── accounts/
│   ├── courses/
│   ├── discussions/
│   ├── errors/
│   ├── lessons/
│   ├── partials/
│   ├── registration/
│   └── reviews/
├── build.sh
├── render.yaml
├── requirements.txt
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

macOS and Linux:

```bash
source .venv/bin/activate
```

Windows:

```bash
.venv\Scripts\activate
```

### 4. Install dependencies

```bash
python -m pip install -r requirements.txt
```

### 5. Configure environment variables

Create your local environment file from the provided example.

macOS and Linux:

```bash
cp .env.example .env
```

Windows:

```bash
copy .env.example .env
```

Open `.env` and configure the required values:

```dotenv
SECRET_KEY=your-generated-secret-key
DEBUG=True
ALLOWED_HOSTS=localhost,127.0.0.1
CSRF_TRUSTED_ORIGINS=
DATABASE_URL=
```

Environment variables:

- `SECRET_KEY` – Django secret key. Generate a unique key for your environment.
- `DEBUG` – Enables or disables Django debug mode.
- `ALLOWED_HOSTS` – Comma-separated list of allowed hostnames.
- `CSRF_TRUSTED_ORIGINS` – Optional trusted origins for HTTPS requests.
- `DATABASE_URL` – Optional database connection URL. When empty, the application uses SQLite locally.

Never commit your real `.env` file or expose secret credentials.

### 6. Apply database migrations

```bash
python manage.py migrate
```

### 7. Create an administrator account

```bash
python manage.py createsuperuser
```

### 8. Start the development server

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

The project currently contains 28 automated tests covering user accounts, courses, enrollments, views, and asynchronous statistics.

## Django Admin

Access the administration panel:

http://127.0.0.1:8000/admin/

Use the superuser credentials created during setup.

## User Groups and Permissions

The project uses two main Django groups:

- **Instructors** – permissions for managing courses and lessons.
- **Students** – permissions for accessing learning content and participating in discussions and reviews.

Groups and their permissions can be configured through Django Admin.

## Deployment

The application is deployed on Render using PostgreSQL.

**Live application:**

https://skillhub-hdz3.onrender.com

**GitHub repository:**

https://github.com/DenisRosenov/skillhub

Deployment configuration is provided through:

- `render.yaml`
- `build.sh`
- Environment variables configured in Render.

Production uses PostgreSQL through `DATABASE_URL`, while local development defaults to SQLite.

The deployment uses Gunicorn with Uvicorn workers and WhiteNoise for static file serving.

Note: Render's free service has resource and storage limitations. Uploaded media files require persistent or external storage for long-term production use.

## Error Handling

Custom error templates are provided for:

- HTTP 400 – Bad Request
- HTTP 403 – Permission Denied
- HTTP 404 – Page Not Found
- HTTP 500 – Internal Server Error

## Future Improvements

- Celery-based background task processing.
- Additional REST API endpoints.
- External persistent media storage.
- Expanded automated test coverage.
- Additional learning and community features.

## Author

**Denis Rosenov**

GitHub: https://github.com/DenisRosenov

## License

This project was developed for educational purposes.