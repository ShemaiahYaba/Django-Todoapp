from django.apps import AppConfig


class TodoappConfig(AppConfig):
    """Configuration for the todoapp Django application.

    Django uses this class to discover app settings like the app name and
    default behavior for primary key fields.
    """
    default_auto_field = 'django.db.models.BigAutoField'
    name = 'todoapp'
