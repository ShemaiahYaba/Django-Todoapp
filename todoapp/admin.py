from django.contrib import admin
from . import models
# Register the Task model so it appears in Django's admin interface
admin.site.register(models.Task)