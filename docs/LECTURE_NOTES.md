# Building a Simple To‑Do App with Django (Models, Views, Templates, URLs)

## Introduction

- What you'll learn in this lesson:
  - How a Django project is structured (project vs. app)
  - The Model–View–Template (MVT) pattern
  - How URLs connect web addresses to Python view functions
  - How to create a database model and use Django’s ORM
  - How to render HTML templates and handle forms

- Why this is important:
  - These are the foundational concepts for almost every Django app. Once you understand this flow (URL → View → Template/Model), you can build many kinds of web applications.

---

## Code Walkthrough

Below we break the project into small chunks and explain each piece. Each snippet includes inline comments to guide you.

### Project Structure Overview

- `manage.py` — Command-line entry point for Django tasks (runserver, migrate, etc.)
- `config/` — Django project settings and top-level URL routing
  - `settings.py` — Project configuration (installed apps, database, etc.)
  - `urls.py` — Routes requests to app URLs
  - `asgi.py` / `wsgi.py` — Server entry points (you usually don’t edit these much)
- `todoapp/` — Your Django app that implements the To‑Do functionality
  - `models.py` — Database models (data structure)
  - `views.py` — View functions (business logic)
  - `urls.py` — App-level URL routes
  - `admin.py` — Admin site registration
  - `apps.py` — App configuration
  - `templates/todoapp/` — HTML templates
    - `landing.html` — Landing page
    - `task_list.html` — List tasks
    - `task_form.html` — Create a task

---

### `manage.py`

```python
#!/usr/bin/env python
"""Django's command-line utility for administrative tasks."""
import os
import sys


def main():
    """Run administrative tasks."""
    # Point Django at the settings module for this project
    os.environ.setdefault('DJANGO_SETTINGS_MODULE', 'config.settings')
    try:
        # Run Django management commands (e.g., runserver, migrate)
        from django.core.management import execute_from_command_line
    except ImportError as exc:
        raise ImportError(
            "Couldn't import Django. Are you sure it's installed and "
            "available on your PYTHONPATH environment variable? Did you "
            "forget to activate a virtual environment?"
        ) from exc
    # Execute the command provided in the terminal, e.g. `python manage.py runserver`
    execute_from_command_line(sys.argv)


if __name__ == '__main__':
    main()
```

- You will often run commands like:
  - `python manage.py runserver` (start dev server)
  - `python manage.py makemigrations` (create migration files from model changes)
  - `python manage.py migrate` (apply migrations to the database)

---

### `config/settings.py` (Selected highlights)

```python
from pathlib import Path

BASE_DIR = Path(__file__).resolve().parent.parent

# SECURITY WARNING: keep the secret key used in production secret!
SECRET_KEY = 'your-secret-key'  # In production, load from an environment variable

# SECURITY WARNING: don't run with debug turned on in production!
DEBUG = True  # Set to False in production

ALLOWED_HOSTS = []  # Add your domain(s) here in production, e.g. ['example.com']

INSTALLED_APPS = [
    'django.contrib.admin',
    'django.contrib.auth',
    'django.contrib.contenttypes',
    'django.contrib.sessions',
    'django.contrib.messages',
    'django.contrib.staticfiles',
    'todoapp',  # Our app that implements the to-do features
]

TEMPLATES = [
    {
        'BACKEND': 'django.template.backends.django.DjangoTemplates',
        'DIRS': [],  # Add extra template folders here (e.g., BASE_DIR / 'templates')
        'APP_DIRS': True,
        'OPTIONS': {
            'context_processors': [
                'django.template.context_processors.request',
                'django.contrib.auth.context_processors.auth',
                'django.contrib.messages.context_processors.messages',
            ],
        },
    },
]

DATABASES = {
    'default': {
        'ENGINE': 'django.db.backends.sqlite3',  # SQLite is great for development
        'NAME': BASE_DIR / 'db.sqlite3',        # The database file lives at the project root
    }
}

LANGUAGE_CODE = 'en-us'      # Default language/locale
TIME_ZONE = 'UTC'            # Server timezone; set to your local timezone in projects
STATIC_URL = 'static/'       # URL prefix for static files (e.g., /static/styles.css)
```

- Key idea: `INSTALLED_APPS` tells Django which apps are active. `todoapp` is where our to-do logic lives.
- `TEMPLATES` with `APP_DIRS=True` means Django will automatically look in each app’s `templates/` folder.

