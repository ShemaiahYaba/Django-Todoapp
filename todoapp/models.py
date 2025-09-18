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
