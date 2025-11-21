# Django Quiz App

Simple Django Quiz Application — final project.

**Description**
- A small quiz system where each `Quiz` contains multiple `Question` items, and each `Question` has multiple `Answer` choices. Users take one question at a time and receive a score at the end.

**Features**
- View all quizzes (`/`)
- Start a quiz and answer questions one-by-one
- Score calculation with percentage and short feedback (Excellent / Good / Needs improvement)
- Simple, clean UI with CSS

**Project Structure (important files)**
- `quiz/` — Django app
  - `models.py` — `Quiz`, `Question`, `Answer`
  - `views.py` — quiz views and session-based state
  - `urls.py` — app URL routes
  - `templates/quiz/` — `base.html`, `quiz_list.html`, `quiz_question.html`, `quiz_result.html`
  - `static/quiz/style.css` — basic CSS
- `quiz_project/` — Django project settings + `urls.py`
- `manage.py` — Django CLI

**How to run (development)**
1. Create and activate a virtual environment (recommended).

PowerShell commands:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

2. Install Django (use a version compatible with the project; e.g. Django 4.x+):

```powershell
pip install django
```

3. Create migrations and apply them:

```powershell
python manage.py makemigrations
python manage.py migrate
```

4. Create a superuser to add quizzes via the admin:

```powershell
python manage.py createsuperuser
```

5. Run the development server:

```powershell
python manage.py runserver
```

6. Open the app at `http://127.0.0.1:8000/` and the admin at `http://127.0.0.1:8000/admin/` to add quizzes, questions, and answers.