---

### `config/urls.py`

```python
from django.contrib import admin
from django.urls import path, include

urlpatterns = [
    # Django's built-in admin site (manage database records in the browser)
    path('admin/', admin.site.urls),
    # Include URL patterns from the todoapp at the root URL
    # This means requests like '/' or '/task_list' are handled by todoapp/urls.py
    path('', include('todoapp.urls')),
]
```

- `include('todoapp.urls')` hands off routing to the app-level URL config, keeping things organized.

---

### `todoapp/apps.py`

```python
from django.apps import AppConfig


class TodoappConfig(AppConfig):
    """Configuration for the todoapp Django application.

    Django uses this class to discover app settings like the app name and
    default behavior for primary key fields.
    """
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'todoapp'
```

- This tells Django how to set up your app.

---

### `todoapp/models.py`

```python
from django.db import models

# Create your models here.
class Task(models.Model):
    """Represents a single to-do item in the list."""
    # A short text description of the task (max 100 characters)
    title = models.CharField(max_length=100)
    # Whether the task has been completed yet (True/False)
    is_completed = models.BooleanField(default=False)
    # When the task was created; set automatically on creation
    created_at = models.DateTimeField(auto_now_add=True)

    def __str__(self):
        """How this object is shown as text (e.g., in the admin site)."""
        return self.title
```

- A `Model` defines your database structure in Python classes.
- Django’s ORM lets you create/read/update/delete tasks without writing SQL.

---

### `todoapp/admin.py`

```python
from django.contrib import admin
from . import models
# Register the Task model so it appears in Django's admin interface
admin.site.register(models.Task)
```

- Visit `/admin/` to manage tasks via the admin site (you’ll need a superuser).

---

### `todoapp/urls.py`

```python
from django.urls import path
from . import views

urlpatterns = [
    # '' means the root URL (e.g., http://localhost:8000/)
    path('', views.landing, name='landing'),  # Show the homepage/landing page
    # A page that lists all tasks
    path('task_list', views.task_list, name='task_list'),
    # A page with a form to create a new task
    path('task_create', views.task_create, name='task_create'),
    # A URL with a number in it (pk) used to toggle a task's completion
    path('task_toggle/<int:pk>', views.task_toggle, name='task_toggle'),
    # A URL with a number in it (pk) used to delete a task
    path('task_delete/<int:pk>', views.task_delete, name='task_delete'),
]
```

- `path('task_toggle/<int:pk>', ...)` shows how to capture a number from the URL and pass it to the view as `pk`.

---

### `todoapp/views.py`

```python
from django.shortcuts import render, redirect
from .models import Task
# Create your views here.
def landing(request):
    """Homepage view: shows links to the task list and create page."""
    return render(request, 'todoapp/landing.html')

def task_list(request):
    # Query all Task records from the database
    tasks = Task.objects.all()
    # Render the task list template, passing the tasks as a variable
    return render(request, 'todoapp/task_list.html', {'tasks': tasks})

def task_create(request):
    # Check if the request is a POST (form submission) or GET (initial page load)
    if request.method == 'POST':
        # When the user submits the form, the browser sends a POST request
        # Get the title from the form data
        user_title = request.POST.get('title')
        # Create a new Task object with the given title
        task = Task.objects.create(title=user_title)
        # Redirect to the task list page after creating the task
        return redirect('task_list')
    # If it's a GET request, render the task creation form
    return render(request, 'todoapp/task_form.html')

def task_delete(request, pk):
    # Look up the Task by its primary key (id) from the URL
    task = Task.objects.get(id=pk)
    # Delete the task from the database
    task.delete()
    # Redirect to the task list page after deleting the task
    return redirect('task_list')

def task_toggle(request, pk):
    # Fetch the task object by its unique ID (primary key) from the URL
    task = Task.objects.get(id=pk)
    # Flip the boolean: if True make it False, if False make it True
    task.is_completed = not task.is_completed
    # Save the updated task to the database
    task.save()
    # Redirect to the task list page after updating the task
    return redirect('task_list')
```

- The view reads/writes data using the model and returns an HTTP response, usually by rendering a template.
- `redirect('task_list')` sends the user to the named URL after an action.

---

### Templates

Templates are HTML files that can include dynamic content using Django’s template language.

