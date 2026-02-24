# Dynamic Portfolio Website (Django)

Production-ready dynamic portfolio website where all content is managed from Django Admin.

## Features

- Admin-managed Home profile (photo, name, bio, social links, resume)
- Dynamic About section with Education entries
- Dynamic Skills with categories and progress levels
- Dynamic Projects (tech stack, links, image, completion date)
- Dynamic Internships/Experience with certificate upload
- Dynamic Certificates with file upload
- Contact form storing messages in database
- SMTP-based acknowledgement email for contact submissions
- Responsive modern UI using Bootstrap 5
- Media and static file configuration included
- Docker support included

## Project Structure

- `portfolio/` app for models, admin, forms, views, urls
- `templates/portfolio/` for inherited templates
- `static/portfolio/css/` for styling
- `media/` for uploaded files

## Setup (Local)

1. Create and activate venv
2. Install dependencies:
   - `pip install -r requirements.txt`
3. Copy env file:
   - `copy .env.example .env` (Windows)
4. Update `.env` values:
   - `DJANGO_SECRET_KEY`
   - `ALLOWED_HOSTS`
   - `EMAIL_HOST_USER`
   - `EMAIL_HOST_PASSWORD`

5. Migrate and create admin user:
   - `python manage.py makemigrations`
   - `python manage.py migrate`
   - `python manage.py createsuperuser`

6. Run server:
   - `python manage.py runserver`

7. Open:
   - Site: `http://127.0.0.1:8000/`
   - Admin: `http://127.0.0.1:8000/admin/`

## SMTP (Gmail App Password)

Use Gmail SMTP in `.env`:

- `EMAIL_HOST=smtp.gmail.com`
- `EMAIL_PORT=587`
- `EMAIL_USE_TLS=True`
- `EMAIL_HOST_USER=your_email@gmail.com`
- `EMAIL_HOST_PASSWORD=your_gmail_app_password`
- `DEFAULT_FROM_EMAIL=your_email@gmail.com`

You shared an app password in chat; for safety, place it only in local `.env` and never commit it.

## Admin Content Entry Order

1. Add one `SiteProfile`
2. Add `SkillCategory` and related `Skill` rows
3. Add `Education`, `Projects`, `Internships`, `Certificates`
4. Contact messages appear automatically when visitors submit the form

## Deployment (Docker)

1. Ensure `.env` exists
2. Build and run:
   - `docker compose up --build`
3. Run migrations in container:
   - `docker compose run --rm web python manage.py migrate`
4. Create superuser:
   - `docker compose run --rm web python manage.py createsuperuser`

## Optional Production Notes

- Set `DEBUG=False`
- Set `ALLOWED_HOSTS` to your domain
- Use PostgreSQL in production if needed
- Serve media/static via Nginx or cloud object storage
