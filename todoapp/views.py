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