#### `templates/todoapp/landing.html`
```html
{# Page heading shown on the homepage #}
<h1>Todo App</h1>
{# The {% url %} tag builds the correct link by the URL name from urls.py #}
<a href="{% url 'task_list' %}">Task List</a>
{# Link to the page where you can add a new task #}
<a href="{% url 'task_create' %}">Create Task</a>
```

#### `templates/todoapp/task_list.html`
```html
{# Page heading for the list of tasks #}
<h1>Task List</h1>
{# Link to the page where users can create a new task #}
<a href="{% url 'task_create' %}">Create Task</a>

<ul>
  {# Loop over the "tasks" variable passed from the view #}
  {% for task in tasks %}
  <li>
    {# Output the task title. {{ ... }} prints a variable's value #}
    {{task.title}} - 
    {# Show different text depending on the task's completion status #}
    {% if task.is_completed %}
      Completed
    {% else %}
      Not Completed
    {% endif %}
    {# Build URLs using the task's id as a path parameter #}
    <a href="{% url 'task_toggle' task.id %}">Toggle</a>
    <a href="{% url 'task_delete' task.id %}">Delete</a>
  </li>
  {% empty %}
  {# This runs if there are no tasks in the list #}
  <li>No tasks yet. Try creating one!</li>
  {% endfor %}
</ul>
```

#### `templates/todoapp/task_form.html`
```html
{# Simple form for creating a new task #}
<h2>Create Task</h2>
{# method="post" sends data securely to the server (not in the URL) #}
<form method="post">
  {# CSRF protection token required for POST forms in Django #}
  {% csrf_token %}
  {# The input name="title" must match what the view expects: request.POST.get('title') #}
  <input type="text" name="title" placeholder="Task Title" />
  <button type="submit">Create</button>
</form>
```

- Key template tags and concepts:
  - `{{ variable }}` outputs values
  - `{% for ... %} ... {% endfor %}` loops
  - `{% if ... %} ... {% endif %}` conditionals
  - `{% url 'name' arg %}` builds links from URL names
  - `{% csrf_token %}` protects POST forms from cross-site request forgery

---

## Key Concepts

- Models (M) define your data structure in `models.py`. Django’s ORM provides Python APIs for database operations.
- Views (V) are functions that handle requests, interact with models, and return responses (often HTML from templates).
- Templates (T) are HTML files with placeholders and logic for displaying dynamic data.
- URL Routing connects web addresses to view functions using `path()` and `include()`.
- HTTP Methods: `GET` to fetch pages, `POST` to submit data (forms).
- CSRF Protection: Always include `{% csrf_token %}` in POST forms.
- Admin Site: Quickly view and manage data at `/admin/` after creating a superuser.
- Settings: `DEBUG`, `ALLOWED_HOSTS`, `INSTALLED_APPS`, `DATABASES`, and `TEMPLATES` are common places you’ll configure.

---

## Practice Exercises

Try these small tasks to deepen your understanding:

1. Add an "Edit Task" feature.
   - Hint: Create a new view `task_edit(request, pk)` that loads a task, shows a form with the current title, and updates on POST.
   - URL: `path('task_edit/<int:pk>', views.task_edit, name='task_edit')`
   - Template: `task_form.html` can be reused with a pre-filled input.

2. Order tasks by newest first.
   - Hint: In `task_list`, use `Task.objects.order_by('-created_at')`.

3. Validate empty titles.
   - Hint: In `task_create`, check `if not user_title.strip():` then re-render the form with an error message.

4. Show a success message after creating/deleting a task.
   - Hint: Use Django’s messages framework: `from django.contrib import messages` and `messages.success(request, 'Created!')`.
   - Remember to display messages in templates.

5. Add a "Mark all completed" action.
   - Hint: New view that does `Task.objects.update(is_completed=True)` then `redirect('task_list')`.

6. Explore the admin site.
   - Hint: Run `python manage.py createsuperuser`, then log in at `/admin/` and add a few tasks.

---

## Summary

- You built a complete, minimal To‑Do app that demonstrates Django’s core MVT pattern.
- You learned how requests flow: URL → View → (Model + Template) → Response.
- You practiced using Django’s ORM, template tags, forms, and redirects.

Next steps:
- Use Django Forms or ModelForms for validation and cleaner form handling.
- Add user authentication so each user can manage their own tasks.
- Explore class-based views (CBVs) like `ListView`, `CreateView`, and `UpdateView`.
- Write tests in `todoapp/tests.py` to ensure everything works as your app grows.
