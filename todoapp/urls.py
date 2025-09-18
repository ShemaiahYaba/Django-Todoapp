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